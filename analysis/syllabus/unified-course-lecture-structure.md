# Unified 12-Week Multi-University Course & Lecture Structure: Mechanistic Interpretability

> **Provenance & Evidence Pinning:** Every slide range, reading, and quantitative anchor below is grounded in verified local files:
> - **Primary Lecture Notes (43 pages, 39 slides):** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (`sha256: 4e947840d5963dc0faec529a04f1ebd7d44691370fd1461853341194bbffb66b`)
> - **Stanford CS 221M (Spring 2026):** `raw-material/auto-ingested/syllabus.txt` (`sha256: 827f78c5...`), `02-slides.txt`–`09-slides.txt`, `final-project.txt`, and `raw-material/companion-courses/stanford-cs221m-spring-2026.md`
> - **ARENA Chapter 1:** `raw-material/companion-courses/arena-chapter1-mech-interp.md`
> - **Learn Mechanistic Interpretability:** `raw-material/companion-courses/learn-mech-interp-textbook.md`
> - **External Frontier Anchors:** Oxford AIGI (`arXiv:2611.08438`), Anthropic Circuit Tracing / Biology (March & May 2025), Sharkey et al. (`arXiv:2501.16496`), Anthropic Sparse Crosscoders (Oct 2024), plus verified 2025–2026 Wave 3 papers (`arXiv:2508.15841`, `arXiv:2603.29262`, `arXiv:2401.06102`, `arXiv:2412.08686v2`, `arXiv:2512.15674v2`, `arXiv:2611.28487`, `arXiv:2506.20790`, `arXiv:2607.13047`, `arXiv:2504.13151`, `arXiv:2510.00845v4`).

---

## 1. Curriculum Architecture: Why Five Sources Fuse Into One 12-Week Arc

Each source contributes a distinct missing layer:
1. **Primary 43-Page Lecture Notes (Slides 1–39):** Supplies the clean, end-to-end narrative spine—tracking one concrete task (Indirect Object Identification in GPT-2 Small, 160 prompt pairs) from observational clues to causal patching, then scaling out to linear representations, superposition, SAEs, transcoders, steering, MoE neurons (Nov 2026), mechanistic shaping (Nov 2026), and Goodharting of probe monitors.
2. **Stanford CS 221M (Spring 2026):** Supplies the formal causal abstraction & structural causal model (SCM) backbone (Icard, Geiger, Zur, Huang), distinguishing "reading" activations from surgical causal interventions, causal mediation, counterfactual design, Distributed Alignment Search (DAS), and memorization/palimpsestic inference.
3. **ARENA Chapter 1:** Supplies the PyTorch / `TransformerLens` / `SAELens` / `nnsight` implementation exercises (Induction Heads, IOI, Grokking/Modular Arithmetic DFT circuits, OthelloGPT, Function Vectors).
4. **Learn Mechanistic Interpretability (87 articles, 17 blocks):** Supplies the encyclopedic conceptual bridge (Tuned/Jacobian Lens, LEACE, Patchscopes, Model Diffing, Weight-Space Decomposition, Refusal Direction, Sleeper Agents & Alignment Faking).
5. **Oxford AIGI (`arXiv:2611.08438`) & Frontier Briefs (2025–2026):** Supplies the 6 research orientations, cross-layer attribution graphs, learning dynamics / developmental interpretability (SLT/RLCT), hidden-state verbalizers (LatentQA/Oracles/PatchLens), parameter decomposition (SPD/tPD), and rigorous statistical/benchmark validation (MIB/SAEBench).

---

## 2. Master 12-Week Curriculum Overview Table

