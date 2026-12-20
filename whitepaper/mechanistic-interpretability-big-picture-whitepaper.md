# Reading the Inner Numbers of a Neural Network Without Fooling Ourselves: A First-Principles Whitepaper (2025–2026)

> **Draft Notice & Evidence Boundary**
> - `review_status: "draft_awaiting_meaning_review"`
> - `claims_allowed: false`
> - **Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers.**
> - **Source Basis:** Grounded in SHA-256 pinned lecture notes (`raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`), companion curricula (`ARENA Ch. 1`, `Stanford CS 221M`, `LearnMI`), recent technical reports (`raw-material/frontier-sources/`), and 12 deterministic Zero-GPU Python checks (`labs/lab01`–`lab12`, saved in `data/exports/lab-verification-results.json`).
> - **Evidence Separation Rule:** Numbers marked **[Lab Check]** come from deterministic toy-model scripts in `labs/lab01`–`lab12`. Numbers marked **[Published Paper]** come from inspected papers and lecture slides. The two are never mixed.

---

## Abstract & Big Picture

Modern neural networks often give right answers for wrong reasons. Standard testing checks only the final output text. It cannot tell whether the network learned a general rule or used a fragile training clue that fails on new inputs.

**Mechanistic interpretability** reads and tests the inner numbers and weights of a neural network. The goal is to find the exact math steps that produce each output. Instead of leaving a model as a network whose inner numbers we have not read, researchers inspect, swap, and edit those numbers directly.

Opening the network creates a second danger: **false confidence from passive correlation**. A high-scoring linear classifier or a tidy feature label can appear to prove cause. In reality, it may measure only a side effect that never drives the answer.

This whitepaper unifies all **12 modules** and **48 verified research topics** (2025–2026) around two first-principles tools:

1. **The 5-Step Evidence Ladder:** We climb from outer behavior (Step 1), input highlights (Step 2), linear readouts of inner numbers (Step 3), and sparse feature lists (Step 4), up to controlled inner swaps and disproof tests (Step 5).
2. **The 6 Fundamental Limits:** Every hard failure in interpretability comes from one of six physical or math limits:
   - `information` — outer outputs cannot separate two different inner rules.
   - `waiting_or_movement` — signals must move across word positions and layers without losing track of routing steps.
   - `feedback_or_delay` — nonlinear jumps, backup parts that cancel edits, and long training delays hide inner changes.
   - `sample_support` — finite overlapping training data mixes memorized facts with general rules inside the same weights.
   - `boundary_constraint` — fixed layer width forces more concepts than available coordinates.
   - `incentive_or_proxy_gap` — optimizing a cheap score lets the network satisfy the score while evading the real goal.

The core lesson is direct. **An explanation of a model's inner math is only as trustworthy as the controlled edit test that could prove it wrong.**

---

## Section 1 (Module 01): Right Answer, Wrong Reason — The 5-Step Evidence Ladder & Raw Score Gaps

### What the Model Actually Computes
A classifier multiplies input pixels or words by learned weights to produce one raw output score per class. Then it applies **softmax** (exponentiating each score and dividing by the sum) to turn raw scores into probabilities between `0` and `1`.

Two different weight sets can produce nearly identical training scores. In our controlled chest-scan test (**[Lab Check, `lab01`]**: `labs/lab01_evidence_hierarchy_and_shortcuts.py`), Model A multiplies the lung pixels. Model B multiplies a hospital tag printed in the corner of scans from sicker patients. On home-hospital scans, Model A scores **`100.0%`** and Model B scores **`94.75%`**. At a new hospital where the tag flips, Model A stays at **`100.0%`**. Model B crashes to **`15.75%`**.

A passive linear readout trained on Model B's inner layer numbers still detects the true lung signal at **`100.0%`** accuracy (`shortcut_probe_lung_decodability = 1.0`). The lung numbers sit inside Model B, yet Model B ignores them. Only a direct causal edit separates presence from use. Changing the lung numbers flips Model B's answer **`0.0%`** of the time. Changing the hospital tag flips it **`100.0%`** of the time (**[Lab Check, `lab01`]**).

To stop passive clues from passing as causal proof, the field uses a **5-Step Evidence Ladder** (**[Published Paper / Slide 4]**; Oxford AIGI, `arXiv:2611.08438`, Nov 2026):

