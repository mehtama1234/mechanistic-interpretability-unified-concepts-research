# mechanistic-interpretability-unified-concepts-research — Why does reading one next word miss what a network is really holding inside?

# Hidden-State Decoding and Feature Geometry

> **Primary Local Sources:**
> - `raw-material/frontier-sources/patchscopes-latentqa-activation-oracles-2026.md` (Patchscopes `arXiv:2401.06102`; LatentQA `arXiv:2412.08686v2`, March 2026; Activation Oracles `arXiv:2512.15674v2`, Jan 2026; PatchLens `arXiv:2611.28487`, Nov 2026; 2D circular feature manifolds)
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 11: Logit lens & Tuned lens—safe reading is *where* the answer appears, not *how strong* it is; Belrose et al., 2023)
> - `raw-material/auto-ingested/04-slides.txt` (Pages 6–12: Logit lens, Backward lens, Future lens, Diffusion lens)
> - `raw-material/auto-ingested/08-slides.txt` (Pages 6–9: Revisiting Logit Lens and moving to causal mediation)
> - `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` (Section 1: Multidimensional and nonlinear feature geometry)

---

## 1. Core Problem: The Information Bottleneck of Fixed Unembedding Readouts

To inspect what a transformer "knows" at intermediate layer $\ell$, early interpretability relied on the **Logit Lens** (nostalgebraist, 2020; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 11; `04-slides.txt`, Pages 6–11): apply the final unembedding matrix $W_U$ directly to an intermediate residual vector $h^{(\ell)}$ to read off next-token probabilities. The **Tuned Lens** (Belrose et al., 2023; Slide 11) improved this by learning a per-layer affine translator $A_\ell h^{(\ell)} + b_\ell$ before multiplying by $W_U$. Related lenses (Backward Lens, Future Lens, Diffusion Lens; `04-slides.txt`, Page 12) extended this projection paradigm across gradients, future tokens, and diffusion steps.

Yet fixed linear unembedding lenses hit an **information** limit (`patchscopes-latentqa-activation-oracles-2026.md`, Section 1):
1. **Single-token output bottleneck:** Multiplying by $W_U$ forces every rich internal representation through a single next-token probability distribution. It cannot naturally verbalize multi-token entity descriptions, latent reasoning steps, or hidden personas.
2. **Coordinate-frame drift:** Early and middle layers use rotated or intermediate coordinate systems not yet aligned with the final vocabulary basis; Slide 11 warns that the safe reading of a logit lens is *where* the answer begins to appear, not *how strong* the internal signal truly is (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 11).

---

## 2. Patchscopes: Turning the Language Model Into Its Own Decoder (2024)

**Patchscopes** (Ghandeharioun et al., ICML 2024, `arXiv:2401.06102`; `patchscopes-latentqa-activation-oracles-2026.md`, Section 2) breaks the single-token bottleneck by replacing the fixed matrix $W_U$ with the language model itself:
- Extract an intermediate hidden vector $h$ from a **source prompt** at layer $\ell$ and token position $i$.
- Patch $h$ (optionally after a mapping $f$) into a **target inspection prompt**—for example, a few-shot description template ending in a placeholder token `x:`—at target layer $\ell^*$ of the same or a more capable target model.
- Allow the target model to generate a multi-token natural-language explanation of the entity or concept stored in $h$.

Because the target model's full nonlinear layers interpret $h$ in context, Patchscopes unifies Logit Lens and Tuned Lens as degenerate special cases while unlocking multi-token entity resolution, multi-hop intermediate state decoding, and cross-layer error diagnosis (`patchscopes-latentqa-activation-oracles-2026.md`, Section 2).

---

## 3. Trained Activation Decoders: LatentQA, Activation Oracles, and PatchLens (2026)

By 2026, hidden-state decoding progressed from hand-engineered inspection prompts to dedicated trained decoders (`patchscopes-latentqa-activation-oracles-2026.md`, Section 3):
1. **LatentQA (`arXiv:2412.08686v2`, March 2026):** Trains a decoder LLM on `(activation, natural-language Q&A)` pairs so auditors can query arbitrary properties of a hidden state in plain English (e.g., latent persona, hidden objective, or intermediate belief) and even backpropagate through the decoder to steer activations.
2. **Activation Oracles (`arXiv:2512.15674v2`, January 2026):** Trains general-purpose activation-explainer LLMs and rigorously benchmarks whether verbalized readings generalize to held-out tasks, secret knowledge, and out-of-distribution states rather than parroting prompt cues.
3. **PatchLens (`arXiv:2611.28487`, November 2026):** Systematizes contextual patching diagnostics to separate true information carried by the patched activation from background priors injected by the target inspection prompt.

---

## 4. Beyond 1D Rays: Multidimensional and Circular Feature Geometry

