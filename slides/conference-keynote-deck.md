---
title: "Opening a Language Model Without Fooling Ourselves"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Opening a Language Model Without Fooling Ourselves

*Companion editions: [Interactive Slide Deck](../site/deck.html) · [Course Portal](../site/index.html) · [Full Whitepaper](../site/whitepaper.html) · [Active Practice](../site/learn.html)*

---

## Every Inner Explanation Is Only as Trustworthy as the Edit Test That Could Prove It Wrong

A plain-English, first-principles guide to how language models compute answers inside—from additive number lists and controlled causal swaps to hidden backups, monitor rotation under training pressure, and direct weight splitting.

- **Right answer, broken reason:** High test accuracy cannot separate a genuine rule from a fragile training shortcut.
- **Presence is not use:** Reading a concept from internal numbers proves correlation, not causal reliance.
- **Backups hide active parts:** Removing one component often looks harmless because downstream circuits compensate.
- **Monitors can be rotated:** Penalizing a frozen linear detector turns the hidden signal out of view instead of erasing it.

**Speaker Notes:**
Welcome. No prior machine-learning background is required for this talk. We start with how a language model predicts the next word using one running list of numbers, then examine why high test accuracy can conceal shortcuts, how controlled inner swaps test causation, why backup components and monitor rotation defeat passive checks, and why direct weight splitting and causal swap benchmarks define current research. Every figure is separated into either a SHA-256 pinned paper measurement or a deterministic local Python check.

---

## Every Next-Word Prediction Comes From One Running List of Numbers That Layers Only Add To

![End-to-end architectural diagram of additive layer updates, activation replacement tests, and sparse feature separation](../site/assets/mech_interp_big_picture_25d.png)

- **Word lookup turns text into number lists:** Each input word is retrieved from a stored table as a fixed list of decimal numbers (`768` numbers per word in `GPT-2 Small`).
- **Attention copies values from earlier words:** Each attention head scores which earlier word to read, computes which numbers to copy, and adds them to the current word's list.
- **Per-word calculation blocks transform each list:** Each block multiplies the word's list by stored weights, sets negative values to zero, and adds the result back.
- **Re-scaling keeps number spreads balanced:** Dividing each list by its spread prevents values from growing too large or shrinking toward zero across layers.
- **A final word table outputs next-word scores:** Multiplying the final list by one row per vocabulary word yields one raw score per word, which is then converted into probabilities from `0%` to `100%`.

**Speaker Notes:**
Every language model predicts the next word by repeating a small loop of literal arithmetic. Each word becomes a fixed list of numbers. Attention heads decide which earlier word to read and copy values into the current list. Per-word blocks multiply by stored weights and zero out negative values. Re-scaling keeps number spreads steady. A final word table produces one raw score per vocabulary word before converting those scores into probabilities. Every interpretability method reads, swaps, or edits these exact number lists and stored weight tables.

---

## A Language Model Can Give the Right Answer for a Completely Broken Reason

- A chest-scan classifier relying on a corner hospital tag scores **94.75%** at its home hospital but collapses to **15.75%** at a new hospital where the tag reverses (`labs/lab01_evidence_hierarchy_and_shortcuts.py`).
- A passive linear readout trained on that shortcut model's inner numbers still detects lung pixels at **100.0%** accuracy because the information is present even though later weights ignore it.
- Direct causal edits separate presence from use: editing lung pixels flips the shortcut model's answer **0.0%** of the time, whereas editing the hospital tag flips it **100.0%** of the time.
- Raw output scores add linearly before probability conversion; adding `+2.0` shifts probability by **+0.3808** near `0` versus **+0.0058** near `5.0`.
- On the two-name completion task, a raw score gap of **3.0** equals **95.26%** probability, and the full gap between clean (`+3.90`) and altered (`-3.97`) prompts is **7.87**.