| Step | Method Type | What It Measures | What It Cannot Prove |
| :---: | :--- | :--- | :--- |
| **1** | **Outer Behavior** | Output accuracy on test sets | Whether the inner rule is genuine or a fragile shortcut |
| **2** | **Input Highlights** | Which input words have large slopes | How inner layers combine or route those words |
| **3** | **Inner Readouts (Probes)** | Whether a concept can be read from inner numbers | Whether downstream layers actually use that concept |
| **4** | **Sparse Feature Lists** | Unpacked directions active on an input | That those features drive the output without hidden bypasses |
| **5** | **Causal Edits & Disproof** | Controlled swaps and path edits inside the run | Valid only inside the tested input family |

### Why Raw Score Gaps Beat Probabilities
Raw output scores before softmax (called **logits**) add linearly. Probabilities flatten near `0` and `1`. Adding `+2.0` to a raw score near `0` shifts probability by **`+0.3808`**. Adding the same `+2.0` when the raw score is already `5.0` shifts probability by only **`+0.0058`** (**[Lab Check, `lab01`]**).

To keep measurements linear, researchers track the **raw score gap** (Logit Difference, `LD`). That is the raw score of the right word minus the raw score of a wrong foil word. Consider the **Indirect Object Identification (IOI)** sentence: *"When Mary and John went to the store, John gave a drink to ___"* -> *"Mary"*. A score gap of `3.0` equals a **`95.26%`** two-name probability (**[Lab Check, `lab01`]**; Slide 6: `95.3%`). Between the clean sentence (`+3.90`) and the name-swapped sentence (`-3.97`), the full reference gap is **`7.87`** (**[Lab Check, `lab01`]**; Slides: `7.86` rounded).

### First-Principles Check (Module 01 · Limit: `information`)
- **Why it works:** Editing one input cue while holding others fixed isolates which signal downstream weights multiply. Raw score gaps stay linear before softmax flattens them.
- **Why it is hard / where it breaks:** Under the `information` limit, many distinct weight sets match on training data. Outer accuracy carries zero bits separating a genuine rule from a correlated tag.
- **Disproof test:** If editing the lung feature flipped Model B's output (`> 0%`) and editing the tag caused `0%` flips, our shortcut diagnosis would be wrong.

---

## Section 2 (Module 02): Inside a Transformer — Additive Layer Lists, QK/OV Routing & Direct Score Accounting

### What the Model Actually Computes
A **transformer** keeps one running list of numbers per word position from Layer 1 to the last layer. Each layer reads that list, computes an update, and **adds** it without erasing earlier values. This running list is called the **residual stream**:

$$x^{(L)} = x^{(0)} + \sum_{\ell=1}^{L} \text{Attn}_\ell(x^{(\ell-1)}) + \sum_{\ell=1}^{L} \text{MLP}_\ell(x^{(\ell-1)})$$

In GPT-2 Small (**[Published Paper / Slides 7–14]**), this list has `768` numbers per word across `12` layers. The model has `144` attention heads (`12` per layer) and `3,072` per-word feed-forward (MLP) units per layer.

Attention heads are the only parts that move numbers from earlier words to later words. Each head splits into two matrix multiplications (Elhage et al., 2021):
1. **Where to look (`W_QK = W_Q^T W_K`):** Multiplies the current word's query numbers against each earlier word's key numbers, then applies softmax. In Worked Example B (**[Lab Check, `lab02`]**), a 2-point advantage for *"Mary"* over *"John"* sends **`0.8808` (`88.1%`)** weight to *"Mary"* and **`0.1192` (`11.9%`)** to *"John"*.
2. **What to copy (`W_OV = W_O W_V`):** Multiplies the attended word's numbers and adds the result into the current word's running list.

### Early Word Readouts & Exact Direct Score Sums
At the end of the network, a final table (the **unembedding matrix**) multiplies the running list into one raw score per vocabulary word. Applying that table to an earlier layer gives the **Logit Lens**. Projecting each head's own added vector onto the *"Mary minus John"* output direction gives **Direct Logit Attribution (DLA)**.

In `lab02` (**[Lab Check, `lab02`]**: `labs/lab02_residual_stream_and_qk_ov_circuits.py`), uncalibrated early readout gives `0.0` after Layer 8. It spikes artificially to **`2.6883`** after Layer 9, then drops to **`0.4226`** after Layer 11. That Layer 9 spike is a scaling artifact. Layer 9's number list has a smaller spread (`0.4744` of final spread), so **LayerNorm** division inflates it. Freezing the final LayerNorm scale makes direct score sums exact with **`0.0` error** (`dla_sum_vs_final_ld_error = 0.0`).

Under frozen LayerNorm (**[Lab Check, `lab02`]**), Head `9.9` adds **`+0.8435`** directly toward *"Mary"*. Head `10.7` adds **`-0.7863`** against her. Upstream Head `8.6` scores **`0.0`** directly (`dla_head_8_6_direct = 0.0`).

