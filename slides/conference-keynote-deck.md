# Reading the Inner Numbers of Language Models — 18-Slide Conference Keynote Deck

> **Draft Status:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers` (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`).
> **Companion Web Deck:** [site/deck.html](../site/deck.html) · [Course Portal](../site/index.html) · [Whitepaper](../site/whitepaper.html) · [Active Learning](../site/learn.html)

---

## Slide 01 — Reading the Inner Numbers of Language Models (Dark Hero)

**Type:** Dark Title Slide (`#3a2e26` espresso)
**Subtitle:** A Plain-English, First-Principles Guide From Outer Answers to Inner Weights and Causal Proof

- **Zero Assumed Background:** Starts with how a language model computes an answer in 5 plain steps
- **12 Core Modules & 48 Topics:** Mapped to 6 fundamental physical and mathematical limits
- **12 Zero-GPU Python Checks:** Reproducing every core calculation deterministically on a laptop
- **60 SHA-256 Pinned Papers:** Grounding every published number in verified local files

**Speaker Notes:**
Welcome. You do not need prior machine-learning training for this talk. We start with the five arithmetic steps a language model runs to predict the next word. Then we climb from right answers for wrong reasons all the way to 2026 direct weight splitting and causal swap benchmarks. Every number comes from a pinned paper or our 12 deterministic Zero-GPU Python checks.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 02 — Foundation: How a Language Model Computes an Answer (In 5 Plain Steps)

**Visual:** 5-Step Sequential Arithmetic Pipeline (`Word Lookup` → `Attention Read/Copy` → `Per-Word Block` → `Re-Scaling` → `Final Word Table`) + `![End-to-End 2.5D Overview](../site/assets/mech_interp_big_picture_25d.png)`

**5 Plain Arithmetic Steps:**
1. **Words become number lists:** Each word is looked up in a table as a fixed list of numbers (`768` numbers in `GPT-2 Small`).
2. **Attention copies from earlier words:** Each head scores **which earlier word to read**, then computes **what numbers to copy** and adds them.
3. **Per-word blocks transform each list:** A per-word calculation block multiplies the list by stored weights, zeroes negative values, and adds the result.
4. **Re-scaling keeps spreads steady:** A re-scaling step divides each list by its spread so numbers stay balanced across layers.
5. **Final word table scores every next word:** One row per vocabulary word outputs a **raw score**, then converts raw scores into probabilities (`0%–100%`).

**Speaker Notes:**
Every language model repeats five simple arithmetic steps. First, each word becomes a list of numbers. Second, attention units decide which earlier word to read and what numbers to copy into the current list. Third, per-word calculation blocks multiply by stored weights and zero out negatives. Fourth, re-scaling keeps number sizes steady. Fifth, a final word table scores every next word. Every interpretability tool inspects or swaps these exact numbers.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 03 — Module 1: Why Right Answers Come From Wrong Reasons

**Visual:** 5-Step Evidence Ladder (`Outer Behavior` → `Input Highlights` → `Inner Readouts` → `Sparse Features` → `Causal Swaps`) + Hospital Shortcut Collapse Chart

- Shortcut model scores **94.75%** at its home hospital but drops to **15.75%** at a new hospital
- Passive inner readout still detects lung pixels at **100.0%** accuracy yet misses the shortcut
- Direct causal edit flips outputs **0.0%** on lung changes versus **100.0%** on hospital-tag edits
- Raw score gaps (right word minus wrong word) stay linear; probabilities flatten (**+0.3808** vs **+0.0058**)
- Name-picking test gap of **3.0** equals **95.26%** probability; clean-vs-altered full gap is **7.87**

**Speaker Notes:**
High test accuracy shows agreement on familiar data, not the inner rule. In Lab 01, a tag-reading model scores 94.75% at home, then drops to 15.75% at a new hospital. A passive inner readout still detects lung pixels at 100.0% inside that shortcut model. Only editing the lung versus the tag reveals which cue the weights actually multiply. Measuring raw score gaps avoids probability flattening near 0% and 100%.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 04 — Module 2: Running Number Lists, Attention Routing & Direct Score Sums

**Visual:** Additive Layer Pipeline (`Start List` + `Attention Read/Copy` + `Per-Word Block` → `Final List` → `Final Word Table`) + Frozen Re-Scaling Chart

