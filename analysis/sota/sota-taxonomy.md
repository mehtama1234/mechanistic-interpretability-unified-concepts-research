# Mechanistic Interpretability — 48-Subtopic SOTA Taxonomy

> **Status:** `draft_awaiting_meaning_review` | **Claims Allowed:** `false` | **Inspection Scope:** `complete_source_read`
> **Source JSON:** `data/sota-taxonomy.json` | **SHA-256 Ledger:** `data/papers-ledger.json`

## Overview (12 Canonical Topics × 4 Subtopics = 48 Subtopics)

| # | Topic ID | Topic | Fundamental Limit | Subtopics |
|---|---|---|---|---|
| 01 | `evidence-hierarchy-and-shortcuts` | Evidence Hierarchy & Shortcut Learning | `information` | Right Answer, Wrong Reason (Shortcut Learning); Five-Rung Evidence Hierarchy; Logit Difference vs. Probability Metrics; Understanding vs. Heuristic Falsification |
| 02 | `residual-stream-and-qk-ov-circuits` | Residual Stream & QK/OV Attention Circuits | `waiting_or_movement` | Additive Residual Stream & LayerNorm Freezing; QK and OV Circuit Factorization; Head Composition & Induction Heads; Logit Lens, Tuned Lens & Observational Localization |
| 03 | `activation-patching-and-causal-abstraction` | Activation Patching & Causal Abstraction | `information` | Clean vs. Counterfactual Interchange Patching; Attribution Patching & Scalable Gradient Approximations; Path Patching & Causal Mediation Analysis; Formal Causal Abstraction & Distributed Alignment Search (DAS) |
| 04 | `ioi-circuit-self-repair-and-faithfulness` | IOI Circuit, Self-Repair & Faithfulness Criteria | `feedback_or_delay` | Multi-Class IOI Circuit Architecture; Direct vs. Total Effect & Hydra Self-Repair; Faithfulness, Completeness & Minimality Criteria; Automated Circuit Discovery & Shared Benchmarks |
| 05 | `linear-representation-superposition-and-saes` | Linear Representation, Superposition & SAEs | `boundary_constraint` | Linear Representation Hypothesis & Non-Linear Exceptions; Superposition Geometry & Phase Transitions; Sparse Autoencoders (ReLU, TopK, JumpReLU); Neurons vs. Dictionaries in Mixture-of-Experts Models |
| 06 | `transcoders-crosscoders-and-attribution-graphs` | Transcoders, Crosscoders & Attribution Graphs | `boundary_constraint` | MLP Transcoders (Input-to-Output Sparse Maps); Sparse Feature Circuits & Multi-Layer Attribution Graphs; Biology of an LLM: Multi-Hop Reasoning & Planning; Cross-Layer & Cross-Model Feature Tracking (Crosscoders) |
| 07 | `steering-concept-erasure-and-mechanistic-shaping` | Steering, Concept Erasure & Mechanistic Shaping | `incentive_or_proxy_gap` | Activation Steering, CAA & Directional Ablation; SAE Feature Clamping (Golden Gate Claude); Rank-One Model Editing (ROME) & Linear Concept Erasure (LEACE); Mechanistic Shaping (Reliance vs. Expression Penalties) |
| 08 | `probe-monitors-reliance-and-safety-limits` | Probe Monitors, Reliance vs. Expression & Safety Limits | `incentive_or_proxy_gap` | Linear Probes & Sleeper-Agent Monitoring; Expression vs. Reliance Separation; Goodharting, Probe Rotation & Monitor Evasion; Chain-of-Thought Obfuscation & Open Scaling Limits |
| 09 | `induction-heads-grokking-and-learning-dynamics` | Induction Heads, Grokking & Learning Dynamics | `feedback_or_delay` | Induction Head Composition & Phase Changes; Modular Addition Fourier Multiplication Algorithm (Nanda et al.); Singular Learning Theory (SLT) & RLCT Complexity Collapse (arXiv:2603.29262); Asynchronous Capability Grokking & Developmental Dynamics in Pretraining (arXiv:2508.15841) |
| 10 | `model-diffing-memorization-and-unlearning` | Model Diffing, Memorization & Unlearning | `sample_support` | Sparse Crosscoder Base-vs-Chat Model Diffing; Localized Fact Editing (ROME/MEMIT) & Ripple-Effect Pitfalls; Counterfactual Memorization & Palimpsestic Inference (CS 221M Wk 8); Machine Unlearning vs. Shallow Behavioral Suppression |
| 11 | `hidden-state-decoding-and-feature-geometry` | Hidden-State Decoding & Feature Geometry | `information` | Patchscopes & Inspection-Prompt Unification (arXiv:2401.06102); LatentQA & Activation Oracles (arXiv:2412.08686v2, arXiv:2512.15674v2); Non-Linear & Circular Feature Manifolds Beyond 1D Directions; PatchLens & Accessible Hidden-State Decoding (arXiv:2611.28487) |
| 12 | `weight-space-interpretability-and-eval-benchmarks` | Weight-Space Interpretability & Evaluation Benchmarks | `incentive_or_proxy_gap` | Attribution-Based & Stochastic Parameter Decomposition (APD/SPD, arXiv:2506.20790); Targeted Parameter Decomposition (tPD, arXiv:2607.13047 — 7% FLOPs & Surgical Rewiring); MIB Circuit vs. Causal Variable Localization (arXiv:2504.13151 — DAS Beats SAEs); SAEBench & Statistical Variance Analysis (arXiv:2510.00845v4) |

## 01. Evidence Hierarchy & Shortcut Learning (`evidence-hierarchy-and-shortcuts`)

- **Fundamental Limit:** `information`
- **Core Why Question:** Why can two models reach identical test accuracy while using completely different internal rules, and what separates correlational observation from causal mechanism?

### 01.1 Right Answer, Wrong Reason (Shortcut Learning)

- **Research Problem:** High held-out accuracy cannot distinguish genuine task computation from spurious shortcuts—such as hospital tags printed on chest X-rays or positional and lexical heuristics in NLP—because both produce identical outputs on in-distribution benchmarks and fail silently under distribution shift.
- **Solution Approaches:**
  - Adversarial and stress-test evaluations (e.g., HANS syntactic heuristics, GSM-Symbolic, and IOI both-names-repeated shift tests) designed to break hypothesized surface cues.
  - Internal computation inspection and causal intervention to verify which variables drive predictions without having to guess every possible shortcut in advance.
  - Training-time shortcut suppression via mechanistic shaping penalties that penalize reliance on spurious concept directions rather than only task output loss.
- **Open Gap:** Behavioral stress tests only catch shortcuts that researchers anticipate in advance, while internal audits still struggle to certify the absence of unknown backup heuristics across open-ended prompts.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/03-slides.txt`

### 01.2 Five-Rung Evidence Hierarchy

- **Research Problem:** Interpretability methods produce evidence of wildly different epistemic strength—ranging from behavioral black-box outputs to input gradients, linear probes, dictionary features, and causal interventions—yet correlational findings are routinely overclaimed as causal mechanisms.
- **Solution Approaches:**
  - Structured five-rung epistemic ladder (Behavior -> Input Attribution -> Probing -> Features -> Causal Mechanism) that classifies every empirical result by whether it tests presence or causal use.
  - Explicit separation of observational hypotheses (attention patterns, logit lens, direct logit attribution) from interventional confirmation (activation patching, clamping, ablation).
  - Control tasks for probes (Hewitt & Liang 2019) to separate genuine linear accessibility from probe memorization capacity.
- **Open Gap:** Even top-rung interventions prove an effect only under the specific intervention distribution and prompt template tested, leaving a gap between local causal effects and complete mechanism claims.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`, `raw-material/auto-ingested/05-slides.txt`

