# mechanistic-interpretability-unified-concepts-research — Why can a clean feature dictionary still fail to beat raw neurons on causal tests?

# Weight-Space Interpretability and Evaluation Benchmarks

> **Primary Local Sources:**
> - `raw-material/frontier-sources/parameter-decomposition-spd-tpd-2026.md` (APD Braun et al. 2025; Stochastic Parameter Decomposition `arXiv:2506.20790`, June 2025; Targeted Parameter Decomposition `arXiv:2607.13047`, June 2026)
> - `raw-material/frontier-sources/mib-saebench-variance-eval-2026.md` (MIB `arXiv:2504.13151`, ICML 2025; SAEBench Karvonen, Marks & Nanda 2025; Mechanistic Interpretability as Statistical Estimation `arXiv:2510.00845v4`, May 2026)
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 23: Wang et al. faithfulness/completeness/minimality & Mueller et al. 2025 MIB; Slide 38: "The right unit is still open... something defined on the weights themselves")
> - `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` (Section 1: Weight-space & parameter decomposition, evaluation, faithfulness, and avoiding illusory explanations)

---

## 1. Core Problem: Proxy Metrics vs. Causal Reality and the Right Unit of Analysis

Two foundational questions define the 2025–2026 frontier of mechanistic interpretability:
1. **What is the right unit of analysis?** Activation-space methods (neurons, SAEs, transcoders) only observe what fires on a chosen dataset, leaving dormant circuits invisible and weight matrices tangled in parameter superposition (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 38; `parameter-decomposition-spd-tpd-2026.md`, Section 1).
2. **Are our evaluation metrics measuring real causal understanding or optimizing broken proxies?** For years, SAE papers optimized unsupervised reconstruction-sparsity curves (`L0` vs. `MSE` / cross-entropy recovered), while circuit papers invented custom one-off metrics—creating a severe **incentive or proxy gap** where proxy winners failed on actual causal tasks (`mib-saebench-variance-eval-2026.md`, Sections 1–2).

---

## 2. Weight-Space Interpretability: Parameter Decomposition (APD, SPD, tPD)

Parameter decomposition moves directly into **weight space**, factoring each network weight matrix $W$ into a sum of simple, low-rank subcomponents that reconstruct the original parameters (`parameter-decomposition-spd-tpd-2026.md`, Sections 1–3):
$$W = \sum_{c=1}^{C} W_c \qquad \text{(in tPD, rank-1 outer products } W_c = U_c V_c^\top\text{)}$$
1. **APD (Braun et al., 2025):** Proposed minimizing mechanistic description length directly in parameter space so that only a sparse set of simple weight subcomponents is active per input, though top-$k$ attribution made optimization brittle (`parameter-decomposition-spd-tpd-2026.md`, Section 2).
2. **Stochastic Parameter Decomposition (SPD, Bushnaq, Braun & Sharkey, `arXiv:2506.20790`, June 2025):** Replaced brittle attribution with **stochastic causal masks** over subcomponents, training learned importance gates $g_c(x) \in [0, 1]$ so randomly masked subnetworks faithfully preserve model activations and outputs (`parameter-decomposition-spd-tpd-2026.md`, Section 2).
3. **Targeted Parameter Decomposition (tPD, `arXiv:2607.13047`, June 2026):** Focused rank-1 decomposition $W = \sum_c U_c V_c^\top$ on target behaviors to scale to multi-layer language models:
   - Extracted a self-contained **CSS submodel** from a **4-block, 28M-parameter transformer** running at only **~7% of the full model's FLOPs**.
   - Isolated rank-1 memorized-sequence subcomponents in a **12-block transformer**, enabling surgical ablation and rewiring without destroying general language modeling (`parameter-decomposition-spd-tpd-2026.md`, Section 3).

---

## 3. Standardized Evaluation: MIB and SAEBench Expose the Proxy Gap

Standardized benchmarks in 2025–2026 replaced bespoke visual anecdotes with head-to-head causal tests (`mib-saebench-variance-eval-2026.md`, Sections 1–2):
- **MIB: A Mechanistic Interpretability Benchmark (Mueller, Geiger et al., ICML 2025, `arXiv:2504.13151`; cited on Slide 23):** Evaluates methods across **2 tracks, 4 tasks, and 5 models**:
  - **Track 1 (Circuit Localization):** Attribution methods (e.g., edge attribution patching with integrated gradients) and learned mask optimization consistently win faithfulness-vs-circuit-size trade-offs over naive baselines.
  - **Track 2 (Causal Variable Localization):** Measured via Interchange Intervention Accuracy (IIA), **supervised Distributed Alignment Search (DAS)** decisively beats unsupervised dictionary methods—and crucially, **unsupervised SAE features do not outperform raw neurons** (`mib-saebench-variance-eval-2026.md`, Section 1).
- **SAEBench (Karvonen, Marks & Nanda, 2025):** Evaluates SAEs across downstream tasks (sparse probing, SHIFT spurious-correlation removal, targeted unlearning, feature absorption, and automated interpretability). It demonstrates that better unsupervised reconstruction (`MSE` / `CE loss recovered`) at fixed `L0` **does not monotonically translate** into better downstream causal utility and can mask severe **feature absorption** (`mib-saebench-variance-eval-2026.md`, Section 2).

---

## 4. Mechanistic Interpretability as Statistical Estimation (May 2026)

