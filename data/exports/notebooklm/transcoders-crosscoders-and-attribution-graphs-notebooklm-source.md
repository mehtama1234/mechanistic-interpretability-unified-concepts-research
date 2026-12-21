# mechanistic-interpretability-unified-concepts-research — How can we trace which hidden steps pass a clue from one layer to the next?

# Transcoders, Crosscoders, and Attribution Graphs

> **Primary Local Sources:**
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 27 Pages 31–32; Slides 32, 36, 38)
> - `raw-material/auto-ingested/08-slides.txt` (Pages 4–45: Causal Mediation Analysis, multi-step information flow, composition of interventions)
> - `raw-material/auto-ingested/09-slides.txt` (Pages 4–12, 36–49: Pointer-reference lookbacks, entity binding, mixing mechanisms)

---

## 1. Core Problem: From Static Feature Dictionaries to Multi-Step Computation

Standard Sparse Autoencoders (SAEs) decompose activations at a single site $x \mapsto f(x) \mapsto \hat{x}$, revealing *what* concepts are present in a residual stream or MLP activation (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27). However, knowing that a feature is active at layer $\ell$ does not directly explain *how* an earlier feature drives a later feature through a nonlinear MLP block.

In multi-step tasks—such as factual recall ("The Eiffel Tower is in the country of France" vs. "The Tokyo Tower is in the country of Japan"), state tracking ("Alice poured coffee into a cup. Then, she put it in the fridge. Now, the cup is cold"), or entity binding via pointer lookbacks (`raw-material/auto-ingested/08-slides.txt`, Pages 16–36; `raw-material/auto-ingested/09-slides.txt`, Pages 8–12, 36–45)—meaningful behavior depends on **movement of information across layers and token positions**. Tracing that movement via brute-force causal mediation analysis requires appropriate minimal pairs for every aspect of behavior and is computationally expensive (`raw-material/auto-ingested/08-slides.txt`, Page 45).

---

## 2. Transcoders: Sparse Input-to-Output Replacement for MLP Blocks

To expose computation rather than just static representation, Dunefsky, Chlenski, and Nanda (2024) introduced **transcoders** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27, Page 31):
- **Mechanism:** Unlike an SAE that reconstructs the same vector ($x \to \hat{x}$), a transcoder is trained to **imitate an MLP block**, mapping the MLP's *input* activation to its *output* activation through a sparse intermediate code.
- **Why this enables circuit tracing:** Because the transcoder replaces the opaque nonlinear MLP with a sparse feature bottleneck between input and output, the direct linear effect of an earlier feature on a later feature can be computed explicitly from the decoder weights of the earlier feature and the encoder weights of the later feature (when attention patterns are held fixed).

---

## 3. Attribution Graphs and Prompt-Specific Circuit Tracing

Stacking transcoders across layers allows researchers to construct **attribution graphs** for a single prompt: directed graphs showing which active sparse features influence which downstream features and ultimately the output logits (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27, Pages 31–32; citing Ameisen et al., 2025, *Circuit tracing*, and Lindsey et al., 2025, *On the biology of a large language model*).

The lecture notes highlight two concrete empirical discoveries from attribution graphs in **Claude 3.5 Haiku** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27, Page 31):
1. **Multi-hop factual reasoning:** On the prompt *"the capital of the state containing Dallas,"* the attribution graph reveals an explicit intermediate **"Texas" feature** activating before the output **"Austin,"** providing direct evidence of a two-hop internal computation rather than a single memorized shortcut.
2. **Forward planning in poetry:** When generating rhyming verse, features corresponding to the upcoming **rhyme word** light up *before* the model writes the line that ends with it, demonstrating internal look-ahead planning rather than purely reactive token-by-token continuation.

---

## 4. Connection to Causal Mediation and Multi-Mechanism Composition

Attribution graphs complement the causal mediation and causal abstraction frameworks taught in Stanford CS 221M (`raw-material/auto-ingested/08-slides.txt`, `09-slides.txt`):
- **Indirect effects and composition:** In `08-slides.txt` (Pages 10–24, 40–43), causal mediation tracks how swapping a mediator changes log-odds (e.g., $\mathrm{LogOdds}(\text{France}, \text{Japan} \mid \text{Eiffel}) - \mathrm{LogOdds}(\text{France}, \text{Japan} \mid \text{Eiffel w/ intervention})$) and shows how two interventions can be composed (e.g., combining Country from Tokyo Tower and Attribute "city" from Eiffel Tower to produce "Tokyo").
- **Algorithmic primitives and mixing mechanisms:** In `09-slides.txt` (Pages 8–12, 38–45), carefully designed counterfactuals reveal pointer-reference / lookback mechanisms (Prakash et al., 2025) and show that models can run multiple mechanisms in parallel—positional, lexical, and reflexive bindings (Gur-Arieh et al., 2025).
- **Bridge to transcoders:** While causal mediation and causal abstraction test *hypothesized* variables via counterfactual swaps, transcoder attribution graphs propose candidate multi-step feature pathways *per prompt* that can then be subjected to causal validation.

---

## 5. Cross-Layer / Cross-Model Generalization and Evidence Boundaries on Crosscoders