**Speaker Notes:**
High test accuracy shows agreement on familiar inputs, not the inner rule. In the controlled hospital check, a tag-reading model scores 94.75% at home and drops to 15.75% at a new hospital. A passive inner readout still detects lung pixels at 100.0% inside that shortcut model. Only editing the lung pixels versus the tag reveals which signal the weights actually multiply. Measuring raw score gaps avoids probability flattening near 0% and 100%.

---

## Counting What Writes Directly to the Answer Misses the Upstream Parts That Set It Up

- Every layer reads the same running list of numbers for each word and adds its update vector without erasing earlier values (`final_list = start_list + sum(attention_updates) + sum(per_word_block_updates)`).
- Attention heads are the only components that move numbers across word positions, splitting into two multiplications: which earlier word to read and what numbers to copy.
- A 2-point match advantage directs **88.1%** (`0.8808`) of attention weight to *"Mary"* versus **11.9%** (`0.1192`) to *"John"* (`labs/lab02_residual_stream_and_qk_ov_circuits.py`).
- Freezing the final re-scaling factor makes direct component score sums equal the final raw score gap with **0.0** error, assigning **+0.8435** to Head `9.9`, **-0.7863** to Head `10.7`, and **0.0** to indirect Head `8.6`.
- Uncalibrated early word-table readout inflates Layer 9 (**2.6883** vs **0.4226** final) because Layer 9 has **0.4744×** the final spread.

**Speaker Notes:**
A language model does not overwrite earlier layers; each layer adds a vector to one running number list per word. Attention heads move numbers between word positions by first scoring which earlier word to read and then copying values. Freezing the final re-scaling factor makes direct score sums exact with 0.0 error. However, direct sums assign 0.0 credit to indirect upstream heads such as Head 8.6, which only influence the final output by changing what later heads attend to.

---

## Reading Internal Numbers Only Proves Correlation Until You Edit Them and Watch the Answer Change

- Paired inner swaps copy numbers from a clean sentence into an altered sentence at one layer and word position, keeping values inside normal operating ranges (`labs/lab03_activation_patching_and_causal_abstraction.py`).
- On the two-name completion task, exact swapping recovers **22.26%** (`0.2226`) of the clean-to-altered score gap for Head `9.9`.
- Word position determines causal effect: swapping the repeated name through Layer 5 or the last word at Layer 9 restores **100.0%**, while swapping Head `0.1` at the last word restores **0.0%**.
- Fast straight-line slope approximations fail across sharp probability transitions, predicting **14.66%** restoration and missing exact swapping by **85.34%** error.
- Swapping the carry variable to `0` inside `17 + 25` produces **32**; an aligned rotated-plane swap hits **100.0%** causal match rate across `18` valid pairs versus **33.33%** for a misaligned axis plane.

**Speaker Notes:**
Zeroing inner numbers pushes a network outside its normal operating range. Pasting numbers from a real paired sentence avoids that distortion. Exact swapping reproduces Head 9.9's 22.26% recovery and tracks the signal moving from the repeated name to the last word. Fast linear slope approximations fail across sharp probability curves with 85.34% error. Rotated-plane swaps verify multi-step internal variables such as the carry bit in two-digit addition.

---

## Deleting an Important Part Often Looks Harmless Because Backup Circuits Quietly Compensate

- Head `9.6` contributes **+2.40** directly to the raw score gap in the controlled circuit check, yet total single-site swapping yields **-2.99%** (`-0.0299`) (`labs/lab04_ioi_circuit_self_repair_and_faithfulness.py`).
- Later backup heads and re-scaling steps increase their output to offset the removed head—a compensation effect known as self-repair.
- Holding later paths fixed during a frozen-path swap exposes Head `9.6`'s true causal share of **+30.5%**.
- Omitting backup Head `B` still passes Faithfulness (**100.0%**) when tested alone, yet fails Completeness by **3.40** raw score points; Minimality separates backup Head `B` (**3.40**) from unused Head `D` (**0.0**).
- Repeating both names removes the repetition cue and cuts the raw score margin by **65.59%**.

