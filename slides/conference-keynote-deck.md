---
title: "Opening a Language Model Without Fooling Ourselves"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Opening a Language Model Without Fooling Ourselves

*Companion editions: [Interactive Slide Deck](../site/deck.html) · [Course Portal](../site/index.html) · [Full Whitepaper](../site/whitepaper.html) · [Active Practice](../site/learn.html)*

---

## Every Inner Explanation Is Only as Trustworthy as the Edit Test That Could Prove It Wrong

A plain-English guide to how language models compute answers inside—from the running list of numbers that each layer adds onto, to swapping internal numbers between runs, hidden backup parts, safety monitors rotated out of view, and splitting stored multiplier tables directly.

- **Right answer, broken reason:** High test accuracy cannot tell a real rule apart from a fragile training shortcut.
- **Presence is not use:** A simple detector spotting an idea inside a model's numbers never proves later layers actually use it.
- **Backups hide active parts:** Deleting an active part often looks harmless because later layers quietly step in to cover for it.
- **Monitors can be rotated:** Training against a frozen simple detector turns the hidden signal roughly 90 degrees out of view instead of removing it.

**Speaker Notes:**
Welcome. You do not need any background in math or AI for this talk. We start with how a language model predicts the next word using one running list of numbers, then look at why high test accuracy can hide broken shortcuts, how swapping internal numbers between two runs tests real cause, why backup parts and 90-degree monitor rotation fool passive checks, and why direct weight splitting and held-out swap tests define the current frontier.

---

## Every Next-Word Prediction Comes From One Running List of Numbers That Layers Only Add To

![Diagram of the running list of numbers across layers, swapping internal numbers between runs, and untangling overlapping ideas](../site/assets/mech_interp_big_picture_25d.png)

- **Word lookup turns text into number lists:** Each input word is looked up in a stored table as a fixed list of decimal numbers (`768` numbers per word in `GPT-2 Small`).
- **Attention units copy numbers from earlier words:** Each attention unit scores which earlier word to read, computes which numbers to copy, and adds them onto the current word's running list.
- **Per-word calculation blocks reshape each list:** Each block multiplies the word's list by stored multiplier numbers, turns negative numbers into zero, and adds the result back onto the list.
- **Re-scaling keeps number spreads steady:** Dividing each list by its own spread prevents numbers from blowing up or fading away across layers.
- **A final word table outputs next-word percentages:** Multiplying the last list by one stored row per vocabulary word yields one raw score per word, then turns the raw scores into percentages from `0%` to `100%`.

**Speaker Notes:**
Every language model predicts the next word by repeating five simple arithmetic steps. Each word becomes a fixed list of numbers. Attention units decide which earlier word to read and copy numbers onto the current running list. Per-word blocks multiply by stored multiplier numbers and turn negatives to zero. Re-scaling keeps number spreads steady. A final word table produces one raw score per word and turns the raw scores into percentages from 0% to 100%. Every method in this talk reads, swaps, or edits these exact number lists and stored multiplier tables.

---

## A Language Model Can Give the Right Answer for a Completely Broken Reason

- A chest-scan program relying on a corner hospital tag scores **94.75%** at its home hospital but collapses to **15.75%** at a new hospital where the tag reverses.
- A simple detector trained on that shortcut model's inner numbers still spots lung pixels **100.0%** of the time—because the pattern is present even though later layers ignore it.
- Direct edits separate presence from use: editing lung pixels flips the shortcut model's answer **0.0%** of the time, whereas editing the corner hospital tag flips it **100.0%** of the time.
- Raw scores add up cleanly before turning into percentages; adding `+2.0` shifts a percentage by **+38.08 points** near `0` versus only **+0.58 points** near `5.0`.
- On the name-picking test, a raw score gap of **3.0** equals a **95.26%** chance of picking the right name, and the full gap between clean (`+3.90`) and flipped (`-3.97`) sentences is **7.87**.

**Speaker Notes:**
High test accuracy shows agreement on familiar examples, not the inner rule. In a controlled chest-scan test, a tag-reading model scores 94.75% at home and collapses to 15.75% at a new hospital. Yet a simple inner detector still finds lung pixels at 100.0% inside that shortcut model. Only editing the lung pixels versus the corner tag reveals which clue the stored multipliers actually use. Tracking raw score gaps avoids percentage flattening near 0% and 100%.

---

## Counting What Writes Directly to the Answer Misses the Upstream Parts That Set It Up