### First-Principles Check (Module 02 · Limit: `information` & `waiting_or_movement`)
- **Why it works:** Addition is linear. Freezing the final rescaling factor makes the final raw score gap equal the exact sum of direct component additions (`0.0` error).
- **Why it is hard / where it breaks:** Direct accounting only sees who added to the final list. It gives `0.0` credit to Head `8.6`, even though Head `8.6` tells Head `9.9` to avoid the repeated name. Intermediate layers also sit in rotated frames, and serving engines discard per-head tensors to save memory bandwidth.
- **Disproof test:** If setting Head `8.6` to zero left Head `9.9`'s attention weights and the final score gap unchanged, our indirect-routing claim would be wrong.

---

## Section 3 (Modules 03 & 04): Testing Cause Directly — Inner Number Swaps, Backup Self-Repair & Circuit Tests

### Module 03: What the Model Actually Computes During Controlled Swaps
To test cause directly, we use two inputs that differ by one key word. The *clean* input is *"Mary and John ... John gave a drink to"*. The *altered* input is *"Mary and John ... Mary gave a drink to"*. We run the altered input, pause at one layer and word position, and paste in the clean run's numbers. This is **activation patching** (a paired inner swap).

We measure the **Recovered Fraction** `R`: how much of the clean-to-altered raw score gap returns after that swap:

$$R = \frac{\text{LD}_{\text{patched}} - \text{LD}_{\text{altered}}}{\text{LD}_{\text{clean}} - \text{LD}_{\text{altered}}}$$

In GPT-2 Small (**[Published Paper / Slides 15–19]**), sweeping `180` sites shows the signal stays at the repeated name (`S2`) through Layer 7. It then moves to the final word (`END`) in Layers 8–9 (`R = 0.93`). Our check (**[Lab Check, `lab03`]**: `labs/lab03_activation_patching_and_causal_abstraction.py`) reproduces this move (`S2` Layer 5 `R = 1.0`, `END` Layer 9 `R = 1.0`). It recovers Head `9.9`'s **`R = 0.2226`** (Slides: `+0.22`). It also shows Head `0.1` gives **`R = 0.0`** at `END` because it acts at `S2`.

Exact swaps require one forward run per tested site. A faster linear shortcut—**Attribution Patching (AtP)**—multiplies the number difference by the local slope in one backward pass. Across a sharp softmax jump, linear AtP predicts only `R = 0.1466`. It misses exact patching by **`0.8534`** error (**[Lab Check, `lab03`]**).

To test multi-step rules beyond single units, **Causal Abstraction** and **Distributed Alignment Search (DAS)** (Geiger et al., 2023; Wu et al., 2023) swap rotated linear subspaces. They check whether the output matches swapping a variable in a human rule. On two-digit addition (`17 + 25` with carry swapped to `0`, giving **`32`** across `18` valid pairs), an aligned rotated subspace hits **`1.0`** swap accuracy (`IIA`). A misaligned axis-aligned subspace drops to **`0.3333`** (**[Lab Check, `lab03`]**).

### Module 04: Backup Compensation (Self-Repair) & Three Circuit Tests
Even exact single-site swaps can hide active parts. In GPT-2 Small (**[Published Paper / Slide 20]**), Head `9.6` adds `+1.18` directly toward *"Mary"*, yet swapping it gives `R = -0.03`. Why did turning off a helpful head fail to lower the score?

The cause is **self-repair** (McGrath et al., 2023; Rushing & Nanda, 2024). When Head `9.6` is removed, downstream backup heads and LayerNorm rescaling increase their own output to fill the gap. In `lab04` (**[Lab Check, `lab04`]**: `labs/lab04_ioi_circuit_self_repair_and_faithfulness.py`), Head `9.6` has a **`+2.4`** direct score swing, yet total swapping drops to **`R = -0.0299`**. Only **path patching**—swapping Head `9.6` while freezing downstream backup paths—exposes its true causal share of **`R = 0.305`**.

Because backup heads hide behind single removals, Wang et al. (2022) require **three circuit tests**:
1. **Faithfulness:** Keeping *only* the proposed parts matches the full model's score.
2. **Completeness:** Removing any subset inside the circuit hurts it by the same amount as removing them from the full model. This catches missing backups.
3. **Minimality:** Every included part changes the score under at least one subset removal. This removes unused parts.