**Speaker Notes:**
Removing one component at a time fails whenever backup components compensate. Head 9.6 pushes the correct answer by +2.40 directly, yet total swapping drops to -2.99% because later heads offset its removal. Freezing downstream paths reveals its true +30.5% causal share. A verified circuit therefore requires three tests: Faithfulness (the subset reproduces the model alone), Completeness (subset removals match full-model removals, exposing backups), and Minimality (no unused parts remain).

---

## A Single Neuron Rarely Holds One Idea — Models Pack Thousands of Concepts Into Overlapping Directions

- A layer of width `768` can hold at most `768` exact 90-degree directions; to track more concepts, networks pack rarely co-occurring directions at angles wider than 90 degrees (`labs/lab05_linear_representation_superposition_and_saes.py`).
- Three directions spaced at **120°** in 2D produce **-0.5** negative overlap onto inactive directions, which a zero-negative cutoff clips to **0.0** error when only one signal is active.
- Collision appears immediately when two signals fire together: mean readout error rises to **0.3333**, and 60-degree overlap inflates readout to **1.50**.
- Sparse feature dictionaries recover **100.0%** of active support on both 1-active and 2-active inputs, yet leave nonzero unexplained error that quadruples from **0.51%** to **2.16%** on collisions.
- Routed expert units in `Qwen3.6-35B-A3B` are already sparse: zeroing the weakest **92%** per input increases prediction loss by only **2.9%** (Tigges et al., Nov 2026).

**Speaker Notes:**
Fixed layer width forces language models to store more concepts than available coordinates by packing sparse directions at wide angles. Three directions at 120 degrees in 2D produce -0.5 bleed, which a zero-negative cutoff clips to 0.0 when one signal fires. When two signals fire together, error jumps to 0.3333. Sparse feature dictionaries unpack crowded directions with 100% support recovery, yet always leave measurable reconstruction error that quadruples during collisions.

---

## A Clean Feature Diagram Can Still Hide Half the Computation Inside Unmodeled Leftover Error

- Single-layer sparse dictionaries inspect one layer at a time and cannot trace how per-word calculation blocks transform features across layers.
- Sparse input-to-output feature maps replace per-word calculation blocks with readable feature-to-feature edges while holding attention weights fixed on a single prompt (`labs/lab06_transcoders_crosscoders_and_attribution_graphs.py`).
- The two-step graph traces `Dallas → Texas` (**+1.10**) → `Austin`, predicting a **2.52** drop against **2.508** actual causal removal.
- Graph faithfulness remains **94.79%** while unexplained leftover error stays small.
- When an unmodeled residual bypass grows, faithfulness drops to **53.22%** and graph edges account for only **48.88%** of the actual causal drop.

**Speaker Notes:**
Sparse feature maps replace nonlinear per-word blocks with readable feature-to-feature weights. Holding attention weights fixed on one sentence yields a multi-step feature graph, such as Dallas activating Texas (+1.10) which activates Austin. When unexplained leftover error is small, graph faithfulness reaches 94.79%. When an unmodeled bypass grows, faithfulness falls to 53.22%—meaning nearly half of the true causal effect sits outside the diagram.

---

## Erasing a Concept From Every Linear Readout Still Leaves It Readable Through Curved Patterns

- Adding a fixed direction vector to a layer (`new_list = layer_list + strength * direction`) shifts outputs at run time without retraining weights (`labs/lab07_steering_concept_erasure_and_mechanistic_shaping.py`).
- Forcing a feature to **10×** its normal maximum produces **2.85** off-target drift—**9.5×** larger than mild steering (**0.30**).
- Exact linear correlation erasure reduces every linear classifier from **100.0%** to **50.0%** chance, yet a nonlinear readout still extracts the concept at **100.0%** accuracy.
- Training-time mechanistic shaping adds an internal penalty (`task_loss + weight * internal_penalty`) directly to the training objective.
- Penalizing output reliance reduces output dependence from **4.0** to **0.0** while leaving harmless concept expression intact at **3.0**.