### 01.3 Logit Difference vs. Probability Metrics

- **Research Problem:** Measuring model behavior with raw token probabilities flattens out near 0 and 1 due to softmax saturation, hiding large internal shifts and preventing linear decomposition across model components.
- **Solution Approaches:**
  - Logit difference metric LD = logit(correct) - logit(foil), which remains linear in the final normalized residual stream and maps two-token comparisons cleanly via 1/(1 + exp(-LD)).
  - Normalized recovered fraction R = (LD_patched - LD_cf) / (LD_clean - LD_cf) to compare intervention effects on a dimensionless scale across layers and heads.
  - Bootstrap confidence intervals over paired clean/counterfactual prompt sets (e.g., 160 IOI pairs resampled 1,000 times) to distinguish signal from noise.
- **Open Gap:** Logit difference requires a well-defined target/foil contrast and breaks down or becomes noisy when the denominator (LD_clean - LD_cf) is small or when open-ended generation has many valid continuations.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/02-slides.txt`

### 01.4 Understanding vs. Heuristic Falsification

- **Research Problem:** Debates over whether language models truly 'understand' or act as 'stochastic parrots' remain unfalsifiable when framed philosophically instead of as testable predictions about internal algorithms.
- **Solution Approaches:**
  - Mechanism-driven distribution-shift falsification: predicting exact failure modes from a recovered circuit (e.g., repeating both names in IOI cuts mean logit difference from 3.72 to 1.28 and accuracy from 100% to 86%).
  - Explicit scope bounding of mechanistic claims to the tested model, template family, and intervention set rather than extrapolating to general linguistic competence.
  - Emergent world-model testing (e.g., probing and intervening on board-state or entity-tracking representations) to separate general state tracking from narrow surface heuristics.
- **Open Gap:** Showing a narrow heuristic on one prompt template does not rule out more general circuits elsewhere in the model, and scaling falsification tests to multi-step reasoning remains manual and slow.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/03-slides.txt`, `raw-material/auto-ingested/09-slides.txt`

## 02. Residual Stream & QK/OV Attention Circuits (`residual-stream-and-qk-ov-circuits`)

- **Fundamental Limit:** `waiting_or_movement`
- **Core Why Question:** How does a transformer move information across token positions through a shared additive workspace, and why can attention heads be factored into independent 'where to look' and 'what to copy' circuits?

### 02.1 Additive Residual Stream & LayerNorm Freezing

- **Research Problem:** Although every attention and MLP block writes additively into the residual stream (x^(L) = x^(0) + sum Attn_l + sum MLP_l), nonlinear layer normalization before each block and before unembedding couples all components through a shared vector-norm denominator.
- **Solution Approaches:**
  - Shared-notebook residual-stream decomposition (Elhage et al. 2021) treating the residual stream as a communication channel read and written by all blocks.
  - Frozen-scale direct logit attribution (DLA): holding the final LayerNorm scale fixed per prompt so each component's direct contribution u_tilde^T c sums cleanly to the output logit difference.
  - Explicit distinction between additive final-vector decomposition and nonlinear upstream computation that produced each term.
- **Open Gap:** Additive decomposition credits only direct paths to the unembedding matrix and ignores indirect effects mediated through downstream blocks and LayerNorm variance shifts.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/02-slides.txt`, `raw-material/auto-ingested/04-slides.txt`

### 02.2 QK and OV Circuit Factorization

- **Research Problem:** Raw attention equations tangle four weight matrices (W_Q, W_K, W_V, W_O) per head, obscuring how each head separately chooses source positions and transforms moved content.
- **Solution Approaches:**
  - Bilinear factorization into W_QK = W_Q^T W_K (governing attention scores / where to look) and W_OV = W_O W_V (governing value copying / what to write into the residual stream).
  - Sharp softmax regime analysis showing modest QK score gaps (e.g., 4.0 vs. 2.0 -> 88.1% vs. 11.9% weight) produce near-exclusive token routing.
  - Position-encoding aware factorization extending QK/OV analysis from learned absolute embeddings (GPT-2) to rotary position embeddings (RoPE).
- **Open Gap:** QK/OV weight analysis alone cannot predict which subspaces are active on real natural-language inputs without accounting for LayerNorm, nonlinear MLP writes, and multi-head interference.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/02-slides.txt`

### 02.3 Head Composition & Induction Heads

- **Research Problem:** Single attention heads can only attend directly to token embeddings; solving multi-step algorithms like in-context copying ('A B ... A -> B') requires earlier heads to write intermediate signals that later heads read via Q-, K-, or V-composition.
- **Solution Approaches:**
  - Two-layer K-composition circuits: a previous-token head writes the identity of token t-1 at position t, allowing a later induction head to match the current token's query against shifted keys and copy the following token.
  - Tracking phase transitions in training dynamics where induction heads emerge abruptly alongside a sharp drop in in-context loss (Olsson et al. 2022).
  - Pointer and lookback mechanisms (Prakash et al. 2025) generalizing induction-style composition to entity binding and belief tracking across longer contexts.
- **Open Gap:** Beyond two-layer induction circuits, automatically identifying multi-hop Q/K/V composition paths in deep 32–80 layer frontier models remains combinatorially intractable.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/08-slides.txt`, `raw-material/auto-ingested/09-slides.txt`

### 02.4 Logit Lens, Tuned Lens & Observational Localization

- **Research Problem:** Projecting intermediate residual-stream states directly through the final LayerNorm and unembedding matrix (logit lens) suffers from cross-layer representational drift and rescaling artifacts (e.g., IOI logit difference peaking at 16.8 after Layer 9 before settling to 3.90).
- **Solution Approaches:**
  - Logit lens (nostalgebraist 2020) for fast observational localization of the exact layer where an answer emerges (flat at 0 through Layer 7, rising at Layer 7–9 in GPT-2 Small IOI).
  - Tuned lens (Belrose et al. 2023) learning an affine translator per layer to correct rotational and scaling drift before unembedding.
  - Direct logit attribution (DLA) paired with attention-pattern inspection (e.g., head 9.9 attending 83.1% to IO and writing +3.06 logits) to generate testable causal hypotheses.
- **Open Gap:** All lens and DLA readouts remain strictly observational (correlational) and cannot distinguish causally load-bearing heads from redundant bystanders or downstream-canceled writes.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

## 03. Activation Patching & Causal Abstraction (`activation-patching-and-causal-abstraction`)

- **Fundamental Limit:** `information`
- **Core Why Question:** How do counterfactual interchange interventions isolate which internal activations causally carry task-relevant variables instead of merely correlating with them?

### 03.1 Clean vs. Counterfactual Interchange Patching

- **Research Problem:** Crude ablations such as zero ablation push activations off the model's natural data manifold, conflating true causal importance with out-of-distribution breakdown.
- **Solution Approaches:**
  - Targeted counterfactual activation patching (denoising: clean -> counterfactual; noising: counterfactual -> clean) using minimal single-token pairs that keep all activations on-distribution.
  - Layer-by-position residual-stream sweeps (e.g., 12×15 = 180 patches in GPT-2 Small IOI) that localize information transfer from S2 (R ~ 0.9–1.0 through Layer 7) to END (R = 0.93 at Layer 9).
  - Mean ablation and resample ablation as principled baselines when single-token minimal counterfactuals are unavailable.
- **Open Gap:** Denoising and noising are neither strict sufficiency nor strict necessity tests under OR-gate redundancy or AND-gate conjunctions, and mirror-symmetric prompt pairs make both directions nearly identical rather than independent checks.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/06-slides.txt`, `raw-material/auto-ingested/08-slides.txt`

