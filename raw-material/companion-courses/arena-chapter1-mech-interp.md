# Companion Course Summary: ARENA Chapter 1 — Transformer Interpretability

- **Source URL:** https://www.arena.education/chapter1
- **Program:** ARENA (Alignment Research Engineer Accelerator), Chapter 1: Transformer Interpretability
- **Cross-Reference in Primary Lecture Notes:** Cited on Slide 39 (`Mechanistic_Interpretability_Lecture_Notes.txt`, line 1113) as *"a hands-on curriculum with exercises on transformers, circuits and SAEs."*

## 1. Curriculum Structure & Branching Design
ARENA Chapter 1 is an implementation-first, engineering-oriented curriculum built around interactive PyTorch / TransformerLens / SAELens / `nnsight` notebooks. After two core foundational days covering transformer internals and mechanistic interpretability fundamentals, the syllabus splits into **three specialized branches** so learners can focus on their target research area:

1. **Core Foundations (Days 1–2):**
   - **Transformer from Scratch & `TransformerLens`:** Building a GPT-2-style transformer from scratch, understanding the residual stream, QK/OV circuit decomposition, and using `TransformerLens` hooks for activation caching, logit lens, and direct logit attribution.
   - **Induction Heads:** Reverse-engineering the two-layer composition (previous-token head + induction head) that implements in-context copying (`A B ... A -> B`).
2. **Branch 1 — Probing and Representations:**
   - **Interpretability with SAEs:** Practical sparse autoencoder workflows on real language models using **SAELens** and **Neuronpedia**, covering superposition prerequisites, latent classification/interpretation, and training & evaluating SAEs.
   - **Function Vectors & Model Steering:** Non-gradient-descent forward-pass interventions using function vectors extracted from in-context learning (ICL) tasks to trigger zero-shot execution, implemented on larger models using the **`nnsight`** library.
3. **Branch 2 — Circuits & Localization (IOI & Path Patching):**
   - **Indirect Object Identification (IOI) in GPT-2 Small:** Full hands-on replication of Wang et al. (2023) using logit difference, activation patching (denoising/noising), path patching, and verifying faithfulness, completeness, and minimality across Duplicate Token, S-Inhibition, Name Mover, Backup Name Mover, and Negative Name Mover heads.
4. **Branch 3 — Toy Models & Algorithmic Reverse-Engineering:**
   - **Superposition:** Implementing Anthropic's *Toy Models of Superposition* (Elhage et al., 2022) where models pack more interpretable directions than dimensions when features are sparse.
   - **Grokking & Modular Arithmetic:** Reverse-engineering a one-layer transformer trained on modular addition (`(a + b) mod p`), uncovering the discrete Fourier transform (DFT) and trigonometric-identity circuit (adapted from Neel Nanda and Tom Lieberum's notebook and accompanying paper).
   - **OthelloGPT:** Investigating emergent world representations in a sequence model trained on Othello moves using linear probes, logit attribution, and activation patching.

## 2. Core Pedagogical Rationale for Algorithmic & Toy Problems
As stated in ARENA Chapter 1, working on algorithmic and toy models serves four specific engineering goals:
- Practicing interpretability techniques on settings with known ground truth.
- Refining intuition for which diagnostic tools succeed or fail before scaling up.
- Isolating phenomena such as superposition or phase transitions (grokking) in controlled settings.
- Testing whether small-model circuit-discovery methods can be automated and scaled to frontier models.

## 3. Role in the Unified Curriculum
ARENA Chapter 1 provides the **hands-on PyTorch implementation backbone** complementing the conceptual 43-page lecture notes and Stanford CS 221M's formal causal abstraction theory—specifically supplying concrete coding blueprints for TransformerLens hooks, Induction Heads, IOI patching, Modular Arithmetic DFT circuits, SAELens/Neuronpedia latent inspection, and `nnsight` steering.