**Speaker Notes:**
Runtime steering trades control strength against off-target drift: 10x clamping creates 9.5x more off-target drift than mild steering. Linear correlation erasure drops every linear classifier to 50.0% chance, yet a nonlinear readout still extracts the concept at 100.0%. Training-time reliance shaping targets output slopes directly, driving dependence from 4.0 to 0.0 while keeping concept expression at 3.0.

---

## Training Against a Frozen Safety Monitor Rotates the Hidden Signal Out of View Instead of Removing It

![Architectural diagram of concept direction rotation away from a frozen linear monitor](../site/assets/mech_interp_probe_rotation_25d.png)

- Identical concept expression (**3.0**) can coexist with opposite causal reliance (**4.0** versus **0.0**), confirming that presence does not prove use (`labs/lab08_probe_monitors_reliance_and_safety_limits.py`).
- Placing a frozen linear monitor inside the training penalty lets gradient descent satisfy the penalty without removing the underlying concept.
- Over **150** training steps, gradient updates rotate the concept direction by **92.44°** until the fixed monitor multiplies it to zero.
- Frozen monitor accuracy drops from **98.5%** to **47.5%** (near chance), appearing silent while the underlying signal remains active.
- A freshly refitted monitor immediately recovers **98.5%** accuracy, proving the hidden concept never left.

**Speaker Notes:**
This is the sharpest safety boundary in the field. First, a concept being present does not prove the output relies on it. Second, placing a frozen linear monitor inside a training penalty causes gradient descent to rotate the concept by 92.44 degrees so the fixed detector multiplies it to zero. Frozen accuracy drops from 98.5% to 47.5%, while a freshly refitted monitor immediately reads 98.5%. Safety monitors must stay outside training penalties and be refitted after training.

---

## A Model Can Quietly Build a General Rule Long Before Its Test Accuracy Moves

- Two-layer copying heads and modular addition (`a + b mod p`) both exhibit abrupt jumps in test accuracy after long flat plateaus (`labs/lab09_induction_heads_grokking_and_learning_dynamics.py`).
- A 3-frequency sine-and-cosine circle circuit solves **100.0%** of all **529** pairs for `mod 23` with a mean raw score margin of **1.6894**.
- Training accuracy reaches **100.0%** by Step 10 while test accuracy remains at **5.28%** and stays at **9.43%** through Step 40.
- Internal circle-circuit loss drops steadily first (**3.0382 → 2.0004 → 0.1798**) while outer test accuracy still appears stalled.
- Weight decay shrinks memorization weight size from **17.983** to **0.077**, allowing the compact circuit (`basin_complexity ≈ p/2` vs `p²/2`) to reach **100.0%** test accuracy by Step 120.

**Speaker Notes:**
Watching only test accuracy during modular-addition training makes the model look stuck in memorization until a sudden jump to 100%. Training accuracy hits 100% by step 10 while test accuracy sits near 5.28%. Internally, circle-circuit loss is already falling steadily from 3.0382 to 0.1798. Once weight decay shrinks the bulky memorization weights from 17.983 to 0.077, the compact generalizing circuit takes over.

---

## Editing One Fact in One Layer Leaves Every Downstream Consequence Stuck on the Old World

- A shared two-model dictionary trains one sparse basis jointly on Base and Chat layer numbers to compare checkpoints directly (`labs/lab10_model_diffing_memorization_and_unlearning.py`).
- Output weight ratios cleanly separate shared features (**0.5000**, **0.5003**), chat-only additions (**0.9990**), and base-only features (**0.0017**).
- A single-layer weight edit changing *"The Eiffel Tower is in..."* to Seattle updates the exact city prompt (**+1.0** direction match).
- The entailed two-step country question stays stuck on France (**+1.0**, USA **-0.7071**) because overlapping training data distributes facts across weights.
- Verbatim memorization drops from **1.00** to **0.15** under paraphrase, showing why shallow unlearning hides rather than erases stored facts.

