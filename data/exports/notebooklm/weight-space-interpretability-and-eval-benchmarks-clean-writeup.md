# Why can a clean feature dictionary still fail to beat raw neurons on causal tests? — Clean Companion Writeup

> **Domain:** `mechanistic-interpretability-unified-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can tools that score well on neat reconstruction charts still lose to raw units on real cause-and-effect tests?

A tidy scorecard for rebuilding snapshots does not guarantee you found the real working parts. When you swap pieces in a true cause-and-effect test, a dictionary trained only on neat snapshots can fail to beat raw parts. Splitting the actual blueprint directly and checking scores on fresh data keeps us from mistaking noise for a real mechanism.

## 2. 5-Rung Why-Ladder
1. **What changed:** Shifted evaluation from unsupervised reconstruction-sparsity curves to standardized causal benchmarks (MIB Track 1/2, SAEBench, statistical estimation with held-out splits) and shifted decomposition from activation snapshots to direct weight-space parameter decomposition (APD, SPD, tPD).
2. **Why it helps:** Benchmarking methods head-to-head on counterfactual interchange interventions and held-out prompt splits exposes when unsupervised dictionaries fail to beat raw neurons, while rank-1 weight decomposition isolates minimal causal submodels directly in parameters.
3. **Why that matters:** Interpretability tooling faces an incentive or proxy gap: optimizing an unsupervised reconstruction proxy (L0 vs. MSE) or evaluating a circuit mask on its own discovery prompts rewards statistical artifacts and feature absorption rather than true causal alignment.
4. **Simple picture:** A car mechanic who only grades blueprints by how neatly the parts list fits on one page may still unplug the wrong wire; you only know you found the brake circuit when cutting that wire stops the wheels on a fresh test track.
5. **What would disprove it:** Compare unsupervised SAE latents, raw neurons, and supervised DAS on MIB Track 2 counterfactual interchange accuracy on held-out prompts: if unsupervised SAEs fail to beat raw neurons while supervised DAS wins, then unsupervised reconstruction sparsity is an insufficient proxy for causal variable localization.

## 3. Analogy & Where It Breaks
- **Familiar example:** A hospital ranks diagnostic software by how cleanly it compresses patient X-rays into small files, only to find on a blind clinical trial that the best compressor misses tumors that a raw unprocessed scan catches.
- **Where it breaks:** X-ray compression is explicitly lossy image storage, whereas neural networks store overlapping causal mechanisms in weight superposition where both raw neurons and unsupervised dictionaries can be misaligned with the true rotated causal subspace.

## 4. Active-Recall Transfer Check
- **Scenario:** A biotech team trains an unsupervised sparse dictionary on protein-folding activations and picks the winning dictionary because it achieves the lowest reconstruction error. They then use its top-ranked features to claim they found the causal binding-site circuit on a set of 60 proteins.
- **Question:** *What two methodological flaws threaten this claim, and how should the team redesign their evaluation?*
- **Strong answer:** Identifies (1) the proxy gap—optimizing unsupervised reconstruction error does not guarantee causal alignment over raw neurons or supervised alignment (DAS)—and (2) finite-sample selection bias from discovering and evaluating on the same 60 proteins; recommends counterfactual swap tests against raw-neuron and supervised baselines on held-out proteins with variance bounds.
- **Common misconception:** Assumes the dictionary with the cleanest reconstruction error automatically isolates the true causal binding-site mechanism.