| Week | Module Title | Primary Slides (Pages) | Pillar Mapping | Zero-GPU Verification Lab | Fundamental Limit |
|---|---|---|---|---|---|
| **Week 1** | Shortcuts, Evidence Hierarchy & The IOI Benchmark | Slides 1–6 (pp. 1–6) | `evidence-hierarchy-and-shortcuts` | `lab01_evidence_hierarchy_and_shortcuts.py` | `information` |
| **Week 2** | Residual Stream Geometry, QK/OV Circuits & Observational Lenses | Slides 7–14 (pp. 7–15) | `residual-stream-and-qk-ov-circuits` | `lab02_residual_stream_and_qk_ov_circuits.py` | `information` |
| **Week 3** | Activation Patching, Attribution Patching & Causal Abstraction | Slides 15–19 (pp. 15–20) | `activation-patching-and-causal-abstraction` | `lab03_activation_patching_and_causal_abstraction.py` | `feedback_or_delay` |
| **Week 4** | IOI Circuit, Head 9.6 Self-Repair (Hydra), Induction & Faithfulness | Slides 20–24 (pp. 20–26) | `ioi-circuit-self-repair-and-faithfulness` | `lab04_ioi_circuit_self_repair_and_faithfulness.py` | `boundary_constraint` |
| **Week 5** | Linear Representation Hypothesis, Superposition & Sparse Autoencoders | Slides 25–28 (pp. 26–33) | `linear-representation-superposition-and-saes` | `lab05_linear_representation_superposition_and_saes.py` | `boundary_constraint` |
| **Week 6** | Transcoders, Crosscoders, Model Diffing & Attribution Graphs | Slide 27 (pp. 31–32) + Frontier | `transcoders-crosscoders-and-attribution-graphs` | `lab06_transcoders_crosscoders_and_attribution_graphs.py` | `waiting_or_movement` |
| **Week 7** | Activation Steering, Directional Ablation, Clamping & Concept Erasure (LEACE/ROME) | Slides 29–30 (pp. 33–35) | `steering-concept-erasure-and-mechanistic-shaping` | `lab07_steering_concept_erasure_and_mechanistic_shaping.py` | `incentive_or_proxy_gap` |
| **Week 8** | Units of Analysis Revisited (MoE Neurons) & Mechanistic Shaping | Slides 31–34 (pp. 35–40) | `steering-concept-erasure-and-mechanistic-shaping` | `lab07` + Toy Reliance-vs-Expression Verification | `incentive_or_proxy_gap` |
| **Week 9** | Probe Monitors Under Optimization Pressure, Goodharting & Safety Limits | Slides 34–36 (pp. 39–42) | `probe-monitors-reliance-and-safety-limits` | `lab08_probe_monitors_reliance_and_safety_limits.py` | `incentive_or_proxy_gap` |
| **Week 10** | Synthesis, Six Research Orientations & Do Models "Understand"? | Slides 37–39 (pp. 42–43) + AIGI | Cross-Pillar Synthesis | Full 8-Lab Verification Suite + Paper Replication | All 6 Limits |
| **Week 11** | **Frontier Capstone I:** Developmental Interp (Grokking, SLT/RLCT) & Model Diffing / Unlearning | Wave 3 Frontier + CS 221M Wk 8 | `induction-heads-grokking-and-learning-dynamics`, `model-diffing-memorization-and-unlearning` | Worked Problems 9–10 + Crosscoder/Fourier Labs | `feedback_or_delay`, `sample_support` |
| **Week 12** | **Frontier Capstone II:** Hidden-State Decoding (Patchscopes/Oracles), Weight-Space (SPD/tPD) & Benchmarks (MIB/Variance) | Wave 3 Frontier (2025–2026) | `hidden-state-decoding-and-feature-geometry`, `weight-space-interpretability-and-eval-benchmarks` | Worked Problems 11–12 + `TransformerLens`/`SAELens`/`nnsight`/`circuit-tracer` Blueprints | `information`, `incentive_or_proxy_gap` |

---

## 3. Detailed Week-by-Week Lecture & Lab Plan

