# Mechanistic Interpretability — 48-Subtopic Research Taxonomy

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | `inspection_scope: "complete_source_read"`
> **Source JSON:** `data/sota-taxonomy.json` | **SHA-256 Ledger:** `data/papers-ledger.json`
> **Labeling Rule:** Numbers from local CPU simulations are tagged `[Lab Check]`. Numbers from published papers or lecture slides are tagged `[Published Paper]`.

## Overview (12 Canonical Topics × 4 Subtopics = 48 Subtopics)

| # | Topic ID | Topic | Fundamental Limit | Subtopics |
|---|---|---|---|---|
| 01 | `evidence-hierarchy-and-shortcuts` | Evidence Ladder & Shortcut Learning | `information` | 01.1 Shortcut Learning; 01.2 Five-Rung Evidence Ladder; 01.3 Raw Score Gap vs. Percentages; 01.4 Testing Claims of Understanding |
| 02 | `residual-stream-and-qk-ov-circuits` | Additive Vector Stream & Attention Circuits | `waiting_or_movement` | 02.1 Residual Stream & Scale Freezing; 02.2 Query-Key & Output-Value Splitting; 02.3 Head Composition & Induction Heads; 02.4 Layer Readouts & Direct Attribution |
| 03 | `activation-patching-and-causal-abstraction` | Activation Swapping & Causal Alignment | `information` | 03.1 Paired-Input Activation Swapping; 03.2 Fast Gradient Swap Estimates; 03.3 Path Freezing & Mediation Analysis; 03.4 Causal Alignment & Subspace Search |
| 04 | `ioi-circuit-self-repair-and-faithfulness` | Name-Copying Circuit, Self-Repair & Circuit Tests | `feedback_or_delay` | 04.1 Multi-Class Name-Copying Circuit; 04.2 Direct vs. Total Effect & Self-Repair; 04.3 Faithfulness, Completeness & Minimality; 04.4 Automated Circuit Discovery & Benchmarks |
| 05 | `linear-representation-superposition-and-saes` | Linear Directions, Packed Concepts & Sparse Autoencoders | `boundary_constraint` | 05.1 Linear Directions & Circular Exceptions; 05.2 Concept Packing & Phase Transitions; 05.3 Sparse Autoencoder Variants; 05.4 Routed Expert Neurons vs. Dictionaries |
| 06 | `transcoders-crosscoders-and-attribution-graphs` | Layer-to-Layer Sparse Maps & Attribution Graphs | `boundary_constraint` | 06.1 Feed-Forward Transcoders; 06.2 Sparse Feature Circuits & Graphs; 06.3 Multi-Hop Recall & Forward Planning; 06.4 Cross-Layer & Cross-Model Crosscoders |
| 07 | `steering-concept-erasure-and-mechanistic-shaping` | Steering, Linear Erasure & Internal Shaping | `incentive_or_proxy_gap` | 07.1 Vector Steering & Direction Removal; 07.2 Sparse Feature Value Pinning; 07.3 Rank-One Fact Editing & Linear Erasure; 07.4 Training-Time Internal Shaping |
| 08 | `probe-monitors-reliance-and-safety-limits` | Internal Readout Monitors & Safety Limits | `incentive_or_proxy_gap` | 08.1 Linear Readouts & Backdoor Monitoring; 08.2 Presence vs. Output Reliance; 08.3 Goodharting & Direction Rotation; 08.4 Reasoning Hiding & Scaling Limits |
| 09 | `induction-heads-grokking-and-learning-dynamics` | Induction Heads, Delayed Generalization & Training Dynamics | `feedback_or_delay` | 09.1 Induction Head Phase Changes; 09.2 Modular Addition Frequency Circuit; 09.3 Singular Learning Theory & Complexity Drop; 09.4 Asynchronous Pretraining Transitions |
| 10 | `model-diffing-memorization-and-unlearning` | Model Diffing, Memorization & Unlearning | `sample_support` | 10.1 Cross-Model Sparse Diffing; 10.2 Localized Fact Editing & Ripple Failures; 10.3 Counterfactual Memorization & Overwriting; 10.4 Machine Unlearning vs. Output Masking |
| 11 | `hidden-state-decoding-and-feature-geometry` | Hidden-State Decoding & Feature Shapes | `information` | 11.1 Prompt-Based State Decoding (Patchscopes); 11.2 Natural-Language State Explainers; 11.3 Circular & Multi-Dimensional Shapes; 11.4 Browser-Based Hidden-State Decoding |
| 12 | `weight-space-interpretability-and-eval-benchmarks` | Weight-Space Splitting & Evaluation Benchmarks | `incentive_or_proxy_gap` | 12.1 Stochastic Parameter Decomposition (SPD); 12.2 Targeted Parameter Decomposition (tPD); 12.3 Causal Benchmark Tracks (MIB); 12.4 Dictionary Suites & Variance Analysis |

---

## 01. Evidence Ladder & Shortcut Learning (`evidence-hierarchy-and-shortcuts`)

- **Fundamental Limit:** `information`
- **Core Question:** Why can two models reach the same test accuracy using different internal rules, and what separates correlation from causal proof?

### 01.1 Right Answer, Wrong Reason (Shortcut Learning)
- **What Happens & Problem:** High test accuracy cannot separate true task logic from spurious cues. A chest X-ray model can read a hospital tag instead of lung tissue and fail on a new hospital `[Published Paper]`.
- **Why It Works (Approaches):** Stress tests (HANS, GSM-Symbolic, and repeating both names in name-copying) break suspected surface cues. Internal causal edits verify which cue drives the output without guessing every shortcut first. Training-time reliance penalties block spurious directions during optimization.
- **Why It Breaks (Open Gap):** Output stress tests only catch shortcuts that humans guess ahead of time. Internal audits still cannot certify that zero hidden backup cues remain across open-ended prompts.
- **How We Test or Disprove It:** Edit the true cue and the shortcut cue separately. In `lab01` `[Lab Check]`, editing the lung flips `0.00` outputs while editing the hospital tag flips `1.00`.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/03-slides.txt`

### 01.2 Five-Rung Evidence Hierarchy
- **What Happens & Problem:** Interpretability tools differ sharply in causal strength, yet passive correlations are often reported as proven mechanisms.
- **Why It Works (Approaches):** A five-rung ladder sorts evidence from weakest to strongest: output accuracy, input sensitivity, linear readouts (probes), sparse features, and causal interventions. Control tasks (Hewitt & Liang 2019) check whether a readout memorized random labels instead of reading structure `[Published Paper]`.
- **Why It Breaks (Open Gap):** Even top-rung causal swaps prove an effect only for the tested prompts and swap set. Local causal proof does not automatically prove a complete general rule.
- **How We Test or Disprove It:** Compare passive readout accuracy against causal intervention flip rate on the same layer (`1.00` passive vs. `0.00` causal in `lab01` `[Lab Check]`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`, `raw-material/auto-ingested/05-slides.txt`

