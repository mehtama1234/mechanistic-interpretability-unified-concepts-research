# Frontier Source Brief: Mechanistic Interpretability Evaluation — MIB, SAEBench, and Statistical Estimation (2025–2026)

- **Scope:** Standardized, falsifiable evaluation benchmarks for circuit localization, causal variable localization, sparse autoencoders, and statistical rigor in mechanistic interpretability.
- **Primary Sources Pinned:**
  1. **Mueller, Geiger, Wiegreffe, Arad, Orgad, Ghandeharioun, Belinkov, Bau, et al. (2025):** *MIB: A Mechanistic Interpretability Benchmark*, ICML 2025 (`arXiv:2504.13151`).
  2. **Karvonen, Marks, Nanda, et al. (2025):** *SAEBench: A Comprehensive Benchmark for Sparse Autoencoders in Language Model Interpretability* (2025).
  3. **Statistical Estimation Framing (2026):** *Mechanistic Interpretability as Statistical Estimation* (`arXiv:2510.00845v4`, May 2026).
- **Cross-References in Local Course Corpus:**
  - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 23: Wang et al. circuit evaluation criteria—Faithfulness, Completeness, Minimality—and citation to Mueller et al., 2025, *MIB: a mechanistic interpretability benchmark*, ICML)
  - `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` (Section 1: Evaluation, Faithfulness, and Causal Verification)

---

## 1. MIB: A Mechanistic Interpretability Benchmark (ICML 2025, `arXiv:2504.13151`)

Before MIB, interpretability papers routinely invented bespoke tasks, metrics, and baselines—making it impossible to tell whether a new method genuinely beat simpler alternatives or merely looked plausible on one prompt template. **MIB** standardizes evaluation across **2 tracks, 4 tasks, and 5 models** (spanning multiple model families and scales):

### Track 1: Circuit Localization
- **Goal:** Identify the minimal subgraph of model components (attention heads, MLPs, edges) that causally implements a target task, evaluated via faithfulness-vs-circuit-size curves (CPR / CMD metrics under counterfactual patching).
- **Key Empirical Finding:** **Attribution-based methods** (e.g., EAP-IG / edge attribution patching with integrated gradients) and **learned mask optimization** consistently outperform naive gradient baselines and heuristic pruning on faithfulness-per-size trade-offs.

### Track 2: Causal Variable Localization
- **Goal:** Locate a subspace or feature set that implements a specific high-level causal variable in an abstract causal model, evaluated via **Interchange Intervention Accuracy (IIA)**.
- **Key Empirical Finding (Critical Proxy-Gap Result):**
  - **Supervised Distributed Alignment Search (DAS)**—which directly optimizes an orthogonal rotation to maximize counterfactual interchange intervention accuracy—decisively outperforms unsupervised dictionary methods.
  - Strikingly, **unsupervised SAE features do not outperform raw neurons** on causal variable localization in MIB! Optimising an unsupervised reconstruction + sparsity proxy does not automatically align dictionary axes with the task's true causal variables.

---

## 2. SAEBench: Exposing the Proxy Gap in SAE Evaluation (Karvonen, Marks & Nanda, 2025)

Early SAE research evaluated dictionaries almost exclusively via **reconstruction-sparsity Pareto frontiers** (`L0` sparsity vs. cross-entropy loss recovered / MSE). **SAEBench** evaluates SAEs across a comprehensive suite of **downstream, task-grounded metrics**—including sparse probing, spurious correlation removal (SHIFT), targeted concept unlearning, feature absorption, and automated interpretability—and reveals a sharp **incentive / proxy gap**:
- Improving unsupervised reconstruction (`MSE` / `CE loss recovered`) at fixed `L0` **does not monotonically improve** downstream utility (unlearning, probing, or avoiding feature absorption).
- Architectures that look superior on proxy reconstruction curves can suffer worse **feature absorption** (where a specific sub-feature absorbs a parent feature's activation on a subset of inputs, silently breaking downstream monitors and unlearning).
- Therefore, SAE quality cannot be judged by unsupervised reconstruction alone; it must be benchmarked on the exact downstream causal or monitoring task it is meant to serve.

---

## 3. Mechanistic Interpretability as Statistical Estimation (`arXiv:2510.00845v4`, May 2026)

*Mechanistic Interpretability as Statistical Estimation* reframes circuit discovery, probing, and feature attribution as **finite-sample statistical estimation problems** rather than deterministic microscope readouts:
- **Estimator Variance & Multiple Comparisons:** Scanning thousands of heads, neurons, or SAE latents on small prompt sets (e.g., 50–100 templates) creates severe selection bias and high variance; top-ranked "circuit components" can fluctuate across prompt samples or random seeds.
- **Identifiability & Confidence Bounds:** Without held-out prompt splits, confidence intervals, and explicit null models, high apparent faithfulness on a discovery split can reflect overfitting the circuit mask to sample noise rather than recovering a true underlying mechanism.
- **Methodological Standard:** Rigorous mechanistic claims require separating discovery splits from evaluation splits, reporting uncertainty/variance across prompts and seeds, and benchmarking against strong simple baselines (raw neurons, supervised DAS, random-subset controls).

---

## 4. Evidence Boundaries
- MIB's finding that SAE features did not beat raw neurons on causal variable localization applies to the evaluated unsupervised SAE families and MIB tasks; supervised or task-conditioned feature methods (like DAS or targeted crosscoders/clamping) remain stronger when causal alignment is directly optimized.
- Benchmark scores on 4–8 standardized tasks establish necessary baselines, not universal proof of real-world safety coverage; they guard against self-deception and proxy overfitting.
