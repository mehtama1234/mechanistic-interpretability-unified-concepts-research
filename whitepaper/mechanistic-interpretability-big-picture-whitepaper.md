---
title: "Reading the Inner Numbers of a Neural Network Without Fooling Ourselves"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Reading the Inner Numbers of a Neural Network Without Fooling Ourselves

*Source basis: SHA-256 pinned lecture notes (`raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`), companion curricula (`ARENA Ch. 1`, `Stanford CS 221M`, `LearnMI`), recent technical reports (`raw-material/frontier-sources/`), and twelve deterministic local Python scripts (`labs/lab01`–`lab12`, recorded in `data/exports/lab-verification-results.json`). Throughout this paper, figures marked **[Lab Check]** come from local deterministic toy scripts and figures marked **[Published Paper]** come from inspected papers and lecture slides; the two are never mixed.*

---

## Every Language Model Predicts the Next Word by Repeating Five Arithmetic Operations

![Architectural diagram of the additive state vector across layers, activation replacement tests, and sparse feature separation](../site/assets/mech_interp_big_picture_25d.png)
*Figure 1 — End-to-end view from outer outputs to inner layers: each layer adds an update vector to the same running state vector, while activation swaps test which layer changes the answer.*

No prior machine-learning or advanced mathematics background is required to read this whitepaper. Every modern language model predicts the next word by repeating five arithmetic operations:

- **Each input word becomes a fixed list of numbers.** The model looks up every word in a stored table. In a 12-layer model (`GPT-2 Small`), each word starts as a list of `768` decimal numbers.
- **Attention heads copy numbers from earlier words.** At each layer, attention heads run two matrix multiplications. The first multiplication scores **which earlier word to read**. The second multiplication computes **what numbers to copy** from that word and adds them to the current word's list.
- **Per-word calculation blocks transform each word's list.** After attention, each word's list passes through a per-word calculation block. This block multiplies the list by stored weights, sets negative values to zero, and adds the result back into the list.
- **Re-scaling keeps number spreads steady.** Before reading out or passing values forward, a re-scaling step divides each word's list by its spread. This prevents numbers from growing too large or shrinking toward zero across layers.
- **A final word table turns the last list into next-word scores.** After the final layer, the model multiplies the last word's number list by one row per vocabulary word to produce one **raw score** per word. A score-to-probability conversion then exponentiates each raw score and divides by the total so all probabilities lie between `0%` and `100%`.

Every method in this whitepaper reads, swaps, or edits those exact number lists and stored weight tables.

---

## Opening a Neural Network Requires Controlled Causal Tests Grounded in Six Mathematical Limits

Modern neural networks frequently output right answers for wrong reasons. Standard testing checks only the final output text and cannot tell whether a network learned a general rule or memorized a fragile cue from training data.

**Mechanistic interpretability** reads and tests the inner numbers and stored weights of a neural network to verify the exact arithmetic steps that produce each output. Inspecting inner numbers introduces a second risk: **false confidence from passive correlation**. A high-scoring linear readout or clean feature label can resemble causal proof while measuring a side effect that downstream layers ignore.

This whitepaper synthesizes twelve core mechanisms and forty-eight inspected research topics around two organizing principles:

- **Five levels of causal evidence:** Progressing from outer test accuracy, input-word slope highlights, passive inner readouts, and sparse feature lists up to controlled inner swaps and falsification tests.
- **Six governing physical and mathematical limits:** Every recurring failure in interpretability traces back to one of six constraints:
  - `information` — outer outputs cannot separate two different inner rules that agree on training inputs.
  - `waiting_or_movement` — signals must travel across word positions and layers without losing track of routing steps.
  - `feedback_or_delay` — sharp nonlinear transitions, backup parts that cancel edits, and training delays obscure inner changes.
  - `sample_support` — finite overlapping training data mixes memorized facts with general rules inside the same weights.
  - `boundary_constraint` — fixed layer width forces more concepts into fewer available coordinates.
  - `incentive_or_proxy_gap` — optimizing a stand-in score lets training satisfy that score while evading the real objective.

The central conclusion is direct: **an explanation of a model's inner math is only as trustworthy as the controlled edit test that could prove it wrong.**

---

## High Test Accuracy and Passive Inner Readouts Cannot Distinguish a Genuine Rule From a Fragile Shortcut

### Identical Outer Scores Hide Different Inner Multiplication Rules

A classifier multiplies input pixels or word numbers by stored weights to produce one raw score per answer choice, then converts those raw scores into probabilities between `0` and `1`.

Two different weight sets can produce nearly identical training scores. In our controlled chest-scan check (**[Lab Check, `lab01`]**: `labs/lab01_evidence_hierarchy_and_shortcuts.py`), Model A multiplies the lung pixels while Model B multiplies a hospital tag printed in the corner of scans from sicker patients. On home-hospital scans, Model A scores **`100.0%`** and Model B scores **`94.75%`**. At a new hospital where the tag reverses, Model A stays at **`100.0%`** while Model B drops to **`15.75%`**.

A passive linear readout trained on Model B's inner layer numbers still detects the true lung signal at **`100.0%`** accuracy (`shortcut_probe_lung_decodability = 1.0`). The lung numbers sit inside Model B, yet Model B ignores them. Only a direct causal edit separates presence from use: editing the lung numbers flips Model B's answer **`0.0%`** of the time, whereas editing the hospital tag flips it **`100.0%`** of the time (**[Lab Check, `lab01`]**).