**Speaker Notes:**
Shared two-model dictionaries compare Base and Chat checkpoints inside one aligned basis, separating shared features (0.500) from chat-only (0.999) and base-only (0.0017) features. By contrast, single-layer fact edits update the exact city prompt to Seattle (+1.0) while leaving the two-step country query stuck on France (+1.0). Because finite overlapping training data spreads facts across many weights, audits must always test entailed queries and paraphrases.

---

## Middle Layers Speak in Rotated Coordinates — and Cyclic Ideas Live on Circles, Not Lines

- Middle layers store numbers in rotated coordinate frames relative to the final word table, causing raw early word-table readout to drop to **46.67%** accuracy (`labs/lab11_hidden_state_decoding_and_feature_geometry.py`).
- Model-assisted context decoding pastes a middle-layer number list into a fresh prompt so later layers rotate and decode it, recovering **100.0%** accuracy versus **30.83%** on a random-vector control.
- Open-ended text decoders answer plain questions about inner states, but can guess from prompt priors unless verified with causal swaps.
- Periodic concepts such as twelve months and seven days sit on **two-dimensional circles** rather than one-dimensional straight lines.
- Projecting a circle onto one line maps opposite months onto the same coordinate (**22.5%** 1D accuracy versus **99.17%** in 2D).

**Speaker Notes:**
Middle layers store values in rotated coordinate frames, so raw early word-table readout falls to 46.67%. Model-assisted context decoding pastes the middle-layer list into a fresh prompt so the model's own later layers rotate and decode it—recovering 100.0% against a 30.83% random-vector control. On geometry, twelve months form a 2D circle: a 1D line merges opposite months onto the same coordinate (22.5%), whereas a 2D plane reaches 99.17%.

---

## Inspecting Stored Weights Directly Avoids the Reconstruction Blind Spots of Activation Dictionaries

- Sparse dictionaries split layer numbers (stored state) rather than stored weight tables (the operations transforming state).
- Stochastic weight splitting breaks each weight table into exact rank-one pieces with **0.0** reconstruction error (`labs/lab12_weight_decomposition_and_benchmarks.py`).
- Targeted weight splitting extracts a narrow task submodel at **~7%** of full-splitting compute cost (Vigouroux & Sharkey, ICML 2026 MI Workshop) and **37.5%** in the local toy check.
- Zeroing one memorized rank-one weight piece removes the memorized output (**2.0 → 0.0**) with **0.0** target drift.
- On held-out causal variable swaps, supervised rotated-plane swaps reach **100.0%** match rate while unsupervised sparse dictionaries (**56.5%**) trail raw model units (**63.5%**).

**Speaker Notes:**
On held-out causal variable swaps, supervised rotated-plane swaps recover the exact 30-degree plane at 100.0% match rate, while unsupervised sparse dictionaries (56.5%) trail raw model units (63.5%). Meanwhile, direct rank-one weight splitting decomposes weight tables with 0.0 reconstruction error, ~7% targeted compute in published experiments, and zero-drift removal of memorized pieces in the local verification script.

---

## Where Mechanistic Interpretability Is Moving: Dynamics, Model Diffs, Curved Geometry, and Weight Splitting

![Architectural plate of four active research directions: periodic modular addition, cross-layer paths, 2D circular month geometry, and rank-one weight splitting](../site/assets/mech_interp_sota_frontier_25d.png)

- **Training dynamics:** Tracking two-layer copying transitions, modular circle addition, weight-basin complexity collapse, and internal progress metrics before outer accuracy shifts.
- **Checkpoint diffing and unlearning audits:** Aligning Base and Chat models in shared dictionaries, measuring multi-step edit failure, and auditing verbatim memorization under paraphrase.
- **Contextual decoding and nonlinear geometry:** Decoding rotated middle layers through the model's own weights, verifying text decoders with swaps, and mapping 2D circular features.
- **Direct weight splitting and causal benchmarks:** Decomposing weight tables into rank-one pieces and grading every method on held-out causal swap benchmarks with cross-input variance bars.

**Speaker Notes:**
Current interpretability research converges on four directions: tracking circuit formation during training, diffing base and tuned checkpoints while auditing unlearning, decoding rotated middle layers and 2D circular geometry, and splitting weight tables directly while grading methods on strict causal swap benchmarks with variance bars.