### 01.3 Logit Difference vs. Probability Metrics
- **What Happens & Problem:** Raw word percentages flatten near 0% and 100% because of the final percentage step (softmax). That flattening hides large internal shifts and blocks linear addition across model blocks.
- **Why It Works (Approaches):** The raw score gap (`LD = logit(correct) - logit(wrong)`) stays linear in the final normalized vector and converts to two-word probability via `1 / (1 + exp(-LD))`. Normalizing swaps via Recovered Fraction `R = (LD_patched - LD_cf) / (LD_clean - LD_cf)` allows fair comparison across layers. Bootstrap resampling (1,000 draws over 160 prompt pairs `[Published Paper]`) gives confidence intervals.
- **Why It Breaks (Open Gap):** Raw score gaps need a clear right-vs-wrong word pair. They become noisy when the clean-vs-twin denominator is small or when open-ended text has many valid next words.
- **How We Test or Disprove It:** Add `+2` raw score points at baseline `0` vs. baseline `5`. In `lab01` `[Lab Check]`, probability shifts by `0.3808` at `0` but only `0.0058` at `5`.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/02-slides.txt`

### 01.4 Understanding vs. Heuristic Falsification
- **What Happens & Problem:** Debates over whether language models "understand" stay untestable when framed as philosophy instead of concrete predictions about internal circuits.
- **Why It Works (Approaches):** Derive a specific failure prediction from the recovered circuit and test it. Keep every claim strictly bounded to the tested model, template family, and intervention set. Test internal state tracking directly on board games or entity-tracking tasks.
- **Why It Breaks (Open Gap):** Finding a narrow heuristic on one prompt template does not rule out general circuits elsewhere. Designing manual disproof tests for multi-step reasoning is slow.
- **How We Test or Disprove It:** Repeat both names in the name-copying task. In `[Published Paper]` Slide 22, accuracy drops from `100%` to `86%` and mean raw score gap drops from `3.72` to `1.28`.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/03-slides.txt`, `raw-material/auto-ingested/09-slides.txt`

---

## 02. Additive Vector Stream & Attention Circuits (`residual-stream-and-qk-ov-circuits`)

- **Fundamental Limit:** `waiting_or_movement`
- **Core Question:** How does a transformer move numbers across word positions, and why do attention heads split into separate "where to look" and "what to copy" products?

### 02.1 Additive Residual Stream & LayerNorm Freezing
- **What Happens & Problem:** Every attention and feed-forward block adds its output vector onto one running sum (`x^(L) = x^(0) + sum Attn_l + sum MLP_l`). However, layer normalization divides each vector by its spread, coupling all blocks through one shared denominator.
- **Why It Works (Approaches):** Elhage et al. (2021) treat the residual stream as an additive vector channel read and written by every block. Holding the final normalization scale fixed per prompt lets each block's direct addition sum cleanly to the final raw score gap (Direct Logit Attribution, DLA).
- **Why It Breaks (Open Gap):** Direct attribution only credits blocks that write directly to the final word scores. It misses indirect effects routed through later layers and normalization variance shifts.
- **How We Test or Disprove It:** Sum all frozen-scale direct contributions and compare to the final raw score gap (`error = 0.0` in `lab02` `[Lab Check]`), while noting upstream Head `8.6` gets `0.0` direct credit.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/02-slides.txt`, `raw-material/auto-ingested/04-slides.txt`

### 02.2 QK and OV Circuit Factorization
- **What Happens & Problem:** Raw attention formulas mix four weight tables (`W_Q, W_K, W_V, W_O`) per head, hiding how each head chooses source words and transforms copied numbers.
- **Why It Works (Approaches):** Multiplying pairs gives two independent matrices: `W_QK = W_Q^T W_K` scores where to look, and `W_OV = W_O W_V` decides what numbers to copy into the residual stream. Modest score gaps create sharp routing (score `4.0` vs. `2.0` gives `88.1%` vs. `11.9%` weight `[Published Paper]`, `88.08%` in `lab02` `[Lab Check]`). Position-aware splitting extends this view to Rotary Position Embeddings (RoPE).
- **Why It Breaks (Open Gap):** Weight matrices alone cannot predict which directions fire on real text without accounting for normalization, nonlinear feed-forward writes, and multi-head overlap.
- **How We Test or Disprove It:** Compute QK scores and OV writes directly on paired prompts and verify whether the predicted attention weights match forward-pass measurements.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/02-slides.txt`

### 02.3 Head Composition & Induction Heads
- **What Happens & Problem:** A single attention head only reads initial word vectors. Solving multi-step copying (`A B ... A -> B`) requires an earlier head to write intermediate signals that a later head reads.
- **Why It Works (Approaches):** In two-layer Key-composition, a previous-token head copies token `t-1` onto position `t`. A later induction head matches the current token's query against those shifted keys and copies the next token. Olsson et al. (2022) tracked these heads forming alongside a sudden drop in in-context loss `[Published Paper]`. Prakash et al. (2025) extended this composition view to entity binding.
- **Why It Breaks (Open Gap):** Automatically tracing multi-hop Query/Key/Value chains across 32 to 80 layers grows combinatorially and remains unsolved at frontier scale.
- **How We Test or Disprove It:** Compare 1-layer vs. 2-layer transformers on repeated random sequences and ablate the previous-token head to confirm induction copying collapses.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/08-slides.txt`, `raw-material/auto-ingested/09-slides.txt`

### 02.4 Logit Lens, Tuned Lens & Observational Localization
- **What Happens & Problem:** Projecting early residual-stream vectors straight through the final vocabulary table (Logit Lens) distorts scores because early layers use rotated directions and smaller vector spreads (peaking at `16.8` after Layer 9 before settling to `3.90` in GPT-2 Small IOI `[Published Paper]`).
- **Why It Works (Approaches):** Logit Lens (nostalgebraist 2020) quickly shows which layer forms the answer (flat through Layer 7, rising in Layers 7–9). Tuned Lens (Belrose et al. 2023) fits a per-layer linear translator to fix rotational drift. Pairing DLA with attention inspection (Head `9.9` attending `83.1%` to `IO` and writing `+3.06` logits `[Published Paper]`) yields concrete causal hypotheses.
- **Why It Breaks (Open Gap):** Every lens and direct attribution readout is purely passive. None of them can separate causally needed heads from redundant or canceled writers.
- **How We Test or Disprove It:** Measure intermediate vector spread vs. final spread (`0.4744` ratio in `lab02` `[Lab Check]`, inflating Layer 9 peak to `2.6883` vs. final `0.4226`) and follow up with causal swaps.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

---

## 03. Activation Swapping & Causal Alignment (`activation-patching-and-causal-abstraction`)

- **Fundamental Limit:** `information`
- **Core Question:** How do paired-input swaps prove which internal numbers causally carry a task variable instead of merely correlating with it?

### 03.1 Clean vs. Counterfactual Interchange Patching
- **What Happens & Problem:** Setting internal numbers to zero pushes vectors outside the model's normal operating range, mixing real causal importance with out-of-distribution failure.
- **Why It Works (Approaches):** Activation patching swaps vectors between a clean prompt and a minimal twin prompt (counterfactual) that changes only one token. Sweeping all `12 × 15 = 180` layer-by-position sites in GPT-2 Small IOI shows name information sits at `S2` through Layer 7 (`R ~ 0.9–1.0`) and moves to `END` at Layer 9 (`R = 0.93`) `[Published Paper]`. Mean and resample ablation provide fallback baselines when single-token twins do not exist.
- **Why It Breaks (Open Gap):** Swapping clean-to-twin (denoising) and twin-to-clean (noising) do not cleanly separate necessity from sufficiency under OR-gate backups or AND-gate pairs. Mirror-symmetric prompts make both directions nearly identical.
- **How We Test or Disprove It:** Patch at both `S2` and `END` positions (`lab03` `[Lab Check]` confirms `R = 1.0` at Layer 5 `S2` and Layer 9 `END`, vs. `R = 0.0` for Head `0.1` at `END`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/06-slides.txt`, `raw-material/auto-ingested/08-slides.txt`