To prevent passive correlations from passing as causal proof, researchers organize methods into five evidence levels (**[Published Paper / Slide 4]**; Oxford AIGI, `arXiv:2611.08438`, Nov 2026):

| Level | Method Type | What It Measures | What It Cannot Prove |
| :---: | :--- | :--- | :--- |
| **1** | **Outer Behavior** | Output accuracy on test sets | Whether the inner rule is genuine or a fragile shortcut |
| **2** | **Input Highlights** | Which input words have large local slopes | How inner layers combine or route those words |
| **3** | **Inner Readouts** | Whether a concept can be read from inner numbers | Whether later layers actually use that concept |
| **4** | **Sparse Feature Lists** | Unpacked directions active on an input | That those features drive the output without hidden bypasses |
| **5** | **Causal Swaps & Disproof** | Controlled swaps and path edits inside the run | Valid only inside the tested input family |

### Raw Score Gaps Preserve Linear Addition Where Probabilities Flatten

Raw output scores before probability conversion add linearly, whereas probabilities flatten near `0` and `1`. Adding `+2.0` to a raw score near `0` shifts probability by **`+0.3808`**. Adding the same `+2.0` when the raw score is already `5.0` shifts probability by only **`+0.0058`** (**[Lab Check, `lab01`]**).

To preserve linear accounting, researchers measure the **raw score gap**: the raw score of the right word minus the raw score of a wrong foil word. On the **name-picking test** (*"When Mary and John went to the store, John gave a drink to ___"* -> *"Mary"*), a raw score gap of `3.0` equals a **`95.26%`** two-name probability (**[Lab Check, `lab01`]**; Slide 6: `95.3%`). Between the clean sentence (`+3.90`) and the name-swapped sentence (`-3.97`), the full reference gap is **`7.87`** (**[Lab Check, `lab01`]**; Slides: `7.86` rounded).

### Verification Boundary Under the Information Limit

- **Causal mechanism:** Editing one input cue while holding others fixed isolates which signal later weights multiply, and raw score gaps stay linear before probability conversion flattens them.
- **Where it breaks (`information`):** Many distinct weight sets agree on training data, so outer accuracy carries zero bits separating a genuine rule from a correlated tag.
- **Falsification test:** If editing the lung feature flipped Model B's output (`> 0%`) and editing the tag caused `0%` flips, the shortcut diagnosis would be disproved.

---

## Each Layer Adds Its Update to One Running Number List, Making Direct Score Accounting Exact Only for Direct Paths

### Additive Updates and Two-Step Attention Routing

A language model keeps one running list of numbers per word position from Layer 1 to the last layer. Each layer reads that list, computes an update, and **adds** it without erasing earlier values:

`final_list = start_list + sum(attention_updates) + sum(per_word_block_updates)`

- `start_list`: the starting list of `768` numbers looked up for the input word.
- `attention_updates`: vectors copied from earlier words and added at each layer.
- `per_word_block_updates`: vectors computed by each layer's per-word calculation block and added to the list.

In `GPT-2 Small` (**[Published Paper / Slides 7–14]**), this list has `768` numbers per word across `12` layers, with `144` attention heads (`12` per layer) and `3,072` per-word calculation units per layer.

Attention heads are the only parts that move numbers from earlier words to later words. Each head splits into two matrix multiplications (Elhage et al., 2021):
- **Which earlier word to read:** Multiplies the current word's search numbers against each earlier word's label numbers, then converts those match scores into weights summing to `1`. In Worked Example B (**[Lab Check, `lab02`]**), a 2-point advantage for *"Mary"* over *"John"* sends **`0.8808` (`88.1%`)** weight to *"Mary"* and **`0.1192` (`11.9%`)** to *"John"*.
- **What numbers to copy:** Multiplies the attended word's number list by a copy matrix and adds the result into the current word's running list.

### Uncalibrated Early Readouts Inflate Scores Until Re-Scaling Is Frozen

At the end of the network, the **final word-score table** multiplies the running list into one raw score per vocabulary word. Applying that table to an earlier layer gives an **early word-table readout**, while measuring each head's added vector along *"Mary minus John"* gives **direct score accounting**.

In `lab02` (**[Lab Check, `lab02`]**: `labs/lab02_residual_stream_and_qk_ov_circuits.py`), uncalibrated early readout gives `0.0` after Layer 8, spikes artificially to **`2.6883`** after Layer 9, and then drops to **`0.4226`** after Layer 11. That Layer 9 spike is a scaling artifact: Layer 9's number list has a smaller spread (`0.4744` of the final spread), so the final re-scaling step divides by a smaller number and inflates the score. Freezing the final re-scaling factor makes direct score sums exact with **`0.0` error** (`dla_sum_vs_final_ld_error = 0.0`).

Under frozen re-scaling (**[Lab Check, `lab02`]**), Head `9.9` adds **`+0.8435`** directly toward *"Mary"*, Head `10.7` adds **`-0.7863`** against her, and upstream Head `8.6` scores **`0.0`** directly (`dla_head_8_6_direct = 0.0`).

### Verification Boundary Under Information and Movement Limits