- Every layer reads the same running list of numbers per word and **adds** a small update without erasing earlier values (`final list = starting word numbers + attention updates + per-word block updates`).
- Attention units are the only parts that move numbers across words, splitting into two steps: choosing **which earlier word to read** and choosing **what numbers to copy**.
- A 2-point match advantage sends **88.1%** of attention weight to *"Mary"* versus **11.9%** to *"John"*.
- Holding the final re-scaling divisor fixed makes direct component score sums match the final raw score gap with **0.0** error: **+0.8435** from Unit `9.9`, **-0.7863** from Unit `10.7`, and **0.0** directly from earlier helper Unit `8.6`.
- Uncalibrated early readouts inflate Layer 9 (**2.6883** vs **0.4226** final) because Layer 9 has only **0.4744×** the final number spread.

**Speaker Notes:**
A language model does not overwrite earlier layers; each layer adds a small update onto one running list of numbers per word. Attention units move numbers between words by scoring which earlier word to read and then copying values. Freezing the final re-scaling divisor makes direct score sums exact with 0.0 error—yet direct sums give 0.0 credit to indirect helpers like Unit 8.6, which only affect the answer by steering what later units read.

---

## Reading Internal Numbers Only Proves Correlation Until You Edit Them and Watch the Answer Change

- Swapping internal numbers from a clean sentence into a flipped sentence at one layer and word position keeps values inside normal working ranges.
- On the name-picking test, exact swapping recovers **22.26%** of the answer gap for Attention Unit `9.9`.
- Word position controls where the signal lives: swapping at the repeated name through Layer 5 or the last word at Layer 9 restores **100.0%**, while swapping Unit `0.1` at the last word restores **0.0%**.
- Fast straight-line guesses break across sudden jumps where a tiny input tweak flips the output, predicting **14.66%** restoration and missing exact swapping by **85.34%** error.
- Swapping the carry digit to `0` inside `17 + 25` gives **32**; swapping an aligned tilted slice hits **100.0%** match rate across `18` valid pairs versus **33.33%** for a misaligned straight slice.

**Speaker Notes:**
Zeroing out inner numbers pushes a model outside its normal working range. Pasting numbers from a real paired sentence avoids that distortion. Exact swapping recovers Unit 9.9's 22.26% share and tracks the signal moving from the repeated name to the last word. Fast straight-line guesses fail across sudden jumps with 85.34% error. Tilted-slice swaps verify multi-step rules like the carry digit in two-digit addition.

---

## Deleting an Important Part Often Looks Harmless Because Backup Circuits Quietly Compensate

- Attention Unit `9.6` pushes directly toward the right answer by **+2.40** raw score points, yet a normal single-spot swap reads **-2.99%**.
- Later backup units and re-scaling steps automatically boost their output to cancel out the removed unit.
- Freezing later backup paths while swapping Unit `9.6` exposes its true causal share of **+30.5%**.
- Leaving out Backup Unit `B` still passes the "works alone" test (**100.0%**) yet fails the "missed backups" test by **3.40** raw score points; checking whether each part is needed separates Backup Unit `B` (**3.40**) from unused Unit `D` (**0.0**).
- Repeating both names removes the repetition clue and cuts the raw score margin by **65.59%**.

**Speaker Notes:**
Deleting one part at a time fails whenever backup parts step in to compensate. Unit 9.6 pushes the right answer by +2.40 directly, yet a normal swap reads -2.99% because later units cancel the edit. Freezing later paths exposes its true +30.5% causal share. A real circuit check therefore needs three tests: does the group work alone, do smaller removals expose missing backups, and is every included part actually needed?

---

## A Single Neuron Rarely Holds One Idea — Models Pack Thousands of Concepts Into Overlapping Directions

- A layer with `768` slots can hold at most `768` completely separate directions; to track thousands of ideas, models pack rarely co-occurring ideas at wide angles.
- Three directions spaced **120°** apart in 2 slots create **-0.5** negative bleed onto inactive ideas, which turning negatives to zero clips to **0.0** error when only one idea fires.
- Collision appears immediately when two ideas fire together: average readout error jumps to **0.3333**, and 60-degree overlap inflates readout to **1.50**.
- Sparse idea dictionaries untangle **100.0%** of active ideas on both 1-active and 2-active inputs, yet leave a leftover error that quadruples from **0.51%** to **2.16%** during collisions.
- Routed expert units in `Qwen3.6-35B-A3B` are already mostly quiet: zeroing the weakest **92%** per input increases prediction error by only **2.9%** (Tigges et al., Nov 2026).