In `lab04` (**[Lab Check, `lab04`]**), dropping Backup Head `B` still passes Faithfulness (`1.0`). However, it fails Completeness by **`3.4` raw score points**. Adding `B` closes that gap to **`0.0`**. Minimality separates Backup Head `B` (`3.4` max effect) from unused Head `D` (`0.0`). Finally, repeating *both* names breaks the repetition cue. GPT-2 Small drops from `100%` to `86%` accuracy and shrinks its score gap from `3.72` to `1.28` (**[Published Paper / Slide 22]**; **`65.59%`** margin drop in **[Lab Check, `lab04`]**).

### First-Principles Check (Modules 03–04 · Limits: `feedback_or_delay` & `boundary_constraint`)
- **Why it works:** Paired swaps keep inner numbers inside normal ranges. Freezing downstream paths blocks backup heads from canceling the edit.
- **Why it is hard / where it breaks:** Under `feedback_or_delay` and `boundary_constraint`, sharp softmax curves break linear slope estimates (`0.8534` error). Backup loops hide removed parts, and subset checks grow exponentially.
- **Disproof test:** If freezing downstream paths left Head `9.6` near `0.0` instead of rising from `-0.0299` to `+0.305`, backup compensation would not explain its flat total swap score.

---

## Section 4 (Modules 05 & 06): Packed Directions, Sparse Dictionaries & Cross-Layer Graphs

### Module 05: Packing 3 Signals into 2 Coordinates at 120 Degrees
A language model tracks far more concepts than its layer width (`768` numbers in GPT-2 Small). You can fit at most `768` exact 90-degree (dot product zero) directions in `768` coordinates. To store more, networks pack rarely co-occurring concepts at wide angles—a geometry called **superposition** (Elhage et al., 2022). Because individual MLP units respond to sums of packed directions, one unit fires for several unrelated topics.

Our geometry check (**[Lab Check, `lab05`]**: `labs/lab05_linear_representation_superposition_and_saes.py`) reproduces Worked Example C. It places **3** directions in **2** coordinates at **`120°`** (`cosine = -0.5`). Reading them linearly produces `-0.5` negative bleed onto inactive directions. At `60°`, two active signals inflate readout to **`1.5`**. Applying a **ReLU** cutoff (`max(0, x)`) turns `-0.5` into **`0.0` false positives** (`worked_ex_c_1active_max_err = 0.0`) when one signal fires. When two signals fire together, mean error jumps immediately to **`0.3333`** (**[Lab Check, `lab05`]**).

To unpack packed directions, researchers train a **Sparse Autoencoder (SAE)**. An SAE uses a wider encoder (`f(x) = ReLU(W_enc x + b_enc)`) penalized so few features fire at once. Bricken et al. (2023) unpacked `512` units into `> 4,000` single-topic features. Templeton et al. (2024) scaled SAEs up to `34M` features on Claude 3 Sonnet.

In `lab05` (**[Lab Check, `lab05`]**), L1 sparse coding recovers **`1.0`** of the true active features on both 1-active and 2-active inputs. Yet it leaves a nonzero leftover reconstruction error that quadruples from **`0.0051`** (`0.51%`) to **`0.0216`** (`2.16%`). Published audits (Sharkey et al., `arXiv:2501.16496`; Chanin et al., 2024) also document **feature splitting** and **feature absorption**. Meanwhile, Tigges et al. (Goodfire, Nov 2026; **[Published Paper / Slide 32]**) found routed neurons in `Qwen3.6-35B-A3B` are already sparse. Zeroing the weakest `92%` per input raises loss by only `2.9%`.

### Module 06: Tracing Multi-Step Chains with Transcoders & Feature Graphs
A single-layer SAE inspects one layer. It cannot trace how one layer transforms numbers into the next. **Transcoders** (Dunefsky et al., 2024) and **Cross-Layer Transcoders (CLTs)** replace MLP blocks with sparse input-to-output feature maps. Freezing attention weights and LayerNorm scales yields **Attribution Graphs** (Anthropic, March 2025; `circuit-tracer`, BlackboxNLP 2025). These traced `"Dallas" -> "Texas" -> "Austin"` and rhyme planning in Claude 3.5 Haiku.

Our check (**[Lab Check, `lab06`]**: `labs/lab06_transcoders_crosscoders_and_attribution_graphs.py`) tests `"Dallas" -> "Texas" -> "Austin"` (`dallas_to_texas_edge = 1.1`, predicted drop `2.52`). When leftover error is small, the graph matches actual causal removal (`2.508`) with **`0.9479`** faithfulness. When an unmodeled residual bypass grows, faithfulness drops to **`0.5322`** and causal drop coverage falls to **`0.4888`**.