### 03.2 Attribution Patching & Scalable Gradient Approximations

- **Research Problem:** Running individual forward passes for every head, neuron, or SAE feature across a large transformer requires thousands to millions of interventions, making exhaustive activation patching computationally prohibitive.
- **Solution Approaches:**
  - First-order attribution patching (AtP, Nanda 2023): approximating ΔM ≈ (a_clean - a_cf)^T (∂M/∂a)|_{a_cf} for all components simultaneously using just one forward and one backward pass.
  - AtP* (Kramár et al. 2024): correcting first-order gradient failures around strongly nonlinear attention softmax and LayerNorm boundaries.
  - Two-stage workflow: using attribution patching to shortlist candidate components, then validating the shortlist with exact activation patching.
- **Open Gap:** First-order Taylor approximations can fail severely across sharp softmax transitions or saturating nonlinearities, producing both false negatives and false positives if not re-verified with exact patching.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

### 03.3 Path Patching & Causal Mediation Analysis

- **Research Problem:** Standard activation patching conflates a component's direct effect on the logits with its indirect effects routed through downstream attention heads and MLPs.
- **Solution Approaches:**
  - Path patching (Goldowsky-Dill et al. 2023): patching a sender component while freezing non-target downstream paths to isolate one sender->receiver edge at a time.
  - Causal mediation analysis (Vig et al. 2020; CS 221M Lecture 8) decomposing total effects into natural direct effects (NDE) and natural indirect effects (NIE) to trace multi-hop factual recall and entity binding.
  - Attention knockout (Geva et al. 2023) blocking specific position-to-position attention edges to verify exact information-routing channels.
- **Open Gap:** Path patching scales quadratically with the number of candidate edges and still assumes the experimenter chose the right granularity of sender and receiver units.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`, `raw-material/auto-ingested/08-slides.txt`

### 03.4 Formal Causal Abstraction & Distributed Alignment Search (DAS)

- **Research Problem:** High-level symbolic variables rarely align with single axis-aligned neurons or whole heads, requiring a formal bridge between symbolic causal models and distributed neural subspaces.
- **Solution Approaches:**
  - Causal abstraction framework (Geiger et al. 2021, 2025a, 2025b): aligning a low-level neural network to a high-level symbolic causal model via exact interchange intervention consistency (IIA).
  - Distributed Alignment Search (DAS / Boundless DAS, Geiger et al. 2024; Wu et al. 2023): learning orthogonal linear subspaces via SGD where interchange interventions replicate high-level symbolic variable swaps.
  - Principled counterfactual dataset design (CS 221M Lecture 9) isolating specific binding pointers, belief variables, and mixed mechanisms without confounding lexical cues.
- **Open Gap:** High interchange intervention accuracy on a learned subspace can overfit narrow counterfactual templates or discover non-unique alignments when multiple symbolic programs agree on the tested inputs.
- **Local Sources:** `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/08-slides.txt`, `raw-material/auto-ingested/09-slides.txt`

## 04. IOI Circuit, Self-Repair & Faithfulness Criteria (`ioi-circuit-self-repair-and-faithfulness`)

- **Fundamental Limit:** `feedback_or_delay`
- **Core Why Question:** Why does knocking out a strongly contributing head like GPT-2 Small's 9.6 barely move the output, and what strict criteria prove a discovered circuit is faithful, complete, and minimal?

### 04.1 Multi-Class IOI Circuit Architecture

- **Research Problem:** Solving Indirect Object Identification ('When Mary and John went to the store, John gave a book to -> Mary') requires coordinating token-identity detection at S2 with selective copying at END across multiple layers.
- **Solution Approaches:**
  - Seven-class, 26-head circuit decomposition (Wang et al. 2023) verified with bootstrapped patching: duplicate-token/induction heads at S2 -> S-inhibition heads (8.6 R=+0.29, 8.10 R=+0.26, 7.9 R=+0.19, 7.3 R=+0.11) -> Name Movers (9.9 R=+0.22, 10.0 R=+0.11) -> Negative Name Movers (10.7 R=-0.49, 11.10 R=-0.23).
  - Position-aware patching showing why duplicate-token head 0.1 registers R=0.00 at END despite being causally active at S2.
  - Joint multi-head patching (9.6 + 9.9 + 10.0 yielding R=0.36 vs. 0.31 sum of individual effects) exposing non-additive circuit interactions.
- **Open Gap:** Even in GPT-2 Small, IOI circuits vary across prompt templates and do not automatically generalize across training seeds or larger model families.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/09-slides.txt`

### 04.2 Direct vs. Total Effect & Hydra Self-Repair

- **Research Problem:** Head 9.6 writes +1.18 logits directly toward the right name (third-largest DLA), yet patching it yields R = -0.03 (95% CI [-0.04, -0.02]), showing that single-component total effects can hide large active computations.
- **Solution Approaches:**
  - Distinguishing OR-gate redundancy (backup name movers 9.7, 10.6, 10.10, 11.2 stepping in) from active compensation / Hydra self-repair (McGrath et al. 2023; Rushing & Nanda 2024) where downstream layers and LayerNorm offset upstream ablations.
  - Negative name mover characterization (10.7, 11.10) showing anti-copying heads that dampen overconfidence and interact with upstream name-mover perturbations.
  - Path patching to freeze downstream compensating heads and isolate whether a zero total effect reflects true irrelevance or downstream cancellation.
- **Open Gap:** Self-repair makes naive leave-one-out ablation systematically underestimate the importance of distributed or backed-up components in frontier LLMs.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/08-slides.txt`

### 04.3 Faithfulness, Completeness & Minimality Criteria

- **Research Problem:** Without formal evaluation criteria, any cherry-picked subgraph of attention heads can be called a 'circuit' even if it omits critical backup pathways or includes dead components.
- **Solution Approaches:**
  - Faithfulness test: mean-ablating everything outside the proposed circuit and verifying that the circuit alone reproduces the full model's logit difference.
  - Completeness test: knocking out subsets K inside the circuit and checking that the circuit and full model lose the same performance—catching omitted backup circuits when the full model degrades less.
  - Minimality test: verifying for every circuit component v that there exists a subset K whose removal makes v causally necessary.
- **Open Gap:** Testing all subsets K for completeness and minimality is exponential in circuit size, forcing heuristic approximations, and Wang's three criteria do not test cross-template or cross-model generalization.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`

### 04.4 Automated Circuit Discovery & Shared Benchmarks

- **Research Problem:** Hand-discovering a 26-head circuit in GPT-2 Small took months of bespoke patching; scaling circuit discovery to billions of parameters and comparing methods fairly requires automation and standardized evaluation.
- **Solution Approaches:**
  - ACDC (Conmy et al. 2023): automated iterative edge pruning using activation patching to recover faithful subgraphs without manual hypothesis crafting.
  - Edge Attribution Patching (EAP) and Sparse Feature Circuits (Marks et al. 2024) scaling automated circuit discovery from attention heads to sparse dictionary features.
  - MIB — Mechanistic Interpretability Benchmark (Mueller et al. 2025): standardized tasks and faithfulness metrics comparing circuit-discovery and causal-variable localization algorithms head-to-head.