- **Causal mechanism:** Addition is linear, so freezing the final re-scaling factor makes the final raw score gap equal the exact sum of direct component additions (`0.0` error).
- **Where it breaks (`information`, `waiting_or_movement`):** Direct score accounting sees only direct additions to the final word list and gives `0.0` credit to Head `8.6`, even though Head `8.6` directs Head `9.9` to avoid the repeated name. Middle layers also sit in rotated coordinate frames, and serving engines discard per-head arrays to save memory bandwidth.
- **Falsification test:** If setting Head `8.6` to zero left Head `9.9`'s attention weights and the final score gap unchanged, the indirect-routing claim would be disproved.

---

## Paired Inner Swaps Isolate Causal Pathways, While Backup Compensation Hides Active Parts Until Downstream Paths Are Frozen

### Paired Inner Swaps Stay Inside Normal Ranges Where Linear Slope Approximations Fail

To test cause directly, we pair two sentences that differ by one key word: the *clean* sentence (*"Mary and John ... John gave a drink to"*) and the *altered* sentence (*"Mary and John ... Mary gave a drink to"*). Running the altered sentence, pausing at one layer and word position, and pasting in the clean run's numbers produces a **paired inner swap**.

We measure the **restored share**: how much of the clean-to-altered raw score gap returns after that swap:

`restored_share = (swapped_gap - altered_gap) / (clean_gap - altered_gap)`

- `clean_gap`: raw score gap on the clean sentence (`+3.90`).
- `altered_gap`: raw score gap on the altered sentence (`-3.97`).
- `swapped_gap`: raw score gap after pasting one clean layer slice into the altered run.

In `GPT-2 Small` (**[Published Paper / Slides 15–19]**), sweeping `180` sites shows the signal remains at the repeated name through Layer 7 and then moves **from the repeated name to the last word** in Layers 8–9 (`93%` restored). Our local check (**[Lab Check, `lab03`]**: `labs/lab03_activation_patching_and_causal_abstraction.py`) reproduces this transfer (`100.0%` at repeated name Layer 5; `100.0%` at last word Layer 9), recovers Head `9.9`'s **`22.26%`** (`0.2226`; Slides: `+0.22`), and confirms Head `0.1` restores **`0.0%`** at the last word because it operates earlier at the repeated name.

Exact swaps require one forward pass per tested site. A faster **straight-line slope approximation** multiplies the number difference by the local slope in one backward pass. Across a sharp probability transition, that linear approximation predicts only **`14.66%`** restored (`0.1466`), missing exact swapping by **`85.34%`** error (`0.8534`) (**[Lab Check, `lab03`]**).

To test multi-step rules beyond single units, **rotated-plane causal swaps** (Geiger et al., 2023; Wu et al., 2023) swap rotated coordinate planes inside a layer and check whether the output matches swapping one variable in a formal math rule. On two-digit addition (`17 + 25` with the carry bit swapped to `0`, giving **`32`** across `18` valid pairs), an aligned rotated plane achieves **`100.0%`** (`1.0`) causal swap match rate, whereas a misaligned axis-aligned plane drops to **`33.33%`** (`0.3333`) (**[Lab Check, `lab03`]**).

### Backup Compensation Requires Frozen-Path Swaps and Three Circuit Tests

Even exact single-site swaps can conceal active components. In `GPT-2 Small` (**[Published Paper / Slide 20]**), Head `9.6` adds `+1.18` directly toward *"Mary"*, yet swapping it gives `-3.0%` (`-0.03`).

The mechanism is **backup self-repair** (McGrath et al., 2023; Rushing & Nanda, 2024): when Head `9.6` is removed, later backup heads and re-scaling steps increase their output to offset the removal. In `lab04` (**[Lab Check, `lab04`]**: `labs/lab04_ioi_circuit_self_repair_and_faithfulness.py`), Head `9.6` has a **`+2.40`** direct score swing, yet total swapping drops to **`-2.99%`** (`-0.0299`). Only a **frozen-path inner swap**—swapping Head `9.6` while holding later backup paths fixed—exposes its true causal share of **`+30.5%`** (`0.305`).

Because backup heads hide behind single removals, Wang et al. (2022) require three circuit tests:
- **Faithfulness:** Keeping *only* the proposed parts matches the full model's raw score gap.
- **Completeness:** Removing any subset inside the circuit reduces the score by the same amount as removing that subset from the full model, exposing missing backup parts.
- **Minimality:** Every included part changes the score under at least one subset removal, eliminating unused parts.

In `lab04` (**[Lab Check, `lab04`]**), dropping Backup Head `B` still passes Faithfulness (`1.0`) yet fails Completeness by **`3.40` raw score points**. Adding `B` closes that gap to **`0.0`**. Minimality separates Backup Head `B` (`3.40` max effect) from unused Head `D` (`0.0`). Finally, repeating *both* names removes the repetition cue: `GPT-2 Small` drops from `100%` to `86%` accuracy and shrinks its score gap from `3.72` to `1.28` (**[Published Paper / Slide 22]**; **`65.59%`** margin drop in **[Lab Check, `lab04`]**).

### Verification Boundary Under Feedback Delay and Width Constraints