### Week 1 — Right Answer, Wrong Reason: Evidence Hierarchy & The IOI Benchmark
- **Primary Lecture Notes:** Slides 1–6 (pp. 1–6) — Shortcut learning (hospital X-ray tag), decompilation metaphor (GPT-2 Small's 124M weights), 5-rung hierarchy of evidence (Behavior -> Input Attribution -> Probing -> Features -> Causal Mechanism), IOI task (`IO`, `S1`, `S2`, `END`), Logit Difference (`LD = logit(Mary) - logit(John)`, Worked Example A: `LD = 3 -> 95.3%`), and 160 clean/counterfactual prompt pairs differing by a single token (`S2`).
- **Companion Readings:**
  - *CS 221M:* Week 1 (`syllabus.txt`, `02-slides.txt`: Review of language models) & Week 2 (`03-slides.txt`: Behavioral analysis & input attribution; `04-slides.txt`: Probes).
  - *LearnMI:* Block 2 (Interpretability Fundamentals) & Block 5 (Probing).
  - *Oxford AIGI (`arXiv:2611.08438`):* Section 4.1 (Behavioural vs. Mechanistic Understanding).
- **Zero-GPU Lab:** `lab01_evidence_hierarchy_and_shortcuts.py` — Simulates a genuine-feature model vs. a shortcut-cue model with identical in-distribution accuracy and proves why behavioral tests miss hidden shortcuts unless guessed in advance, while internal causal checks separate them.
- **Deep Why-Question:** *Why can two models achieve identical held-out accuracy while one fails catastrophically on a new hospital or prompt distribution?* (Limit: **`information`** — output accuracy throws away which internal cue produced the label.)

### Week 2 — The Shared Notebook: Residual Stream, QK/OV Circuits & Observational Lenses
- **Primary Lecture Notes:** Slides 7–14 (pp. 7–15) — Residual stream as additive shared notebook ($x^{(L)} = x^{(0)} + \sum \text{Attn}_\ell + \sum \text{MLP}_\ell$; 768-dim in GPT-2 Small; LayerNorm scale-fixing caveat; MLPs as 3,072-neuron key-value memories), QK vs. OV circuit split ($W_{QK} = W_Q^\top W_K$, $W_{OV} = W_O W_V$; 144 heads; Worked Example B: score gap 2 -> 88.1% attention weight), Logit Lens, Direct Logit Attribution (head 9.9 writes ~+3 logits toward Mary; head 10.7 writes ~-2 logits against her), attention pattern of head 9.9, and Slide 14's explicit boundary (*"Evidence so far: observational only"*).
- **Companion Readings:**
  - *ARENA Ch. 1:* Days 1–2 (Transformer from scratch, `TransformerLens` hooks, Logit Lens, DLA).
  - *LearnMI:* Block 1 (Transformer Foundations) & Block 3 (Logit Lens, Tuned Lens, Jacobian Lens).
  - *Oxford AIGI:* Section 4.4 (Transformer Computation).
- **Zero-GPU Lab:** `lab02_residual_stream_and_qk_ov_circuits.py` — Implements an exact linear residual stream decomposition with QK/OV factored attention and LayerNorm scale freezing, verifying additive DLA vs. nonlinear dependence.
- **Deep Why-Question:** *Why does an attention head's large direct logit write or crisp attention pattern still fail to prove the model relies on it?* (Limit: **`information`** — observational attribution measures presence/alignment on one pass, not counterfactual necessity.)

### Week 3 — Surgical Editing: Activation Patching, Attribution Patching & Causal Abstraction
- **Primary Lecture Notes:** Slides 15–19 (pp. 15–20) — Activation patching (denoising vs. noising; why counterfactual prompts beat zero ablation), Recovered Fraction $R = (\text{LD}_{\text{patched}} - \text{LD}_{\text{cf}}) / (\text{LD}_{\text{clean}} - \text{LD}_{\text{cf}})$ over the 7.86-logit gap, first-order Taylor Attribution Patching ($\Delta M \approx (a_{\text{clean}} - a_{\text{cf}})^\top \partial M / \partial a$) and its softmax-nonlinearity pitfalls, 180-site residual stream patching heatmap (information sits at `S2` through Layer 7, moves to `END` across Layers 8–9), head-level patching with 1,000-resample bootstrap 95% CIs (`8.6: +0.29`, `8.10: +0.26`, `7.9: +0.19`, `7.3: +0.11`, `9.9: +0.22`, `10.0: +0.11`, `10.7: -0.49`, `11.10: -0.23`), and Worked Calculation for head 9.9 (`R = 0.22`) plus why `0.1` shows `R = 0.00` at `END` (wrong position).
- **Companion Readings:**
  - *CS 221M:* Week 3 (`05-slides.txt`: Emerging Causal Paradigm; `06-slides.txt`: Interventions), Week 4 (`08-slides.txt`: Causal Mediation Analysis), Week 5 (`09-slides.txt`: Designing Counterfactuals, DAS / Boundless DAS).
  - *LearnMI:* Block 4 (Causal Interventions & Choosing Causal Mediators).
- **Zero-GPU Lab:** `lab03_activation_patching_and_causal_abstraction.py` — Runs exact denoising/noising activation patching, compares against first-order Taylor attribution patching across linear vs. sharp-softmax regimes, and checks counterfactual alignment.
- **Deep Why-Question:** *Why does patching at the wrong token position or using zero ablation produce false negatives and off-distribution artifacts?* (Limit: **`feedback_or_delay`** — causal effects propagate along delayed, position-specific downstream pathways that must be probed on-manifold.)

### Week 4 — IOI Circuit, Self-Repair (Hydra Effect), Induction Heads & Evaluation Criteria
- **Primary Lecture Notes:** Slides 20–24 (pp. 20–26) — Head 9.6 anomaly (direct effect `+1.18` logits, total patching effect `R = -0.03`), Worked Example D contrasting **redundancy (OR-gate)** vs. **compensation / self-repair ("Hydra effect")** and why **path patching** separates them, Induction Head two-layer composition (`A B ... A -> B`), Slide 22 distribution-shift disproof test (*both names repeated*: accuracy drops `100% -> 86%`, mean LD drops `3.72 -> 1.28`), and Slide 23 circuit criteria (**Faithfulness, Completeness, Minimality** + out-of-template generalization).
- **Companion Readings:**
  - *CS 221M:* Week 4 readings (Wang et al. 2023 IOI; Mueller et al. 2025 MIB / Quest for the Right Mediator).
  - *ARENA Ch. 1:* Induction Heads & IOI Path Patching notebooks.
  - *LearnMI:* Block 12 (Circuit Finding).
- **Zero-GPU Lab:** `lab04_ioi_circuit_self_repair_and_faithfulness.py` — Simulates a multi-head circuit with both OR-gate backup redundancy and downstream Hydra self-repair, showing how direct effect diverges from total effect and how path patching isolates the mechanism.
- **Deep Why-Question:** *Why can knocking out a head that writes +1.18 logits directly toward the answer leave the final output almost unchanged?* (Limit: **`boundary_constraint`** — finite residual capacity and downstream LayerNorm/backup heads constrain and compensate for single-component perturbations.)

### Week 5 — Linear Representations, Polysemanticity, Superposition & Sparse Autoencoders
- **Primary Lecture Notes:** Slides 25–28 (pp. 26–33) — Why IOI's whole-head analysis fails for factual/conceptual knowledge stored in MLPs; polysemantic neurons (e.g., academic citations + English dialogue + HTTP + Korean text); Linear Representation Hypothesis ($h \approx \sum a_i d_i$) and non-orthogonal interference ($\cos 60^\circ = 0.5$) plus nonlinear counterexamples (days of the week on a circle); Superposition Worked Example C (3 features at $120^\circ$ in 2D, $\cos 120^\circ = -0.5$ filtered by ReLU when sparse); Sparse Autoencoders ($f(x) = \text{ReLU}(W_{\text{enc}} x + b_{\text{enc}})$, L1 penalty + unit decoder norm; 512 neurons -> >4,000 features; Claude 3 Sonnet 1M/4M/34M dictionaries, Golden Gate Bridge feature); SAE failure modes (**"dark matter" reconstruction error, feature splitting, feature absorption**) and TopK / JumpReLU variants.
- **Companion Readings:**
  - *ARENA Ch. 1:* Branch 1 (Interpretability with SAEs via `SAELens` & `Neuronpedia`) & Branch 3 (Superposition).
  - *LearnMI:* Block 8 (Superposition & Feature Extraction) & Block 9 (Feature Geometry).
  - *Oxford AIGI:* Sections 4.2–4.3 (Polysemanticity & Features).
- **Zero-GPU Lab:** `lab05_linear_representation_superposition_and_saes.py` — Packs $M > d$ sparse features in superposition, verifies ReLU interference thresholds, trains a toy SAE, and quantifies reconstruction dark matter and feature absorption.
- **Deep Why-Question:** *How can a 768-dimensional residual stream store hundreds of thousands of concepts, and what hidden errors do sparse autoencoders introduce when unpacking them?* (Limit: **`boundary_constraint`** — packing $M \gg d$ features into $d$ dimensions forces non-orthogonal geometry where sparsity buys capacity at the cost of collision and dark-matter residuals.)

### Week 6 — Transcoders, Crosscoders, Model Diffing & Attribution Graphs
- **Primary Lecture Notes:** Slide 27 (pp. 31–32) — Transcoders imitating MLP blocks, stacking cross-layer transcoders for prompt-level attribution graphs (Claude 3.5 Haiku: `"Dallas" -> "Texas" -> "Austin"` and poetry rhyme planning).
- **Companion & Frontier Readings:**
  - *Anthropic (Oct 2024):* `raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md` — L1-of-norms sparsity, cross-layer feature drift, base-vs-chat model diffing.
  - *Anthropic (March & May 2025):* `raw-material/frontier-sources/anthropic-circuit-tracing-biology-2025.md` — Cross-Layer Transcoders (CLTs), linearized replacement-model attribution graphs, Claude 3.5 Haiku biology case studies, and open-source `circuit-tracer` on Gemma-2-2B / Llama-3.2-1B.
  - *LearnMI:* Block 10 (Model Diffing), Block 11 (Hidden State Decoding / Patchscopes), Block 12 (Attribution Graphs).
- **Zero-GPU Lab:** `lab06_transcoders_crosscoders_and_attribution_graphs.py` — Builds a multi-layer toy MLP replacement model with cross-layer transcoders, compares per-layer SAE graph redundancy vs. CLT hop-back simplification, and measures error-node leakage.
- **Deep Why-Question:** *Why do per-layer SAEs produce tangled identity-relay graphs across layers, and what fidelity risks appear when we replace MLPs with cross-layer transcoders?* (Limit: **`waiting_or_movement`** — tracking features moving and drifting across layers/models creates redundant relay chains unless cross-layer mappings are modeled directly.)

### Week 7 — Activation Steering, Directional Ablation, Clamping & Concept Erasure
- **Primary Lecture Notes:** Slides 29–30 (pp. 33–35) — Activation steering ($h' = h + \alpha v$ via contrastive mean or SAE decoder), Directional ablation ($h' = h - (\hat{r}^\top h)\hat{r}$; Arditi et al. 2024 single-direction refusal mediation), Feature clamping ($h' = h + (c - f_i(h)) d_i$; Golden Gate Claude at ~10x max activation), plus weight-space edits (ROME rank-one MLP updates and multi-hop ripple failures) and **LEACE** (closed-form perfect *linear* concept erasure, leaving nonlinear readouts potentially intact).
- **Companion Readings:**
  - *ARENA Ch. 1:* Branch 1 (Function Vectors & Model Steering with `nnsight`).
  - *LearnMI:* Block 6 (Steering), Block 7 (Model Editing & LEACE), Block 15 (Refusal Direction).
  - *Oxford AIGI:* Sections 13.2–13.3 (PISCES concept erasure & steering vectors).
- **Zero-GPU Lab:** `lab07_steering_concept_erasure_and_mechanistic_shaping.py` — Implements contrastive steering, directional ablation, feature clamping, and LEACE linear erasure, measuring target behavior change vs. off-target capability side effects and nonlinear residual leakage.
- **Deep Why-Question:** *Why can removing a single direction disable refusal or erase linear probe accuracy while leaving the underlying concept recoverable by nonlinear readouts or causing collateral capability damage?* (Limit: **`incentive_or_proxy_gap`** — steering/erasing a single linear proxy direction does not guarantee removal of all nonlinear or distributed causal pathways.)

### Week 8 — Units of Analysis Revisited (MoE Neurons) & Mechanistic Shaping
- **Primary Lecture Notes:** Slides 31–34 (pp. 35–40) — Tigges et al. (Nov 10, 2026, Goodfire) on **Qwen3.6-35B-A3B** MoE routed activations: causally sparse (zeroing weakest 92% per input raises LM loss by only 2.9%), concisely describable (69% of neuron poles have one mode accounting for $\ge 90\%$ of ablation damage; average ~2.8 modes), and predictable (95% judge discrimination, 73% ablation-damage recovery); **Mechanistic Shaping** (Fel et al., Nov 2026, `arXiv:2611.07071`; $\mathcal{L} = \mathcal{L}_{\text{task}} + \lambda \mathcal{L}_{\text{mech}}$), RLFR (Goodfire, Feb 2026), GRPO Countdown experiment (ordinary training gamed reward within ~10 updates; expression shaping kept 96–98% honest), and Worked Example E (**Reliance vs. Expression**: $v=(1,0), z=(3,1)$, Model A $w=(2,0)$ has expression 3 & reliance 4; Model B $w=(0,2)$ has expression 3 & reliance 0).
- **Companion Readings:**
  - *LearnMI:* Block 14 (Weight-Space Interpretability).
  - *Sharkey et al. (`arXiv:2501.16496`):* Fundamental Units & Decomposition Open Problems.
- **Zero-GPU Lab:** Continuation of `lab07` — Verifies the Worked Example E reliance-vs-expression separation and simulates how expression penalties delete representations while reliance penalties decouple output dependence without deleting knowledge.
- **Deep Why-Question:** *Why is penalizing internal concept expression often the wrong training objective compared to penalizing output reliance?* (Limit: **`incentive_or_proxy_gap`** — a model may need to represent a concept like a hospital tag without basing its prediction on it; penalizing presence targets the wrong proxy.)

### Week 9 — Probe Monitors Under Optimization Pressure, Goodharting & AI Safety Limits
- **Primary Lecture Notes:** Slides 34–36 (pp. 39–42) — Linear probe monitors ($p(y=1|h) = \sigma(w^\top h + b)$) catching sleeper agents (Hubinger et al. 2024; MacDiarmid et al. 2024); **Goodhart's Law under gradient pressure** (direction rotation, layer migration, nonlinear re-encoding); Countdown shaping result (attached-probe balanced accuracy fell from `0.98 -> 0.57` by update 150 while freshly refitted probes recovered `0.97–0.98` at every checkpoint); parallel with CoT obfuscation (Baker et al., 2025, `arXiv:2503.11926`); Slide 36 Summary of Evidence.
- **Companion Readings:**
  - *LearnMI:* Block 15 (Sleeper Agent Detection, Deception Detection & Alignment Faking — trained backdoor salience vs. natural strategic deception).
  - *Oxford AIGI (`arXiv:2611.08438`):* Section 13.7 (Epistemic Risks & Operational Silent Failure Modes).
  - *CS 221M:* Week 8 Guest Lecture (Jing Huang on memorization & counterfactual tests).
- **Zero-GPU Lab:** `lab08_probe_monitors_reliance_and_safety_limits.py` — Simulates gradient optimization against a frozen linear probe monitor, demonstrating representation rotation that collapses frozen-probe accuracy while a refitted probe recovers near-100% detection.
- **Deep Why-Question:** *Why does a silent internal probe monitor fail to prove a dangerous concept has been removed once training optimizes against it?* (Limit: **`incentive_or_proxy_gap`** — optimizing against a fixed readout rewards hiding or rotating the internal state rather than eliminating the underlying behavior.)

### Week 10 — Synthesis, Six Research Orientations & Do Models "Understand"?
- **Primary Lecture Notes:** Slides 37–39 (pp. 42–43) — *"Do language models understand?"* (replacing philosophical slogans with empirical tests distinguishing general algorithms from heuristics, e.g., IOI's `100% -> 86%` both-names-repeated drop), Slide 38 Takeaways (validate before you believe; right unit is still open; interpretability as a training signal; scaling causal validation & adversarial-robust monitors), Slide 39 tooling ecosystem (`TransformerLens`, `nnsight`, `SAELens`, `Neuronpedia`).
- **Companion & Frontier Readings:**
  - *Oxford AIGI (`arXiv:2611.08438`):* Section 12 (Six Research Orientations: Pragmatic, Ambitious, Developmental, Across-Time, Introspective, Automated).
  - *Sharkey et al. (`arXiv:2501.16496`):* Socio-technical open problems & "imperfect interpretability."
  - *CS 221M:* `final-project.txt` — Replicating and explaining a key figure from a published MI paper.
- **Capstone Checkpoint:** Run the full 8-lab Zero-GPU verification suite (`python3 labs/run_all_labs.py`) and complete a CS 221M-style mentored key-figure replication notebook.
- **Deep Why-Question:** *How do we turn partial, imperfect mechanistic insight into reliable scientific and safety decisions without falling into false confidence?* (Integrates all 6 fundamental limits.)

---

## 4. Frontier Capstone Extension (Weeks 11–12: 2025–2026 Research Frontier)

### Week 11 — Frontier Capstone I: Developmental Interpretability, Grokking/SLT, Model Diffing & Unlearning
- **Core Modules & Quantitative Anchors:**
  1. **Developmental Interpretability & Grokking:** Two-layer Induction Head phase transitions (Olsson et al., 2022), Modular Addition **Fourier Multiplication Algorithm (FMA)** and continuous progress measures (Nanda et al., 2023; ARENA Ch. 1 Branch 3), **Singular Learning Theory (SLT)** free-energy crossover $F_n(W) = n\mathcal{L}(W) + \lambda(W)\ln n$ with RLCT collapse from $\lambda_{\text{mem}} \approx p^2/2$ to $\lambda_{\text{gen}} \approx p/2$ (`arXiv:2603.29262`), and asynchronous capability grokking across pretraining checkpoints (`arXiv:2508.15841`).
  2. **Model Diffing, Memorization & Unlearning:** Base-vs-chat **Sparse Crosscoder** model diffing via L1-of-norms sparsity and relative decoder norm ratios (`raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md`), ROME/MEMIT ripple-effect failures, **counterfactual memorization & palimpsestic inference** (CS 221M Week 8: Huang et al. 2024; Kuditipudi et al. 2025), and auditing **machine unlearning vs. shallow behavioral suppression**.
- **Problem Set & Hands-On Lab:** Worked Problems 9–10 in `analysis/problem-sets/worked-problem-sets-and-code-labs.md` (exact RLCT collapse & Fourier trig identity verification; crosscoder norm-ratio classification & ROME ripple-effect audit).
- **Deep Why-Question:** *Why do internal circuits reorganize abruptly during flat test-accuracy plateaus, and why do post-training edits or unlearning often mask rather than remove memorized pathways?* (Limits: **`feedback_or_delay`** & **`sample_support`**.)

### Week 12 — Frontier Capstone II: Hidden-State Decoding (Patchscopes/Oracles), Weight-Space (SPD/tPD) & Benchmarks (MIB/Variance)
- **Core Modules & Quantitative Anchors:**
  1. **Hidden-State Decoding & Non-Linear Feature Geometry:** **Patchscopes** inspection-prompt unification (`arXiv:2401.06102`), **LatentQA** (`arXiv:2412.08686v2`, ICLR 2026) and generalist **Activation Oracles** (`arXiv:2512.15674v2`) decoding hidden fine-tuned goals and system prompts into natural language, irreducible 2D circular feature manifolds (`arXiv:2405.14860`), and **PatchLens** browser-based Logit Lens + Activation Patching on NDIF (`arXiv:2611.28487`).
  2. **Weight-Space Interpretability & Rigorous Evaluation:** **Stochastic Parameter Decomposition (SPD)** (`arXiv:2506.20790`) and **Targeted Parameter Decomposition (tPD)** (`arXiv:2607.13047` — ~7% FLOPs via high-rank catch-all component & surgical rewiring of memorized sequences), **MIB** (`arXiv:2504.13151`, ICML 2025 — showing supervised DAS beats unsupervised SAEs on causal variable localization), **SAEBench**, and **Statistical Variance Analysis** (`arXiv:2510.00845v4` — decomposing CMA variance and EAP structural fragility).
- **Problem Set & Hands-On Code Blueprints:** Worked Problems 11–12 plus end-to-end idiomatic Python blueprints (`TransformerLens`, `SAELens`, `nnsight`, and Anthropic's `circuit-tracer`) in `analysis/problem-sets/worked-problem-sets-and-code-labs.md`.
- **Deep Why-Question:** *When do activation-space proxies and natural-language verbalizers mislead us, and how do weight-space decompositions, standardized causal benchmarks, and variance bars enforce scientific rigor?* (Limits: **`information`** & **`incentive_or_proxy_gap`**.)

