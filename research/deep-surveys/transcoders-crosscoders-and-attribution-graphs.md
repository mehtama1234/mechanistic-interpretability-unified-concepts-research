---
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Transcoders Trace Multi-Step Computation Across Layers Only Within Unmodeled Residual Bounds

> **Primary Local Sources:**
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 27 Pages 31–32; Slides 32, 36, 38)
> - `raw-material/auto-ingested/08-slides.txt` (Pages 4–45: Causal Mediation Analysis, multi-step information flow, composition of interventions)
> - `raw-material/auto-ingested/09-slides.txt` (Pages 4–12, 36–49: Pointer-reference lookbacks, entity binding, mixing mechanisms)

**Why** do single-site feature dictionaries fail to show how an earlier concept drives a later one—and why can attribution graphs still mislead if unmodeled leftover signal carries part of the computation?

---

## 1. Core Problem: From Static Feature Dictionaries to Multi-Step Computation

Standard Sparse Autoencoders (SAEs) decompose activations at a single site $x \mapsto f(x) \mapsto \hat{x}$, revealing *what* concepts are present in a residual stream or MLP activation (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27). However, knowing that a feature is active at layer $\ell$ does not directly explain *how* an earlier feature drives a later feature through a nonlinear MLP block.

In multi-step tasks—such as factual recall ("The Eiffel Tower is in the country of France" vs. "The Tokyo Tower is in the country of Japan"), state tracking ("Alice poured coffee into a cup. Then, she put it in the fridge. Now, the cup is cold"), or entity binding via pointer lookbacks (`raw-material/auto-ingested/08-slides.txt`, Pages 16–36; `raw-material/auto-ingested/09-slides.txt`, Pages 8–12, 36–45)—meaningful behavior depends on **movement of information across layers and word positions**. Tracing that movement via brute-force causal mediation analysis requires appropriate minimal pairs for every aspect of behavior and is computationally expensive (`raw-material/auto-ingested/08-slides.txt`, Page 45).

---

## 2. Transcoders: Sparse Input-to-Output Replacement for MLP Blocks

To expose computation rather than just static representation, Dunefsky, Chlenski, and Nanda (2024) introduced **transcoders** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27, Page 31):
- **Mechanism:** Unlike an SAE that reconstructs the same vector ($x \to \hat{x}$), a transcoder is trained to **imitate an MLP block**, mapping the MLP's *input* activation to its *output* activation through a sparse intermediate code.
- **Why this enables circuit tracing:** Because the transcoder replaces the opaque nonlinear MLP with a sparse feature bottleneck between input and output, the direct linear effect of an earlier feature on a later feature can be computed explicitly from the decoder weights of the earlier feature and the encoder weights of the later feature (when attention patterns are held fixed).

---

## 3. Attribution Graphs and Prompt-Specific Circuit Tracing

Stacking transcoders across layers allows researchers to construct **attribution graphs** for a single prompt: directed graphs showing which active sparse features influence which downstream features and ultimately the output answer scores (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27, Pages 31–32; citing Ameisen et al., 2025, *Circuit tracing*, and Lindsey et al., 2025, *On the biology of a large language model*).

The lecture notes highlight two concrete empirical discoveries from attribution graphs in **Claude 3.5 Haiku** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27, Page 31):
1. **Multi-hop factual reasoning:** On the prompt *"the capital of the state containing Dallas,"* the attribution graph reveals an explicit intermediate **"Texas" feature** activating before the output **"Austin,"** providing direct evidence of a two-hop internal computation rather than a single memorized shortcut.
2. **Forward planning in poetry:** When generating rhyming verse, features corresponding to the upcoming **rhyme word** light up *before* the model writes the line that ends with it, demonstrating internal look-ahead planning rather than purely reactive word-by-word continuation.

---

## 4. Connection to Causal Mediation and Multi-Mechanism Composition

Attribution graphs complement the causal mediation and causal abstraction frameworks taught in Stanford CS 221M (`raw-material/auto-ingested/08-slides.txt`, `09-slides.txt`):
- **Indirect effects and composition:** In `08-slides.txt` (Pages 10–24, 40–43), causal mediation tracks how swapping a mediator changes log-odds (e.g., $\mathrm{LogOdds}(\text{France}, \text{Japan} \mid \text{Eiffel}) - \mathrm{LogOdds}(\text{France}, \text{Japan} \mid \text{Eiffel w/ intervention})$) and shows how two interventions can be composed (e.g., combining Country from Tokyo Tower and Attribute "city" from Eiffel Tower to produce "Tokyo").
- **Algorithmic primitives and mixing mechanisms:** In `09-slides.txt` (Pages 8–12, 38–45), carefully designed counterfactuals reveal pointer-reference / lookback mechanisms (Prakash et al., 2025) and show that models can run multiple mechanisms in parallel—positional, lexical, and reflexive bindings (Gur-Arieh et al., 2025).
- **Bridge to transcoders:** While causal mediation and causal abstraction test *hypothesized* variables via counterfactual swaps, transcoder attribution graphs propose candidate multi-step feature pathways *per prompt* that can then be subjected to causal validation.

---

## 5. Cross-Layer / Cross-Model Generalization and Evidence Boundaries on Crosscoders

A central open challenge highlighted on Slide 38 of `Mechanistic_Interpretability_Lecture_Notes.txt` is:
- **Scaling causal validation:** Researchers can now find millions of features and draw prompt-level attribution graphs, yet rarely verify complete start-to-finish mechanisms.
- **Generalization across prompts, training runs, and model families:** A prompt-specific attribution graph or single-layer dictionary does not automatically tell us how features persist across layers or align across training runs and model checkpoints.
- **Explicit Evidence Boundary (Crosscoders):** While the theme title includes *crosscoders* (architectures designed to learn shared sparse dictionaries across multiple layers or across two models to track cross-layer persistence and model diffs), the inspected local source files (`Mechanistic_Interpretability_Lecture_Notes.txt` and `raw-material/auto-ingested/*.txt`) explicitly document **transcoders** and **attribution graphs** (Slide 27, Pages 31–32) and the open **cross-run / cross-family generalization** problem (Slide 38), but do **not** contain mathematical specifications or empirical benchmarks for crosscoders. Therefore, no quantitative claims about crosscoders are made here beyond noting the cross-layer/cross-model gap they aim to address.
- **Unmodeled leftover signal and faithfulness:** Similarly to SAEs, transcoders are sparse approximations of real MLP blocks; unmodeled residual error (leftover signal not captured by the sparse features) and non-fixed attention pathways mean an attribution graph is a hypothesis about information movement until verified by direct causal intervention on the underlying model (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slides 27, 36, 38).
