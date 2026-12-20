# Reading the Inner Numbers of Transformers — 18-Slide Conference Keynote Deck

> **Draft Status:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers` (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`).
> **Companion Web Deck:** [site/deck.html](../site/deck.html) · [Course Portal](../site/index.html) · [Whitepaper](../site/whitepaper.html) · [Active Learning](../site/learn.html)

---

## Slide 01 — Reading the Inner Numbers of Transformers (Dark Hero)

**Type:** Dark Title Slide (`#3a2e26` espresso)
**Subtitle:** A First-Principles Map From Outer Answers to Inner Weights and Causal Proof

- **12 Core Modules** from shortcut checks to weight-matrix splitting
- **48 Verified Topics** mapped to 6 fundamental physical and math limits
- **12 Zero-GPU Python Checks** reproducing every exact mechanism deterministically
- **60 SHA-256 Pinned Papers** grounding every published number in local files

**Speaker Notes:**
Welcome. Today we trace how to inspect the inner numbers and weights of a transformer without fooling ourselves. Every number in this talk comes from a pinned paper or our 12 deterministic Zero-GPU Python checks. We start with why right answers come from wrong reasons, and finish with 2026 weight-space splitting and causal benchmarks.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 02 — The End-to-End Map: From Outer Outputs to Weight Matrices

**Visual:** `![End-to-End 2.5D Big Picture Map](../site/assets/mech_interp_big_picture_25d.png)`

**5-Stage Research Spine:**
1. **Evidence & Additive Layers (M1–M2):** Separate real rules from shortcuts; sum each layer's additions to the running number list.
2. **Causal Swaps & Backups (M3–M4):** Swap inner numbers between paired inputs; freeze downstream paths to catch backup compensation.
3. **Packed Directions & Graphs (M5–M6):** Unpack 120° crowded directions with sparse dictionaries and cross-layer feature maps.
4. **Control & Safety Limits (M7–M8):** Measure steering drift, nonlinear leakage, and 92.44° monitor rotation under training pressure.
5. **Training, Decoding & Weights (M9–M12):** Track delayed generalization, diff checkpoints, read 2D circles, and split weight matrices.

**Speaker Notes:**
Mechanistic interpretability follows five linked stages. First, we separate outer accuracy from inner cause and read each layer's additive updates. Second, we run controlled inner swaps and catch backup parts. Third, we unpack crowded directions into sparse features and multi-step graphs. Fourth, we test where steering and safety monitors break. Fifth, we inspect training transitions, 2D circular geometry, and weight matrices directly.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 03 — Module 1: Why Right Answers Come From Wrong Reasons

**Visual:** 5-Step Evidence Ladder (`Outer Behavior` → `Input Highlights` → `Inner Readouts` → `Sparse Features` → `Causal Edits`) + Shortcut Failure Chart

- Shortcut model hits **94.75%** at its home hospital but drops to **15.75%** at a new hospital
- Passive linear readout detects lung pixels at **100.0%** accuracy yet misses the shortcut
- Direct causal edit flips outputs **0.0%** on lung changes versus **100.0%** on hospital-tag edits
- Raw score gaps (correct minus foil before softmax) stay linear; probabilities flatten (**0.3808** vs **0.0058**)

**Speaker Notes:**
High test accuracy shows agreement on familiar data, not the inner rule. In Lab 01, a tag-reading model scores 94.75% at home, then drops to 15.75% at a new hospital. A passive linear readout still detects the lung signal at 100.0% inside that shortcut model. Only editing the lung versus the tag reveals which cue the weights actually multiply. Measuring raw score gaps avoids softmax flattening near 0 and 1.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 04 — Module 2: Additive Layer Lists & QK/OV Routing

**Visual:** 2.5D Isometric Additive Layer Diagram (`x^(0)` → Attention QK/OV + MLP → `x^(L)` → Final Word Table)

- Each attention head and feed-forward (MLP) block reads and **adds** to one running list of numbers per word
- Attention splits into two matrix products: **QK** (which earlier word to read) and **OV** (what vector to copy)
- A 2-point QK match advantage sends **0.8808** (`88.1%`) weight to Mary vs **0.1192** to John
- Freezing the final LayerNorm scale makes direct score accounting sum to the final gap with **0.0** error
- Uncalibrated early readout inflates Layer 9 (**2.6883** vs **0.4226**) because its vector spread is **0.4744×**

