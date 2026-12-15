# Companion Course Summary: Learn Mechanistic Interpretability (Open-Source Textbook)

- **Source URL:** https://learnmechinterp.com/ (Topics map: https://learnmechinterp.com/topics/, About: https://learnmechinterp.com/about/)
- **Author / License:** Open-source community textbook (original author Ivan Arcuschin, CC BY-SA 4.0)
- **Cross-Reference in Primary Lecture Notes:** Cited on Slide 39 (`Mechanistic_Interpretability_Lecture_Notes.txt`, line 1112) as *"an organized open reference."*

## 1. Textbook Architecture & Scope
*Learn Mechanistic Interpretability* organizes mechanistic interpretability into a prerequisite-ordered curriculum of **87 articles across 17 thematic blocks**, where each article explains a durable concept, technique, or limitation rather than summarizing a single paper in chronological publication order.

### Verified 17-Block Curriculum Map (`https://learnmechinterp.com/topics/`)
1. **Transformer Foundations (12 topics):** Prerequisites, transformer architecture, residual stream, attention QK/OV, MLPs.
2. **Interpretability Fundamentals (3 topics):** What is mechanistic interpretability; the Linear Representation Hypothesis (LRH).
3. **Basic Techniques (4 topics):** The Logit Lens and Tuned Lens; the Jacobian Lens.
4. **Causal Interventions (6 topics):** Activation patching and causal interventions; choosing causal mediators.
5. **Probing (6 topics):** Probing classifiers; truthfulness probing and the geometry of truth.
6. **Steering (8 topics):** Addition steering; ablation steering (including directional ablation).
7. **Model Editing (3 topics):** Localized fact editing (e.g., ROME) and its pitfalls; **LEACE** and linear concept erasure.
8. **Superposition & Feature Extraction (8 topics):** Superposition; **Sparse Autoencoders (SAEs)**, **Transcoders**, and **Crosscoders** for decomposing superposition.
9. **Feature Geometry (3 topics):** Feature geometry beyond one-dimensional directions (e.g., circular/multidimensional features).
10. **Model Diffing (3 topics):** Logit diff amplification and cross-model representation comparison.
11. **Hidden State Decoding (8 topics):** Decoding hidden vectors into natural language (including **Patchscopes** and related inspection methods).
12. **Circuit Finding (8 topics):** Induction heads and in-context learning; IOI; modern attribution graphs with explicit faithfulness tests.
13. **Black-Box Interpretability (1 topic):** Counterfactual resampling.
14. **Weight-Space Interpretability (3 topics):** Parameter decomposition.
15. **MI for AI Safety (6 topics):** **The Refusal Direction**, **Sleeper Agent Detection** (Hubinger et al., 2024; Anthropic defection probes), and **Deception Detection & Alignment Faking**, explicitly emphasizing the critical gap between trained backdoors ("model organisms") and natural strategic deception.
16. **Tools (3 topics):** `TransformerLens`, `nnsight`, `SAELens` / Neuronpedia ecosystem.
17. **More Resources (2 topics):** Glossary, reading lists, and community references.

## 2. Key Epistemic Emphasis Relevant to the Unified Course
- **Linearity as Both Blessing and Vulnerability:** In its AI Safety block (Refusal Direction, Sleeper Agents, Alignment Faking), LearnMI highlights that linear representations make safety-relevant states easy to detect with simple probes (e.g., contrastive activation directions), yet that same simplicity also makes them fragile under distribution shift or optimization pressure—and trained backdoors (lookup triggers) may be much more linearly salient than natural strategic deception.
- **Explicit Pitfalls of Editing & Erasure:** Covers both localized fact editing failures (side effects, lack of multi-hop ripple generalization) and the exact scope of LEACE (removes all *linear* predictability while leaving nonlinear readouts potentially intact).

## 3. Role in the Unified Curriculum
*Learn Mechanistic Interpretability* serves as the **encyclopedic concept textbook** bridging the concise 39-slide primary lecture notes with advanced topics including Tuned/Jacobian Lens, LEACE, Patchscopes, Model Diffing, Weight-Space Decomposition, Refusal Direction, and Sleeper Agent / Alignment Faking probes.