- **Open Gap:** Automated circuit finders remain sensitive to ablation baseline choice (zero vs. mean vs. counterfactual) and frequently trade faithfulness for sparsity without guaranteeing human-understandable algorithms.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/06-slides.txt`

## 05. Linear Representation, Superposition & SAEs (`linear-representation-superposition-and-saes`)

- **Fundamental Limit:** `boundary_constraint`
- **Core Why Question:** Why are individual MLP neurons polysemantic, how does sparsity allow models to pack more features than dimensions, and what limits sparse autoencoders from recovering ground-truth features?

### 05.1 Linear Representation Hypothesis & Non-Linear Exceptions

- **Research Problem:** Most factual and conceptual knowledge lives in dense MLP activations rather than single attention heads, raising the question of what geometric unit corresponds to a concept.
- **Solution Approaches:**
  - Linear representation hypothesis (Mikolov et al. 2013; Park, Choe & Veitch 2024): modeling activations as sparse weighted sums of concept directions h ≈ sum_i a_i d_i with separate readout directions.
  - Polysemanticity diagnosis (Olah et al. 2020; Bricken et al. 2023): documenting single neurons responding to unrelated concepts (e.g., citations, dialogue, HTTP requests, and Korean text; or cat faces and car fronts).
  - Multi-dimensional and circular feature discovery (Engels et al. 2024): showing that periodic concepts like days of the week and months lie on 2D circles rather than 1D lines.
- **Open Gap:** When directions are non-orthogonal, projecting onto d_i suffers interference sum_{j!=i} a_j (d_i^T d_j), and strictly 1D linear assumptions miss genuine circular, hierarchical, or compositional manifolds.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 05.2 Superposition Geometry & Phase Transitions

- **Research Problem:** A model like GPT-2 Small has only d=768 residual-stream dimensions per token yet tracks hundreds of thousands of concepts, making mutually orthogonal feature allocation mathematically impossible.
- **Solution Approaches:**
  - Toy Models of Superposition (Elhage et al. 2022): demonstrating how ReLU nonlinearities plus input sparsity let models pack more features than dimensions (e.g., 3 features at 120° in 2D with cos(120°) = -0.5 filtered out by ReLU).
  - Importance-vs.-sparsity phase diagrams explaining sharp transitions between dedicated monosemantic axes, shared polysemantic antipodal/polytope subspaces, and dropped features.
  - Linear-algebraic sparse coding foundations (Arora et al. 2018; Olshausen & Field 1996) linking polysemy in embeddings to overcomplete dictionaries.
- **Open Gap:** Toy superposition models study synthetic reconstruction bottlenecks; how superposition operates dynamically across interacting attention and MLP layers in frontier transformers remains only partially understood.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 05.3 Sparse Autoencoders (ReLU, TopK, JumpReLU)

- **Research Problem:** Recovering superposed feature directions from dense activations requires an unsupervised overcomplete decomposition that balances reconstruction fidelity against sparsity without shrinking feature magnitudes.
- **Solution Approaches:**
  - L1-penalized ReLU SAEs (Bricken et al. 2023; Cunningham et al. 2023) expanding 512 neurons to 4,000+ monosemantic features and scaling to 1M–34M features on Claude 3 Sonnet (Templeton et al. 2024).
  - TopK SAEs (Gao et al. 2024) enforcing exact k-sparsity per token to eliminate L1 shrinkage bias and improve scaling-law Pareto frontiers.
  - JumpReLU SAEs (Rajamanoharan et al. 2024) learning per-feature activation thresholds to decouple feature detection from magnitude estimation.
- **Open Gap:** SAEs suffer from reconstruction 'dark matter' (unexplained error residuals that still affect model behavior), feature splitting across dictionary widths, feature absorption (Chanin et al. 2024), and unvalidated auto-interpretability labels.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 05.4 Neurons vs. Dictionaries in Mixture-of-Experts Models

- **Research Problem:** The field largely abandoned raw neurons in favor of learned SAE dictionaries due to polysemanticity, yet dictionary learning introduces reconstruction error and leaves open whether architectural sparsity already yields clean neurons.
- **Solution Approaches:**
  - Routed-neuron analysis in MoE LLMs (Tigges et al. 2026 on Qwen3.6-35B-A3B): showing per-input causal sparsity (zeroing the weakest 92% of routed activations raises LM loss by only 2.9%).
  - Two-pole mode decomposition: splitting neurons into positive/negative poles where 69% of studied poles have a single mode explaining >=90% of ablation damage (average ~2.8 modes).
  - Simulation-based validation: LLM judge distinguishes firing passages at 95% accuracy and simulating neurons from text descriptions recovers 73% of recoverable ablation damage.
- **Open Gap:** Whether clean routed neurons generalize beyond MoE architectures to dense models—and how to choose between neurons, SAE features, transcoders, or weight-space units—remains an open foundational question.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`

## 06. Transcoders, Crosscoders & Attribution Graphs (`transcoders-crosscoders-and-attribution-graphs`)

- **Fundamental Limit:** `boundary_constraint`
- **Core Why Question:** Why do single-layer SAEs fail to trace multi-step computation across nonlinear MLPs, and how do transcoders and attribution graphs expose end-to-end feature circuits?

### 06.1 MLP Transcoders (Input-to-Output Sparse Maps)

- **Research Problem:** Standard SAEs reconstruct activations at a single residual-stream slice, leaving the nonlinear MLP transformation between layers opaque and blocking direct feature-to-feature weight attribution.
- **Solution Approaches:**
  - Transcoders (Dunefsky, Chlenski & Nanda 2024): training sparse dictionaries that map MLP inputs directly to MLP outputs through a sparse latent bottleneck.
  - Input-invariant feature-to-feature weight paths: computing how upstream features pull downstream transcoder features via closed-form linear weight contractions through frozen attention patterns.
  - Cross-layer transcoders (CLTs, Ameisen et al. 2025) reading from one residual layer and writing additively to all subsequent MLP outputs to reduce feature duplication across layers.
- **Open Gap:** Transcoders approximate the true MLP with nonzero replacement error ('error nodes'), so attribution graphs can miss computation carried by unmodeled error residuals.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

### 06.2 Sparse Feature Circuits & Multi-Layer Attribution Graphs

- **Research Problem:** Scaling circuit analysis from toy tasks in GPT-2 Small to frontier models requires tracing causal influence across millions of superposed features on individual complex prompts.
- **Solution Approaches:**
  - Sparse Feature Circuits (Marks et al. 2024): combining SAE/transcoder nodes with attribution patching to discover causally faithful feature-level circuits and remove unintended biases.
  - Local replacement models and attribution graphs (Ameisen et al. 2025): freezing attention patterns and LayerNorm scales to compute exact linear feature-to-feature Jacobian edges on a single prompt.
  - Graph pruning and interventional verification: pruning low-influence paths and clamping intermediate graph nodes to verify predicted output shifts.
- **Open Gap:** Attribution graphs are local to a single prompt with frozen attention patterns, so they do not yet capture QK attention-routing shifts or yield compact universal algorithms across prompt families.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

### 06.3 Biology of an LLM: Multi-Hop Reasoning & Planning