- Each layer reads one running list of numbers per word and **adds** its update without erasing earlier values
- Attention heads split into two multiplications: **which earlier word to read** and **what numbers to copy**
- A 2-point match advantage sends **88.1%** (`0.8808`) weight to Mary versus **11.9%** (`0.1192`) to John
- Freezing the final re-scaling factor makes direct score sums match the final gap with **0.0** error
- Uncalibrated early word readout inflates Layer 9 (**2.6883** vs **0.4226**) because its spread is **0.4744×**

**Speaker Notes:**
A language model does not overwrite earlier work; each layer adds a new vector to one running list of numbers. Attention heads are the only parts that move numbers across words, first picking which word to read and then copying values. Freezing the final re-scaling factor makes direct score sums exact with 0.0 error. However, direct sums give 0.0 credit to indirect upstream heads like Head 8.6.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 05 — Module 3: Testing Cause Directly With Paired Inner Swaps

**Visual:** Clean / Altered / Swapped Flow + Two-Digit Carry Swap (`17 + 25 → 32`) & Straight-Line Error Chart

- Paired inner swaps paste numbers from a clean sentence into an altered sentence inside normal ranges
- On the name-picking test, exact swapping recovers **22.26%** (`0.2226`) of the answer for Head **9.9**
- Word position matters: repeated name to last word hits **100%**, while swapping Head 0.1 at the last word gives **0.0%**
- Fast straight-line slope guesses miss sharp probability jumps by **85.34%** error (predicting only **14.66%**)
- Swapping carry=0 into `17 + 25` outputs **32**; aligned rotated swap hits **100.0%** vs **33.33%** misaligned

**Speaker Notes:**
Zeroing out inner numbers pushes a model outside normal ranges. Pasting numbers from a real paired sentence avoids that distortion. In Lab 03, exact swapping reproduces Head 9.9's 22.26% recovery and tracks the signal moving from the repeated name to the last word. Fast straight-line slope guesses fail across sharp probability curves with 85.34% error. Rotated-direction swaps verify exact variables like the carry bit in 17 + 25.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 06 — Module 4: When Backup Parts Hide the Cause (Self-Repair & Circuit Tests)

**Visual:** Bar Chart — Head `9.6` Direct Swing (`+2.40`) vs Total Swap (`-2.99%`) vs Frozen-Path Swap (`+30.5%`)

- Head **9.6** adds **+2.40** directly to the raw score gap, yet total swapping gives **-2.99%** (`-0.0299`)
- Later backup heads and re-scaling steps increase output to cancel the removed head
- Holding later paths fixed (frozen-path swap) exposes Head 9.6's true causal share (**+30.5%**)
- Dropping backup Head B still passes Faithfulness (**100%**) but fails Completeness by **3.40** score points
- Repeating both names cuts the score margin by **65.59%**, proving the circuit relies on repetition

**Speaker Notes:**
Removing one part at a time fails whenever backup parts compensate. In Lab 04, Head 9.6 pushes the right answer by +2.40, yet total swapping drops to -2.99% because later heads self-repair. Freezing later paths reveals its true +30.5% share. A verified circuit therefore needs three tests: Faithfulness (the subset works alone), Completeness (subset removals match the full model, catching backups), and Minimality (no unused parts).

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 07 — Module 5: Wide-Angle Direction Packing (120°) & Sparse Feature Dictionaries

**Visual:** 3-Directions-in-2D (`120°`) Geometry + Zero-Negative Cutoff & Leftover Error Comparison

- Fixed layer width forces networks to pack rarely co-occurring concepts at angles wider than 90°
- Three directions at **120°** in 2D create **-0.5** overlap bleed, which zero-negative cutoff clips to **0.0** error
- Collision appears immediately when two signals fire together (**0.3333** mean error; 60° reads **1.50**)
- Sparse feature dictionaries recover **100%** active support yet leave leftover error (**0.51%** to **2.16%**)
- Routed expert units are naturally sparse: zeroing the weakest **92%** adds only **2.9%** prediction loss

**Speaker Notes:**
A 768-number layer tracks far more than 768 concepts by packing sparse directions at wide angles. In Lab 05, three 120-degree directions in 2D produce -0.5 bleed, which a zero-negative cutoff clips to 0.0 when one signal fires. When two fire together, error jumps to 0.3333. Sparse feature dictionaries unpack crowded directions with 100% support recovery, yet always leave measurable leftover error that quadruples on collisions.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 08 — Module 6: Tracing Multi-Step Chains With Sparse Feature Maps

**Visual:** Two-Step Feature Graph (`Dallas → Texas → Austin`) + Faithfulness Under Leftover Error (`94.79%` vs `53.22%`)