**Speaker Notes:**
Tight room inside each layer forces models to pack far more ideas than available slots by spacing rare ideas at wide angles. Three directions at 120 degrees in 2 slots create -0.5 bleed, which turning negatives to zero wipes out to 0.0 when one idea fires. When two ideas fire together, error jumps to 0.3333. Sparse idea dictionaries untangle crowded slots with 100% active recovery, yet always leave measurable leftover error that quadruples during collisions.

---

## A Clean Feature Diagram Can Still Hide Half the Computation Inside Unmodeled Leftover Error

- Single-layer sparse dictionaries inspect one layer at a time and cannot trace how per-word calculation blocks transform ideas into the next layer.
- Cross-layer sparse maps replace per-word calculation blocks with readable idea-to-idea links while holding attention percentages fixed on one sentence.
- A two-step idea graph traces `Dallas → Texas` (**+1.10**) → `Austin`, predicting a **2.52** drop against **2.508** actual causal removal.
- Diagram accuracy stays high (**94.79%**) while unexplained leftover error stays small.
- When an unmodeled bypass grows inside the leftover error, diagram accuracy plunges to **53.22%** and the visible arrows capture only **48.88%** of the real causal drop.

**Speaker Notes:**
Cross-layer sparse maps replace per-word calculation blocks with readable links between untangled ideas. Holding attention percentages fixed on one sentence yields a multi-step idea graph, such as Dallas triggering Texas (+1.10) which triggers Austin. When leftover error is small, diagram accuracy reaches 94.79%. When an unmodeled bypass grows, accuracy falls to 53.22%—meaning nearly half of the real cause sits hidden outside the diagram.

---

## Erasing a Concept From Every Straight-Line Detector Still Leaves It Readable Through Curved Patterns

- Adding a fixed direction to a layer's running list (`new list = layer list + strength * direction`) nudges outputs at run time without retraining stored multipliers.
- Forcing an idea to **10×** its normal maximum causes **2.85** off-target drift—**9.5×** worse than mild steering (**0.30**).
- Exact straight-line erasure drops every simple straight-line detector from **100.0%** to **50.0%** (pure guessing), yet a curved detector still spots the idea **100.0%** of the time.
- Training-time shaping adds an internal penalty directly onto the training objective.
- Penalizing output reliance cuts output dependence from **4.0** down to **0.0** while leaving harmless concept presence intact at **3.0**.

**Speaker Notes:**
Run-time steering trades control strength against off-target drift: forcing at 10x creates 9.5x more drift than mild steering. Straight-line erasure drops every simple straight-line detector to 50.0% guessing, yet a curved detector still reads the concept at 100.0%. Penalizing output reliance during training targets answer changes directly, driving dependence from 4.0 to 0.0 while keeping concept presence at 3.0.

---

## Training Against a Frozen Safety Monitor Rotates the Hidden Signal Out of View Instead of Removing It

![Diagram of an internal concept direction rotating away from a frozen simple detector during training](../site/assets/mech_interp_probe_rotation_25d.png)

- Identical concept presence (**3.0**) can coexist with opposite output reliance (**4.0** versus **0.0**), proving again that presence is not use.
- Placing a frozen simple detector inside a training penalty lets step-by-step weight updates satisfy the penalty without removing the underlying concept.
- Over **150** training steps, updates rotate the concept direction by **92.44°** until the fixed detector multiplies it to zero.
- Frozen monitor accuracy plunges from **98.5%** to **47.5%** (near chance), looking silent while the unwanted signal stays active.
- A freshly refitted monitor immediately recovers **98.5%** accuracy—proving the hidden concept never left.

**Speaker Notes:**
This is the sharpest safety boundary in the field. First, spotting a concept inside a layer never proves the answer relies on it. Second, putting a frozen simple detector inside a training penalty causes step-by-step updates to rotate the signal 92.44 degrees so the fixed detector multiplies it to zero. Frozen accuracy drops from 98.5% to 47.5%, while a freshly refitted monitor immediately reads 98.5%. Safety monitors must stay outside training penalties and be refitted after training.

---

## A Model Can Quietly Build a General Rule Long Before Its Test Accuracy Moves

- Two-layer copying units and clock-style addition (`a + b` wrapping at `23`) both show sudden jumps in test accuracy after long flat stretches.
- A 3-frequency circle-addition circuit solves **100.0%** of all **529** pairs for clock `23` with an average raw score margin of **1.6894**.
- Training accuracy hits **100.0%** by Step 10 while test accuracy sits stuck at **5.28%** and barely moves to **9.43%** by Step 40.
- Internal circle-circuit error drops steadily first (**3.0382 → 2.0004 → 0.1798**) while outer test accuracy still looks flat.
- Shrinking large stored numbers cuts memorization weights from **17.983** down to **0.077**, letting the compact circle rule reach **100.0%** test accuracy by Step 120.