A central open challenge highlighted on Slide 38 of `Mechanistic_Interpretability_Lecture_Notes.txt` is:
- **Scaling causal validation:** Researchers can now find millions of features and draw prompt-level attribution graphs, yet rarely verify complete end-to-end mechanisms.
- **Generalization across prompts, training runs, and model families:** A prompt-specific attribution graph or single-layer dictionary does not automatically tell us how features persist across layers or align across training runs and model checkpoints.
- **Explicit Evidence Boundary (Crosscoders):** While the theme title includes *crosscoders* (architectures designed to learn shared sparse dictionaries across multiple layers or across two models to track cross-layer persistence and model diffs), the inspected local source files (`Mechanistic_Interpretability_Lecture_Notes.txt` and `raw-material/auto-ingested/*.txt`) explicitly document **transcoders** and **attribution graphs** (Slide 27, Pages 31–32) and the open **cross-run / cross-family generalization** problem (Slide 38), but do **not** contain mathematical specifications or empirical benchmarks for crosscoders. Therefore, no quantitative claims about crosscoders are made here beyond noting the cross-layer/cross-model gap they aim to address.
- **Unmodeled leftover signal and faithfulness:** Just as with SAEs, transcoders are sparse approximations of real MLP blocks; unmodeled residual error (leftover signal not captured by the sparse features) and non-fixed attention pathways mean an attribution graph is a hypothesis about information movement until verified by direct causal intervention on the underlying model (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slides 27, 36, 38).

---

# How can we trace which hidden steps pass a clue from one layer to the next?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** clues, bridge, steps, path, gaps

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can we map which early hidden clues actually feed into later clues across layers during a single answer?

A snapshot of one layer shows active clues, but not how they move forward. Replacing each hidden block with a sparse bridge maps input clues directly to output clues so we can trace a clear path of steps across layers. This traced path stays reliable only if leftover unmapped gaps do not carry the real answer.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Trained sparse transcoders to map each MLP block's input to its output through a sparse feature code, then stacked them across layers to build prompt-specific attribution graphs.
2. **Why it helps:** Standard SAEs only reconstruct activations at one point, leaving the nonlinear MLP transition opaque. Mapping MLP input directly to MLP output through sparse codes exposes explicit linear weights from earlier features to later features.
3. **Why that matters:** Multi-hop reasoning and forward planning depend on waiting and movement of intermediate information across layers (such as computing 'Texas' before 'Austin' or activating a rhyme word before the line ends). Attribution graphs trace that cross-layer movement directly on a single prompt.
4. **Simple picture:** Instead of taking separate photos of packages at two different warehouse doors, you install clear sorting chutes between the doors so you can watch each labeled box slide from the 'Dallas' chute into the 'Texas' chute and out to 'Austin'.
5. **What would disprove it:** Intervene directly on the traced intermediate feature (for example, suppress or swap the 'Texas' feature in the real model): if the final output ('Austin') does not shift as predicted by the attribution graph, then the traced edge was an artifact and the real computation traveled through unmodeled residual error.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A relay race handoff sheet that records which runner passed the baton to whom at each leg, rather than just listing which runners were on the track at each minute.
- **Where the analogy breaks:** In a relay race, one whole baton passes along a single track, whereas in a transformer many sparse features combine additively, attention heads route signals dynamically across token positions, and unmodeled residual 'dark matter' can bypass the sparse chutes.
- **Boundary / counterexample:** Attribution graphs are prompt-specific approximations whose fidelity depends on small transcoder error; the local corpus documents transcoders and attribution graphs but does not contain empirical specs for cross-layer/cross-model crosscoders, and full end-to-end causal validation across prompts remains an open problem.
- **Transfer puzzle:** A city water department builds a simplified pipe map linking pumping stations to neighborhood faucets, but 35% of total water flow runs through unmapped underground bypass tunnels. *If a technician uses only the simplified map to predict which valve shuts off a downtown leak, what will go wrong and what check is required?*
  - *Strong answer:* Predicts that closing the mapped valve may fail to stop the leak because the unmapped bypass tunnels ('dark matter' gaps) carry a large share of the real flow; requires measuring the unmapped flow fraction and directly testing the valve intervention in the real network.
  - *Common misconception:* Assumes that because the mapped pipes show a clear connected route from pump to faucet, shutting that pipe guarantees the leak will stop.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Transcoder** (a sparse bridge trained to imitate an MLP block by mapping its input to its output), **Attribution Graph** (a prompt-specific map of which earlier clues drive later clues and final outputs), **Causal Mediation Analysis** (swapping an intermediate clue between paired prompts to measure how much output shifts), **Dark Matter Error Node** (the unmodeled leftover gap between the sparse bridge output and the real MLP output)
- **Source:** `research/deep-surveys/transcoders-crosscoders-and-attribution-graphs.md` (SHA-256: `7c7ec584f18b863b…`)
- **What proof does not establish:** Prompt-specific attribution graphs show candidate pathways on one prompt under fixed attention and sparse MLP approximation; they do not prove circuit generalization across prompts or model families, and crosscoder benchmarks are outside the inspected local sources.
