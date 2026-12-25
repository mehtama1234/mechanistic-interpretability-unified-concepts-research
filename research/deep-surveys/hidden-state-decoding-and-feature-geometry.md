---
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Fixed Word-Table Lenses Miss Multi-Step and Curved Internal Representations

> **Primary Local Sources:**
> - `raw-material/frontier-sources/patchscopes-latentqa-activation-oracles-2026.md` (Patchscopes `arXiv:2401.06102`; LatentQA `arXiv:2412.08686v2`, March 2026; Activation Oracles `arXiv:2512.15674v2`, Jan 2026; PatchLens `arXiv:2611.28487`, Nov 2026; 2D circular feature manifolds)
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 11: Logit lens & Tuned lens—safe reading is *where* the answer appears, not *how strong* it is; Belrose et al., 2023)
> - `raw-material/auto-ingested/04-slides.txt` (Pages 6–12: Logit lens, Backward lens, Future lens, Diffusion lens)
> - `raw-material/auto-ingested/08-slides.txt` (Pages 6–9: Revisiting Logit Lens and moving to causal mediation)
> - `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` (Section 1: Multidimensional and nonlinear feature geometry)

**Why** do fixed output-table readouts fail to decode multi-word thoughts, rotated middle-layer coordinates, and cyclic concepts—and why do natural-language activation decoders need null-vector controls to avoid hallucinating?

---

## 1. Core Problem: The Information Bottleneck of Fixed Unembedding Readouts

To inspect what a language model "knows" at intermediate layer $\ell$, early interpretability relied on the **Logit Lens** (nostalgebraist, 2020; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 11; `04-slides.txt`, Pages 6–11): apply the final unembedding matrix $W_U$ directly to an intermediate residual vector $h^{(\ell)}$ to read off next-word probabilities. The **Tuned Lens** (Belrose et al., 2023; Slide 11) improved this by learning a per-layer affine translator $A_\ell h^{(\ell)} + b_\ell$ before multiplying by $W_U$. Related lenses (Backward Lens, Future Lens, Diffusion Lens; `04-slides.txt`, Page 12) extended this projection method across gradients, future words, and diffusion steps.

Yet fixed linear unembedding lenses hit an **information** limit (`patchscopes-latentqa-activation-oracles-2026.md`, Section 1):
1. **Single-word output bottleneck:** Multiplying by $W_U$ forces every rich internal representation through a single next-word probability distribution. It cannot naturally verbalize multi-word entity descriptions, latent reasoning steps, or hidden personas.
2. **Coordinate-frame drift:** Early and middle layers use rotated or intermediate coordinate systems not yet aligned with the final vocabulary basis; Slide 11 warns that the safe reading of a logit lens is *where* the answer begins to appear, not *how strong* the internal signal truly is (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 11).

---

## 2. Patchscopes: Turning the Language Model Into Its Own Decoder (2024)

**Patchscopes** (Ghandeharioun et al., ICML 2024, `arXiv:2401.06102`; `patchscopes-latentqa-activation-oracles-2026.md`, Section 2) breaks the single-word bottleneck by replacing the fixed matrix $W_U$ with the language model itself:
- Extract an intermediate hidden vector $h$ from a **source prompt** at layer $\ell$ and word position $i$.
- Patch $h$ (optionally after a mapping $f$) into a **target inspection prompt**—for example, a few-shot description template ending in a placeholder symbol `x:`—at target layer $\ell^*$ of the same or a more capable target model.
- Allow the target model to generate a multi-word natural-language explanation of the entity or concept stored in $h$.

Because the target model's full nonlinear layers interpret $h$ in context, Patchscopes unifies Logit Lens and Tuned Lens as degenerate special cases while enabling multi-word entity resolution, multi-hop intermediate state decoding, and cross-layer error diagnosis (`patchscopes-latentqa-activation-oracles-2026.md`, Section 2).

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