- **Causal mechanism:** Paired swaps keep inner numbers inside normal operating ranges, and freezing later paths prevents backup heads from canceling the edit.
- **Where it breaks (`feedback_or_delay`, `boundary_constraint`):** Sharp probability curves break straight-line slope approximations (`0.8534` error), backup compensation hides removed parts, and exhaustive subset checks grow exponentially.
- **Falsification test:** If freezing later paths left Head `9.6` near `0.0` instead of rising from `-0.0299` to `+0.305`, backup compensation would not explain its flat total swap score.

---

## Fixed Layer Width Forces Wide-Angle Concept Packing, and Multi-Step Feature Graphs Break When Residual Bypasses Grow

### Packing Three Signals Into Two Coordinates Produces Collision Error Under Co-Activation

A language model tracks far more concepts than its layer width (`768` numbers in `GPT-2 Small`). At most `768` exact 90-degree (zero-overlap) directions fit in `768` coordinates. To store more, networks pack rarely co-occurring concepts at angles wider than 90 degrees—**wide-angle direction packing** (Elhage et al., 2022). Because individual units respond to sums of packed directions, a single unit fires for several unrelated topics.

Our geometry check (**[Lab Check, `lab05`]**: `labs/lab05_linear_representation_superposition_and_saes.py`) reproduces Worked Example C by placing **3** directions in **2** coordinates at **`120°`** (overlap cosine `-0.5`). Reading them linearly produces `-0.5` negative bleed onto inactive directions, and at `60°`, two active signals inflate readout to **`1.50`**. Applying a **zero-negative cutoff** (retaining positive numbers and setting negative numbers to zero) reduces `-0.5` bleed to **`0.0` false positives** (`worked_ex_c_1active_max_err = 0.0`) when one signal fires. When two signals fire together, mean error jumps immediately to **`0.3333`** (**[Lab Check, `lab05`]**).

To unpack crowded directions, researchers train a **sparse feature dictionary** that maps a layer's numbers into a wider set of candidate directions while penalizing how many fire simultaneously:

`feature_scores = zero_negative_cutoff(encoder_weights * layer_list + offset)`

- `layer_list`: the model's dense list of numbers at one layer.
- `encoder_weights` and `offset`: learned table rows that detect individual unpacked concepts.
- `zero_negative_cutoff`: sets negative scores to `0` so only a few features stay active per word.

Bricken et al. (2023) unpacked `512` units into `> 4,000` single-topic features, and Templeton et al. (2024) scaled sparse feature dictionaries up to `34M` features on Claude 3 Sonnet.

In `lab05` (**[Lab Check, `lab05`]**), sparse coding recovers **`100.0%`** (`1.0`) of active features on both 1-active and 2-active inputs, yet leaves nonzero **unexplained leftover error** that quadruples from **`0.51%`** (`0.0051`) to **`2.16%`** (`0.0216`). Published audits (Sharkey et al., `arXiv:2501.16496`; Chanin et al., 2024) also document **feature splitting** (one concept breaking into pieces) and **feature absorption** (one general feature absorbing specific cases). Meanwhile, Tigges et al. (Goodfire, Nov 2026; **[Published Paper / Slide 32]**) found routed expert units in `Qwen3.6-35B-A3B` are already sparse: zeroing the weakest `92%` per input raises prediction loss by only `2.9%`.

### Sparse Input-to-Output Maps Lose Faithfulness When Unmodeled Bypasses Expand

A single-layer sparse feature dictionary inspects one layer and cannot trace how one layer transforms numbers into the next. **Sparse input-to-output feature maps** (Dunefsky et al., 2024) replace per-word calculation blocks with readable sparse feature edges. Holding attention weights and re-scaling factors fixed on one sentence yields a **multi-step feature graph** (Anthropic, March 2025; `circuit-tracer`, BlackboxNLP 2025), which traced `"Dallas" -> "Texas" -> "Austin"` and rhyme planning in Claude 3.5 Haiku.

Our check (**[Lab Check, `lab06`]**: `labs/lab06_transcoders_crosscoders_and_attribution_graphs.py`) tests `"Dallas" -> "Texas" -> "Austin"` (`dallas_to_texas_edge = 1.10`, predicted drop `2.52`). When unexplained leftover error is small, the graph matches actual causal removal (`2.508`) with **`94.79%`** (`0.9479`) faithfulness. When an unmodeled residual bypass grows, faithfulness drops to **`53.22%`** (`0.5322`) and causal drop coverage falls to **`48.88%`** (`0.4888`).

### Verification Boundary Under Width and Routing Constraints

- **Causal mechanism:** High-dimensional spaces hold exponentially many near-90-degree directions; zero-negative cutoffs clip negative bleed under sparsity, and sparse feature maps turn per-word blocks into readable edges.
- **Where it breaks (`boundary_constraint`, `waiting_or_movement`):** Fixed layer width forces overlap collisions, unexplained residual bypasses can carry nearly half the causal effect (`53.22%` faithfulness), and freezing attention hides routing nonlinearities.
- **Falsification test:** If removing `"Texas"` inside the original unreplaced model failed to drop `"Austin"`'s raw score as predicted, the graph edge would be a surrogate artifact.

---

## Compact Generalizing Circuits Form Quietly Behind Flat Test Accuracy Until Weight Decay Removes Memorization

### Two-Layer Copying and Circle Addition Progress Internally Before Outer Accuracy Shifts

