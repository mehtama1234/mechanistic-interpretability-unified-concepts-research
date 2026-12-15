# Frontier Source Brief: Weight-Space Interpretability — Parameter Decomposition (APD, SPD, tPD) (2025–2026)

- **Scope:** Moving from activation-space dictionary learning (SAEs, transcoders) to direct **weight-space / parameter decomposition** that decomposes neural network weight matrices into minimal causal subcomponents.
- **Primary Sources Pinned:**
  1. **Braun, Bushnaq, Heimersheim, Mendel & Sharkey (2025):** *Interpretability in Parameter Space: Minimizing Mechanistic Description Length with Attribution-based Parameter Decomposition (APD)* (`arXiv:2501.14926`).
  2. **Bushnaq, Braun & Sharkey (2025):** *Stochastic Parameter Decomposition (SPD)* (`arXiv:2506.20790`, June 2025).
  3. **Targeted Parameter Decomposition (tPD) (2026):** *Targeted Parameter Decomposition* (`arXiv:2607.13047`, June 2026).
- **Cross-References in Local Course Corpus:**
  - `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` (Section 1: Weight-Space & Parameter Decomposition as a core methodological open problem)
  - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 38: "The right unit is still open. Neurons, dictionary features, transcoder features, or something defined on the weights themselves: the field has not settled which is most faithful and most useful.")

---

## 1. Why Activation-Space SAEs Leave a Gap: Superposition in Weights

Sparse Autoencoders (SAEs) and transcoders decompose **activations** on a dataset. That leaves two structural blind spots:
1. **Input-distribution dependence:** An activation dictionary can only see mechanisms that fire on the chosen audit dataset; dormant circuits (such as rare backdoors or out-of-distribution memorized pathways) remain invisible.
2. **Untangled activations vs. tangled weights:** Even if an SAE finds sparse features at layer $\ell$, it does not directly explain how the weight matrices $W$ themselves store multiple overlapping circuits in superposition ("parameter superposition") or how to surgically extract a self-contained subnetwork.

**Parameter Decomposition** reframes the unit of analysis from *activation features* to **weight-space subcomponents** that sum directly to the original network's weights:
$$W = \sum_{c=1}^{C} W_c$$
where each subcomponent $W_c$ is structured (typically low-rank or rank-1) and only a sparse subset of subcomponents is needed to compute the model's output on any given input.

---

## 2. From APD to Stochastic Parameter Decomposition (SPD, 2025)

1. **Attribution-based Parameter Decomposition (APD, Braun et al., 2025):** Introduced the goal of decomposing network parameters into minimal-description-length mechanisms—subcomponents that sum to the original weights, are individually simple (low-rank), and are sparsely active per input. However, APD was computationally expensive and fragile to scale because of top-$k$ attribution selection and gradient instability.
2. **Stochastic Parameter Decomposition (SPD, Bushnaq, Braun & Sharkey, `arXiv:2506.20790`, June 2025):** Replaced APD's brittle attribution step with **stochastic causal masks** over subcomponents:
   - Each weight matrix $W$ is decomposed into a sum of simple subcomponents $W \approx \sum_c W_c$.
   - On each training input $x$, a learned gating function computes continuous causal importance scores $g_c(x) \in [0, 1]$, and SPD trains with **stochastic subnetwork masking** so that randomly sampled subsets of active subcomponents still match the original model's intermediate activations and outputs.
   - This eliminates APD's hyperparameter brittleness, directly enforces **faithfulness under subnetwork ablation**, and recovers ground-truth circuits in toy models in superposition (TMS) and small transformers without requiring activation-only proxies.

---

## 3. Targeted Parameter Decomposition (tPD, June 2026)

*Targeted Parameter Decomposition* (`arXiv:2607.13047`, June 2026) scales parameter decomposition to multi-layer language models by focusing decomposition on a **target behavior or distribution** while preserving exact parameter additivity:
- **Rank-1 Subcomponent Factorization:** Each matrix $W$ is decomposed into rank-1 outer products:
  $$W = \sum_{c=1}^{C} U_c V_c^\top$$
  so every subcomponent has minimal structural complexity (rank 1) and can be selectively turned on, ablated, or rewired in weight space.
- **Submodel Extraction at ~7% FLOPs:** On a **4-block, 28M-parameter transformer**, tPD extracted a sparse, self-contained **CSS submodel** that reproduced the target CSS-generation behavior while using only **~7% of the full model's FLOPs**.
- **Surgical Ablation and Rewiring in a 12-Block Transformer:** On a **12-block transformer**, tPD isolated rank-1 parameter subcomponents responsible for **memorized sequences**, enabling surgical ablation of memorized continuations and targeted rewiring without collapsing general language modeling capabilities.

---

## 4. Evidence Boundaries & Open Limits
- Parameter decomposition is still early in its scaling curve: tPD demonstrates strong results on 4-block (28M) and 12-block transformers, whereas frontier 70B+ parameter models have not yet been fully decomposed in weight space.
- Targeted decomposition (tPD) trades global whole-model coverage for tractability on a chosen target distribution—meaning off-target circuits outside the targeted slice are bundled into residual/background components rather than fully factorized.