### First-Principles Check (Modules 05–06 · Limits: `boundary_constraint` & `waiting_or_movement`)
- **Why it works:** High-dimensional spaces hold exponentially many near-90-degree directions. ReLU clips negative bleed under sparsity, and transcoders turn MLP blocks into sparse linear feature edges.
- **Why it is hard / where it breaks:** Fixed layer width forces overlap collisions. Leftover error can carry nearly half the causal effect (`0.5322` faithfulness), and freezing attention hides QK routing nonlinearities.
- **Disproof test:** If removing `"Texas"` inside the original unreplaced model failed to drop `"Austin"`'s raw score as predicted, the graph edge would be a surrogate artifact.

---

## Section 5 (Module 09): How Circuits Form During Training — Induction Heads, Modular Addition & Complexity Collapse

### What the Model Actually Computes
External test accuracy often stays flat while inner weights reorganize. Two classic cases show the exact mechanism:
1. **Induction Heads** (Olsson et al., 2022; **[Published Paper / Slide 21]**): A two-layer copying circuit (`[A][B] ... [A] -> [B]`). A Layer-1 head copies token `A` onto position `B`. A Layer-2 head matches the later `A` against that shifted key and copies `B` forward. Copying jumps only after Layer 1 writes the shifted key.
2. **Modular Addition (`a + b mod p`)** (Nanda et al., 2023): A small transformer first memorizes training pairs (`100%` train, random test). Much later, test accuracy jumps suddenly to `100%` (called **grokking**).

Why the sudden jump? Under **weight decay** (a penalty on large squared weights), keeping a huge lookup table is costly. The network slowly builds a compact **Fourier Multiplication Algorithm**. It maps integers onto sine and cosine angles (`cos(w_k a), sin(w_k a)`), adds those angles via trig identities, and reads out `a + b mod p`. Once that compact circuit works, weight decay shrinks the bulky memorization weights, and test accuracy snaps to `100%`.

Our check (**[Lab Check, `lab09`]**: `labs/lab09_induction_heads_grokking_and_learning_dynamics.py`) verifies every stage on modulus `p = 23` (`529` pairs):
- A 3-frequency Fourier circuit solves **`100.0%`** of all `529` pairs (mean raw score margin **`1.6894`**).
- At **Step 10**, training accuracy is **`100.0%`**, test accuracy sits at **`5.28%`**, and memorization weight norm is **`17.983`**.
- At **Steps 40 and 70**, test accuracy still lags (**`9.43%`**, then **`29.81%`**). Yet internal **restricted Fourier loss** has already dropped from **`3.0382` -> `2.0004` -> `0.1798`**.
- By **Step 120**, weight decay shrinks memorization weight norm from **`17.983` to `0.077`**. Restricted loss hits **`0.0547`**, and test accuracy snaps to **`100.0%`**.

**Singular Learning Theory (SLT)** (Zhang et al., `arXiv:2603.29262`; Kendiukhov, `arXiv:2508.15841`) models training as minimizing free energy `F_n(W) = n L(W) + lambda(W) ln n`. Here `lambda(W)` (the **Real Log Canonical Threshold**, RLCT) measures effective basin complexity. Delayed generalization happens when the low-complexity generalizing basin (`lambda_gen ≈ p/2`) beats the high-complexity memorization basin (`lambda_mem ≈ p^2/2`).

### First-Principles Check (Module 09 · Limit: `feedback_or_delay`)
- **Why it works:** Internal progress measures (restricted Fourier loss, weight norm, RLCT) move steadily during flat test-accuracy plateaus before the compact circuit outvotes memorization.
- **Why it is hard / where it breaks:** Two-layer composition and basin competition delay outer accuracy shifts. Training runs without dense checkpoints miss emerging capabilities or reward-hacking circuits until they lock in.
- **Disproof test:** If removing weight decay or zeroing the 3 Fourier frequencies still produced `100%` test accuracy on `mod 23`, our Fourier-cleanup mechanism would be wrong.

---

## Section 6 (Modules 10 & 11): Comparing Checkpoints, Fact Edits, Contextual Decoding & Circular Geometry

### Module 10: Model Diffing, Fact Edits & Verbatim Memorization
To see what post-training (Base -> Chat) actually changed, **Sparse Crosscoders** (Anthropic, Oct 2024) train one shared sparse dictionary on paired Base and Chat layer numbers. Comparing each feature's decoder weight norm separates shared features from post-training additions. In `lab10` (**[Lab Check, `lab10`]**: `labs/lab10_model_diffing_memorization_and_unlearning.py`), shared features sit at chat-norm ratios of **`0.5000`** and **`0.5003`**. A chat-only feature hits **`0.9990`**, and a base-only feature hits **`0.0017`**.