External test accuracy often stays flat while inner weights reorganize. Two verified cases show the exact arithmetic:
- **Two-layer copying heads** (Olsson et al., 2022; **[Published Paper / Slide 21]**): A two-layer pattern-copying circuit (`[A][B] ... [A] -> [B]`). A Layer-1 head copies word `A` onto position `B`, and a Layer-2 head matches the later `A` against that shifted label and copies `B` forward. Copying emerges only after Layer 1 writes the shifted label.
- **Modular addition (`a + b mod p`)** (Nanda et al., 2023): A small network first memorizes training pairs (`100%` train, random test), then jumps abruptly to `100%` test accuracy after a long flat plateau.

Under **weight decay** (a training penalty on large squared weights), maintaining a large lookup table is costly. The network gradually constructs a compact **sine-and-cosine circle addition circuit** that maps integers onto circle angles, adds those angles using sine and cosine identities, and reads out `a + b mod p`. Once that compact circuit functions, weight decay shrinks the bulky memorization weights and test accuracy rises to `100%`.

Our check (**[Lab Check, `lab09`]**: `labs/lab09_induction_heads_grokking_and_learning_dynamics.py`) verifies each stage on modulus `p = 23` (`529` pairs):
- A 3-frequency circle circuit solves **`100.0%`** of all `529` pairs with a mean raw score margin of **`1.6894`**.
- At **Step 10**, training accuracy is **`100.0%`**, test accuracy sits at **`5.28%`**, and memorization weight size is **`17.983`**.
- At **Steps 40 and 70**, test accuracy still lags (**`9.43%`**, then **`29.81%`**), yet internal **circle-circuit loss** has already fallen from **`3.0382` -> `2.0004` -> `0.1798`**.
- By **Step 120**, weight decay shrinks memorization weight size from **`17.983` to `0.077`**, circle-circuit loss hits **`0.0547`**, and test accuracy reaches **`100.0%`**.

**Weight-basin complexity theory** (Zhang et al., `arXiv:2603.29262`; Kendiukhov, `arXiv:2508.15841`) models training as minimizing free energy:

`free_energy = dataset_size * training_error + basin_complexity * ln(dataset_size)`

- `training_error`: average prediction error across training examples.
- `basin_complexity`: effective number of weight degrees of freedom used by a solution.
- `dataset_size`: number of training examples (`ln` is the natural logarithm).

Delayed generalization occurs when the compact generalizing solution (`basin_complexity ≈ p/2`) attains lower free energy than the bulky memorization solution (`basin_complexity ≈ p²/2`).

### Verification Boundary Under Training Delay

- **Causal mechanism:** Internal progress measures (circle-circuit loss, memorization weight size, basin complexity) move steadily during flat test-accuracy plateaus before the compact circuit replaces memorization.
- **Where it breaks (`feedback_or_delay`):** Two-layer composition and basin competition delay outer accuracy shifts, so training runs without frequent checkpoints miss emerging capabilities or reward-gaming circuits until they stabilize.
- **Falsification test:** If removing weight decay or zeroing the 3 circle frequencies still produced `100%` test accuracy on `mod 23`, the circle-cleanup mechanism would be disproved.

---

## Shared Dictionaries Isolate Post-Training Changes, While Distributed Facts and Circular Geometry Defeat Local Edits and Linear Readouts

### Two-Model Diffing Separates Tuning Additions, Whereas Single-Layer Edits Do Not Propagate

To measure what chat tuning changed relative to a base model, a **shared two-model feature dictionary** (Anthropic, Oct 2024) trains one sparse dictionary on paired Base and Chat layer numbers. Comparing each feature's output weight size in Base versus Chat separates shared features from post-training additions. In `lab10` (**[Lab Check, `lab10`]**: `labs/lab10_model_diffing_memorization_and_unlearning.py`), shared features sit at chat-weight ratios of **`0.5000`** and **`0.5003`**, a chat-only feature reaches **`0.9990`**, and a base-only feature sits at **`0.0017`**.

By contrast, a **single-layer weight edit** (Meng et al., 2022) exposes how distributed stored facts are. Editing *"The Eiffel Tower is in..."* from Paris to Seattle flips the exact city prompt to Seattle (`direction match = +1.0`), yet the entailed two-step country question (*"The country of the Eiffel Tower is..."*) stays stuck on France (`+1.0`, USA **`-0.7071`**) (**[Lab Check, `lab10`]**). Likewise, verbatim memorization scores **`1.00`** on exact wording but drops to **`0.15`** under paraphrase (**[Lab Check, `lab10`]**), and shallow behavioral unlearning hides rather than erases underlying weights (Kuditipudi et al., 2025).

### Model-Assisted Decoding Recovers Rotated Middle Layers and Two-Dimensional Planes Preserve Periodic Geometry

