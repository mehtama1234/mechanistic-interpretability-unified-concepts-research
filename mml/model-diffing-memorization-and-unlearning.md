# Why does erasing one memorized answer leave the old habit alive elsewhere?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** copy, patch, spread, compare, trigger

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can patching a single wrong fact or checking a few replies still leave old memorized habits hidden inside a tuned model?

A single fact or memorized passage rarely lives in just one neat box. When you patch one phrasing, related clues stay spread across other pathways, so a slightly different trigger still wakes up the old copy. To see what truly changed after tuning, you must compare both models side by side rather than trusting one prompt.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Combined joint base-vs-chat sparse crosscoder diffing (using L1 sum of per-model decoder norms) with counterfactual paraphrase tests and weight-space surgical ablation (tPD) instead of relying solely on local rank-one edits (ROME) or single-layer linear erasure (INLP/LEACE).
2. **Why it helps:** Reading both models through one shared sparse dictionary separates shared knowledge from fine-tuning-specific additions, while paraphrase and multi-hop ripple checks expose where local edits failed to update related pathways.
3. **Why that matters:** Auditing fine-tuning, memorization, and unlearning hits a sample support limit: behavioral tests only probe a tiny slice of triggers, and local edits modify only one narrow cue while leaving correlated pathways and nonlinear encodings untouched.
4. **Simple picture:** Changing a store's address on one printed flyer does not update the sign on the highway or the map in your neighbor's drawer; anyone who takes a different road still drives to the old building.
5. **What would disprove it:** Apply a local fact edit (such as ROME) or linear erasure (LEACE/INLP), then test multi-hop follow-up questions, paraphrases, and nonlinear readouts: if the edited prompt flips while related inferences still recall the old fact, the edit was purely local.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** An editor fixes a misspelled character name on page 12 of a printed novel using correction tape, leaving the old spelling intact on every other page and in the index.
- **Where the analogy breaks:** Words in a book sit at discrete, readable page numbers, whereas neural facts and memorized sequences are stored in overlapping distributed weights where editing one key-value association can silently distort unrelated associations or leave nonlinear backups intact.
- **Boundary / counterexample:** Crosscoder diffing surfaces candidate model-specific features but still requires causal ablation to prove behavioral impact; surgical rank-1 unlearning via tPD is validated up to 12-block transformers rather than frontier 70B+ models.
- **Transfer puzzle:** A legal team asks an AI vendor to remove a copyrighted novel excerpt from a deployed assistant. The vendor applies a localized weight patch so the opening sentence no longer triggers the excerpt, and shows a passing test on that exact prompt. *Why is that single-prompt pass insufficient proof of unlearning, and what two checks should the legal team demand?*
  - *Strong answer:* Explains that local patches only alter one narrow trigger while memorized pathways and related clues remain spread across the model; demands paraphrase/shifted-trigger stress tests (including multi-hop or prefix perturbations) plus a model-diffing or causal weight audit comparing before and after.
  - *Common misconception:* Accepts the passing test on the opening sentence as proof that the copyrighted passage has been permanently erased from the model.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Sparse Crosscoder Model Diffing** (comparing a base model and a tuned model through one shared dictionary to separate shared habits from newly added ones), **ROME (Rank-One Model Editing)** (a localized weight patch at one memory site that flips a single fact phrasing without updating related inferences), **LEACE / INLP Concept Erasure** (projecting out linear directions so linear alarms stop firing, even if nonlinear pathways still hold the copy), **Counterfactual Memorization** (measuring how much a verbatim continuation relies on an exact rare trigger rather than general reasoning)
- **Source:** `research/deep-surveys/model-diffing-memorization-and-unlearning.md` (SHA-256: `a59c32a7f79c95fb…`)
- **What proof does not establish:** Decoder-norm separation in a crosscoder does not by itself prove causal necessity without ablations, and localized edits or linear erasure do not prove complete unlearning under paraphrase or retraining.