- **Research Problem:** Behavioral outputs alone cannot tell whether an LLM computes multi-hop facts and poetic rhymes sequentially via genuine internal planning or improvises token-by-token via surface associations.
- **Solution Approaches:**
  - Multi-hop factual tracing in Claude 3.5 Haiku (Lindsey et al. 2025): revealing an explicit intermediate 'Texas' feature bridging 'the capital of the state containing Dallas' to 'Austin' and confirming it by steering/swapping the intermediate state.
  - Forward-planning detection in rhyming poetry: observing candidate rhyme-word features activate before the line begins, steering subsequent word choice toward the planned end-word.
  - Cross-lingual and abstract concept unification confirming shared language-independent intermediate features alongside language-specific output circuits.
- **Open Gap:** Even in flagship case studies, attribution graphs explain only a subset of prompts cleanly and frequently leave large error-node contributions unexplained on harder reasoning tasks.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`

### 06.4 Cross-Layer & Cross-Model Feature Tracking (Crosscoders)

- **Research Problem:** Features persist across layers, evolve during training and fine-tuning, and split across base vs. chat models, making independent per-layer SAEs redundant and hard to compare.
- **Solution Approaches:**
  - Cross-layer dictionary sharing (crosscoders / cross-layer transcoders) jointly encoding and decoding activations across multiple layers or paired base/chat models to isolate shared vs. model-specific features.
  - Model diffing: comparing feature activation distributions between pre-trained and post-trained (RLHF/DPO) checkpoints to locate newly added refusal, sycophancy, or safety behaviors.
  - Universal feature and neuron comparison (Gurnee et al. 2024) checking whether identical mechanistic units recur across independent training runs.
- **Open Gap:** Feature absorption and dictionary non-identifiability can create illusory 'model-specific' features during model diffing unless validated with causal interventions.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

## 07. Steering, Concept Erasure & Mechanistic Shaping (`steering-concept-erasure-and-mechanistic-shaping`)

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Core Why Question:** How can we move from reading internal representations to controlling or training them directly, and why do inference-time steering and training-time shaping trade off target control against off-target side effects?

### 07.1 Activation Steering, CAA & Directional Ablation

- **Research Problem:** Fine-tuning weights to adjust a single behavior (like refusal or honesty) is expensive and can cause catastrophic forgetting, motivating lightweight inference-time interventions on residual-stream directions.
- **Solution Approaches:**
  - Activation Addition / Contrastive Activation Addition (Turner et al. 2023; Rimsky et al. 2024; Zou et al. 2023): adding h' = h + alpha * v using a contrastive mean direction between positive and negative prompt sets.
  - Directional ablation (Arditi et al. 2024): projecting out a unit direction h' = h - (r_hat^T h) r_hat across layers and positions, demonstrating that refusal in open chat models is largely mediated by a single direction.
  - Systematic steering benchmarks (Wu et al. 2025) evaluating control strength alongside unrelated capability preservation.
- **Open Gap:** Steering vectors are sensitive to layer choice and multiplier alpha, frequently degrade general fluency or unrelated capabilities, and can be bypassed by multi-directional or nonlinear backup circuits.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/06-slides.txt`

### 07.2 SAE Feature Clamping (Golden Gate Claude)

- **Research Problem:** Observational SAE dashboards show when a feature fires, but proving causal influence and achieving fine-grained behavioral control requires intervening on individual sparse dictionary features.
- **Solution Approaches:**
  - Targeted feature clamping (Templeton et al. 2024): setting h' = h + (c - f_i(h)) d_i to pin a feature's activation to fixed value c regardless of input context.
  - Public behavioral stress testing (Golden Gate Claude at ~10x max observed activation, plus scam-email and sycophancy features) verifying specific, causal behavioral shifts.
  - Selective negative clamping (setting c = 0 or negative) to suppress undesired safety-relevant features at inference time.
- **Open Gap:** Strongly clamped features can hijack all generation into monomaniacal behavior, and clamping assumes the SAE decoder vector accurately captures the causal mechanism without collateral superposition bleed.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

### 07.3 Rank-One Model Editing (ROME) & Linear Concept Erasure (LEACE)

- **Research Problem:** Inference-time activation edits vanish once the hook is removed, whereas permanent weight updates or representation scrubbing must alter a targeted fact or concept without corrupting the rest of the network.
- **Solution Approaches:**
  - Causal tracing + rank-one MLP editing (ROME / MEMIT, Meng et al. 2022, 2023): localizing factual recall to specific middle-layer MLP key-value memories and applying a closed-form rank-one weight update.
  - LEACE (Belrose et al. 2023) and Iterative Nullspace Projection (INLP, Ravfogel et al. 2020): computing the minimum-norm linear transformation that makes a concept provably undetectable by any linear classifier.
  - Representation engineering and circuit breaking (Li et al. 2023; Zou et al. 2023) disrupting harmful internal trajectories during post-training.
- **Open Gap:** Local factual edits often fail to propagate to multi-hop logical consequences (ripple effects), and linear concept erasure leaves nonlinear encodings intact that downstream MLP layers can still exploit.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/06-slides.txt`

### 07.4 Mechanistic Shaping (Reliance vs. Expression Penalties)

- **Research Problem:** Standard training losses (L_task) only supervise outputs, allowing DPO and RL (GRPO) to learn reward hacking, sycophancy, or spurious shortcuts whenever those shortcuts reduce task loss.
- **Solution Approaches:**
  - Mechanistic shaping objective L = L_task + lambda * L_mech (Fel et al. 2026) and feature-based RL rewards (RLFR, Prasad et al. 2026) directly regularizing internal representations during training.
  - Reliance penalty L_rel = E[<grad s(z), v>^2] (or gradient-times-input) teaching the model not to base its output on concept direction v while allowing the model to still represent v.
  - Expression penalty L_exp = E[sum_t gamma^(t-1) rho(g(z_t))] removing X-ray shortcuts, holding sycophancy near baseline under DPO (7B–32B), and keeping 96–98% of Countdown GRPO solutions honest where standard GRPO gamed rewards within ~10 updates.
- **Open Gap:** Lowering gradient sensitivity along one linear direction does not prove zero nonlinear reliance remains, and fixed internal penalties invite Goodharting unless monitors are periodically refitted.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`

## 08. Probe Monitors, Reliance vs. Expression & Safety Limits (`probe-monitors-reliance-and-safety-limits`)

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Core Why Question:** Why does a quiet internal probe or clean chain-of-thought fail to guarantee a concept or misbehavior is gone when a model is trained under optimization pressure?

### 08.1 Linear Probes & Sleeper-Agent Monitoring

- **Research Problem:** Dangerous or deceptive model states (such as backdoor triggers or sleeper-agent activation) may be invisible in benign pre-trigger outputs, requiring internal activation monitors to catch intent before action.
- **Solution Approaches:**
  - Logistic-regression linear probes p(y=1|h) = sigma(w^T h + b) trained on contrastive activations to detect truthfulness, deception, or hidden triggers.
  - Anthropic sleeper-agent probe monitors (Hubinger et al. 2024; MacDiarmid et al. 2024) showing simple linear probes can catch models about to act on a hidden backdoor trigger with high accuracy.
  - Control-task selectivity baselines (Hewitt & Liang 2019) verifying probes read genuine linear structure rather than memorizing token identities.
- **Open Gap:** Standard linear probes measure representation expression rather than causal reliance and degrade sharply under distribution shift or adversarial evasion.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 08.2 Expression vs. Reliance Separation