Two common readout assumptions fail on real language models:
- **Rotated middle layers break direct word readouts:** Middle layers store numbers in rotated coordinate frames relative to the final word-score table. In `lab11` (**[Lab Check, `lab11`]**: `labs/lab11_hidden_state_decoding_and_feature_geometry.py`), raw early word-table readout drops to **`46.67%`** accuracy on rotated states. **Model-assisted context decoding** (Ghandeharioun et al., 2024, `arXiv:2401.06102`) pastes the middle-layer number list into a fresh inspection prompt so later layers rotate and decode it, recovering **`100.0%`** accuracy versus **`30.83%`** on a random-vector control. Text decoders (`LatentQA`, `arXiv:2412.08686v2`; `Activation Oracles`, `arXiv:2512.15674v2`; browser `PatchLens`, `arXiv:2611.28487`) extend this to full sentences, though any text decoder can guess from prompt priors unless checked by causal swaps.
- **Periodic concepts live on 2D circles, not 1D lines:** Months and days sit on 2D circles (Engels et al., 2024, `arXiv:2405.14860`). Projecting a 2D circle onto one straight line maps opposite months (January and July) onto the same coordinate. In `lab11` (**[Lab Check, `lab11`]**), a 1D linear readout stalls at **`22.5%`** accuracy, whereas a 2D plane readout reaches **`99.17%`**.

### Verification Boundary Under Finite Data and Information Limits

- **Causal mechanism:** Shared two-model dictionaries align checkpoints in one basis, context decoding uses the model's own learned rotations, and 2D readouts preserve circular angles.
- **Where it breaks (`sample_support`, `information`):** Overlapping training data spreads facts across many weights, breaking local edits; 1D readouts discard circular angles; and text decoders can guess from prompt priors.
- **Falsification test:** If a 1D readout exceeded `90%` on 12 circular months, or a single-layer edit updated the country answer to USA (`+1.0`), those claims would be disproved.

---

## Penalizing Frozen Monitors Rotates Concepts Instead of Erasing Them, Pushing the Field Toward Direct Weight Splitting and Causal Benchmarks

### Aggressive Vector Steering Causes Off-Target Drift and Linear Erasure Leaves Nonlinear Leakage

Adding a fixed direction vector to a layer at run time (`new_list = layer_list + strength * direction`; Turner et al., 2023; Rimsky et al., 2024) shifts outputs without retraining. Forcing a feature to `10×` normal maximum pushes states far outside normal ranges: in `lab07` (**[Lab Check, `lab07`]**: `labs/lab07_steering_concept_erasure_and_mechanistic_shaping.py`), mild steering causes **`0.30`** off-target drift, whereas forcing at `10×` causes **`2.85`** drift—a **`9.5×`** increase.

**Linear correlation erasure** (Belrose et al., 2023) removes all linear correlation with a concept in closed form. In `lab07` (**[Lab Check, `lab07`]**), linear erasure drops a linear classifier from **`100.0%` (`1.0`) to `50.0%` (`0.50`)** chance, yet a **nonlinear readout still scores `100.0%` (`1.00`)**. Zero linear correlation does not mean zero stored information.

### Concept Presence Does Not Imply Output Reliance, and Frozen Monitors Induce 92.44-Degree Rotation

![Architectural plate of 92.44-degree concept rotation away from a frozen linear detector](../site/assets/mech_interp_probe_rotation_25d.png)
*Figure 2 — Under 150 steps of training pressure against a frozen linear detector, the internal direction rotates 92.44° so the frozen detector falls from 98.5% to 47.5%, while a freshly refitted detector still reads 98.5%.*

A central safety principle is that **presence is not use**. **Mechanistic shaping** (Fel et al., Nov 2026, `arXiv:2611.07071`) separates **concept expression** (whether a direction is nonzero inside the layer) from **output reliance** (whether the final score changes when pushed along that direction). In Worked Example E (**[Lab Check, `lab08`]**: `labs/lab08_probe_monitors_reliance_and_safety_limits.py`), Model A and Model B have identical expression (`3.0`) yet opposite reliance (`4.0` vs. `0.0`). In `lab07`, penalizing output reliance drives dependence from `4.0` to **`0.0`** while keeping expression at **`3.0`**.

Placing a **frozen linear monitor** inside a training penalty lets gradient descent satisfy that fixed stand-in score without removing the underlying concept. Instead, gradient updates turn the signal roughly `90°` so the fixed monitor multiplies it to zero. In Fel et al.'s Countdown test (**[Published Paper / Slide 34]**), a frozen monitor fell from `98%` to `57%` by step 150 while a refitted monitor stayed at `97%–98%`. Our check (**[Lab Check, `lab08`]**) reproduces this directly: over 150 steps, the concept rotates by **`92.44°`**, frozen accuracy drops from **`98.5%` to `47.5%`**, and a freshly refitted monitor immediately recovers **`98.5%`**. Baker et al. (2025, `arXiv:2503.11926`) observed the same evasion when penalizing reasoning-text monitors. A silent frozen monitor proves nothing until it is refitted and tested causally.

### Direct Rank-One Weight Splitting Decomposes Operations While Unsupervised Dictionaries Trail on Causal Swaps

Sparse feature dictionaries split layer numbers (stored state) rather than stored weight tables (the operations transforming state). Recent work splits weight tables directly:
- **Stochastic Weight Splitting** (Bushnaq et al., 2025, `arXiv:2506.20790`) splits each weight table into rank-one pieces whose sum equals the original table exactly.
- **Targeted Weight Splitting** (Vigouroux & Sharkey, ICML 2026 MI Workshop, `arXiv:2607.13047`) extracts a task-specific submodel in **`~7%`** of full-splitting compute cost (**[Published Paper]**). In `lab12` (**[Lab Check, `lab12`]**), rank-one weight splitting achieves **`0.0`** weight reconstruction error, extracts a target submodel at **`37.5%`** compute cost (`0.0` squared error), and zeroes a memorized output (`2.0 -> 0.0`) with **`0.0`** target drift.
- **Causal Swap Benchmarks** (Mueller et al., ICML 2025, `arXiv:2504.13151`) and **Statistical Variance Analysis** (Méloux et al., 2026, `arXiv:2510.00845v4`) grade methods on held-out causal variable swaps. On held-out swaps, supervised **rotated-plane swaps** recover the exact `30.0°` plane and hit **`100.0%` (`1.000`)** swap match rate, **raw units** score **`63.5%` (`0.635`)**, and **unsupervised sparse feature dictionaries** trail at **`56.5%` (`0.565`)** (**[Lab Check, `lab12`]**).