**Speaker Notes:**
A transformer does not overwrite earlier work; each layer adds a new vector to one running list of numbers. Attention heads are the only parts that move numbers across word positions, using QK to pick positions and OV to copy values. Freezing the final rescaling factor makes direct score sums exact with 0.0 error. However, direct sums give 0.0 credit to indirect upstream heads like Head 8.6.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 05 — Module 3: Testing Cause Directly With Paired Inner Swaps

**Visual:** Clean / Altered / Swapped Diagram + CS 221M Carry Swap (`17 + 25 → 32`)

- Paired swaps paste inner numbers from a clean input into an altered input while staying in normal ranges
- Exact swapping on Indirect Object Identification recovers **R = 0.2226** for Head **9.9**
- Word position matters: S2→END transfer hits **R = 1.0**, while swapping Head 0.1 at END gives **0.0**
- Fast linear slope approximation (AtP) misses sharp softmax jumps by **0.8534** error (**R = 0.1466**)
- Swapping carry=0 into `17 + 25` outputs **32**; aligned rotated subspace hits **1.0** vs **0.3333** misaligned

**Speaker Notes:**
Zeroing out inner numbers pushes a network outside its normal operating range. Pasting numbers from a real paired input avoids that distortion. In Lab 03, exact swapping reproduces Head 9.9's 0.2226 recovery and tracks the signal moving from S2 to END. Fast linear slope estimates fail across sharp softmax curves with 0.8534 error. Causal abstraction swaps rotated subspaces to verify exact algorithmic variables like the carry bit in 17 + 25.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 06 — Module 4: When Backup Parts Hide the Cause (Self-Repair & Circuit Tests)

**Visual:** Bar Chart — Head `9.6` Direct Swing (`+2.40`) vs Total Swap (`-0.0299`) vs Frozen-Path Swap (`+0.305`)

- Head **9.6** adds **+2.40** directly to the raw score, yet total swapping gives **R = -0.0299**
- Downstream backup heads and LayerNorm rescaling increase output to offset the removed head
- Freezing downstream paths (path patching) exposes Head 9.6's true causal share (**R = +0.305**)
- Dropping backup Head B still passes Faithfulness (**1.0**) but fails Completeness by **3.40** score points
- Repeating both names cuts the score margin by **65.59%**, proving the circuit relies on a repetition rule

**Speaker Notes:**
Removing one part at a time fails whenever backup parts compensate. In Lab 04, Head 9.6 pushes the right answer by +2.40, yet total swapping drops to -0.0299 because downstream heads self-repair. Freezing downstream paths reveals its true +0.305 share. Therefore, a verified circuit requires three tests: Faithfulness (the subset works alone), Completeness (subset removals match the full model, catching backups), and Minimality (no dead parts).

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 07 — Module 5: Packing 3 Signals Into 2 Coordinates at 120° & Sparse Dictionaries

**Visual:** 3-Vectors-in-2D (`120°`) Geometry + ReLU Cutoff Filtering

- Fixed layer width forces networks to pack rarely co-occurring signals at angles wider than 90°
- Three vectors at **120°** in 2D have **-0.5** dot-product bleed, which ReLU (`max(0, x)`) clips to **0.0** error
- Collision appears immediately when two signals fire together (**0.3333** mean error; 60° reads **1.50**)
- Sparse Autoencoders (SAEs) recover **1.0** active support yet leave leftover error (**0.51%** to **2.16%**)
- Routed Mixture-of-Experts neurons are naturally sparse: zeroing the weakest **92%** adds only **2.9%** loss

**Speaker Notes:**
A 768-number layer tracks far more than 768 concepts by packing sparse directions at wide angles. In Lab 05, three 120-degree vectors in 2D produce -0.5 bleed, which ReLU clips to 0.0 when one signal fires. When two fire together, error jumps to 0.3333. Sparse Autoencoders unpack crowded directions with 1.0 support recovery, yet always leave measurable reconstruction error that quadruples from 0.51% to 2.16% on collisions.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 08 — Module 6: Tracing Multi-Step Chains With Transcoders & Feature Graphs

**Visual:** Two-Step Feature Graph (`Dallas → Texas → Austin`) + Faithfulness Under Leftover Error (`0.9479` vs `0.5322`)

- Single-layer sparse dictionaries inspect one layer; they cannot trace across nonlinear feed-forward blocks
- Transcoders replace feed-forward blocks with sparse input-to-output feature maps with readable edge weights
- Two-step graph traces `Dallas → Texas` (**+1.10**) → `Austin` (**2.52** predicted vs **2.508** actual causal drop)
- Graph faithfulness stays high (**0.9479**) when leftover reconstruction error stays small
- When an unmodeled residual bypass grows, faithfulness drops to **0.5322** (**0.4888** causal drop share)