- Single-layer sparse dictionaries inspect one layer; they cannot trace across per-word calculation blocks
- Sparse input-to-output feature maps replace calculation blocks with readable feature-to-feature weights
- Two-step graph traces `Dallas → Texas` (**+1.10**) → `Austin` (**2.52** predicted vs **2.508** actual causal drop)
- Graph faithfulness stays high (**94.79%**) when unexplained leftover error stays small
- When an unmodeled residual bypass grows, faithfulness drops to **53.22%** (**48.88%** causal drop share)

**Speaker Notes:**
Sparse feature maps replace nonlinear per-word calculation blocks with readable feature-to-feature weights. Freezing attention weights on one sentence produces a multi-step feature graph, such as Dallas driving Texas (+1.10) which drives Austin. In Lab 06, the graph matches causal removal (94.79% faithfulness) when leftover error is small. When an unmodeled bypass grows, faithfulness collapses to 53.22%—meaning nearly half the causal effect is missing.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 09 — Module 7: Vector Steering, Linear Erasure Leakage & Reliance Shaping

**Visual:** Off-Target Drift Chart (`0.30` Mild Steering vs `2.85` 10× Clamping) + Linear (`50%`) vs Nonlinear (`100%`) Readout

- Adding a fixed direction vector to a layer shifts outputs at run time without retraining weights
- Forcing a feature to **10×** normal max causes **2.85** off-target drift—**9.5×** worse than mild steering (**0.30**)
- Linear correlation erasure drops linear readouts to **50.0%** (chance), yet nonlinear readouts stay **100.0%**
- Mechanistic shaping adds an internal penalty (`task_loss + weight * internal_penalty`) during training
- Reliance shaping cuts output dependence (**4.0 → 0.0**) while keeping harmless concept expression (**3.0**)

**Speaker Notes:**
Run-time steering and clamping trade control strength for off-target damage. In Lab 07, 10x clamping creates 9.5x more collateral drift than mild steering. Linear correlation erasure blinds every linear classifier to 50.0% chance, yet a nonlinear readout still extracts the concept at 100.0%. Training-time reliance shaping targets output slopes directly, dropping reliance from 4.0 to 0.0 while keeping expression at 3.0.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 10 — Module 8: Presence vs. Use & 92.44° Monitor Rotation Under Training Pressure

**Visual:** 2D Vector Rotation Diagram (`92.44°` Turn Into Zero-Readout Direction) + Frozen vs Refitted Accuracy Chart + `![92.44-Degree Monitor Rotation 2.5D Plate](../site/assets/mech_interp_probe_rotation_25d.png)`

- Worked Example E: identical concept presence (**3.0**) hides opposite causal reliance (**4.0** vs **0.0**)
- Putting a frozen linear monitor inside the training penalty triggers Goodhart evasion
- Over 150 steps, gradient descent turns the concept **92.44°** so the fixed monitor multiplies it to zero
- Frozen monitor accuracy drops from **98.5%** to **47.5%** (near chance), looking quiet while failing
- A freshly refitted monitor immediately recovers **98.5%**—proving the hidden concept never left

**Speaker Notes:**
This is the sharpest safety limit in the curriculum. First, a concept being present does not mean the output relies on it. Second, if you penalize a frozen linear monitor during training, gradient descent rotates the concept 92.44 degrees so the fixed detector multiplies it to zero. In Lab 08, frozen accuracy falls from 98.5% to 47.5%, while a refitted monitor immediately reads 98.5%. Always isolate and refit safety monitors.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 11 — Module 9: How Circuits Form During Training — Copying Heads, Circle Addition & Basins

**Visual:** Delayed Test-Accuracy Jump Curve (`test_acc: 5.28% → 100%`, `circle_loss: 3.038 → 0.055`, `mem_norm: 17.98 → 0.08`)

- Two-layer copying heads and clock-arithmetic addition both show abrupt test-accuracy jumps during training
- A 3-frequency sine/cosine circle circuit solves **100.0%** of all **529** pairs (`mod 23`, margin **1.6894**)
- Train accuracy hits **100.0%** at step 10 while test accuracy stalls at **5.28%** through step 40 (**9.43%**)
- Internal circle-circuit loss drops steadily first (**3.0382 → 0.1798**) while test accuracy looks flat
- Weight decay shrinks memorization weight size (**17.983 → 0.077**), snapping test accuracy to **100.0%**
- Weight-basin complexity theory explains this as compact solutions outvoting bulky memorization (`p²/2 → p/2`)