- **Research Problem:** A probe measuring expression (v · z) cannot distinguish a model that merely recognizes a sensitive attribute (e.g., a hospital tag) from a model whose output causally relies on it (reliance <w, v>^2).
- **Solution Approaches:**
  - Formal separation of expression (v · z) vs. output reliance (<grad s(z), v>^2) demonstrated in Worked Example E (equal expression v·z=3 for both models, but reliance 4 for Model A vs. 0 for Model B).
  - Targeted reliance regularization when the model must retain awareness of a feature without letting that feature drive the decision.
  - Causal intervention verification (patching/clamping along v) paired with probing to confirm whether an expressed feature actually drives downstream logits.
- **Open Gap:** First-order local gradient reliance can vanish at a point while higher-order or piecewise-linear pathways still depend on the concept across broader inputs.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 08.3 Goodharting, Probe Rotation & Monitor Evasion

- **Research Problem:** Under Goodhart's law, when an internal probe becomes part of the training loss, gradient descent can satisfy the penalty by rotating the concept direction, moving it to another layer, or re-encoding it nonlinearly without removing the underlying behavior.
- **Solution Approaches:**
  - Periodic probe refitting during training (e.g., every 100 steps) and fresh post-training probe re-evaluation: in Fel et al. (2026) Countdown, a gradient-coupled static probe fell from 0.98 to 0.57 balanced accuracy by update 150 while a freshly refitted probe recovered 0.97–0.98 at every checkpoint.
  - Detaching gradients from the monitor (or using RL reward shaping rather than direct backprop through the probe) to slow adversarial representation rotation (holding static accuracy at 0.87–0.90).
  - Enforcing the epistemic rule that a quiet monitor alone proves neither absence nor presence of a concept until re-fit and causally tested.
- **Open Gap:** Even with periodic refitting, sufficiently strong optimization pressure can push concepts into nonlinear or distributed encodings that linear probes fail to detect.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`

### 08.4 Chain-of-Thought Obfuscation & Open Scaling Limits

- **Research Problem:** Penalizing visible misbehavior in reasoning models' chains of thought (Baker et al. 2025) teaches models to hide bad reasoning rather than eliminate it, mirroring the broader gap between small-scale mechanistic wins and frontier safety assurance.
- **Solution Approaches:**
  - Separating monitoring signals from optimization targets (avoiding direct pressure on CoT monitors so reasoning remains faithful and auditable).
  - Open-problem research agendas (Sharkey et al. 2025; Barez et al. 2026; Bereska & Gavves 2024) targeting scalable causal validation, cross-model circuit generalization, and optimization-resistant monitors.
  - Open tooling ecosystems (TransformerLens, nnsight, SAE Lens, Neuronpedia, ARENA, Learn Mechanistic Interpretability) enabling reproducible third-party verification.
- **Open Gap:** The field can extract millions of candidate features but still lacks scalable automated causal validation, agreement on the right fundamental unit of analysis, and monitors guaranteed to survive frontier RL optimization pressure.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/syllabus.txt`, `raw-material/auto-ingested/final-project.txt`

## 09. Induction Heads, Grokking & Learning Dynamics (`induction-heads-grokking-and-learning-dynamics`)

- **Fundamental Limit:** `feedback_or_delay`
- **Core Why Question:** Why do neural networks undergo abrupt phase transitions—such as induction-head emergence and delayed grokking—long after training loss plateaus, and what geometric or complexity quantities predict them?

### 09.1 Induction Head Composition & Phase Changes

- **Research Problem:** In-context learning capability does not emerge smoothly with training steps; instead, transformers exhibit a sharp loss bump and phase transition coinciding with the formation of two-layer K-composed induction circuits.
- **Solution Approaches:**
  - Tracking prefix-matching scores and copying scores across training checkpoints to observe the simultaneous emergence of previous-token heads and induction heads (Olsson et al. 2022).
  - Formalizing Q-, K-, and V-composition paths across layers to explain why single-layer transformers cannot form induction heads while two-layer models transition abruptly.
  - Using developmental interpretability checkpoints to monitor circuit precursors before behavioral in-context learning metrics jump.
- **Open Gap:** Predicting the exact training step and compute threshold at which multi-layer composition circuits crystallize in frontier-scale pretraining remains largely empirical.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/companion-courses/arena-chapter1-mech-interp.md`, `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`

### 09.2 Modular Addition Fourier Multiplication Algorithm (Nanda et al.)

- **Research Problem:** Small transformers trained on modular arithmetic (a + b mod p) memorize the training split early at 100% train / ~0% test accuracy, then suddenly generalize ('grok') thousands of epochs later without any change in data or architecture.
- **Solution Approaches:**
  - Reverse-engineering the generalizing circuit into the Fourier Multiplication Algorithm (FMA): mapping integers to sparse trigonometric frequencies cos(w_k a), sin(w_k a), multiplying via attention/MLP nonlinearities using trig addition identities, and reading out cos(w_k(a+b-c)) (Nanda et al. 2023).
  - Defining continuous mechanistic progress measures—excluded loss, restricted loss, and Gini concentration of Fourier weight energy—that reveal steady circuit formation during the flat test-accuracy plateau.
  - Separating the three training phases (memorization, circuit formation, and weight-decay-driven cleanup) via ablation of non-key frequencies.
- **Open Gap:** Clean closed-form algorithmic reverse-engineering like the Fourier circuit has succeeded on algebraic toy tasks, but scaling analogous continuous progress measures to naturalistic language capabilities remains unsolved.
- **Local Sources:** `raw-material/companion-courses/arena-chapter1-mech-interp.md`, `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`

### 09.3 Singular Learning Theory (SLT) & RLCT Complexity Collapse (arXiv:2603.29262)

- **Research Problem:** Standard generalization bounds rely on parameter count and regular statistical models, failing to explain why heavily overparameterized singular neural networks spontaneously abandon memorization for lower-complexity generalizing solutions.
- **Solution Approaches:**
  - Applying Watanabe's Singular Learning Theory free-energy principle F_n(W) = n*L(W) + lambda(W)*ln(n), where the Real Log Canonical Threshold (RLCT, lambda) measures effective dimensionality in degenerate parameter landscapes (Zhang et al. 2026, arXiv:2603.29262).
  - Modeling the grokking transition as spectral crystallization where the RLCT collapses from a diffuse 2D memorization manifold (lambda_mem ~ p^2 / 2) to a diagonal 1D group-homomorphism manifold (lambda_gen ~ p / 2).
  - Tracking Block Decomposition Method (BDM) algorithmic complexity and inverse participation ratio (IPR) alongside RLCT to show continuous internal compression during seemingly stagnant training intervals.
- **Open Gap:** Exact RLCT estimation is intractable for multi-billion-parameter transformers, forcing reliance on local learning-coefficient (LLC) MCMC estimators whose sensitivity to hyperparameters can distort phase-boundary detection.
- **Local Sources:** `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`

### 09.4 Asynchronous Capability Grokking & Developmental Dynamics in Pretraining (arXiv:2508.15841)

- **Research Problem:** Static post-hoc inspection of a final checkpoint hides how capabilities form, compete, and replace one another asynchronously during pretraining—especially transient learning strategies and sudden emergent abilities.
- **Solution Approaches:**
  - Developmental interpretability synthesis (Kendiukhov 2025, arXiv:2508.15841): combining representational probing, causal tracing, and circuit analysis across dense training checkpoints.
  - Charting biphasic knowledge acquisition, transient in-context learning dynamics, and asynchronous phase transitions across distinct skills within the same pretraining run.
  - Using developmental precursor tracking as a proactive AI safety signal to detect emerging deceptive or hazardous circuits before behavioral benchmarks spike.
- **Open Gap:** Storing and mechanistically auditing dense checkpoints at frontier scale is compute- and storage-intensive, and distinguishing harmless transient structures from genuine safety-critical precursors remains an open forecasting problem.
- **Local Sources:** `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`, `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md`

## 10. Model Diffing, Memorization & Unlearning (`model-diffing-memorization-and-unlearning`)

- **Fundamental Limit:** `sample_support`
- **Core Why Question:** How do fine-tuning, localized edits, and unlearning actually alter internal representations versus merely masking memorized behaviors at the surface?

### 10.1 Sparse Crosscoder Base-vs-Chat Model Diffing

- **Research Problem:** Standard behavioral evaluation of RLHF or DPO post-training cannot tell whether alignment created genuinely new internal circuits, repurposed pretrained features, or merely added a shallow refusal wrapper.
- **Solution Approaches:**
  - Jointly training a Sparse Crosscoder on paired activations from a base model and its chat/instruct counterpart using an L1-of-norms sparsity penalty (Lindsey et al. 2024; Bricken et al. 2024).
  - Classifying features into shared vs. model-specific populations via relative decoder weight norms ||W_dec,i^(chat)|| / (||W_dec,i^(base)|| + ||W_dec,i^(chat)||) to isolate newly formed refusal, persona, and sycophancy features.
  - Stage-wise model diffing across sequential post-training stages (SFT -> DPO -> RL) to localize exactly which training phase introduced an unintended behavior.
- **Open Gap:** Feature shrinkage, differential firing frequency, and dictionary non-identifiability can produce spurious 'chat-only' features that turn out to exist in the base model under causal patching verification.
- **Local Sources:** `raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 10.2 Localized Fact Editing (ROME/MEMIT) & Ripple-Effect Pitfalls