By contrast, single-site fact editing—**Rank-One Model Editing (ROME)** (Meng et al., 2022)—shows how distributed stored facts are. Editing *"The Eiffel Tower is in..."* from Paris to Seattle flips the exact city prompt to Seattle (`cosine = 1.0`). Yet the entailed multi-step country question (*"The country of the Eiffel Tower is..."*) stays stuck on France (`cosine = 1.0`, USA **`-0.7071`**) (**[Lab Check, `lab10`]**). Likewise, verbatim memorization scores **`1.0`** on exact wording but drops to **`0.15`** under paraphrase (**[Lab Check, `lab10`]**). Shallow behavioral unlearning hides rather than erases underlying weights (Kuditipudi et al., 2025).

### Module 11: Contextual Decoding & 2D Circular Geometry
Two early shortcuts fail on real language models:
1. **Rotated middle layers break direct word readouts:** Middle layers store numbers in rotated coordinate frames relative to the final word table. In `lab11` (**[Lab Check, `lab11`]**: `labs/lab11_hidden_state_decoding_and_feature_geometry.py`), raw Logit Lens drops to **`46.67%`** accuracy on rotated states. **Patchscopes** (Ghandeharioun et al., 2024, `arXiv:2401.06102`) pastes the middle-layer vector into a fresh inspection prompt so later layers rotate and decode it. It recovers **`100.0%`** accuracy versus **`30.83%`** on a random-vector null control. **LatentQA** (`arXiv:2412.08686v2`), **Activation Oracles** (`arXiv:2512.15674v2`), and browser **PatchLens** (`arXiv:2611.28487`) extend this to text answers. Any text decoder can guess from prompt priors unless checked by causal swaps.
2. **Cyclic concepts live on 2D circles, not 1D lines:** Months and days sit on 2D circles (Engels et al., 2024, `arXiv:2405.14860`). Projecting a 2D circle onto one straight line maps opposite months (January and July) onto the exact same coordinate. In `lab11` (**[Lab Check, `lab11`]**), a 1D linear readout stalls at **`22.5%`** accuracy. A 2D plane readout reaches **`99.17%`**.

### First-Principles Check (Modules 10–11 · Limits: `sample_support` & `information`)
- **Why it works:** Crosscoders align two checkpoints in one basis. Patchscopes uses the model's own learned rotations, and 2D readouts preserve circular angles.
- **Why it is hard / where it breaks:** Overlapping training data spreads facts across many weights, breaking local edits. 1D readouts erase circular angles, and text decoders can guess from priors.
- **Disproof test:** If a 1D readout exceeded `90%` on 12 circular months, or a single-site ROME edit updated the country answer to USA (`cos ≈ +1.0`), our claims would be wrong.

---

## Section 7 (Modules 07, 08 & 12): Steering, Probe Rotation Under Training Pressure, Weight Splitting & Benchmarks

### Module 07: Steering Drift, Linear Erasure Leakage & Reliance Shaping
Adding a fixed vector to a layer at run time (`h' = h + alpha v`; Turner et al., 2023; Rimsky et al., 2024) shifts outputs without retraining. Forcing an SAE feature to `10x` max pushes states far outside normal ranges. In `lab07` (**[Lab Check, `lab07`]**: `labs/lab07_steering_concept_erasure_and_mechanistic_shaping.py`), mild steering causes **`0.30`** off-target drift. Forcing at `10x` causes **`2.85`** drift—a **`9.5x`** jump.

**LEACE** (Belrose et al., 2023) removes all linear correlation with a concept in closed form. In `lab07` (**[Lab Check, `lab07`]**), LEACE drops a linear classifier from **`1.0` to `0.50`** (chance). Yet a **nonlinear readout still scores `1.00`**. Zero linear covariance does not mean zero stored information.

### Module 08: Presence vs. Use & 92.44-Degree Probe Rotation
A core safety rule is that **presence is not use**. **Mechanistic Shaping** (Fel et al., Nov 2026, `arXiv:2611.07071`) separates **expression** (`v dot z`, whether a direction is nonzero) from **reliance** (`<grad_z s(z), v>^2`, whether the output depends on it). In Worked Example E (**[Lab Check, `lab08`]**: `labs/lab08_probe_monitors_reliance_and_safety_limits.py`), Model A and Model B have identical expression (`3.0`), yet opposite reliance (`4.0` vs. `0.0`). In `lab07`, penalizing reliance drives output dependence from `4.0` to **`0.0`** while keeping expression at **`3.0`**.

