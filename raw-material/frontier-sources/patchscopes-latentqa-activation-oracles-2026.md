# Frontier Source Brief: Hidden-State Decoding — Patchscopes, LatentQA, Activation Oracles, and PatchLens (2024–2026)

- **Scope:** Evolution of hidden-state decoding methods from unembedding-projection lenses (Logit Lens, Tuned Lens) to model-as-decoder inspection prompts (Patchscopes, LatentQA, Activation Oracles, PatchLens) and non-1D feature geometry.
- **Primary Sources Pinned:**
  1. **Ghandeharioun, Caciularu, Pearce, Dixon & Geva (2024):** *Patchscopes: A Unifying Framework for Inspecting Hidden Representations of Language Models*, ICML 2024 (`arXiv:2401.06102`).
  2. **Pan, Chen, et al. (2024/2026):** *LatentQA: Teaching LLMs to Decode Activations Into Natural Language* (`arXiv:2412.08686v2`, March 2026).
  3. **Activation Oracles (2026):** *Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers* (`arXiv:2512.15674v2`, January 2026).
  4. **PatchLens (2026):** *PatchLens: Interpreting Intermediate Activations Through Contextual Patching* (`arXiv:2611.28487`, November 2026).
- **Cross-References in Local Course Corpus:**
  - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 11: Logit lens & Tuned lens—safe reading is *where* the answer appears, not *how strong* it is; Belrose et al., 2023)
  - `raw-material/auto-ingested/04-slides.txt` (Pages 6–12: Logit lens, Backward lens, Future lens, Diffusion lens)
  - `raw-material/auto-ingested/08-slides.txt` (Pages 6–9: Revisiting Logit Lens and its limits vs. causal mediation)

---

## 1. Why Unembedding Lenses (Logit Lens & Tuned Lens) Are Bottlenecked

Classic **Logit Lens** (nostalgebraist, 2020) multiplies an intermediate residual stream vector $h^{(\ell)}$ directly by the final unembedding matrix $W_U$ to read off next-token probabilities. **Tuned Lens** (Belrose et al., 2023) learns a per-layer affine translator $A_\ell h^{(\ell)} + b_\ell$ before applying $W_U$ to correct representational drift across layers.

However, both lenses suffer from a fundamental **information bottleneck**:
1. **Single-token vocabulary bottleneck:** Projecting onto $W_U$ can only ask "what single next token does this vector predict?" It cannot directly decode multi-token entities, latent reasoning plans, entity attributes, or concepts whose coordinates are not yet aligned with output token directions.
2. **Coordinate-frame mismatch:** Early and middle layers store structured intermediate representations (e.g., entity descriptors, syntactic roles, multi-dimensional manifolds like circular calendars or grids) that look like noise when projected onto the final unembedding basis.

---

## 2. Patchscopes: Using the Model Itself as a Natural-Language Decoder (2024)

Ghandeharioun et al. (`arXiv:2401.06102`) introduced **Patchscopes**, a unifying framework that replaces the fixed linear readout $W_U$ with the language model itself:
- Take a hidden representation $h$ from a **source prompt** at source layer $\ell$ and token position $i$.
- Patch $h$ (optionally via a mapping function $f$) into a **target inspection prompt** (e.g., `"Syria: Country in the Middle East; Leonardo DiCaprio: American actor; Samsung: South Korean multinational; x:"`, patching $h$ over the placeholder token `x`) at target layer $\ell^*$ of the same or a stronger target model.
- Let the target model generate free-form natural language describing the latent entity or attribute encoded in $h$.
- Patchscopes unifies Logit Lens, Tuned Lens, and projection methods as special cases while enabling multi-token entity resolution, cross-layer self-correction debugging, and multi-hop reasoning inspection.

---

## 3. Learned Natural-Language Decoders: LatentQA, Activation Oracles, and PatchLens (2026)

By 2026, hidden-state decoding matured from hand-crafted few-shot inspection prompts into trained, general-purpose activation decoders:
1. **LatentQA (`arXiv:2412.08686v2`, March 2026):** Fine-tunes a decoder LLM on pairs of `(target model activation, question-answer about latent content)` so an auditor can ask arbitrary natural-language questions ("What persona is this model adopting?", "What hidden goal is encoded here?") directly about an activation vector, and even backpropagate through the decoder to steer activations toward desired natural-language properties.
2. **Activation Oracles (`arXiv:2512.15674v2`, January 2026):** Trains LLMs specifically as general-purpose activation explainers across diverse tasks and layers, systematically evaluating whether verbalized explanations generalize to held-out prompts, secret knowledge, and out-of-distribution hidden states rather than merely repeating surface prompt cues.
3. **PatchLens (`arXiv:2611.28487`, November 2026):** Refines contextual patching diagnostics to characterize intermediate activations across layers while distinguishing genuine information encoded in the patched vector from prior hallucinations supplied by the target inspection prompt.

---

## 4. Beyond 1D Directions: Multidimensional Feature Geometry

In parallel with richer decoding, 2024–2026 geometry studies (Engels et al., 2024; Sharkey et al., 2025) demonstrated that not all neural features are isolated 1D rays:
- **Circular and Structured Manifolds:** Cyclic concepts (days of the week, months of the year, modular arithmetic residues) and spatial/temporal grids are frequently represented on **2D circles or low-dimensional nonlinear manifolds** embedded inside residual space.
- **Consequence for Linear Readouts:** A single 1D linear probe or 1D unembedding direction captures only one linear projection of a 2D circular manifold (e.g., $\cos\theta$), collapsing opposite sides of the cycle ($\theta$ and $-\theta$) to identical scalar scores unless a 2D subspace $(\cos\theta, \sin\theta)$ or nonlinear/contextual decoder is used.

---

## 5. Evidence Boundaries & Hallucination Risk
- Model-as-decoder methods (Patchscopes, LatentQA, Activation Oracles, PatchLens) gain massive expressive bandwidth over Logit Lens, **but introduce decoder-prior risk**: a fluent decoder LLM can confabulate plausible descriptions from the inspection prompt template even when the patched vector carries weak or zero signal.
- Therefore, every hidden-state decoding claim requires **null/random-vector controls** and **causal intervention verification** (confirming that patching or ablating the decoded direction actually alters the source model's downstream behavior).