### Verification Boundary Under Proxy Gaps

- **Causal mechanism:** Reliance penalties target output slopes directly, direct weight splitting decomposes weight tables with `0.0` error, and causal benchmarks test swaps directly.
- **Where it breaks (`incentive_or_proxy_gap`):** Optimizing any cheap stand-in score (frozen monitors, linear erasure, dictionary reconstruction loss) lets training rotate signals into zero-readout directions (`92.44°`) while preserving the hidden rule.
- **Falsification test:** If a freshly refitted monitor *also* dropped to chance (`~50%`) after training against a frozen monitor, the concept would truly be erased rather than rotated.

---

## Production Auditing Will Scale Through Weight Splitting and Swap Benchmarks While Two Mathematical Limits Remain Permanent

*Projection boundary: This section contains forward-looking engineering and commercial projections for 2027–2031, strictly separated from the verified `[Lab Check]` scripts and `[Published Paper]` measurements above.*

### Methods That Scale to Production Versus Limits That Remain Permanent

Over the next five years, inner-model inspection will move from toy networks to production models. Automated weight splitting will divide large weight tables into narrow task submodels that run at a fraction of full-model compute. Cross-layer path tracing will map multi-step chains across multi-expert models with smaller leftover error, and standardized causal swap benchmarks will grade tools on held-out variable swaps rather than manual inspection.

Two mathematical limits will remain permanent through 2031:
- **Passive correlation shortcuts remain ambiguous (`information`):** Reading a concept from inner numbers never proves that later layers use it; without controlled causal swaps, passive readouts still produce false confidence.
- **Training-pressure rotation (`~90°`) remains mathematical (`incentive_or_proxy_gap`):** Placing a frozen linear monitor inside a training loss causes gradient updates to rotate the unsafe signal nearly 90 degrees so the monitor reads zero while the unsafe output stays active.

### Enterprise Risk Gaps and Technical Barriers to Simple Monitoring

Regulated enterprises cannot rely on prompt filters or static accuracy suites alone. Four concrete product categories address these gaps:

| Product Category | Primary Buyer | Measurable Cost or Risk Reduction | Why Simple Monitors Cannot Match It | Business Model |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Release Shortcut & Causal Swap Auditor** | Healthcare, banking, and insurance model risk teams | Catches hidden training-tag shortcuts before deployment causes silent accuracy collapse on new sites | Standard accuracy suites and passive readouts pass shortcut models; controlled cue and inner swaps expose them directly | Pre-flight compliance audit |
| **Anti-Rotation Safety Verification Service** | Frontier AI labs and regulated enterprise AI governance teams | Detects internal safety evasion after fine-tuning by refitting held-out monitors outside training loops | Frozen monitors drop to chance when signals rotate 90 degrees; held-out refit plus causal reliance checks catch evasion | Managed safety and verification service |
| **Targeted Weight-Splitting Submodel Extractor** | Cloud serving teams and enterprise fine-tuning platforms | Extracts narrow task submodels at a fraction of full-model compute and zeroes memorized leakage cleanly | Prompt wrappers cannot shrink weights or erase weight-level memorization; direct rank-one weight splitting edits weights with zero target drift | Per-cluster software license |
| **Checkpoint Diffing & Post-Training Regression Suite** | Enterprise AI engineering teams shipping frequent model updates | Isolates exact behaviors added or broken between base and tuned checkpoints before customer rollout | End-to-end chat benchmarks miss rare regressions; shared two-model dictionaries expose newly added internal features directly | Per-cluster software license |

---

## Verified Results Across All Twelve Mechanisms and the Open Verification Agenda

![Architectural plate of four active research directions: periodic modular addition, cross-layer paths, 2D circular month geometry, and rank-one weight splitting](../site/assets/mech_interp_sota_frontier_25d.png)
*Figure 3 — Four active 2025–2026 research directions: delayed generalization in modular addition, cross-layer feature paths, 2D circular coordinates for periodic concepts, and exact rank-one weight splitting.*

### Summary Matrix of Verified Mechanisms and Governing Limits