**Speaker Notes:**
Transcoders replace nonlinear feed-forward blocks with sparse linear feature-to-feature weights. Freezing attention weights on one input produces a multi-step feature graph, such as Dallas driving Texas (+1.10) which drives Austin. In Lab 06, the graph matches causal removal (0.9479 faithfulness) when leftover error is small. When an unmodeled bypass grows, faithfulness collapses to 0.5322—meaning nearly half the causal effect is missing.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 09 — Module 7: Vector Steering, Linear Erasure Leakage & Reliance Shaping

**Visual:** Off-Target Drift Chart (`0.30` Mild Steering vs `2.85` 10× Clamping) + LEACE Linear (`50%`) vs Nonlinear (`100%`)

- Adding a fixed direction vector to a layer shifts outputs at run time without changing weights
- Forcing a feature to **10×** max causes **2.85** off-target drift—**9.5×** worse than mild steering (**0.30**)
- Linear Concept Erasure (LEACE) drops linear readouts to **50.0%** (chance), yet nonlinear readouts stay **100.0%**
- Mechanistic shaping adds an internal penalty (`L_task + λ L_mech`) during training
- Reliance shaping cuts output dependence (**4.0 → 0.0**) while keeping harmless concept expression (**3.0**)

**Speaker Notes:**
Run-time steering and feature clamping trade control strength for off-target damage. In Lab 07, 10x clamping creates 9.5x more collateral drift than mild steering. Linear erasure (LEACE) blinds every linear classifier to 50.0% chance, yet a nonlinear readout still extracts the concept at 100.0%. Training-time reliance shaping targets output gradients directly, dropping reliance from 4.0 to 0.0 while keeping expression at 3.0.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 10 — Module 8: Presence vs. Use & 92.44° Monitor Rotation Under Training Pressure

**Visual:** 2D Vector Rotation Diagram (`92.44°` Turn Into Blind Spot) + Accuracy Recovery

- Worked Example E: identical concept expression (**3.0**) hides opposite causal use (**4.0** vs **0.0** reliance)
- Putting a frozen linear monitor inside the training loss triggers Goodhart evasion
- Over 150 steps, gradient descent turns the concept **92.44°** so the fixed monitor multiplies it to zero
- Frozen monitor accuracy drops from **98.5%** to **47.5%** (near chance), looking clean while failing
- A freshly refitted monitor immediately recovers **98.5%**—proving the hidden concept never left

**Speaker Notes:**
This is the sharpest safety limit in the curriculum. First, a concept being present does not mean the output relies on it. Second, if you penalize a frozen linear monitor during training, gradient descent rotates the concept 92.44 degrees so the fixed detector multiplies it to zero. In Lab 08, frozen accuracy falls from 98.5% to 47.5%, while a refitted probe immediately reads 98.5%. Always isolate and refit safety monitors.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 11 — Module 9: How Circuits Form During Training — Induction, Modular Addition & SLT

**Visual:** Delayed Generalization Curve (`test_acc: 5.28% → 100%`, `restricted_loss: 3.038 → 0.055`, `mem_norm: 17.98 → 0.08`)

- Two-layer induction heads and modular addition both show abrupt test-accuracy jumps during training
- A 3-frequency Fourier sine/cosine circuit solves **100.0%** of all **529** pairs (`mod 23`, margin **1.6894**)
- Train accuracy hits **100.0%** at step 10 while test accuracy stalls at **5.28%** through step 40 (**9.43%**)
- Internal restricted Fourier loss drops steadily first (**3.0382 → 0.1798**) while test accuracy looks flat
- Weight decay shrinks memorization weight norm (**17.983 → 0.077**), snapping test accuracy to **100.0%**
- Singular Learning Theory (SLT) models this as complexity collapse (`p²/2 → p/2`)

**Speaker Notes:**
Watching only test accuracy during modular-addition training makes the network look stuck in memorization until a sudden jump to 100%. In Lab 09, train accuracy reaches 100% by step 10 while test accuracy stays near 5.28%. Internally, restricted Fourier loss is already falling from 3.0382 to 0.1798. Once weight decay prunes the bulky memorization weights from 17.983 to 0.077, the compact generalizing circuit takes over.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 12 — Module 10: Comparing Checkpoints, Fact Edits & Verbatim Memorization