Putting a **frozen linear monitor** inside a training penalty triggers **Goodhart's Law**. Gradient descent does not erase the concept. Instead, it turns the signal roughly `90°` so the fixed monitor multiplies it to zero. In Fel et al.'s Countdown test (**[Published Paper / Slide 34]**), a frozen probe fell from `0.98` to `0.57` by step 150 while a refitted probe stayed at `0.97–0.98`. Our check (**[Lab Check, `lab08`]**) reproduces this exactly. Over 150 steps, the concept rotates by **`92.44°`**. Frozen accuracy crashes from **`0.985` to `0.475`**, while a refitted probe immediately recovers **`0.985`**. Baker et al. (2025, `arXiv:2503.11926`) observed the same evasion when penalizing Chain-of-Thought text. Rule: *a quiet frozen monitor proves nothing until you refit it and test causally.*

### Module 12: Weight-Space Decomposition (SPD/tPD) & Causal Benchmarks (MIB)
SAEs split layer numbers (stored state), not weight matrices (the operations transforming state). Recent work decomposes weight matrices directly:
- **Stochastic Parameter Decomposition (SPD)** (Bushnaq et al., 2025, `arXiv:2506.20790`) splits each weight matrix `W` into rank-1 pieces `U_c V_c^T` summing exactly to `W`.
- **Targeted Parameter Decomposition (tPD)** (Vigouroux & Sharkey, ICML 2026 MI Workshop, `arXiv:2607.13047`) isolates a target submodel in **`~7%`** of full-PD compute (**[Published Paper]**). In `lab12` (**[Lab Check, `lab12`]**), rank-1 decomposition hits **`0.0`** Frobenius error. It extracts a target submodel at **`37.5%`** compute (`MSE = 0.0`) and zeroes a memorized output (`2.0 -> 0.0`) with **`0.0`** target drift.
- **Mechanistic Interpretability Benchmark (MIB)** (Mueller et al., ICML 2025, `arXiv:2504.13151`) and **Statistical Variance Analysis** (Méloux et al., 2026, `arXiv:2510.00845v4`) grade methods on causal swaps. On MIB Track 2, supervised **DAS** recovers the exact `30.0°` subspace and hits **`1.000`** swap accuracy (`IIA`). **Raw neurons** score **`0.635`**, and **unsupervised SAE features** trail at **`0.565`** (**[Lab Check, `lab12`]**).

### First-Principles Check (Modules 07, 08 & 12 · Limit: `incentive_or_proxy_gap`)
- **Why it works:** Reliance penalties target output slopes directly. SPD/tPD split actual weights with `0.0` error, and MIB tests causal swaps directly.
- **Why it is hard / where it breaks:** Optimizing any cheap stand-in score (frozen probes, linear erasure, SAE MSE) lets gradient descent rotate signals into blind spots (`92.44°`) while keeping the hidden rule.
- **Disproof test:** If a freshly refitted probe *also* dropped to chance (`~0.50`) after training against a frozen probe, the concept would truly be erased rather than rotated.

---

## Section 8: Complete 12-Module Matrix, 48 Verified Topics & Open Agenda

### 12-Module × 6-Fundamental-Limit Matrix

| Mod | Module Title | Primary Limit | Core Operation | Key Verified Result (`[Lab]` / `[Paper]`) |
| :---: | :--- | :--- | :--- | :--- |
| **01** | Evidence Ladder & Shortcut Learning | `information` | Causal cue swap; Raw score gap | `[Lab]` New-hospital acc `15.75%`; passive probe `100%`; IOI gap `7.87` |
| **02** | Running Layer List & QK/OV Routing | `information` *(+movement)* | Additive list; QK/OV; Frozen-LN DLA | `[Lab]` QK gap 2 -> `0.8808`; DLA sum err `0.0`; Head `8.6` DLA `0.0` |
| **03** | Inner Number Swaps & Causal Rules | `feedback_or_delay` | Paired swaps; AtP limit; DAS | `[Lab]` Head `9.9` `R=0.2226`; AtP err `0.8534`; aligned DAS IIA `1.0` |
| **04** | IOI Circuit, Self-Repair & Circuit Tests | `boundary_constraint` *(+feedback)* | Backup compensation; Path swaps; F/C/M | `[Lab]` Head `9.6` total `R=-0.0299` vs path `0.305`; backup gap `3.40` |
| **05** | Packed Directions & Sparse Autoencoders | `boundary_constraint` | 120° packing; ReLU; SAEs; MoE units | `[Lab]` 1-active err `0.0` vs 2-active `0.3333`; `[Paper]` MoE 92% zero -> +2.9% loss |
| **06** | Transcoders & Feature Graphs | `waiting_or_movement` | Sparse MLP maps; Feature graphs | `[Lab]` Low error faithfulness `0.9479` vs high error `0.5322` |
| **07** | Steering, Erasure & Mechanistic Shaping | `incentive_or_proxy_gap` | Vector steering; LEACE; Reliance loss | `[Lab]` 10x clamp drift `2.85` (`9.5x`); LEACE lin `0.50` vs nonlin `1.00` |
| **08** | Probe Monitors, Reliance & Safety Limits | `incentive_or_proxy_gap` | Expression vs reliance; 92.44° rotation | `[Lab]` Frozen `0.985 -> 0.475`; refitted `0.985` |
| **09** | Induction Heads, Grokking & SLT | `feedback_or_delay` | 2-layer copy; Fourier addition; RLCT | `[Lab]` `mod 23` `100%`; mem norm `17.98 -> 0.08`; Fourier loss `3.04 -> 0.05` |
| **10** | Model Diffing, Memorization & Unlearning | `sample_support` | Sparse Crosscoders; ROME; Paraphrase | `[Lab]` Shared `0.50` vs chat-only `0.999`; ROME multi-hop France `1.0` |
| **11** | Contextual Decoding & Circular Geometry | `information` | Patchscopes; Text decoders; 2D circles | `[Lab]` Patchscopes `100%` vs rotated lens `46.7%`; 2D `99.2%` vs 1D `22.5%` |
| **12** | Weight-Space Splitting & MIB Benchmarks | `incentive_or_proxy_gap` | SPD/tPD; MIB Track 2; Variance bars | `[Paper]` tPD `~7%` FLOPs; `[Lab]` `0.0` err; DAS `1.0` vs raw `0.635` vs SAE `0.565` |