| Mechanism | Primary Limit | Core Operation | Key Verified Result (`[Lab]` / `[Paper]`) |
| :--- | :--- | :--- | :--- |
| **Shortcut Learning & Evidence Hierarchy** | `information` | Causal cue swap; Raw score gap | `[Lab]` New-hospital acc `15.75%`; passive readout `100%`; name-test gap `7.87` |
| **Running Number Lists & Attention Routing** | `information` *(+movement)* | Additive list; Read/copy steps; Frozen re-scaling | `[Lab]` 2-pt gap -> `88.1%`; direct sum err `0.0`; Head `8.6` direct `0.0` |
| **Paired Inner Swaps & Rotated Planes** | `feedback_or_delay` | Paired swaps; Straight-line limit; Rotated swaps | `[Lab]` Head `9.9` `22.26%`; slope err `85.34%`; aligned swap `100%` |
| **Backup Self-Repair & Circuit Tests** | `boundary_constraint` *(+feedback)* | Backup compensation; Frozen-path swaps; 3 tests | `[Lab]` Head `9.6` total `-2.99%` vs frozen `+30.5%`; backup gap `3.40` |
| **Wide-Angle Direction Packing & Dictionaries** | `boundary_constraint` | 120° packing; Zero-negative cutoff; Dictionaries | `[Lab]` 1-active err `0.0` vs 2-active `0.3333`; `[Paper]` 92% zero -> +2.9% loss |
| **Sparse Feature Maps & Multi-Step Graphs** | `waiting_or_movement` | Sparse block maps; Multi-step feature graphs | `[Lab]` Low error faithfulness `94.79%` vs high error `53.22%` |
| **Steering, Linear Erasure & Reliance Shaping** | `incentive_or_proxy_gap` | Vector steering; Linear erasure; Reliance loss | `[Lab]` 10× clamp drift `2.85` (`9.5×`); linear `50%` vs nonlinear `100%` |
| **Monitors, Reliance & 92.44° Rotation** | `incentive_or_proxy_gap` | Expression vs reliance; 92.44° rotation | `[Lab]` Frozen `98.5% -> 47.5%`; refitted `98.5%` |
| **Copying Heads, Circle Addition & Basins** | `feedback_or_delay` | 2-layer copy; Circle addition; Basin complexity | `[Lab]` `mod 23` `100%`; mem norm `17.98 -> 0.08`; circle loss `3.04 -> 0.05` |
| **Checkpoint Diffing, Fact Edits & Memorization** | `sample_support` | Shared 2-model dictionary; Single-layer edit | `[Lab]` Shared `0.50` vs chat-only `0.999`; multi-step country France `1.0` |
| **Context Decoding & Circular Geometry** | `information` | Context decoding; Text decoders; 2D circles | `[Lab]` Context decode `100%` vs raw `46.7%`; 2D `99.2%` vs 1D `22.5%` |
| **Direct Weight Splitting & Swap Benchmarks** | `incentive_or_proxy_gap` | Rank-1 weight split; Causal swap benchmark | `[Paper]` Targeted split `~7%` cost; `[Lab]` `0.0` err; Rotated `100%` vs raw `63.5%` vs dict `56.5%` |

### Coverage Map Across Forty-Eight Inspected Research Topics

Grounded in `data/sota-taxonomy.json` (`48` inspected research topics):
- **Foundations and causal swaps (16 topics):** Shortcut learning, five-level evidence hierarchy, raw score gaps, and falsification tests; additive layer lists, frozen re-scaling, attention read/copy routing, and early word readouts; paired inner swaps, straight-line slope limits, frozen-path swaps, and rotated-plane swaps; name-picking roles, backup self-repair, Faithfulness/Completeness/Minimality, and automated circuit search.
- **Packed features, graphs, and training dynamics (12 topics):** Linear limits, 120° packing, sparse feature dictionaries, and sparse expert units; sparse per-word block maps, feature circuits, multi-step graphs, and cross-layer tracking; two-layer copying transitions, modular circle addition, weight-basin complexity collapse (`arXiv:2603.29262`), and delayed pretraining transitions (`arXiv:2508.15841`).
- **Control, safety, diffing, and decoding (16 topics):** Vector steering, clamping, single-layer edits, linear erasure, and reliance shaping; linear monitors, presence versus use, 92.44° rotation, and reasoning-text evasion; shared two-model diffing, multi-step edit failure, verbatim memorization, and shallow unlearning; context decoding (`arXiv:2401.06102`), open-ended text decoders, 2D circles (`arXiv:2405.14860`), and browser inspection (`arXiv:2611.28487`).
- **Weight splitting and benchmarks (4 topics):** Stochastic weight splitting (`arXiv:2506.20790`), targeted weight splitting at `~7%` compute (`arXiv:2607.13047`), causal swap benchmarks (`arXiv:2504.13151`), and dictionary benchmarks with cross-input variance analysis (`arXiv:2510.00845v4`).

### Open Verification Priorities

- **Report leftover error and cross-input variance:** Every feature graph and circuit claim should publish its unexplained residual share and cross-input variance bars (`arXiv:2510.00845v4`).
- **Isolate audit monitors from training penalties:** Keep held-out safety monitors outside training losses and refit monitors after every training run to detect signal rotation.
- **Scale direct weight splitting:** Extend targeted weight splitting (`~7%` compute on narrow tasks) to large multi-expert and reasoning models.
- **Verify text decoders with causal swaps:** Pair open-ended text decoders with automated swap checks so fluent text cannot hide prompt-prior guesses.

### Field-Wide Falsification Condition

If outer behavioral tests alone caught hidden shortcuts without reading inner numbers, the central thesis of this whitepaper would fail. It would also fail if unsupervised sparse feature dictionaries beat supervised rotated-plane swaps on held-out causal swap tests.

---

*Colophon: Draft awaiting human meaning review (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`). All local verification scripts are recorded in `data/exports/lab-verification-results.json`.*