*Mechanistic Interpretability as Statistical Estimation* (`arXiv:2510.00845v4`, May 2026; `mib-saebench-variance-eval-2026.md`, Section 3) adds a statistical discipline to circuit and feature benchmarks:
- Scanning thousands of candidate heads, neurons, or SAE features on a small prompt sample creates **multiple-comparisons selection bias** and high estimator variance.
- A circuit mask evaluated on the same prompts used to discover it can look highly faithful purely from overfitting sample noise.
- Reliable mechanistic evaluation therefore requires **held-out prompt splits**, **variance / confidence intervals across samples and seeds**, and **strong simple baselines** (raw neurons, supervised DAS, random masks).

---

## 5. Evidence Boundaries
- Weight-space decomposition (SPD, tPD) is validated up to 4-block (28M) and 12-block transformers; decomposing frontier 70B+ models end-to-end in parameter space remains an open engineering challenge (`parameter-decomposition-spd-tpd-2026.md`, Section 4).
- MIB's finding that SAE features did not beat raw neurons on Track 2 applies to unsupervised SAEs on the evaluated causal variable localization tasks; supervised alignment (DAS) or task-conditioned decompositions remain strong when causal objectives are directly optimized (`mib-saebench-variance-eval-2026.md`, Section 4).

---

# Why can a clean feature dictionary still fail to beat raw neurons on causal tests?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** scorecard, blueprint, parts, swap, noise

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can tools that score well on neat reconstruction charts still lose to raw units on real cause-and-effect tests?

A tidy scorecard for rebuilding snapshots does not guarantee you found the real working parts. When you swap pieces in a true cause-and-effect test, a dictionary trained only on neat snapshots can fail to beat raw parts. Splitting the actual blueprint directly and checking scores on fresh data keeps us from mistaking noise for a real mechanism.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Shifted evaluation from unsupervised reconstruction-sparsity curves to standardized causal benchmarks (MIB Track 1/2, SAEBench, statistical estimation with held-out splits) and shifted decomposition from activation snapshots to direct weight-space parameter decomposition (APD, SPD, tPD).
2. **Why it helps:** Benchmarking methods head-to-head on counterfactual interchange interventions and held-out prompt splits exposes when unsupervised dictionaries fail to beat raw neurons, while rank-1 weight decomposition isolates minimal causal submodels directly in parameters.
3. **Why that matters:** Interpretability tooling faces an incentive or proxy gap: optimizing an unsupervised reconstruction proxy (L0 vs. MSE) or evaluating a circuit mask on its own discovery prompts rewards statistical artifacts and feature absorption rather than true causal alignment.
4. **Simple picture:** A car mechanic who only grades blueprints by how neatly the parts list fits on one page may still unplug the wrong wire; you only know you found the brake circuit when cutting that wire stops the wheels on a fresh test track.
5. **What would disprove it:** Compare unsupervised SAE latents, raw neurons, and supervised DAS on MIB Track 2 counterfactual interchange accuracy on held-out prompts: if unsupervised SAEs fail to beat raw neurons while supervised DAS wins, then unsupervised reconstruction sparsity is an insufficient proxy for causal variable localization.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A hospital ranks diagnostic software by how cleanly it compresses patient X-rays into small files, only to find on a blind clinical trial that the best compressor misses tumors that a raw unprocessed scan catches.
- **Where the analogy breaks:** X-ray compression is explicitly lossy image storage, whereas neural networks store overlapping causal mechanisms in weight superposition where both raw neurons and unsupervised dictionaries can be misaligned with the true rotated causal subspace.
- **Boundary / counterexample:** Targeted parameter decomposition (tPD) is currently demonstrated up to 4-block (28M) and 12-block transformers rather than frontier 70B+ models, and benchmark scores on 4-8 tasks establish necessary baselines rather than complete safety coverage.
- **Transfer puzzle:** A biotech team trains an unsupervised sparse dictionary on protein-folding activations and picks the winning dictionary because it achieves the lowest reconstruction error. They then use its top-ranked features to claim they found the causal binding-site circuit on a set of 60 proteins. *What two methodological flaws threaten this claim, and how should the team redesign their evaluation?*
  - *Strong answer:* Identifies (1) the proxy gap—optimizing unsupervised reconstruction error does not guarantee causal alignment over raw neurons or supervised alignment (DAS)—and (2) finite-sample selection bias from discovering and evaluating on the same 60 proteins; recommends counterfactual swap tests against raw-neuron and supervised baselines on held-out proteins with variance bounds.
  - *Common misconception:* Assumes the dictionary with the cleanest reconstruction error automatically isolates the true causal binding-site mechanism.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **MIB (Mechanistic Interpretability Benchmark)** (a standardized causal scorecard across 2 tracks, 4 tasks, and 5 models comparing circuit and variable localization), **SAEBench** (a downstream task scorecard showing that neat reconstruction curves do not guarantee unlearning or prevent feature absorption), **SPD / tPD (Parameter Decomposition)** (splitting the weight blueprint directly into minimal rank-1 parts U_c V_c^T that sum back to the original weights), **Supervised DAS (Distributed Alignment Search)** (optimizing a rotated subspace directly on counterfactual swaps rather than relying on unsupervised snapshots)
- **Source:** `research/deep-surveys/weight-space-interpretability-and-eval-benchmarks.md` (SHA-256: `cc72245cf2895914…`)
- **What proof does not establish:** Passing MIB or SAEBench on standard tasks does not guarantee coverage of all real-world safety failure modes, and tPD results on 12-block models do not yet prove turnkey scaling to 70B+ frontier weights.