**Speaker Notes:**
Watching only test accuracy during modular-addition training makes the model look stuck in memorization until a sudden jump to 100%. In Lab 09, train accuracy reaches 100% by step 10 while test accuracy stays near 5.28%. Internally, circle-circuit loss is already falling from 3.0382 to 0.1798. Once weight decay shrinks the bulky memorization weights from 17.983 to 0.077, the compact generalizing circuit takes over.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 12 — Module 10: Comparing Two Models, Single-Layer Fact Edits & Memorization

**Visual:** Shared Two-Model Dictionary Ratios (`0.50` Shared / `0.999` Chat-Only / `0.0017` Base-Only) + Single-Layer Edit Mismatch

- Shared two-model dictionaries train one sparse basis on Base and Chat layer numbers to diff tuning
- Output weight ratios cleanly separate shared (**0.500**), chat-only (**0.999**), and base-only (**0.0017**) features
- A single-layer weight edit flips the exact city prompt to Seattle (**direction match +1.0**)
- The entailed country question stays stuck on France (**+1.0**, USA **-0.7071**)—local edits do not propagate
- Verbatim memorization drops **1.00 → 0.15** on paraphrase; shallow unlearning hides rather than erases

**Speaker Notes:**
Shared two-model dictionaries compare Base and Chat checkpoints directly in one basis, separating shared features (0.500) from chat-only (0.999) and base-only (0.0017) additions. Meanwhile, single-layer fact edits flip the exact city prompt to Seattle (+1.0) while leaving the two-step country query stuck on France (+1.0). Because overlapping training data spreads facts across weights, always audit multi-step consequences and paraphrases.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 13 — Module 11: Model-Assisted Context Decoding & 2D Circular Geometry

**Visual:** 12-Month 2D Circle (`2D Plane: 99.17%` vs `1D Line: 22.5%`) + Context Decoding (`100%`) vs Raw Readout (`46.67%`)

- Raw early word-table readout drops to **46.67%** on rotated middle layers and outputs single words only
- Context decoding pastes a middle-layer list into an inspection prompt, recovering **100.0%** (control **30.83%**)
- Open-ended text decoders answer plain questions but can guess from prompt priors without swap checks
- Periodic concepts (months, days) sit on **2D circles**, not 1D straight lines
- Projecting a circle onto 1 line maps opposite months onto the same spot (**22.5%** vs **99.17%** in 2D)

**Speaker Notes:**
Middle layers store numbers in rotated coordinate frames, so raw early word-table readout drops to 46.67% in Lab 11. Model-assisted context decoding pastes the middle-layer list into a fresh prompt so the model's own later layers rotate and decode it—recovering 100.0% against a 30.83% random-vector control. On geometry, 12 months form a 2D circle: a 1D line merges opposite months onto the same coordinate (22.5%), while a 2D plane reaches 99.17%.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 14 — Module 12: Direct Weight Splitting & The Causal Swap Benchmark Verdict

**Visual:** Held-Out Causal Swap Benchmark Chart (`Rotated Swaps 100.0%` vs `Raw Units 63.5%` vs `Sparse Dictionaries 56.5%`) + Weight Splitting Metrics

- Sparse dictionaries split layer numbers (stored state), not weight tables (the operations transforming state)
- Stochastic weight splitting breaks each weight table into exact rank-one pieces (**0.0** reconstruction error)
- Targeted weight splitting extracts a task submodel in **~7%** full-splitting compute cost (Vigouroux 2026)
- Zeroing one memorized weight piece eliminates memorized output (**2.0 → 0.0**) with **0.0** target drift
- On held-out causal swaps, supervised rotated swaps hit **100.0%** while unsupervised dictionaries (**56.5%**) trail raw units (**63.5%**)

**Speaker Notes:**
Module 12 delivers the 2025–2026 benchmark verdict. On held-out causal variable swaps, supervised rotated-direction swaps recover the exact 30-degree plane at 100.0% match rate, while unsupervised sparse dictionaries (56.5%) fail to beat raw units (63.5%). Meanwhile, direct weight splitting breaks weight tables into rank-one pieces with 0.0 reconstruction error, ~7% targeted compute, and zero-drift removal of memorized pieces in Lab 12.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 15 — Four Active Research Areas (2025–2026 Frontier)

**Visual:** `![Four 2025–2026 Frontier Research Areas](../site/assets/mech_interp_sota_frontier_25d.png)`