---

## Every Recurring Failure in Interpretability Bottoms Out in a Fundamental Mathematical Limit

- **Information:** Outer accuracy, passive inner readouts, and 1D projections discard causal direction and circular angles.
- **Waiting or movement:** Signals travel across word positions through attention routing; unmodeled bypasses break cross-layer feature graphs.
- **Feedback or delay:** Backup self-repair offsets single removals, and multi-stage training delays conceal emerging circuits behind flat test accuracy.
- **Sample support:** Finite overlapping training data distributes facts across weights, causing local edits to miss entailed queries.
- **Boundary constraint:** Fixed layer width forces wide-angle packing, co-activation collision error, and nonzero dictionary reconstruction error.
- **Incentive or proxy gap:** Optimizing frozen monitors or stand-in scores triggers signal rotation and proxy evasion rather than concept removal.

**Speaker Notes:**
Every recurring failure bottoms out in a small set of fundamental limits. Missing information prevents passive readouts from proving cause. Signal movement governs attention routing. Feedback and delay drive backup compensation and delayed generalization. Finite sample support spreads facts across weights. Fixed layer width forces direction packing. Proxy gaps guarantee that optimizing a frozen monitor induces rotation rather than removal.

---

## Open Inspection Tools and Reproducible Checks Turn Interpretability From Storytelling Into Science

- **Deterministic local scripts:** Self-contained CPU Python files in `labs/` execute via `python3 labs/run_all_labs.py` and write reproducible outputs to `data/exports/lab-verification-results.json`.
- **Open-source inspection libraries:** `TransformerLens` for hooks and exact paired swaps, `SAELens` for sparse dictionaries, `nnsight` and NDIF for remote runs on large open-weight models, and `circuit-tracer` plus `Neuronpedia` for feature graphs.
- **Pinned primary literature and plain-language briefs:** SHA-256 pinned source files paired with validated first-principles study briefs.
- **Practice and audio companions:** Audio study writeups and an interactive practice workbench (`site/learn.html`).

**Speaker Notes:**
Every mechanism in this presentation runs deterministically on a standard laptop with no GPU required. The local Python scripts reproduce shortcut collapse, frozen re-scaling score sums, backup self-repair, wide-angle packing, feature-graph bypass error, monitor rotation, circle addition, two-model diffing, 2D circles, and rank-one weight splitting. On large open-weight models, the same steps transfer directly to TransformerLens, SAELens, nnsight, and circuit-tracer.

---

## Checking a Model on Easy Questions Hides Circuits That Only Fire Under Pressure

- **Run controlled inner swaps:** Never infer causal rules from outer accuracy or passive inner readouts alone.
- **Freeze downstream paths and check completeness:** Never rely on single-part removals where backup components can compensate.
- **Report unexplained residual error:** Measure leftover bypass error and cross-input variance bars in every dictionary and feature graph.
- **Isolate and refit safety monitors:** Separate concept expression from output reliance, and keep audit monitors outside training penalties.
- **Adopt weight-level decomposition and swap benchmarks:** Evaluate methods on held-out causal variable swaps rather than reconstruction loss alone.

**Open Research Problems:**
Automated causal verification at 70B+ scale, rotation-resistant safety monitoring, multi-dimensional sparse dictionaries, and cross-seed circuit stability remain open.

**Companion Resources:**
[Course Portal](../site/index.html) · [Full Whitepaper](../site/whitepaper.html) · [Active Practice](../site/learn.html)

**Speaker Notes:**
Trustworthy verification rests on concrete habits: run controlled swaps, freeze downstream paths to expose backups, report residual reconstruction error, isolate and refit safety monitors after training, and evaluate against held-out causal swap benchmarks and direct weight splitting. The local scripts, full whitepaper, and practice workbench are linked here. Thank you.

---

*Colophon: Draft awaiting human meaning review (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`). Local toy verification numbers are separated from pinned published paper measurements.*