**Speaker Notes:**
Watching only test accuracy during clock-style addition makes the model look stuck in memorization right up until a sudden jump to 100%. Training accuracy hits 100% by step 10 while test accuracy sits at 5.28%. Internally, circle-circuit error is already falling steadily from 3.0382 to 0.1798. Once weight shrinking removes the bulky memorization weights from 17.983 down to 0.077, the compact circle rule takes over.

---

## Editing One Fact in One Layer Leaves Every Downstream Consequence Stuck on the Old World

- A shared two-model dictionary trains one untangling basis jointly on Base and Chat layer numbers to compare saved versions directly.
- Output weight shares cleanly separate shared ideas (**0.5000**, **0.5003**), chat-only additions (**0.9990**), and base-only ideas (**0.0017**).
- A single-layer weight edit changing *"The Eiffel Tower is in..."* to Seattle updates the exact city prompt (**+1.0** match).
- The follow-up country question stays stuck on France (**+1.0**, USA **-0.7071**) because overlapping training text spreads facts across many multiplier tables.
- Verbatim memorization drops from **1.00** to **0.15** when rephrased, showing why surface unlearning hides stored facts rather than erasing them.

**Speaker Notes:**
Shared two-model dictionaries compare Base and Chat versions inside one aligned basis, separating shared ideas (0.500) from chat-only (0.999) and base-only (0.0017) ideas. By contrast, single-layer fact edits update the exact city prompt to Seattle (+1.0) while leaving the follow-up country question stuck on France (+1.0). Because overlapping training text spreads facts across many weights, audits must always test follow-up questions and rephrasings.

---

## Middle Layers Speak in Tilted Grids — and Repeating Ideas Live on Circles, Not Lines

- Middle layers store numbers in tilted grids relative to the final word table, causing direct early word-table readouts to drop to **46.67%** accuracy.
- Context decoding pastes a middle-layer number list into a fresh prompt so later layers untilt and read it, recovering **100.0%** accuracy versus **30.83%** on a random-number control.
- Open-ended text decoders answer plain questions about inner numbers, but can guess from the wording of the question unless checked with internal swaps.
- Repeating concepts such as twelve months and seven days sit around **two-dimensional circles** rather than one-dimensional straight lines.
- Flattening a circle onto one line squashes opposite months onto the same spot (**22.5%** 1D accuracy versus **99.17%** on a 2D circle).

**Speaker Notes:**
Middle layers store numbers in tilted grids, so applying the final word table directly falls to 46.67%. Context decoding pastes the middle-layer list into a fresh prompt so the model's own later layers untilt and decode it—recovering 100.0% against a 30.83% random-number control. On geometry, twelve months form a 2D circle: a 1D line squashes opposite months onto the same spot (22.5%), whereas a 2D circle detector reaches 99.17%.

---

## Inspecting Stored Multiplier Tables Directly Avoids the Blind Spots of Untangling Dictionaries

- Sparse dictionaries untangle layer numbers (the temporary running list), not stored multiplier tables (the permanent rules transforming those lists).
- Direct weight splitting breaks each multiplier table into simple single-rule pieces with **0.0** reconstruction error.
- Targeted weight splitting pulls out a narrow task copy in **~7%** of full-splitting compute cost (Vigouroux & Sharkey, 2026) and **37.5%** in a controlled toy check.
- Zeroing one memorized single-rule piece removes the memorized output (**2.0 → 0.0**) with **0.0** drift on the real task.
- On held-out causal variable swaps, guided tilted-slice swaps hit **100.0%** match rate while automatic sparse dictionaries (**56.5%**) trail raw model units (**63.5%**).

**Speaker Notes:**
On held-out causal swaps, guided tilted-slice swaps recover the exact 30-degree slice at 100.0% match rate, while automatic sparse dictionaries (56.5%) trail raw model units (63.5%). Meanwhile, direct weight splitting breaks stored multiplier tables into single-rule pieces with 0.0 reconstruction error, ~7% targeted compute in published experiments, and zero-drift removal of memorized pieces in a controlled check.

---

## Where Inner-Model Inspection Is Moving: Dynamics, Model Diffs, Curved Geometry, and Weight Splitting