Even with better decoders, a second **information** limit arises when we assume every concept is a 1D linear direction (`patchscopes-latentqa-activation-oracles-2026.md`, Section 4; `sharkey-open-problems-mech-interp-2025.md`, Section 1):
- **2D Circular Manifolds:** Cyclic concepts—such as days of the week, months of the year, and modular arithmetic residues—are often embedded on **2D circles** $(\cos\theta, \sin\theta)$ inside the residual stream rather than along a single 1D line.
- **Why 1D Linear Probes Fail on Circles:** A 1D linear readout projects a circle onto a single axis (e.g., $\cos\theta$), collapsing distinct opposite states ($\theta$ and $-\theta$) onto identical scalar scores and losing half the cyclic structure. Recovering the true state requires either a **2D subspace readout** (decoding both $\cos\theta$ and $\sin\theta$ to recover $\text{atan2}$) or a nonlinear/contextual decoder.

---

## 5. Evidence Boundaries & Hallucination Controls
- **Decoder-prior hallucination risk:** A fluent natural-language decoder (Patchscopes, LatentQA, Activation Oracles, PatchLens) can confabulate plausible text from the inspection prompt template even when the patched vector carries noise (`patchscopes-latentqa-activation-oracles-2026.md`, Section 5).
- **Mandatory verification protocol:** Hidden-state decoding is observational (`08-slides.txt`, Page 9). Every decoded claim must be checked against **null/random-vector patching controls** and corroborated by **causal mediation / interchange interventions** on the source model.

---

# Why does reading one next word miss what a network is really holding inside?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** peephole, translate, circle, shadow, guess

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can forcing a middle state to guess one next word hide rich ideas and circular patterns stored inside?

Checking only the next predicted word is like looking through a tiny peephole. Rich ideas and multi-word facts get squeezed into a single word guess, and ideas arranged in a circle cast a flat shadow that merges opposite points. Letting a model translate the hidden state into full sentences reveals far more, if we test against blind guessing.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Replaced fixed single-token unembedding readouts (Logit Lens / Tuned Lens) with model-as-decoder contextual patching (Patchscopes, LatentQA, Activation Oracles, PatchLens) and multi-dimensional subspace readouts for circular manifolds.
2. **Why it helps:** Using the model itself (or a trained activation decoder) to verbalize patched hidden states expands readout bandwidth from one vocabulary token to full natural-language descriptions, while 2D subspace readouts preserve cyclic angles that 1D linear projections collapse.
3. **Why that matters:** Hidden-state inspection faces an information limit: projecting high-dimensional intermediate states through a fixed 1D linear axis or single-token vocabulary readout discards multi-token structure, coordinate-frame rotations, and 2D circular geometry.
4. **Simple picture:** Shining a flashlight from one side onto a clock face casts a flat shadow where 2 o'clock and 10 o'clock land on the exact same spot on the wall; you need two angles—or someone looking directly at the clock—to tell the true time.
5. **What would disprove it:** Patch a random or null vector into the exact same inspection prompt and compare decoder outputs against the real activation: if the decoder still produces confident descriptions from the prompt template alone, the reading is decoder hallucination rather than genuine internal information.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A doctor trying to understand a patient's full medical chart by asking only 'give me one single word' gets a vague guess, whereas handing the chart to a specialist who can answer open questions recovers the full diagnosis—provided the specialist does not invent symptoms from memory.
- **Where the analogy breaks:** A medical chart is written in a shared human language, whereas intermediate neural states live in rotated high-dimensional coordinates that may not align with the target decoder's own layer basis without a learned translator or careful layer matching.
- **Boundary / counterexample:** Natural-language activation decoders are observational tools: fluent verbalizations can come from the inspection prompt's prior, so decoded claims remain unverified until checked against null controls and causal patching in the source model.
- **Transfer puzzle:** A team uses a trained Activation Oracle to inspect hidden states from a customer-support bot. When patched into the prompt 'The user's hidden frustration level is: x', the oracle outputs 'High frustration about billing' on 90% of samples. *Before trusting this reading as a live monitoring signal, what two controls must the team run to rule out decoder confabulation?*
  - *Strong answer:* Demands (1) null/random-vector or mismatched-activation patching controls into the exact same inspection prompt to measure how often the oracle hallucinates 'High frustration' from the prompt prior alone, and (2) causal intervention tests in the source bot confirming that perturbing the decoded state actually changes support behavior.
  - *Common misconception:* Treats the oracle's fluent, specific sentence as direct proof that the hidden state encodes billing frustration.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Logit Lens / Tuned Lens** (a single-word peephole that projects middle states onto the output vocabulary, optionally after a learned linear alignment), **Patchscopes** (patching a hidden state into a target inspection prompt so the model translates it into multi-word plain language), **LatentQA / Activation Oracles / PatchLens** (trained natural-language decoders and contextual patching checks that answer open questions about hidden states), **2D Circular Feature Manifold** (a ring-shaped arrangement of cyclic concepts whose full angle is lost if squashed into a 1D linear shadow)
- **Source:** `research/deep-surveys/hidden-state-decoding-and-feature-geometry.md` (SHA-256: `1821990ed21bfef8…`)
- **What proof does not establish:** A fluent natural-language description produced by Patchscopes, LatentQA, or an Activation Oracle does not prove the source model causally uses that description without null-vector controls and causal mediation tests.