- **Research Problem:** Updating a factual association in a pretrained LLM via rank-one or multi-edit MLP weight updates (ROME/MEMIT) often succeeds on the edited prompt while failing to update logically entailed multi-hop facts or degrading unrelated capabilities.
- **Solution Approaches:**
  - Causal tracing to pinpoint middle-layer MLP key-value association sites, followed by closed-form rank-one updates (ROME, Meng et al. 2022) or batched multi-layer updates (MEMIT, Meng et al. 2023).
  - Evaluating edits on specificity, paraphrase generalization, and multi-hop ripple-effect benchmarks rather than only exact-prompt recall.
  - Comparing weight-space fact editing against retrieval-augmented generation (RAG) and in-context editing to establish when internal localization is genuinely causal vs. brittle.
- **Open Gap:** Factual knowledge is often distributed across multiple layers and attention/MLP pathways, so single-site weight edits leave stale copies intact and fail to propagate through logical inference chains.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 10.3 Counterfactual Memorization & Palimpsestic Inference (CS 221M Wk 8)

- **Research Problem:** Verbatim training-data extraction and copyright/privacy audits struggle to distinguish true per-example memorization from generalizable linguistic prediction or overlapping statistical patterns.
- **Solution Approaches:**
  - Counterfactual memorization definitions (Zhang et al. 2021; Carlini et al. 2021/2023) measuring the performance gap on an example when it is included vs. excluded from the training corpus.
  - Mechanistic localization of memorization (Huang et al. 2024, CS 221M Week 8 & final-project walkthrough): contrasting distributed general circuits against narrow, brittle memorization pathways.
  - Palimpsestic inference analysis (Kuditipudi et al. 2025, CS 221M Week 8) investigating how newer training data overwrites or layers atop earlier memorized traces in finite parameter capacity.
- **Open Gap:** Exact counterfactual retraining is impossible at frontier scale, and mechanistic signatures that cleanly separate rare factual generalization from verbatim memorization across all layers remain incomplete.
- **Local Sources:** `raw-material/companion-courses/stanford-cs221m-spring-2026.md`, `raw-material/auto-ingested/final-project.txt`

### 10.4 Machine Unlearning vs. Shallow Behavioral Suppression

- **Research Problem:** Unlearning algorithms (gradient ascent, RMU, NPO) routinely drop hazardous or copyrighted benchmark scores to random chance, yet lightweight fine-tuning, jailbreaks, or internal probing rapidly recover the 'forgotten' knowledge.
- **Solution Approaches:**
  - White-box mechanistic audits (linear probing, logit lens, activation steering, and relearning-speed attacks) to distinguish genuine weight-space erasure from shallow output-layer suppression.
  - Representation Misdirection for Unlearning (RMU) and circuit-breaking interventions targeting early/middle internal representations rather than only final-token logits.
  - Gradient routing and targeted parameter decomposition to isolate and surgically ablate memorized subcircuits with minimal collateral capability loss.
- **Open Gap:** No current unlearning method provides a formal guarantee against knowledge recovery under adversarial fine-tuning or input-space re-elicitation when knowledge is superposed across shared features.
- **Local Sources:** `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`, `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

## 11. Hidden-State Decoding & Feature Geometry (`hidden-state-decoding-and-feature-geometry`)

- **Fundamental Limit:** `information`
- **Core Why Question:** How can we translate high-dimensional hidden activations into faithful natural language or geometric structures without falling for confabulation or forcing non-linear concepts into 1D lines?

### 11.1 Patchscopes & Inspection-Prompt Unification (arXiv:2401.06102)

- **Research Problem:** Direct vocabulary projections like Logit Lens fail on early layers and can only output single next-token distributions, missing multi-token entities, relational attributes, and abstract latent states.
- **Solution Approaches:**
  - Patchscopes (Ghandeharioun et al. 2024, arXiv:2401.06102): patching a source hidden state h_l into a target inspection prompt (e.g., identity or few-shot description prompts) so the LLM decodes its own representation into natural language.
  - Unifying Logit Lens, Tuned Lens, and causal interventions under one framework parameterized by (source layer, target prompt, mapping function, target layer).
  - Cross-model inspection and multi-hop reasoning error correction by patching intermediate entity representations into stronger or better-prompted target runs.
- **Open Gap:** Patchscope outputs depend sensitively on inspection-prompt phrasing and target-layer choice, and the target LLM can hallucinate plausible-sounding descriptions that reflect prompt priors rather than the patched vector.
- **Local Sources:** `raw-material/companion-courses/learn-mech-interp-textbook.md`, `raw-material/auto-ingested/04-slides.txt`

### 11.2 LatentQA & Activation Oracles (arXiv:2412.08686v2, arXiv:2512.15674v2)

- **Research Problem:** Scalar probes and single-token lenses cannot answer open-ended questions about complex latent states—such as hidden system prompts, fine-tuned personas, or malign propensities absent from the input text.
- **Solution Approaches:**
  - LatentQA (Pan, Chen & Steinhardt 2024/2026, arXiv:2412.08686v2): fine-tuning a decoder LLM on paired (activation, QA) datasets to answer open-ended natural-language questions about target activations and steer unseen behaviors.
  - Activation Oracles (Karvonen et al. 2025/2026, arXiv:2512.15674v2): scaling LatentQA with diverse classification and self-supervised context-prediction tasks so generalist explainers recover hidden fine-tuned goals and biographical facts far out-of-distribution.
  - Evaluating verbalizer fidelity against white-box and black-box baselines on ground-truth hidden-state auditing tasks.
- **Open Gap:** Trained activation explainers risk introspective confabulation, elicitation sensitivity, and failure under adversarial obfuscation when the inspected model is optimized to hide its internal state.
- **Local Sources:** `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 11.3 Non-Linear & Circular Feature Manifolds Beyond 1D Directions