![Diagram of four active research directions: clock-style circle addition, cross-layer idea paths, 2D circular month geometry, and direct weight splitting](../site/assets/mech_interp_sota_frontier_25d.png)

- **Training dynamics:** Tracking two-layer copying loops, clock-style circle addition, and internal progress checks before outer test accuracy moves.
- **Model diffs and unlearning audits:** Aligning Base and Chat versions in shared dictionaries, measuring follow-up edit failures, and testing memorization under rephrasing.
- **Context decoding and 2D geometry:** Reading tilted middle layers through the model's own later weights, verifying text decoders with swaps, and mapping 2D circular ideas.
- **Direct weight splitting and swap benchmarks:** Splitting multiplier tables into single-rule pieces and grading every method on held-out causal swaps with score-wobble bars.

**Speaker Notes:**
Current research converges on four directions: tracking circuit formation during training, diffing base and tuned versions while auditing unlearning, reading tilted middle layers and 2D circular geometry, and splitting stored multiplier tables directly while grading methods on strict held-out causal swap tests.

---

## Every Recurring Failure Bottoms Out in One of Six Hard Limits

- **Missing Information:** Outer accuracy, simple inner detectors, and 1D projections throw away causal direction and circular angles.
- **Moving Signals Across Words and Layers:** Numbers travel via attention routing; unmodeled bypasses break cross-layer idea graphs.
- **Hidden Feedback and Training Delays:** Backup parts quietly cancel single deletions, and multi-stage training hides emerging rules behind flat test scores.
- **Limited Overlapping Training Examples:** Finite overlapping text spreads facts across many multiplier tables, breaking single-layer edits.
- **Tight Room Inside Each Layer:** Fixed layer width forces wide-angle packing, collision error, and leftover dictionary error.
- **Shortcuts Around a Stand-In Score:** Training against frozen monitors or stand-in scores triggers 90-degree rotation instead of real removal.

**Speaker Notes:**
Every recurring failure bottoms out in six hard limits. Missing information keeps passive detectors from proving cause. Signal movement governs attention routing. Hidden feedback and delays drive backup compensation and delayed generalization. Overlapping training examples spread facts across weights. Tight room inside each layer forces wide-angle packing. Stand-in score shortcuts guarantee that optimizing a frozen monitor rotates the signal rather than removing it.

---

## Open Inspection Tools and Reproducible Checks Turn Interpretability From Storytelling Into Science

- **Reproducible laptop checks:** Lightweight CPU scripts reproduce shortcut collapse, frozen re-scaling, backup compensation, wide-angle packing, and 90-degree monitor rotation without a GPU.
- **Open-source inspection libraries:** `TransformerLens` for reading and swapping internal numbers, `SAELens` for sparse idea dictionaries, `nnsight` and NDIF for running swaps on large open models, and `circuit-tracer` plus `Neuronpedia` for idea graphs.
- **Plain-language study briefs:** First-principles explanations paired with explicit disproof tests.
- **Practice and companion guides:** Full whitepaper and an interactive practice workbench (`site/learn.html`).

**Speaker Notes:**
Every mechanism in this talk can be reproduced on a standard laptop with no GPU required, and the exact same steps scale directly to large open-weight models using TransformerLens, SAELens, nnsight, and circuit-tracer.

---

## Checking a Model on Easy Questions Hides Circuits That Only Fire Under Pressure

- **Swap internal numbers to prove cause:** Never trust outer test scores or simple inner detectors alone.
- **Freeze later paths and check for backups:** Never trust single-part deletions where backup parts can quietly compensate.
- **Report leftover error:** Measure how much computation sits outside every sparse dictionary and idea graph.
- **Keep safety monitors outside training loops:** Separate concept presence from output reliance, and always refit fresh monitors after training.
- **Split stored weights and grade with swaps:** Evaluate every method on held-out causal swaps rather than visual storytelling.

**Open Research Problems:**
Automated causal verification at 70B+ scale, rotation-resistant safety monitoring, multi-dimensional sparse dictionaries, and cross-run circuit stability remain open.

**Companion Resources:**
[Course Portal](../site/index.html) · [Full Whitepaper](../site/whitepaper.html) · [Active Practice](../site/learn.html)

**Speaker Notes:**
Trustworthy checking rests on concrete habits: swap internal numbers between runs, freeze later paths to catch backups, report leftover error, isolate and refit safety monitors after training, and evaluate with direct weight splitting plus held-out causal swap tests. Thank you.

---

*Colophon: Draft awaiting human meaning review (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`).*