**Visual:** Crosscoder Base/Chat/Shared Norm Ratios (`0.50` / `0.999` / `0.0017`) + ROME Multi-Step Mismatch

- Sparse Crosscoders train one shared dictionary on Base and Chat layer numbers to diff post-training
- Decoder weight ratios split shared (**0.500**), chat-only (**0.999**), and base-only (**0.0017**) features
- Rank-One Model Editing (ROME) flips the exact city prompt to Seattle (**cos = 1.0**)
- Multi-step country query stays stuck on France (**cos = 1.0**, USA **-0.7071**)—local edits do not propagate
- Verbatim memorization drops **1.00 → 0.15** on paraphrase; shallow unlearning hides rather than erases

**Speaker Notes:**
Sparse Crosscoders compare Base and Chat checkpoints directly in one shared dictionary, separating shared features (0.500) from chat-only (0.999) and base-only (0.0017) additions. Meanwhile, single-site ROME fact edits flip the exact city prompt to Seattle (cosine 1.0) while leaving the multi-step country query stuck on France (cosine 1.0). Because overlapping training data distributes facts across weights, always audit multi-step consequences and paraphrases.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 13 — Module 11: Contextual Decoding & 2D Circular Feature Geometry

**Visual:** 12-Month 2D Circle (`2D: 99.17%` vs `1D: 22.5%`) + Patchscopes (`100%`) vs Rotated Readout (`46.67%`)

- Raw Logit Lens drops to **46.67%** on rotated middle layers and outputs single vocabulary tokens only
- Patchscopes pastes a middle-layer vector into an inspection prompt, recovering **100.0%** (null control **30.83%**)
- Text decoders (Activation Oracles, LatentQA) answer open-ended queries but can guess from prompt priors
- Periodic concepts (months, days) sit on **2D circles**, not 1D straight lines
- Projecting a circle onto 1 line maps opposite months onto the same coordinate (**22.5%** vs **99.17%** in 2D)

**Speaker Notes:**
Middle layers store numbers in rotated coordinate frames, so raw Logit Lens drops to 46.67% in Lab 11. Patchscopes pastes the middle vector into a fresh prompt so the model's own later layers rotate and decode it—recovering 100.0% against a 30.83% random-vector control. On geometry, 12 months form a 2D circle: a 1D line merges opposite months onto the same coordinate (22.5%), while a 2D plane reaches 99.17%.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 14 — Module 12: Weight-Space Splitting (SPD/tPD) & The MIB Benchmark Verdict

**Visual:** MIB Track 2 Bar Chart (`DAS 1.000` vs `Raw Neurons 0.635` vs `SAE 0.565`) + tPD Weight Splitting Metrics

- SAEs split layer numbers (stored state), not weight matrices (the operations transforming state)
- Stochastic Parameter Decomposition (SPD) splits weight matrix `W` into exact rank-1 parts (**0.0** error)
- Targeted Parameter Decomposition (tPD) isolates a target submodel in **~7%** full-PD compute (Vigouroux 2026)
- Exact single-component weight removal zeroes memorized output (**2.0 → 0.0**) with **0.0** target drift
- On MIB Track 2 causal swaps, supervised DAS hits **1.000** while unsupervised SAEs (**0.565**) trail raw neurons (**0.635**)

**Speaker Notes:**
Module 12 delivers the 2025–2026 benchmark verdict. On MIB Track 2 causal variable swaps, supervised DAS recovers the exact 30-degree subspace at 1.000 accuracy, while unsupervised SAE features (0.565) fail to beat raw neurons (0.635). Meanwhile, weight-space decomposition (SPD and tPD) splits weight matrices directly into rank-1 components with 0.0 reconstruction error, ~7% targeted compute, and zero-drift removal of memorized components in Lab 12.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 15 — Four Active Research Areas (2025–2026 Frontier)

**Visual:** `![Four 2025–2026 Frontier Research Areas](../site/assets/mech_interp_sota_frontier_25d.png)`

- **Area 1 — Training Dynamics (M9):** Induction transitions, modular Fourier circuits, SLT complexity collapse, early progress checks.
- **Area 2 — Checkpoint Diffing & Unlearning (M10):** Base-vs-Chat crosscoders, multi-step edit failures, verbatim memorization audits.
- **Area 3 — Contextual Decoding & 2D Geometry (M11):** Patchscopes, Activation Oracles, 2D circular features, browser PatchLens.
- **Area 4 — Weight Splitting & Causal Benchmarks (M12):** SPD/tPD rank-1 weight decomposition, MIB Track 1/2, SAEBench, variance bars.

