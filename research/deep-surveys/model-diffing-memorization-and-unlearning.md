---
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Post-Training Diffs and Local Fact Edits Fail When Distributed Pathways Remain Untouched

> **Primary Local Sources:**
> - `raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md` (Lindsey, Templeton, Marcus, Conerly, Batson & Olah, Oct 2024; Stage-Wise Model Diffing, Oct 2024; Insights on Crosscoder Model Diffing, 2025)
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 30: ROME causal tracing & rank-one MLP weight editing, local edits failing to carry over to related facts, LEACE linear concept erasure)
> - `raw-material/auto-ingested/06-slides.txt` (Pages 2–13: Editing facts, verbatim memorization for copyright, INLP nullspace projection, Meng et al. 2022 noise ablation)
> - `raw-material/frontier-sources/parameter-decomposition-spd-tpd-2026.md` (Section 3: Targeted Parameter Decomposition `arXiv:2607.13047` isolating rank-1 memorized-sequence subcomponents in a 12-block model)
> - `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` (Section 2: Imperfect interpretability for auditing, unlearning, and editing)

**Why** do local fact edits and surface refusal fail to erase distributed knowledge or verbatim memorization—and how can shared dictionaries compare a base model against its post-trained descendant?

---

## 1. Core Problem: Why Post-Training Audits and Fact Edits Miss Distributed Knowledge

When a base model is adapted into a chat assistant, or when a developer tries to edit a wrong fact or unlearn copyrighted/hazardous sequences, behavioral testing alone cannot see *what changed inside*. Two distinct problems arise from the **sample support** limit:
1. **Model Diffing:** Comparing a base model and its adapted descendant purely through prompt outputs misses latent changes (hidden refusal triggers, persona shifts, or residual base-model habits) that only fire on untested inputs.
2. **Memorization, Editing, and Unlearning:** Facts and verbatim sequences are rarely stored in one isolated slot with clean boundaries. Editing one phrasing or erasing one linear probe direction often fails to generalize to paraphrases or multi-hop consequences ("ripple effects"), while verbatim memorization can survive shallow behavioral refusal (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30; `06-slides.txt`, Pages 8–12).

---

## 2. Sparse Crosscoders for Model Diffing (Base vs. Chat / Adapted Models)

To compare two models mechanistically rather than only behaviorally, Anthropic introduced **Sparse Crosscoders** (`anthropic-sparse-crosscoders-model-diffing.md`, Sections 1–2):
- Instead of training separate single-layer SAEs on the base model and the chat model (whose feature indices do not align), a **shared crosscoder** reads activations from *both* models simultaneously and reconstructs both models' activations using a shared sparse latent vector $f_j(x)$.
- Crucially, the sparsity penalty uses the **L1 sum of per-model decoder norms** ($\sum_j f_j(x) \sum_m \|d_{j,m}\|_2$) rather than an L2-of-norms penalty. This avoids artificially forcing every feature to spread across both models, allowing the crosscoder to cleanly separate:
  - **Shared features:** Comparable decoder norms in both base and chat models ($\|d_{j,\text{base}}\|_2 \approx \|d_{j,\text{chat}}\|_2$).
  - **Model-specific features:** Decoder norm concentrated almost entirely in one model—surfacing chat-specific refusal, persona, or instruction-following features versus base-only features (`anthropic-sparse-crosscoders-model-diffing.md`, Section 2.3).
- Follow-up analyses (*Stage-Wise Model Diffing*, Oct 2024; *Insights on Crosscoder Model Diffing*, 2025) confirm that crosscoders surface real adaptation changes across checkpoints and even across different architectures, while cautioning that many extracted features remain only partially understood and can reflect training-distribution artifacts rather than clean causal modules (`anthropic-sparse-crosscoders-model-diffing.md`, Section 3).

---

## 3. Localized Model Editing (ROME) vs. Concept Erasure (INLP / LEACE)

Mechanistic editing modifies weights or activations directly instead of running full retraining (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30; `06-slides.txt`, Pages 3–13):
1. **Rank-One Model Editing (ROME, Meng et al., 2022):** Uses causal tracing (noise ablation + restoration) to localize the middle-layer MLP where a factual association (e.g., `"The Eiffel Tower is in Paris"`) is recalled, then applies a closed-form **rank-one weight update** to change the recalled target (e.g., to `"Seattle"` or `"Rome"`).
   - **Core failure mode:** As noted on Slide 30 (`Mechanistic_Interpretability_Lecture_Notes.txt`), such edits are *strikingly local* on the exact edited prompt, yet **often fail to carry over to related facts** (multi-hop deductions, paraphrases, or reverse queries) because the surrounding knowledge graph in other layers and training associations was never updated.
2. **Linear Concept Erasure (INLP & LEACE):**
   - **INLP** (`06-slides.txt`, Pages 9–10) iteratively trains linear probes for a concept (such as gender bias or verbatim memorization cues) and projects activations into each probe's nullspace.
   - **LEACE** (Belrose et al., 2023; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30) performs the minimal closed-form linear transformation making a concept undetectable by *any* linear classifier.
   - **Core failure mode:** Both erase only *linear* accessibility at the intervened site; nonlinear readouts or downstream layers can still reconstruct or route around the erased signal.

---

## 4. Memorization vs. Generalization and Surgical Unlearning

Verbatim memorization (e.g., copyright-sensitive passages; `06-slides.txt`, Page 8) behaves differently from generalizable reasoning because it relies on narrow **sample support**—memorized sequences are anchored to exact rare trigger prefixes rather than broad conceptual rules:
- **Counterfactual Memorization:** A model's probability of emitting a memorized sequence drops sharply when a single rare trigger word is paraphrased, whereas a genuinely generalized capability remains stable across paraphrases.
- **Weight-Space Surgical Unlearning (tPD, 2026):** Rather than only suppressing output raw answer scores at the surface, *Targeted Parameter Decomposition* (`parameter-decomposition-spd-tpd-2026.md`, Section 3; `arXiv:2607.13047`) isolates rank-1 weight subcomponents $U_c V_c^\top$ in a 12-block language model that specifically drive memorized sequences, enabling surgical ablation or rewiring of memorized continuations while preserving general language modeling.

---

## 5. Evidence Boundaries
- Crosscoder model diffing (`anthropic-sparse-crosscoders-model-diffing.md`, Section 3) is explicitly marked as an evolving research tool: relative decoder norms separate shared vs. model-specific directions, but causal ablation is still required to prove a chat-specific latent actually drives refusal or persona behavior.
- Local rank-one edits (ROME) and linear erasure (LEACE/INLP) do not establish complete unlearning: related multi-hop prompts, paraphrases, and nonlinear readouts can retain or recover the original fact (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30).
- Surgical rank-1 ablation of memorized sequences via tPD is demonstrated up to 12-block models; scaling full unlearning guarantees to frontier 70B+ models remains an open problem (`sharkey-open-problems-mech-interp-2025.md`, Section 2).