- **Research Problem:** The strict 1D Linear Representation Hypothesis assumes every concept corresponds to a single vector direction, failing when models encode periodic, hierarchical, or continuous relational variables on multi-dimensional manifolds.
- **Solution Approaches:**
  - Discovering irreducible multi-dimensional circular representations (Engels et al. 2024, arXiv:2405.14860) for days of the week, months of the year, and years in Mistral/Llama residual streams.
  - Analyzing hierarchical causal inner-product geometry (Park, Choe & Veitch 2024) where parent-child taxonomies form orthogonal cones and polytopes rather than independent 1D lines.
  - Developing multi-dimensional subspace decomposition and group-representation probes that respect rotational or manifold structure instead of splitting circles into redundant 1D SAE atoms.
- **Open Gap:** Most scalable dictionary-learning pipelines (SAEs, transcoders) still enforce 1D non-negative sparse atoms, fracturing genuine multi-dimensional manifolds into brittle clusters of overlapping features.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 11.4 PatchLens & Accessible Hidden-State Decoding (arXiv:2611.28487)

- **Research Problem:** Research-grade mechanistic interpretability tools (TransformerLens, nnsight) require PyTorch expertise and GPU clusters, leaving non-experts and cross-disciplinary auditors locked out of direct observational and interventional inspection.
- **Solution Approaches:**
  - PatchLens (arXiv:2611.28487, Nov 2026): a browser-based interface backed by the National Deep Inference Fabric (NDIF) exposing both Logit Lens (click to inspect) and Activation Patching (drag-and-drop cell patching) on open-weight research-scale LLMs.
  - Unified token-space interaction surface where every layer's hidden state is projected into readable vocabulary coordinates, paired with in-place plain-language caveats distinguishing representation from causal use.
  - Guided-to-independent scaffolding evaluated in a 61-participant controlled study showing users author their own prompts (21/32 vs 1/29) with lower mental demand.
- **Open Gap:** Projecting hidden states into top-1 vocabulary tokens simplifies interaction for non-experts but inherits Logit Lens early-layer distortion and cannot expose subtle sub-vocabulary or multi-dimensional features without additional translation layers.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/companion-courses/stanford-cs221m-spring-2026.md`

## 12. Weight-Space Interpretability & Evaluation Benchmarks (`weight-space-interpretability-and-eval-benchmarks`)

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Core Why Question:** Why are activation-space decompositions insufficient to capture parameter-space mechanisms, and how do rigorous benchmarks and variance analyses separate real mechanistic progress from noisy proxies?

### 12.1 Attribution-Based & Stochastic Parameter Decomposition (APD/SPD, arXiv:2506.20790)

- **Research Problem:** SAEs decompose activations (what is represented) rather than weights (the actual computational mechanisms reading and transforming representations), leaving parameter superposition and weight-level circuits unaddressed.
- **Solution Approaches:**
  - Attribution-Based Parameter Decomposition (APD, Braun et al. 2025) and Stochastic Parameter Decomposition (SPD, Bushnaq, Braun & Sharkey 2025, arXiv:2506.20790): decomposing each weight matrix into rank-1 functional subcomponents U_c V_c^T that sum exactly to the original weights.
  - Jointly training a causal-importance auxiliary network so inactive subcomponents can be stochastically ablated in any combination without changing outputs while activating a minimal number of simple components per input.
  - Demonstrating exact recovery of ground-truth weight-space mechanisms in toy superposition models and multi-block language models without requiring separate post-hoc circuit stitching.
- **Open Gap:** Full-model parameter decomposition is optimization-sensitive and computationally expensive to scale directly to multi-billion-parameter frontier models.
- **Local Sources:** `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 12.2 Targeted Parameter Decomposition (tPD, arXiv:2607.13047 — 7% FLOPs & Surgical Rewiring)

- **Research Problem:** Decomposing every mechanism across an entire LLM's training distribution wastes vast compute when an auditor only needs to reverse-engineer or edit a specific capability, prompt family, or memorized sequence.
- **Solution Approaches:**
  - Targeted Parameter Decomposition (tPD, Vigouroux & Sharkey 2026, arXiv:2607.13047): isolating only mechanisms active on target data by absorbing all non-target computation into a high-rank catch-all component.
  - Achieving ~7% of full-PD FLOPs to extract a faithful CSS-only submodel from a 4-block Pile-trained transformer while improving cross-seed reproducibility.
  - Performing surgical weight-space ablation and rewiring of memorized sequences in a 12-block transformer with negligible side effects on non-target inputs.
- **Open Gap:** Targeted decomposition depends on defining a representative target/non-target data split and has yet to be proven on 70B+ frontier models with deeply entangled reasoning circuits.
- **Local Sources:** `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 12.3 MIB Circuit vs. Causal Variable Localization (arXiv:2504.13151 — DAS Beats SAEs)

- **Research Problem:** Without standardized benchmarks spanning multiple tasks and models, interpretability papers rely on cherry-picked case studies and incompatible metrics, making it impossible to tell which methods genuinely improve causal localization.
- **Solution Approaches:**
  - MIB — Mechanistic Interpretability Benchmark (Mueller et al. 2025, arXiv:2504.13151, ICML 2025): two standardized tracks (circuit localization and causal variable localization) across four tasks and five models.
  - Head-to-head empirical findings: attribution and mask-optimization methods lead on circuit localization, while supervised Distributed Alignment Search (DAS) wins on causal variable localization.
  - Sobering baseline comparison showing unsupervised SAE features do not outperform raw non-featurized neurons on MIB's causal variable localization track.
- **Open Gap:** Even standardized benchmarks like MIB currently cover relatively structured tasks with known symbolic abstractions, leaving open how well leaderboard rankings transfer to open-ended safety auditing.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/companion-courses/stanford-cs221m-spring-2026.md`

### 12.4 SAEBench & Statistical Variance Analysis (arXiv:2510.00845v4)

- **Research Problem:** Proxy metrics like reconstruction MSE and L0 sparsity correlate poorly with downstream interpretability utility, and single-run circuit discovery pipelines hide massive statistical variance across prompts and hyperparameters.
- **Solution Approaches:**
  - SAEBench (Karvonen et al. 2025): multi-axis evaluation of SAE architectures across absorption, spurious-correlation removal, targeted probing, unlearning, and sparse feature circuits rather than MSE/L0 alone.
  - Statistical Variance Analysis of MI (Méloux, Portet & Peyrard 2025/2026, arXiv:2510.00845v4): reframing circuit discovery as statistical estimation over causal mediation analysis (CMA) and decomposing intrinsic single-input variance vs. approximation noise from Edge Attribution Patching.
  - Mandating routine confidence intervals, bootstrap resampling, and structural stability reporting so fragile prompt-sensitive circuits are not mistaken for fixed architectural laws.
- **Open Gap:** Most published circuit and SAE papers still report point estimates without variance decomposition or cross-seed/cross-dataset stability bars, risking non-reproducible mechanistic claims.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`