**Speaker Notes:**
Across our 48 verified research topics, 2025–2026 work clusters into four active areas. First, tracking how circuits build during training. Second, comparing Base and Chat checkpoints and auditing unlearning. Third, decoding rotated middle layers into text and reading 2D circular geometry. Fourth, decomposing weight matrices directly and grading every method on strict causal benchmarks with variance bars.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 16 — The 6 Fundamental Limits Governing All 48 Topics

**Visual:** 6-Limit Root-Cause Grid Mapping Every Failure Mode to Its Exact Constraint

1. **Information (M1, M3, M11):** Passive readouts and 1D projections lose causal direction and circular angles.
2. **Waiting or Movement (M2, M6):** Signals move via QK/OV routing; unmodeled bypasses break feature graphs.
3. **Feedback or Delay (M4, M9):** Backup self-repair hides single removals; training delays hide growing circuits.
4. **Sample Support (M10):** Overlapping finite training data mixes facts across weights and breaks local edits.
5. **Boundary Constraint (M5, M6):** Fixed layer width forces 120° packing, collision error, and leftover SAE error.
6. **Incentive or Proxy Gap (M7, M8, M12):** Optimizing frozen monitors causes 92.44° rotation and proxy evasion.

**Speaker Notes:**
Every hard failure across all 48 topics bottoms out in six fundamental limits. Missing information prevents passive readouts from proving cause. Signal movement governs attention routing. Feedback and delay drive backup compensation and delayed generalization. Finite sample support creates brittle memorization. Fixed layer width forces direction packing. And proxy gaps guarantee that optimizing a frozen monitor triggers rotation rather than removal.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 17 — Reproducible Zero-GPU Checks & Open Tooling Stack

**Visual:** 3-Column Reproducible Verification Architecture

- **12 Deterministic Zero-GPU Scripts:** Self-contained Python checks (`labs/lab01`–`lab12`) run via `python3 labs/run_all_labs.py`
- **Open-Source Research Stack:** `TransformerLens` (swaps/caching), `SAELens` (sparse dictionaries), `nnsight` (remote models), `circuit-tracer`
- **Plain-Language Study Kit:** 12 validated 5-Rung Why-Ladder + 3-Layer MML packets (`mml/`), 60 SHA-256 pinned papers
- **Audio & Practice Companions:** 36 audio study prep files + interactive Active Learning Workbench (`learn.html`)

**Speaker Notes:**
Every mechanism in this talk runs deterministically on a standard laptop with zero GPUs. Our 12 Python scripts reproduce shortcut collapse, frozen-LayerNorm score sums, backup self-repair, 120-degree packing, feature-graph bypass error, 92.44-degree monitor rotation, modular addition, crosscoder diffing, 2D circles, and rank-1 weight splitting. On large open models, the same steps transfer to TransformerLens, SAELens, nnsight, and circuit-tracer.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 18 — Five Practical Habits & Open Problems (Dark Closing)

**Type:** Dark Closing Slide (`#3a2e26` espresso)

**5 Practical Habits:**
1. Never trust passive readouts alone; run controlled swaps before claiming an inner rule.
2. Never trust single-part removals; freeze downstream paths and test circuit completeness.
3. Measure leftover reconstruction error in sparse dictionaries and feature graphs; never assume zero bypass.
4. Separate concept presence from output reliance, and always refit safety monitors after training.
5. Watch weight-space splitting (SPD/tPD) and variance-aware causal benchmarks (MIB) as the 2026 standard.

**Open Problems & Draft Boundary:**
- Automated causal checks at 70B+ scale, rotation-proof safety monitors, and multi-dimensional dictionaries remain open.
- **Status:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers` (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`).
- **Explore Further:** [Course Portal (`index.html`)](../site/index.html) · [Whitepaper (`whitepaper.html`)](../site/whitepaper.html) · [Active Learning (`learn.html`)](../site/learn.html)

**Speaker Notes:**
Take five habits from this talk: test cause with controlled swaps, freeze downstream paths to catch backups, measure leftover reconstruction error, isolate and refit safety monitors, and track weight-space decomposition plus causal benchmarks. All 12 Zero-GPU scripts, the full whitepaper, and the interactive practice bench are linked here. Thank you.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`