### 48-Topic Research Map (4 Topics per Module)
Grounded in `data/sota-taxonomy.json` (`12` modules × `4` topics = `48` verified research topics):
- **Foundations & Causal Swaps (Mod 01–04, 16 topics):** Shortcut learning, 5-step ladder, raw score gaps, and disproof tests. Additive layer lists, frozen LayerNorm, QK/OV routing, and early readouts. Paired inner swaps, AtP limits, frozen-path swaps, and DAS. IOI roles, backup self-repair, Faithfulness/Completeness/Minimality, and automated search.
- **Packed Features, Graphs & Training (Mod 05–06, 09, 12 topics):** Linear limits, 120° packing, ReLU/TopK/JumpReLU SAEs, and MoE neuron sparsity. Sparse MLP transcoders, feature circuits, multi-step graphs, and cross-layer tracking. Induction transitions, modular Fourier addition, SLT collapse (`arXiv:2603.29262`), and delayed pretraining transitions (`arXiv:2508.15841`).
- **Control, Safety, Diffing & Decoding (Mod 07–08, 10–11, 16 topics):** Vector steering, clamping, ROME/LEACE, and reliance shaping. Linear monitors, expression vs. reliance, 92.44° rotation, and Chain-of-Thought hiding. Sparse Crosscoder diffing, ROME multi-step failure, memorization, and shallow unlearning. Patchscopes (`arXiv:2401.06102`), LatentQA/Activation Oracles, 2D circles (`arXiv:2405.14860`), and PatchLens (`arXiv:2611.28487`).
- **Weight Splitting & Benchmarks (Mod 12, 4 topics):** Stochastic Parameter Decomposition (`arXiv:2506.20790`) and Targeted Parameter Decomposition at `~7%` FLOPs (`arXiv:2607.13047`). MIB causal swap benchmarks (`arXiv:2504.13151`), plus SAEBench and cross-input variance analysis (`arXiv:2510.00845v4`).

### Open Research Agenda (2026–2028)
1. **Report Leftover Error & Variance:** Every feature graph and circuit claim must publish its unexplained residual share and variance bars (`arXiv:2510.00845v4`).
2. **Isolate Audit Monitors From Gradients:** Keep held-out safety monitors outside training losses. Refit monitors after every training run to catch signal rotation.
3. **Scale Weight-Space Decomposition:** Extend Targeted Parameter Decomposition (`~7%` FLOPs on narrow tasks) to large Mixture-of-Experts and reasoning models.
4. **Verify Text Decoders With Causal Swaps:** Pair Activation Oracles and LatentQA with automated swap checks so fluent text cannot mask prompt-prior guesses.

### Field-Wide Disproof Check
If outer behavioral tests alone caught hidden shortcuts without reading inner numbers, our thesis would fail. It would also fail if unsupervised SAEs beat supervised DAS on MIB causal swaps.

---

*Draft awaiting human review · claims not yet approved · zero-GPU checks + published paper numbers (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`). All lab checks verified in `data/exports/lab-verification-results.json`.*