- **Area 1 — Training Dynamics (M9):** Two-layer copying jumps, circle addition, weight-basin complexity collapse, early checks.
- **Area 2 — Checkpoint Diffing & Unlearning (M10):** Base-vs-Chat dictionaries, multi-step edit failures, memorization audits.
- **Area 3 — Context Decoding & 2D Geometry (M11):** Context decoding, text decoders, 2D circular features, browser inspection.
- **Area 4 — Direct Weight Splitting & Benchmarks (M12):** Rank-one weight splitting, held-out causal swaps, cross-input variance bars.

**Speaker Notes:**
Across our 48 verified research topics, 2025–2026 work clusters into four active areas. First, tracking how circuits build during training. Second, comparing Base and Chat checkpoints and auditing unlearning. Third, decoding rotated middle layers into text and reading 2D circular geometry. Fourth, splitting weight tables directly and grading every method on strict causal swap benchmarks with variance bars.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 16 — The 6 Fundamental Limits Governing All 48 Topics

**Visual:** 6-Limit Root-Cause Grid With Crisp Icons Mapping Every Failure Mode to Its Exact Constraint

1. **Information (M1, M3, M11):** Passive readouts and 1D projections lose causal direction and circular angles.
2. **Waiting or Movement (M2, M6):** Signals move via attention routing; unmodeled bypasses break feature graphs.
3. **Feedback or Delay (M4, M9):** Backup self-repair hides single removals; training delays hide growing circuits.
4. **Sample Support (M10):** Overlapping finite training data spreads facts across weights and breaks local edits.
5. **Boundary Constraint (M5, M6):** Fixed layer width forces 120° packing, collision error, and leftover dictionary error.
6. **Incentive or Proxy Gap (M7, M8, M12):** Optimizing frozen monitors causes 92.44° rotation and proxy evasion.

**Speaker Notes:**
Every hard failure across all 48 topics bottoms out in six fundamental limits. Missing information prevents passive readouts from proving cause. Signal movement governs attention routing. Feedback and delay drive backup compensation and delayed generalization. Finite sample support creates brittle memorization. Fixed layer width forces direction packing. And proxy gaps guarantee that optimizing a frozen monitor triggers rotation rather than removal.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 17 — Reproducible Zero-GPU Checks & Open Tooling Stack

**Visual:** 3-Column Reproducible Verification Architecture

- **12 Deterministic Zero-GPU Scripts:** Self-contained Python checks (`labs/lab01`–`lab12`) run via `python3 labs/run_all_labs.py`
- **Open-Source Research Stack:** `TransformerLens` (swaps/caching), `SAELens` (sparse dictionaries), `nnsight` (remote runs), `circuit-tracer`
- **Plain-Language Study Kit:** 12 validated 5-Rung Why-Ladder + 3-Layer plain-language packets (`mml/`), 60 SHA-256 pinned papers
- **Audio & Practice Companions:** 36 audio study prep files + interactive Active Learning Workbench (`learn.html`)

**Speaker Notes:**
Every mechanism in this talk runs deterministically on a standard laptop with zero GPUs. Our 12 Python scripts reproduce shortcut collapse, frozen re-scaling score sums, backup self-repair, 120-degree packing, feature-graph bypass error, 92.44-degree monitor rotation, circle addition, two-model diffing, 2D circles, and rank-one weight splitting. On large open models, the same steps transfer to TransformerLens, SAELens, nnsight, and circuit-tracer.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`

---

## Slide 18 — Five Practical Habits & Open Problems (Dark Closing)

**Type:** Dark Closing Slide (`#3a2e26` espresso)

**5 Practical Habits:**
1. Never trust passive readouts alone; run controlled inner swaps before claiming an inner rule.
2. Never trust single-part removals; freeze later paths and test circuit completeness.
3. Measure unexplained leftover error in sparse dictionaries and feature graphs; never assume zero bypass.
4. Separate concept presence from output reliance, and always refit safety monitors after training.
5. Watch direct weight splitting and variance-aware causal swap benchmarks as the 2026 standard.

**Open Problems & Draft Boundary:**
- Automated causal checks at 70B+ scale, rotation-proof safety monitors, and multi-dimensional dictionaries remain open.
- **Status:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers` (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`).
- **Explore Further:** [Course Portal (`index.html`)](../site/index.html) · [Whitepaper (`whitepaper.html`)](../site/whitepaper.html) · [Active Learning (`learn.html`)](../site/learn.html)

**Speaker Notes:**
Take five habits from this talk: test cause with controlled swaps, freeze later paths to catch backups, measure leftover reconstruction error, isolate and refit safety monitors, and track direct weight splitting plus causal swap benchmarks. All 12 Zero-GPU scripts, the full whitepaper, and the interactive practice bench are linked here. Thank you.

**Footer:** `Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers`