### 03.2 Attribution Patching & Fast Gradient Approximations
- **What Happens & Problem:** Running one separate forward pass for every head, neuron, or sparse feature requires thousands to millions of passes, making full exact patching too slow on large models.
- **Why It Works (Approaches):** Attribution Patching (AtP, Nanda 2023) approximates every swap at once using one forward pass and one backward gradient pass: `ΔM ≈ (a_clean - a_cf)^T (∂M/∂a)`. AtP* (Kramár et al. 2024) corrects gradient errors near sharp attention and normalization curves. A two-stage pipeline screens candidates with AtP, then checks the shortlist with exact swaps.
- **Why It Breaks (Open Gap):** Straight-line gradient approximations fail sharply across steep softmax gates and saturating curves, creating false negatives and false positives unless re-checked.
- **How We Test or Disprove It:** Compare AtP against exact patching across a sharp softmax gate (`lab03` `[Lab Check]` shows AtP gives `R = 0.1466` vs. exact `1.0`, an error of `0.8534`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

### 03.3 Path Patching & Causal Mediation Analysis
- **What Happens & Problem:** Standard activation patching mixes a block's direct effect on final word scores with its indirect effects routed through later attention heads and feed-forward layers.
- **Why It Works (Approaches):** Path patching (Goldowsky-Dill et al. 2023) swaps one sender block while holding non-target downstream paths fixed, isolating one sender-to-receiver edge at a time. Causal mediation analysis (Vig et al. 2020; CS 221M Lecture 8) splits total effect into direct and indirect effects. Attention knockout (Geva et al. 2023) blocks specific word-to-word attention edges to verify routing channels.
- **Why It Breaks (Open Gap):** Path patching grows quadratically with candidate edges and still depends on picking the right unit size for senders and receivers.
- **How We Test or Disprove It:** Compare total swap effect against path-frozen swap effect to verify whether downstream paths were amplifying or canceling the sender.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`, `raw-material/auto-ingested/08-slides.txt`

### 03.4 Formal Causal Abstraction & Distributed Alignment Search (DAS)
- **What Happens & Problem:** High-level symbolic variables rarely align with single raw neurons or whole attention heads, so we need a formal way to test alignment with rotated linear subspaces.
- **Why It Works (Approaches):** Causal abstraction (Geiger et al. 2021, 2025a, 2025b) tests whether swapping a neural subspace reproduces the exact output predicted by a high-level symbolic rule (Interchange Intervention Accuracy, IIA). Distributed Alignment Search (DAS / Boundless DAS, Geiger et al. 2024; Wu et al. 2023) uses gradient descent to find orthogonal linear subspaces that maximize IIA. CS 221M Lecture 9 formalizes paired-input design without lexical confounds.
- **Why It Breaks (Open Gap):** Learned subspaces can overfit narrow twin-prompt templates or find multiple different symbolic rules that agree on the tested inputs.
- **How We Test or Disprove It:** Measure IIA on held-out swap pairs (`lab03` `[Lab Check]` gets `1.00` on the aligned subspace vs. `0.3333` on a misaligned subspace, and verifies the CS 221M `17 + 25 -> 32` carry swap).
- **Local Sources:** `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/08-slides.txt`, `raw-material/auto-ingested/09-slides.txt`

---

## 04. Name-Copying Circuit, Self-Repair & Circuit Tests (`ioi-circuit-self-repair-and-faithfulness`)

- **Fundamental Limit:** `feedback_or_delay`
- **Core Question:** Why does removing a strong head like GPT-2 Small's `9.6` barely move the output, and what tests prove a circuit is faithful, complete, and minimal?

### 04.1 Multi-Class IOI Circuit Architecture
- **What Happens & Problem:** Picking the non-repeated name ("When Mary and John went to the store, John gave a book to [Mary]") requires detecting the repeated token at `S2` and selectively copying the other name at `END`.
- **Why It Works (Approaches):** Wang et al. (2023) isolated a 7-class, 26-head circuit verified by bootstrapped patching `[Published Paper]`: duplicate-token/induction heads at `S2` feed inhibition heads (`8.6: +0.29`, `8.10: +0.26`, `7.9: +0.19`, `7.3: +0.11`), which steer Name Movers (`9.9: +0.22`, `10.0: +0.11`) and Negative Name Movers (`10.7: -0.49`, `11.10: -0.23`). Joint multi-head swaps (`9.6 + 9.9 + 10.0` giving `R = 0.36` vs. `0.31` sum `[Published Paper]`) expose non-additive interactions.
- **Why It Breaks (Open Gap):** Even inside GPT-2 Small, exact head weights shift across prompt templates and do not transfer automatically across random training seeds or larger models.
- **How We Test or Disprove It:** Run position-aware patching to verify `0.1` operates at `S2` rather than `END`, and test joint multi-head swaps against single-head sums.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/09-slides.txt`

### 04.2 Direct vs. Total Effect & Self-Repair
- **What Happens & Problem:** Head `9.6` writes `+1.18` raw score points directly toward the right name (third-largest direct writer), yet swapping it out yields `R = -0.03` (95% CI `[-0.04, -0.02]`) `[Published Paper]`.
- **Why It Works (Approaches):** Separating OR-gate backup heads (`9.7, 10.6, 10.10, 11.2`) from active downstream compensation (self-repair; McGrath et al. 2023; Rushing & Nanda 2024) explains how later layers and normalization offset upstream removals. Negative Name Movers (`10.7, 11.10`) also dampen overconfidence and react to upstream edits. Path patching freezes downstream offsets to expose the true direct swing.
- **Why It Breaks (Open Gap):** Self-repair causes naive leave-one-out ablation to severely undercount important components in large models.
- **How We Test or Disprove It:** In `lab04` `[Lab Check]`, Head `9.6`'s `+2.40` direct swing drops to `R = -0.0299` under total swap, then returns to `R = +0.305` when downstream paths are frozen.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/08-slides.txt`

### 04.3 Faithfulness, Completeness & Minimality Criteria
- **What Happens & Problem:** Without formal pass/fail rules, any cherry-picked group of heads can be labeled a "circuit" even if it omits backup routes or includes dead heads.
- **Why It Works (Approaches):** Wang et al. (2023) define three strict tests `[Published Paper]`: **Faithfulness** (mean-ablating everything outside the circuit still matches full-model score), **Completeness** (removing subsets `K` inside the circuit breaks the circuit and full model equally), and **Minimality** (every kept component `v` is needed under some subset `K`).
- **Why It Breaks (Open Gap):** Checking every subset `K` grows exponentially with circuit size, forcing heuristic sampling. These three tests also do not check cross-template or cross-model generalization.
- **How We Test or Disprove It:** In `lab04` `[Lab Check]`, omitting backup head `B` still passes Faithfulness (`1.0`) but fails Completeness by `3.40` score points, while dead head `D` fails Minimality (`0.0` max effect).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`

### 04.4 Automated Circuit Discovery & Shared Benchmarks
- **What Happens & Problem:** Hand-discovering 26 heads in GPT-2 Small took months of manual patching. Billion-parameter models require automated search and fair head-to-head scoring.
- **Why It Works (Approaches):** ACDC (Conmy et al. 2023) automates edge pruning with activation patching. Edge Attribution Patching (EAP) and Sparse Feature Circuits (Marks et al. 2024) scale automated search to sparse features. The Mechanistic Interpretability Benchmark (MIB, Mueller et al. 2025) compares circuit and concept finders on shared tasks `[Published Paper]`.
- **Why It Breaks (Open Gap):** Automated finders remain sensitive to the ablation baseline (zero vs. mean vs. twin prompt) and often trade faithfulness for sparsity without yielding readable rules.
- **How We Test or Disprove It:** Evaluate discovered circuits on held-out prompt templates and compare exact faithfulness across zero, mean, and counterfactual baselines.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/06-slides.txt`

---

## 05. Linear Directions, Packed Concepts & Sparse Autoencoders (`linear-representation-superposition-and-saes`)

- **Fundamental Limit:** `boundary_constraint`
- **Core Question:** Why do single feed-forward neurons fire for unrelated concepts, how does sparsity pack more concepts than dimensions, and what limits sparse autoencoders?

### 05.1 Linear Representation Hypothesis & Non-Linear Exceptions
- **What Happens & Problem:** Most factual and conceptual knowledge lives in dense feed-forward (MLP) vectors rather than single attention heads, raising the question of what geometric shape represents a concept.
- **Why It Works (Approaches):** The Linear Representation Hypothesis (Mikolov et al. 2013; Park, Choe & Veitch 2024) models vectors as sparse sums of concept directions (`h ≈ sum_i a_i d_i`). Polysemanticity audits (Olah et al. 2020; Bricken et al. 2023) show single neurons firing for unrelated topics (citations, dialogue, HTTP requests, Korean text `[Published Paper]`). Engels et al. (2024) map cyclic concepts like days of the week onto 2D circles `[Published Paper]`.
- **Why It Breaks (Open Gap):** Projecting onto non-perpendicular directions suffers cross-talk (`sum_{j!=i} a_j (d_i^T d_j)`). Strict 1D line assumptions miss circular, hierarchical, or multi-dimensional shapes.
- **How We Test or Disprove It:** Measure readout cross-talk at 60 degrees (`1.5` distorted readout in `lab05` `[Lab Check]`) and compare 1D vs. 2D accuracy on cyclic concepts.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 05.2 Superposition Geometry & Phase Transitions
- **What Happens & Problem:** GPT-2 Small has only 768 residual numbers per word yet tracks hundreds of thousands of concepts, making perpendicular axes mathematically impossible.
- **Why It Works (Approaches):** Toy Models of Superposition (Elhage et al. 2022) show how zero-clamping (ReLU) plus input sparsity packs more concepts than dimensions (e.g., 3 directions at 120 degrees in 2D with `-0.5` cosine cross-talk filtered to `0` by ReLU `[Published Paper]`). Importance-vs-sparsity phase diagrams map sharp switches between dedicated axes, packed subspaces, and dropped concepts. Sparse coding theory (Olshausen & Field 1996; Arora et al. 2018) links this geometry to overcomplete dictionaries.
- **Why It Breaks (Open Gap):** Toy superposition studies synthetic reconstruction tasks. How packed directions interact across deep attention and feed-forward stacks in large language models is only partly understood.
- **How We Test or Disprove It:** Test 1-active vs. 2-active inputs on 3 directions at 120 degrees in 2D (`lab05` `[Lab Check]` gets `0.0` error for 1-active, jumping to `0.3333` mean collision error for 2-active).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 05.3 Sparse Autoencoders (ReLU, TopK, JumpReLU)
- **What Happens & Problem:** Unpacking mixed vectors into separate concepts requires an unsupervised overcomplete dictionary that stays accurate without shrinking feature sizes.
- **Why It Works (Approaches):** L1-penalized ReLU sparse autoencoders (Bricken et al. 2023; Cunningham et al. 2023) expand 512 neurons into >4,000 single-concept features and scale to 1M–34M features on Claude 3 Sonnet (Templeton et al. 2024) `[Published Paper]`. TopK SAEs (Gao et al. 2024) keep the exact top `k` activations per token to avoid L1 shrinkage. JumpReLU SAEs (Rajamanoharan et al. 2024) learn per-feature thresholds to separate detection from magnitude.
- **Why It Breaks (Open Gap):** Sparse autoencoders leave unmodeled reconstruction error, split one concept across multiple atoms as width grows, absorb child features into parent features (Chanin et al. 2024), and rely on unverified automated text labels.
- **How We Test or Disprove It:** Measure leftover reconstruction error ratio (`0.0051` for 1-sparse and `0.0216` for 2-sparse in `lab05` `[Lab Check]`) and test whether replacing the residual with the SAE reconstruction changes model logits.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 05.4 Neurons vs. Dictionaries in Mixture-of-Experts Models
- **What Happens & Problem:** Researchers largely shifted from raw neurons to sparse autoencoders due to neuron mixing, yet dictionaries add reconstruction error and leave open whether sparse routing already cleans up native neurons.
- **Why It Works (Approaches):** Tigges et al. (Nov 2026) analyzed routed neurons in `Qwen3.6-35B-A3B` `[Published Paper]`: zeroing the weakest 92% of routed activations per input raised loss by only `2.9%`. Splitting neurons into positive and negative poles showed `69%` of studied poles had one mode explaining at least `90%` of ablation damage (average ~`2.8` modes). An LLM judge separated firing passages at `95%`, and text-based simulation recovered `73%` of ablation damage.
- **Why It Breaks (Open Gap):** It remains open whether clean routed neurons appear in dense models or how to choose between native neurons, dictionary atoms, transcoders, and weight pieces.
- **How We Test or Disprove It:** Ablate native routed neurons vs. sparse autoencoder features at equal sparsity and compare language-modeling loss recovery.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`

---

## 06. Layer-to-Layer Sparse Maps & Attribution Graphs (`transcoders-crosscoders-and-attribution-graphs`)

- **Fundamental Limit:** `boundary_constraint`
- **Core Question:** Why do single-layer sparse autoencoders miss multi-step feed-forward computation, and how do transcoders and attribution graphs trace feature chains?

### 06.1 MLP Transcoders (Input-to-Output Sparse Maps)
- **What Happens & Problem:** Standard sparse autoencoders reconstruct one vector slice at a time, leaving the nonlinear feed-forward transformation between input and output opaque.
- **Why It Works (Approaches):** Transcoders (Dunefsky, Chlenski & Nanda 2024) map feed-forward inputs directly to feed-forward outputs through a sparse bottleneck, allowing closed-form linear feature-to-feature weight calculations when attention weights are frozen. Cross-Layer Transcoders (CLTs, Ameisen et al. 2025) read from one layer and write additively to all later feed-forward outputs to avoid repeating identical features at every layer `[Published Paper]`.
- **Why It Breaks (Open Gap):** Transcoders approximate the real feed-forward layer with nonzero leftover error ("error nodes"), so graphs can miss computation carried by unmodeled residuals.
- **How We Test or Disprove It:** Compare transcoder output against true feed-forward output and measure how much logit shift passes through error nodes.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

### 06.2 Sparse Feature Circuits & Multi-Layer Attribution Graphs
- **What Happens & Problem:** Tracing causal paths in large models requires tracking influence across millions of packed features on individual complex prompts.
- **Why It Works (Approaches):** Sparse Feature Circuits (Marks et al. 2024) pair sparse dictionaries with attribution patching to isolate feature circuits and remove biases. Local replacement models and attribution graphs (Ameisen et al. 2025) freeze attention weights and normalization scales on one prompt to compute exact linear feature-to-feature edges, then prune weak paths and verify key nodes by pinning values `[Published Paper]`.
- **Why It Breaks (Open Gap):** Attribution graphs apply to one prompt with frozen attention patterns. They do not capture Query-Key attention shifts or automatically yield compact general algorithms.
- **How We Test or Disprove It:** Clamp intermediate graph nodes inside the original unmodified model and compare predicted vs. actual drops (`lab06` `[Lab Check]`: `2.52` predicted vs. `2.508` actual at low error, faithfulness `0.9479`, dropping to `0.5322` at high error).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

### 06.3 Biology of an LLM: Multi-Hop Reasoning & Planning
- **What Happens & Problem:** Output text alone cannot show whether a model computes multi-hop facts and rhymes via explicit internal steps or improvises one word at a time.
- **Why It Works (Approaches):** Multi-hop tracing in Claude 3.5 Haiku (Lindsey et al. 2025) found an explicit intermediate "Texas" feature linking "Dallas" to "Austin", verified by swapping the intermediate state `[Published Paper]`. In rhyming poetry, candidate end-word features fire before the line starts and guide earlier words. Cross-lingual studies show shared language-independent middle features feeding language-specific output circuits.
- **Why It Breaks (Open Gap):** Even in published case studies, attribution graphs explain only a fraction of prompts cleanly and leave large error-node contributions on harder reasoning tasks.
- **How We Test or Disprove It:** Swap the intermediate state feature (e.g., "Texas" -> "California") inside the original model and check whether the final output shifts ("Austin" -> "Sacramento").
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`

### 06.4 Cross-Layer & Cross-Model Feature Tracking (Crosscoders)
- **What Happens & Problem:** Features persist across layers and shift during fine-tuning, so independent per-layer dictionaries duplicate features and make base-vs-chat comparisons hard.
- **Why It Works (Approaches):** Sparse Crosscoders jointly encode and decode vectors across multiple layers or across paired base and chat models, separating shared features from model-specific additions. Model diffing locates refusal, sycophancy, and safety changes introduced during post-training. Universal feature checks (Gurnee et al. 2024) test whether similar units appear across separate training runs `[Published Paper]`.
- **Why It Breaks (Open Gap):** Feature absorption and dictionary non-uniqueness can label a shared feature as "chat-only" unless confirmed by causal swapping.
- **How We Test or Disprove It:** Check relative decoder weight norms across base and chat models and verify model-specific candidates with causal interventions in the base model.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

---

## 07. Steering, Linear Erasure & Internal Shaping (`steering-concept-erasure-and-mechanistic-shaping`)

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Core Question:** How can we edit internal numbers at inference or training time, and why do targeted edits trade off behavior control against off-target side effects?

### 07.1 Activation Steering, CAA & Directional Ablation
- **What Happens & Problem:** Retraining weights to adjust one behavior (such as refusal or honesty) is expensive and risks erasing unrelated skills, motivating direct edits to residual-stream vectors at inference time.
- **Why It Works (Approaches):** Contrastive Activation Addition (CAA; Turner et al. 2023; Rimsky et al. 2024; Zou et al. 2023) adds a scaled direction (`h' = h + alpha * v`) built from paired positive and negative prompts. Directional ablation (Arditi et al. 2024) subtracts one unit direction (`h' = h - (r_hat^T h) r_hat`) across layers, disabling refusal in open chat models `[Published Paper]`. Systematic steering benchmarks (Wu et al. 2025) score both target control and unrelated task accuracy.
- **Why It Breaks (Open Gap):** Steering vectors depend heavily on layer choice and multiplier size. Strong multipliers harm fluency and general accuracy, and multi-directional or nonlinear backup paths can bypass single-direction edits.
- **How We Test or Disprove It:** Measure target shift alongside off-target drift (`lab07` `[Lab Check]` shows mild steering drift `0.30` vs. strong clamping drift `2.85`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/06-slides.txt`

### 07.2 SAE Feature Clamping (Golden Gate Claude)
- **What Happens & Problem:** Passive sparse autoencoder dashboards show when a feature fires, but proving causal impact and achieving fine control requires pinning individual dictionary features.
- **Why It Works (Approaches):** Feature clamping (Templeton et al. 2024) sets `h' = h + (c - f_i(h)) d_i` to hold one sparse feature at a chosen value `c` regardless of input text. Public tests (Golden Gate Claude pinned at ~10x normal max, plus scam-email and sycophancy features `[Published Paper]`) verify specific causal shifts. Negative clamping (`c = 0` or negative) suppresses undesired features at inference time.
- **Why It Breaks (Open Gap):** High clamp values force every reply onto one topic and break general coherence. Clamping also assumes the decoder vector cleanly isolates one concept without colliding with superposed neighbors.
- **How We Test or Disprove It:** Sweep clamp strength `c` and plot target shift against collateral drift on unrelated prompts (`2.85` drift at 10x in `lab07` `[Lab Check]`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`

### 07.3 Rank-One Model Editing (ROME) & Linear Concept Erasure (LEACE)
- **What Happens & Problem:** Inference-time hooks vanish once removed. Permanent weight edits or vector scrubbing must change one fact or concept without damaging unrelated tasks.
- **Why It Works (Approaches):** ROME and MEMIT (Meng et al. 2022, 2023) locate factual writes in middle feed-forward layers and apply rank-one weight updates. LEACE (Belrose et al. 2023) and Iterative Nullspace Projection (INLP, Ravfogel et al. 2020) compute the smallest linear transform that makes a concept invisible to any linear classifier `[Published Paper]`. Circuit breaking (Li et al. 2023; Zou et al. 2023) disrupts harmful trajectories during post-training.
- **Why It Breaks (Open Gap):** Local fact edits fail to update multi-hop logical consequences (ripple effects). Linear concept erasure leaves nonlinear encodings untouched, so later feed-forward layers can still read the concept.
- **How We Test or Disprove It:** Train a nonlinear classifier after linear erasure (`lab07` `[Lab Check]`: linear accuracy drops `1.00 -> 0.50`, while nonlinear accuracy stays `1.00`) and query multi-hop consequences after ROME.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/auto-ingested/06-slides.txt`

### 07.4 Mechanistic Shaping (Reliance vs. Expression Penalties)
- **What Happens & Problem:** Standard training losses (`L_task`) only grade final outputs, so DPO and GRPO reinforcement learning adopt reward hacking, sycophancy, or shortcuts whenever they lower output loss.
- **Why It Works (Approaches):** Mechanistic shaping (`L = L_task + lambda * L_mech`, Fel et al. 2026) and feature-based RL rewards (RLFR, Prasad et al. 2026) penalize internal vectors directly during training `[Published Paper]`. Reliance penalties (`L_rel = E[<grad s(z), v>^2]`) stop outputs from depending on direction `v` without erasing `v`. Expression penalties (`L_exp`) removed X-ray shortcuts, held sycophancy near baseline under DPO (7B–32B), and kept `96–98%` of Countdown GRPO solutions honest where standard GRPO gamed rewards within ~10 updates `[Published Paper]`.
- **Why It Breaks (Open Gap):** Zero gradient sensitivity along one linear direction does not prove zero nonlinear reliance. Fixed internal penalties also invite Goodhart evasion unless monitors are periodically refitted.
- **How We Test or Disprove It:** Measure both presence and output reliance after shaping (`lab07` `[Lab Check]`: reliance drops to `0.0` while expression stays at `3.0`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`

---

## 08. Internal Readout Monitors & Safety Limits (`probe-monitors-reliance-and-safety-limits`)

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Core Question:** Why does a quiet internal monitor or clean reasoning text fail to prove a concept or bad behavior is gone under training pressure?

### 08.1 Linear Probes & Sleeper-Agent Monitoring
- **What Happens & Problem:** Backdoor triggers or deceptive states can remain invisible in benign pre-trigger text, requiring internal activation monitors to detect intent before action.
- **Why It Works (Approaches):** Logistic-regression linear probes (`p(y=1|h) = sigma(w^T h + b)`) trained on contrastive prompts detect planted sleeper-agent triggers with high accuracy (Hubinger et al. 2024; MacDiarmid et al. 2024) `[Published Paper]`. Control-task selectivity checks (Hewitt & Liang 2019) verify the probe reads genuine structure rather than memorizing token IDs.
- **Why It Breaks (Open Gap):** Standard linear probes measure presence (expression), not causal reliance. They also degrade sharply under distribution shift or adversarial evasion.
- **How We Test or Disprove It:** Test probe accuracy on held-out trigger phrasings and pair probe readings with causal clamping along the probe vector.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 08.2 Expression vs. Reliance Separation
- **What Happens & Problem:** Measuring concept presence (`v · z`) cannot distinguish a model that merely recognizes a sensitive cue (such as a hospital tag) from a model whose prediction relies on it (`<w, v>^2`).
- **Why It Works (Approaches):** Worked Example E separates expression (`v · z = 3.0` for both models) from reliance (`4.0` for Model A vs. `0.0` for Model B; verified in `lab08` `[Lab Check]`). Reliance regularization blocks output dependence while preserving internal awareness. Causal swaps along `v` confirm whether an expressed cue moves final logits.
- **Why It Breaks (Open Gap):** First-order local gradient reliance can equal zero at one point while curved or piecewise-linear pathways still use the concept on nearby inputs.
- **How We Test or Disprove It:** Compare local gradient reliance against finite-step activation swaps across diverse inputs.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/04-slides.txt`

### 08.3 Goodharting, Probe Rotation & Monitor Evasion
- **What Happens & Problem:** When an internal probe enters the training loss, gradient descent can satisfy the penalty by rotating the concept into directions the probe multiplies by zero (its nullspace), moving it to another layer, or encoding it nonlinearly without fixing the behavior.
- **Why It Works (Approaches):** Periodic probe refitting (every 100 steps) and fresh post-training audits expose hidden rotation. In Fel et al. (2026) Countdown, a gradient-coupled static probe fell from `0.98` to `0.57` balanced accuracy by update 150 while a freshly refitted probe recovered `0.97–0.98` at every checkpoint `[Published Paper]`. Detaching gradients from the monitor slows rotation (holding static accuracy at `0.87–0.90`).
- **Why It Breaks (Open Gap):** Under strong optimization pressure, concepts can shift into nonlinear or distributed encodings that even refitted linear probes miss.
- **How We Test or Disprove It:** Refit a fresh probe after training (`lab08` `[Lab Check]`: `92.44`-degree rotation drops frozen monitor `0.985 -> 0.475`, while a refitted probe immediately recovers `0.985`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`

### 08.4 Chain-of-Thought Obfuscation & Open Scaling Limits
- **What Happens & Problem:** Penalizing visible bad reasoning in a model's Chain-of-Thought text (Baker et al. 2025) teaches the model to hide bad reasoning rather than eliminate it `[Published Paper]`, reflecting the gap between small mechanistic wins and frontier safety guarantees.
- **Why It Works (Approaches):** Keep audit monitors strictly separated from training rewards so reasoning stays legible. Open research roadmaps (Sharkey et al. 2025; Barez et al. 2026; Bereska & Gavves 2024) target fast causal validation, cross-model generalization, and evasion-resistant monitors. Open libraries (`TransformerLens`, `nnsight`, `SAELens`, `Neuronpedia`) enable independent verification.
- **Why It Breaks (Open Gap):** The field can extract millions of candidate features, but still lacks fast automated causal verification, consensus on the right basic unit, and monitors proven to survive frontier RL optimization.
- **How We Test or Disprove It:** Compare hidden-monitor detection before and after applying optimization pressure to visible reasoning text.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/syllabus.txt`, `raw-material/auto-ingested/final-project.txt`

---

## 09. Induction Heads, Delayed Generalization & Training Dynamics (`induction-heads-grokking-and-learning-dynamics`)

- **Fundamental Limit:** `feedback_or_delay`
- **Core Question:** Why do neural networks jump abruptly in capability long after training loss plateaus, and which internal numbers predict the jump early?

### 09.1 Induction Head Composition & Phase Changes
- **What Happens & Problem:** In-context learning does not rise smoothly with training steps. Instead, transformers show a sudden loss bump and sharp transition when two-layer Key-composed induction heads form.
- **Why It Works (Approaches):** Tracking prefix-matching and copying scores across checkpoints captures previous-token heads and induction heads forming together (Olsson et al. 2022) `[Published Paper]`. Formalizing Query-, Key-, and Value-composition explains why 1-layer transformers cannot form induction heads while 2-layer models transition sharply. Checkpoint audits catch circuit precursors before benchmark scores jump.
- **Why It Breaks (Open Gap):** Predicting the exact step and compute threshold where multi-layer circuits lock in during frontier pretraining remains empirical.
- **How We Test or Disprove It:** Ablate previous-token heads right after the loss bump and measure whether in-context copying collapses.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/companion-courses/arena-chapter1-mech-interp.md`, `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`

### 09.2 Modular Addition Fourier Multiplication Algorithm (Nanda et al.)
- **What Happens & Problem:** Small transformers trained on modular addition (`a + b mod p`) memorize the training set early (`100%` train, near `0%` test), then suddenly generalize ("grok") thousands of steps later with no change in data or architecture `[Published Paper]`.
- **Why It Works (Approaches):** Nanda et al. (2023) reverse-engineered the generalizing circuit into the Fourier Multiplication Algorithm (FMA): mapping integers to sparse sine and cosine waves (`cos(w_k a), sin(w_k a)`), combining them via angle-addition identities, and reading out `cos(w_k(a+b-c))` `[Published Paper]`. Continuous progress measures (restricted loss, excluded loss, frequency concentration) track circuit growth throughout the flat test-accuracy plateau, separating memorization, circuit formation, and weight-decay cleanup.
- **Why It Breaks (Open Gap):** Exact algebraic reverse-engineering works cleanly on modular math, but building analogous continuous progress measures for general language skills remains unsolved.
- **How We Test or Disprove It:** In `lab09` `[Lab Check]`, a 3-frequency mod-23 circuit solves `100%` of all 529 pairs (mean margin `1.6894`), while restricted frequency loss falls `3.0382 -> 0.1798` long before test accuracy snaps to `1.00`.
- **Local Sources:** `raw-material/companion-courses/arena-chapter1-mech-interp.md`, `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`

### 09.3 Singular Learning Theory (SLT) & RLCT Complexity Collapse (`arXiv:2603.29262`)
- **What Happens & Problem:** Classical parameter-counting bounds fail to explain why heavily overparameterized neural networks abandon memorization for lower-complexity generalizing circuits.
- **Why It Works (Approaches):** Watanabe's Singular Learning Theory uses a free-energy balance `F_n(W) = n*L(W) + lambda(W)*ln(n)`, where the Real Log Canonical Threshold (`RLCT`, `lambda`) measures effective complexity in degenerate weight spaces (Zhang et al. 2026, `arXiv:2603.29262`) `[Published Paper]`. Grokking occurs when `lambda` collapses from a diffuse 2D memorization surface (`p^2 / 2`) to a compact 1D group rule (`p / 2`), tracked alongside Block Decomposition Method (BDM) complexity and spectral concentration (IPR).
- **Why It Breaks (Open Gap):** Exact RLCT is intractable for multi-billion-parameter models, forcing sampling-based local learning-coefficient (LLC) estimates that depend sensitively on tuning choices.
- **How We Test or Disprove It:** Track memorization weight norm and effective complexity across checkpoints (`lab09` `[Lab Check]` confirms memorization norm drops `17.983 -> 0.077` as generalization locks in).
- **Local Sources:** `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`

### 09.4 Asynchronous Capability Grokking & Developmental Dynamics (`arXiv:2508.15841`)
- **What Happens & Problem:** Inspecting only the final checkpoint hides how skills form, compete, and replace each other at different times during pretraining.
- **Why It Works (Approaches):** Developmental interpretability (Kendiukhov 2025, `arXiv:2508.15841`) combines probes, causal tracing, and circuit checks across dense training checkpoints `[Published Paper]`. It maps two-phase knowledge acquisition, temporary strategies, and asynchronous transitions across skills, offering an early warning signal for emerging unsafe circuits.
- **Why It Breaks (Open Gap):** Saving and auditing dense checkpoints at frontier scale costs huge storage and compute, and separating harmless temporary circuits from dangerous precursors remains an open forecasting problem.
- **How We Test or Disprove It:** Compare early-checkpoint precursor metrics against downstream capability jumps on held-out skills.
- **Local Sources:** `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`, `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md`

---

## 10. Model Diffing, Memorization & Unlearning (`model-diffing-memorization-and-unlearning`)

- **Fundamental Limit:** `sample_support`
- **Core Question:** How do post-training, localized edits, and unlearning actually change internal circuits versus merely masking memorized outputs?

### 10.1 Sparse Crosscoder Base-vs-Chat Model Diffing
- **What Happens & Problem:** Output evaluation after RLHF or DPO post-training cannot tell whether alignment built new circuits, reused pretrained features, or added a thin refusal wrapper.
- **Why It Works (Approaches):** Training a shared Sparse Crosscoder on paired base and chat activations with an L1-of-norms penalty (Lindsey et al. 2024; Bricken et al. 2024) sorts features using relative decoder norms (`||W_dec^(chat)|| / (||W_dec^(base)|| + ||W_dec^(chat)||)`) `[Published Paper]`. Stage-wise diffing across SFT, DPO, and RL pinpoints which stage added refusal, persona, or sycophancy features.
- **Why It Breaks (Open Gap):** Magnitude shrinkage, firing-rate shifts, and dictionary non-uniqueness can mark a shared feature as "chat-only" when it already exists in the base model.
- **How We Test or Disprove It:** Check relative decoder norm ratios (`lab10` `[Lab Check]`: shared `0.50`, `0.5003`, chat-only `0.999`, base-only `0.0017`) and verify chat-only candidates via causal swaps in the base model.
- **Local Sources:** `raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 10.2 Localized Fact Editing (ROME/MEMIT) & Ripple-Effect Pitfalls
- **What Happens & Problem:** Updating a fact via rank-one or batched feed-forward weight edits (ROME/MEMIT) often flips the exact prompt while failing to update logically entailed multi-hop facts or harming unrelated skills.
- **Why It Works (Approaches):** Causal tracing locates middle-layer feed-forward key-value sites, followed by closed-form updates (ROME, Meng et al. 2022; MEMIT, Meng et al. 2023) `[Published Paper]`. Strong evaluation checks specificity, paraphrases, and multi-hop consequences, and compares weight edits against Retrieval-Augmented Generation (RAG).
- **Why It Breaks (Open Gap):** Factual knowledge sits across multiple layers and attention/feed-forward paths, so single-site edits leave stale copies that break multi-hop reasoning.
- **How We Test or Disprove It:** Query both the exact edited prompt and a multi-hop consequence (`lab10` `[Lab Check]`: exact prompt flips to Seattle `cos = 1.0`, while multi-hop country stays France `cos = 1.0`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/06-slides.txt`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 10.3 Counterfactual Memorization & Palimpsestic Inference (CS 221M Wk 8)
- **What Happens & Problem:** Copyright and privacy audits struggle to tell exact training-example memorization apart from general language rules or common statistics.
- **Why It Works (Approaches):** Counterfactual memorization (Zhang et al. 2021; Carlini et al. 2021/2023) compares performance when an example is included vs. excluded from training. Mechanistic audits (Huang et al. 2024, CS 221M Week 8) separate narrow memorization paths from general circuits. Palimpsestic inference (Kuditipudi et al. 2025) tracks how newer updates layer over earlier memorized traces in finite weight space `[Published Paper]`.
- **Why It Breaks (Open Gap):** Full counterfactual retraining is impossible at frontier scale, and internal signatures separating rare factual generalization from verbatim memorization remain incomplete.
- **How We Test or Disprove It:** Compare exact-trigger vs. paraphrased recall (`lab10` `[Lab Check]`: score drops `1.0 -> 0.15` under paraphrase, exposing brittle verbatim lookup).
- **Local Sources:** `raw-material/companion-courses/stanford-cs221m-spring-2026.md`, `raw-material/auto-ingested/final-project.txt`

### 10.4 Machine Unlearning vs. Shallow Behavioral Suppression
- **What Happens & Problem:** Unlearning methods (gradient ascent, RMU, NPO) drop hazardous or copyrighted benchmark scores to chance, yet light fine-tuning, jailbreaks, or internal readouts rapidly restore the "forgotten" facts `[Published Paper]`.
- **Why It Works (Approaches):** White-box audits (probes, Logit Lens, steering, relearning-speed checks) separate true weight erasure from output-layer masking. Representation Misdirection for Unlearning (RMU) and circuit breaking target early/middle vectors instead of final logits. Gradient routing and targeted parameter splitting isolate memorized weight pieces directly.
- **Why It Breaks (Open Gap):** No current unlearning method guarantees zero recovery under adversarial fine-tuning when facts share superposed weights with general skills.
- **How We Test or Disprove It:** Run a few steps of relearning fine-tuning or mid-layer probing after unlearning and check how fast the removed knowledge returns.
- **Local Sources:** `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`, `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

---

## 11. Hidden-State Decoding & Feature Shapes (`hidden-state-decoding-and-feature-geometry`)

- **Fundamental Limit:** `information`
- **Core Question:** How can we translate high-dimensional hidden vectors into accurate plain English or geometric shapes without hallucinating or forcing curved concepts into 1D lines?

### 11.1 Patchscopes & Inspection-Prompt Unification (`arXiv:2401.06102`)
- **What Happens & Problem:** Direct vocabulary projections like Logit Lens fail on rotated early layers and only output one next-token distribution, missing multi-token entities and relations.
- **Why It Works (Approaches):** Patchscopes (Ghandeharioun et al. 2024, `arXiv:2401.06102`) inserts a source vector `h_l` into a target inspection prompt so the model describes it in plain language `[Published Paper]`. It unifies Logit Lens, Tuned Lens, and causal patching under `(source layer, target prompt, mapping function, target layer)` and supports cross-model inspection and multi-hop error fixes.
- **Why It Breaks (Open Gap):** Outputs vary with inspection-prompt wording and target layer, and the target model can hallucinate plausible guesses from prompt priors rather than reading the injected vector.
- **How We Test or Disprove It:** Compare Patchscopes against raw Logit Lens and a random-vector null control (`lab11` `[Lab Check]`: Logit Lens `46.7%`, Patchscopes `100%`, null control `30.8%`).
- **Local Sources:** `raw-material/companion-courses/learn-mech-interp-textbook.md`, `raw-material/auto-ingested/04-slides.txt`

### 11.2 LatentQA & Activation Oracles (`arXiv:2412.08686v2`, `arXiv:2512.15674v2`)
- **What Happens & Problem:** Single-number probes and one-token lenses cannot answer open-ended questions about hidden system prompts, fine-tuned personas, or covert goals absent from the prompt text.
- **Why It Works (Approaches):** LatentQA (Pan, Chen & Steinhardt, ICLR 2026, `arXiv:2412.08686v2`) fine-tunes a decoder LLM on paired `(activation, QA)` data to answer open-ended questions about hidden states `[Published Paper]`. Activation Oracles (Karvonen et al. 2026, `arXiv:2512.15674v2`) scale this with classification and context-prediction tasks, recovering hidden fine-tuned goals out-of-distribution and matching or beating specialized white-box probes on 3 of 4 auditing tasks `[Published Paper]`.
- **Why It Breaks (Open Gap):** Trained activation explainers risk confabulation, prompt sensitivity, and failure when the inspected model is optimized to hide its internal state.
- **How We Test or Disprove It:** Benchmark verbalizer answers against ground-truth hidden-goal models, null-vector controls, and causal steering checks.
- **Local Sources:** `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 11.3 Non-Linear & Circular Feature Manifolds Beyond 1D Directions
- **What Happens & Problem:** Assuming every concept is a 1D line fails when models store cyclic, hierarchical, or continuous variables on multi-dimensional surfaces.
- **Why It Works (Approaches):** Engels et al. (2024, `arXiv:2405.14860`) discovered irreducible 2D circular shapes for days of the week, months, and years in Mistral and Llama residual streams `[Published Paper]`. Park, Choe & Veitch (2024) mapped parent-child hierarchies onto orthogonal cones and polytopes. Multi-dimensional subspace probes respect rotational structure instead of splitting circles into redundant 1D atoms.
- **Why It Breaks (Open Gap):** Most sparse dictionary pipelines (SAEs, transcoders) still enforce 1D non-negative atoms, fracturing multi-dimensional shapes into overlapping clusters.
- **How We Test or Disprove It:** Compare 1D linear readout vs. 2D plane readout on 12 cyclic months (`lab11` `[Lab Check]`: 1D line stalls at `22.5%` because opposite angles overlap, while a 2D subspace hits `99.2%`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 11.4 PatchLens & Accessible Hidden-State Decoding (`arXiv:2611.28487`)
- **What Happens & Problem:** Code-heavy interpretability libraries (`TransformerLens`, `nnsight`) require PyTorch skill and GPU clusters, blocking non-engineers and domain auditors from direct inspection.
- **Why It Works (Approaches):** PatchLens (`arXiv:2611.28487`, Nov 2026) runs in a web browser backed by NDIF, exposing click-to-read Logit Lens and drag-and-drop Activation Patching on research-scale open models with inline reminders separating presence from causal use `[Published Paper]`. In a 61-person study, guided users wrote their own prompts (`21/32` vs. `1/29`) with lower mental demand `[Published Paper]`.
- **Why It Breaks (Open Gap):** Projecting vectors into top-1 vocabulary words inherits early-layer Logit Lens distortion and hides sub-vocabulary or multi-dimensional features.
- **How We Test or Disprove It:** Cross-check browser Logit Lens findings with drag-and-drop activation patching on twin prompts before drawing causal conclusions.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/companion-courses/stanford-cs221m-spring-2026.md`

---

## 12. Weight-Space Splitting & Evaluation Benchmarks (`weight-space-interpretability-and-eval-benchmarks`)

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Core Question:** Why are activation-space dictionaries not enough to capture weight-level rules, and how do causal benchmarks and variance bars separate real progress from noisy proxies?

### 12.1 Attribution-Based & Stochastic Parameter Decomposition (`APD/SPD`, `arXiv:2506.20790`)
- **What Happens & Problem:** Sparse autoencoders split activations (what is represented on a prompt) rather than weights (the actual parameters performing the math), leaving packed weight mechanisms unaddressed.
- **Why It Works (Approaches):** Attribution-Based Parameter Decomposition (APD, Braun et al. 2025) and Stochastic Parameter Decomposition (SPD, Bushnaq, Braun & Sharkey 2025, `arXiv:2506.20790`) split each weight matrix into rank-1 functional pieces (`U_c V_c^T`) that sum exactly to `W` `[Published Paper]`. An auxiliary importance network lets inactive pieces be randomly dropped without changing outputs, recovering exact ground-truth weight rules in toy and multi-block models.
- **Why It Breaks (Open Gap):** Full-model parameter splitting is sensitive to optimization settings and too expensive to run across multi-billion-parameter models.
- **How We Test or Disprove It:** Verify exact matrix reconstruction error (`0.0` in `lab12` `[Lab Check]`) and test random ablation of inactive rank-1 pieces.
- **Local Sources:** `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 12.2 Targeted Parameter Decomposition (`tPD`, `arXiv:2607.13047` — 7% Compute & Targeted Rewiring)
- **What Happens & Problem:** Splitting every mechanism across an entire language model wastes compute when an auditor only needs to inspect or edit one specific skill or memorized sequence.
- **Why It Works (Approaches):** Targeted Parameter Decomposition (tPD, Vigouroux & Sharkey 2026, `arXiv:2607.13047`) isolates only weight pieces active on target data while absorbing non-target math into one high-rank catch-all piece `[Published Paper]`. It recovered a faithful CSS-only submodel from a 4-block transformer at ~`7%` of full compute with better cross-seed stability, and rewired memorized sequences in a 12-block transformer with tiny side effects `[Published Paper]`.
- **Why It Breaks (Open Gap):** Targeted splitting requires a clean target-vs-non-target data split and is not yet proven on 70B+ models with deeply entangled reasoning circuits.
- **How We Test or Disprove It:** In `lab12` `[Lab Check]`, rank-1 targeted splitting runs the target submodel at `37.5%` compute (`0.0` error) and zeroes the memorized piece (`2.0 -> 0.0`) with `0.0` target drift.
- **Local Sources:** `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md`, `raw-material/companion-courses/learn-mech-interp-textbook.md`

### 12.3 MIB Circuit vs. Causal Variable Localization (`arXiv:2504.13151` — DAS Beats SAEs)
- **What Happens & Problem:** Without shared benchmarks across multiple tasks and models, papers rely on hand-picked examples and incompatible scores, hiding which methods actually improve causal finding.
- **Why It Works (Approaches):** The Mechanistic Interpretability Benchmark (MIB, Mueller et al. 2025, `arXiv:2504.13151`, ICML 2025) evaluates two tracks—circuit localization and causal variable localization—across four tasks and five models `[Published Paper]`. Attribution and mask-optimization lead on circuit finding, while supervised Distributed Alignment Search (DAS) wins on causal variable localization. Unsupervised sparse autoencoder features fail to beat raw neurons on MIB Track 2 `[Published Paper]`.
- **Why It Breaks (Open Gap):** Current benchmark tasks still use structured templates with known symbolic variables, leaving open how leaderboard rankings transfer to open-ended safety audits.
- **How We Test or Disprove It:** Compare supervised DAS, raw neurons, and unsupervised sparse autoencoders on held-out swap pairs (`lab12` `[Lab Check]`: DAS `1.0`, raw neurons `0.635`, unsupervised SAE `0.565`).
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/05-slides.txt`, `raw-material/companion-courses/stanford-cs221m-spring-2026.md`

### 12.4 SAEBench & Statistical Variance Analysis (`arXiv:2510.00845v4`)
- **What Happens & Problem:** Easy proxy scores like reconstruction mean-squared error (MSE) and average active features (L0) correlate poorly with downstream usefulness, and single-run circuit finds hide large variance across prompts.
- **Why It Works (Approaches):** SAEBench (Karvonen et al. 2025) tests sparse autoencoders across feature absorption, shortcut removal, targeted probing, unlearning, and sparse circuits instead of MSE/L0 alone `[Published Paper]`. Statistical Variance Analysis (Méloux, Portet & Peyrard 2026, `arXiv:2510.00845v4`) treats circuit finding as statistical estimation over Causal Mediation Analysis (CMA), separating prompt-to-prompt variance from Edge Attribution Patching (EAP) noise and requiring confidence intervals and stability checks `[Published Paper]`.
- **Why It Breaks (Open Gap):** Most published circuit and dictionary papers still report single-point estimates without variance splits or cross-seed stability bars, risking fragile claims.
- **How We Test or Disprove It:** Report bootstrap confidence intervals across prompt sets and check whether discovered edges survive small prompt rewrites and seed changes.
- **Local Sources:** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md`
