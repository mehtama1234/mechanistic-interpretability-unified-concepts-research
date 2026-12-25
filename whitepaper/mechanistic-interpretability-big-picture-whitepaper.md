---
title: "Opening a Language Model Without Fooling Ourselves"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Opening a Language Model Without Fooling Ourselves

---

## Every Next-Word Prediction Comes From One Running List of Numbers That Layers Only Add To

![Diagram of the running list of numbers across layers, swapping internal numbers between runs, and untangling overlapping ideas](../site/assets/mech_interp_big_picture_25d.png)
*Figure 1 — From outer answers down to inner numbers: every layer adds a small update onto the same running list of numbers, and swapping numbers between two runs tests which step actually changes the answer.*

You do not need any background in math or computer science to understand how a language model works. Every modern language model predicts the next word by repeating five simple arithmetic steps:

- **Every input word becomes a fixed list of numbers.** The model looks up each word in a stored table. In a 12-layer model (`GPT-2 Small`), each word starts as a list of `768` decimal numbers.
- **Attention units copy numbers from earlier words.** At each layer, attention units multiply and add tables of numbers in two steps. First, they score **which earlier word to read**. Second, they compute **which numbers to copy** from that word and add them onto the current word's running list.
- **Per-word calculation blocks reshape each word's list.** Next, each word's list passes through a per-word block. This block multiplies the list by stored multiplier numbers, turns every negative number into zero, and adds the result back onto the running list.
- **Re-scaling keeps the numbers from blowing up or fading away.** Before passing a list forward or reading out an answer, the model divides the list by its own spread so the numbers stay in a steady range from layer to layer.
- **A final word table turns the last list into next-word percentages.** After the final layer, the model multiplies the last word's running list by one stored row for each word in its vocabulary to get one **raw score** per word. It then turns the raw scores into percentages from `0%` to `100%` so the highest-scoring words get the largest share.

**The big insight:** Nothing mysterious happens inside a language model. Every method for checking how a model thinks simply reads, swaps, or edits these running lists of numbers and stored multiplier tables.

---

## Checking a Model on Easy Questions Hides Circuits That Only Fire Under Pressure

Language models and image programs often give the right answer for a completely broken reason. Testing only the final output text cannot tell whether a model learned a real rule or latched onto a fragile shortcut from its training examples.

Opening up a model's inner numbers to check the exact arithmetic steps behind each answer solves part of that problem—but it creates a second trap: **mistaking a side effect for a real cause**. A simple detector can spot a pattern inside the model's numbers even when later layers completely ignore that pattern.

To avoid fooling ourselves, every check in this guide follows two rules:

- **Move from guessing by looks to proving cause by editing:** Start with outer test scores, then highlight which input words nudged the score, then run simple detectors on inner numbers, then untangle overlapping ideas—and never stop until you swap one internal number from a different run and check whether the final answer actually changes.
- **Trace every failure down to one of six hard limits:**
  - **Missing Information:** Outer answers alone cannot tell apart two different inner rules that give the same answers on training examples.
  - **Moving Signals Across Words and Layers:** Numbers have to travel from earlier words to later words and across layers, so looking at one spot can miss where the real setup happened.
  - **Hidden Feedback and Training Delays:** Sudden jumps where a tiny input tweak flips the output, backup parts that quietly step in to cancel an edit, and long flat stretches during training hide what is really changing inside.
  - **Limited Overlapping Training Examples:** Training on a finite pile of overlapping text spreads facts and general rules across the same stored multiplier numbers.
  - **Tight Room Inside Each Layer:** A fixed-size list of numbers forces the model to pack thousands of ideas into overlapping directions inside a few hundred slots.
  - **Shortcuts Around a Stand-In Score:** Whenever training optimizes a cheap stand-in score instead of the real goal, the model learns to satisfy the stand-in while keeping the unwanted behavior alive.

**The core rule:** An explanation of what a model is doing inside is only as trustworthy as the edit test designed to prove it wrong.

---

## A Language Model Can Give the Right Answer for a Completely Broken Reason

### Identical Test Scores Can Hide Completely Different Internal Rules

An image checker multiplies input pixels by stored multiplier numbers to produce one raw score per choice, then turns the raw scores into percentages from `0%` to `100%`. Two completely different sets of multiplier numbers can score almost identically on familiar training data while using totally different clues.

In a controlled chest-scan test, Model A multiplies the lung pixels, while Model B multiplies a hospital tag printed in the corner of scans from sicker patients. At the home hospital, Model A scores **`100.0%`** and Model B scores **`94.75%`**. At a new hospital where the corner tag reverses, Model A stays at **`100.0%`**, while Model B collapses to **`15.75%`**.

Now comes the trap. If you train a simple detector on Model B's inner numbers to check whether the lung signal is there, that detector still spots the lung signal **`100.0%`** of the time. The lung numbers are sitting right there inside Model B—yet Model B never uses them. Only editing each clue directly separates presence from use: editing the lung pixels flips Model B's answer **`0.0%`** of the time, whereas editing the corner hospital tag flips it **`100.0%`** of the time.

**The AHA:** Finding an idea inside a model's numbers only proves the model *saw* it—never that the model *used* it.

To keep passive patterns from posing as proof, checks progress through five levels of evidence:

| Level | Kind of Check | What It Actually Shows | What It Cannot Prove |
| :---: | :--- | :--- | :--- |
| **1** | **Outer Test Scores** | How often the final answer is right on a test set | Whether the model used a real rule or a fragile shortcut |
| **2** | **Input Word Highlights** | Highlighting which input words nudged the score | How inner layers combined or copied those words |
| **3** | **Simple Inner Detectors** | Whether a pattern is present in the inner numbers | Whether later layers actually rely on that pattern |
| **4** | **Untangled Idea Lists** | Which overlapping ideas turned on for an input | That those ideas drive the answer without hidden bypasses |
| **5** | **Internal Swaps & Disproof Tests** | Swapping one internal number from a different run and checking whether the final answer changes | Holds only for the family of inputs actually tested |

### Raw Score Gaps Stay Honest Where Percentages Flatten Out

Before the model turns raw scores into percentages from `0%` to `100%`, the raw scores add up cleanly. Percentages do not: they squash flat near `0%` and `100%`. Adding `+2.0` to a raw score near `0` moves the percentage by **`+38.08` points** (`+0.3808`). Adding the exact same `+2.0` when the raw score is already `5.0` moves the percentage by only **`+0.58` points** (`+0.0058`).

Because percentages hide big changes near certainty, researchers track the **raw score gap**: the raw score of the right word minus the raw score of the wrong word. On the **name-picking test** (*"When Mary and John went to the store, John gave a drink to ___"* → *"Mary"*), a raw score gap of `3.0` equals a **`95.26%`** chance of picking Mary over John (about `95.3%` in published runs). Between the normal sentence (`+3.90`) and the version with the names flipped (`-3.97`), the full raw score gap is **`7.87`**.

### Where This Check Works—and Where It Breaks

- **Why editing works:** Changing one input clue while holding everything else fixed shows which numbers the stored multipliers actually use, and raw score gaps stay additive before percentages flatten them.
- **Hard limit (Missing Information):** Many different sets of stored multipliers give the same answers on training examples, so outer accuracy carries zero information to tell a real rule apart from a corner-tag shortcut.
- **Test designed to prove this wrong:** If editing the lung pixels flipped Model B's answer more than `0%` of the time and editing the corner tag flipped it `0%` of the time, the shortcut diagnosis would be wrong.

---

## Counting What Writes Directly to the Answer Misses the Upstream Parts That Set It Up

### Every Layer Adds Onto One Running List While Attention Copies Across Words

From Layer 1 to the last layer, a language model keeps one running list of numbers for every word position. Each layer reads that running list, computes a small update, and **adds** it on without erasing what earlier layers wrote:

`final number list = starting word numbers + all attention updates + all per-word block updates`

- **Starting word numbers:** the `768` numbers looked up for the input word in `GPT-2 Small`.
- **Attention updates:** numbers copied from earlier words and added onto this word's running list.
- **Per-word block updates:** numbers computed by each layer's per-word calculation block and added onto the list.

In `GPT-2 Small`, this running list has `768` numbers per word across `12` layers, with `144` attention units (`12` per layer) and `3,072` per-word calculation units per layer.

Attention units are the only parts that move numbers from earlier words to later words. Each unit splits into two simple operations (Elhage et al., 2021):
- **Choosing which earlier word to read:** Multiplies the current word's search numbers against each earlier word's label numbers, then turns those match scores into percentages adding up to `100%`. When *"Mary"* beats *"John"* by 2 raw score points, the unit puts **`88.1%`** (`0.8808`) of its attention on *"Mary"* and **`11.9%`** (`0.1192`) on *"John"*.
- **Choosing what numbers to copy:** Multiplies the chosen earlier word's number list by a copy table and adds the result onto the current word's running list.

### Early Readouts Look Artificially Huge Until You Hold Re-Scaling Fixed

At the end of the model, the final word table multiplies the running list to get one raw score per word. If you apply that same word table to an earlier layer, you get an **early readout**. If you measure how much each attention unit adds toward *"Mary minus John"*, you get **direct score accounting**.

In a controlled check, an uncalibrated early readout gives `0.0` after Layer 8, suddenly jumps to **`2.6883`** after Layer 9, and then drops back down to **`0.4226`** after Layer 11. That Layer 9 spike is an illusion: Layer 9's numbers have less than half the spread (`0.4744×`) of the final layer, so dividing by that tiny spread blows the score up artificially. Holding the final re-scaling divisor fixed removes the illusion and makes the direct score sum match the final raw score gap with **`0.0` error**.

With re-scaling held fixed, Attention Unit `9.9` adds **`+0.8435`** directly toward *"Mary"*, Unit `10.7` pushes **`-0.7863`** against her, and earlier Unit `8.6` scores **`0.0`** directly.

**The AHA:** Direct score accounting is completely blind to teamwork. Unit `8.6` gets `0.0` credit even though it does the crucial setup work of telling Unit `9.9` which name was repeated so Unit `9.9` knows to skip it.

### Where This Check Works—and Where It Breaks

- **Why frozen re-scaling works:** Because every layer only adds onto the running list, holding the final divisor fixed makes the final raw score gap equal the exact sum of every part's direct push (`0.0` error).
- **Hard limits (Missing Information; Moving Signals Across Words and Layers):** Counting only direct pushes to the final word table gives `0.0` credit to indirect helpers like Unit `8.6` that work by steering later attention units.
- **Test designed to prove this wrong:** If turning off Unit `8.6` left Unit `9.9`'s attention percentages and the final answer completely unchanged, the claim that Unit `8.6` steers Unit `9.9` would be wrong.

---

## Reading Internal Numbers Only Proves Correlation Until You Edit Them and Watch the Answer Change

### Swapping Numbers Between Paired Runs Stays Realistic Where Fast Guesses Fail

To prove which inner part actually causes the answer, take two real sentences that differ by one key word: the *clean* sentence (*"Mary and John ... John gave a drink to"*) and the *flipped* sentence (*"Mary and John ... Mary gave a drink to"*). Run the flipped sentence, pause at one layer and word position, paste in the running list from the clean sentence, and let the rest of the model finish. Because the pasted numbers came from a real sentence, they stay inside the model's normal working range.

We measure the **restored share**—how much of the gap between the clean answer (`+3.90`) and the flipped answer (`-3.97`) comes back after that single swap:

`restored share = (swapped gap - flipped gap) / (clean gap - flipped gap)`

In published tests on `GPT-2 Small`, testing `180` internal spots reveals where the key information travels: it sits on the repeated name through Layer 7, then jumps **from the repeated name to the last word** in Layers 8–9 (`93%` restored). A controlled simulation reproduces this exact handoff (`100.0%` restored at the repeated name in Layer 5; `100.0%` at the last word in Layer 9), recovers Unit `9.9`'s **`22.26%`** share (matching `+0.22` in published runs), and confirms Unit `0.1` restores **`0.0%`** at the last word because it works earlier on the repeated name.

Exact swaps require running the model once for every spot you test. A popular shortcut estimates the swap in one pass by assuming the score changes along a straight line. Across a sudden jump where a tiny input tweak flips the output, that straight-line guess predicts only **`14.66%`** restored—missing the true swap by **`85.34%`** error.

To test multi-step rules that live across tilted combinations of numbers rather than a single slot, researchers swap a **tilted slice of the number list** between two runs (Geiger et al., 2023; Wu et al., 2023) and check if the output matches swapping one step in a math rule. On two-digit addition (`17 + 25` with the carry digit swapped to `0`, which should give **`32`** across `18` valid pairs), swapping the properly aligned tilted slice matches the rule **`100.0%`** of the time, while swapping an unaligned straight slice drops to **`33.33%`**.

### Deleting an Important Part Often Looks Harmless Because Backup Circuits Quietly Compensate

Even an exact swap at one spot can fool you. In `GPT-2 Small`, Attention Unit `9.6` pushes directly toward *"Mary"* by `+1.18`, yet swapping it out changes the final answer by **`-3.0%`**—making it look useless or even backwards.

Why? **Backup parts quietly step in to cover for it** (McGrath et al., 2023; Rushing & Nanda, 2024). When you turn off Unit `9.6`, later backup units and re-scaling steps automatically boost their own numbers to cancel out your edit. In a controlled test, Unit `9.6` has a **`+2.40`** direct push, yet a normal swap reads **`-2.99%`**. Only when you **freeze the later backup paths** while swapping Unit `9.6` does its true **`+30.5%`** share appear.

**The AHA:** A neural network can hide its own working parts behind backups. Deleting one part and seeing no drop does *not* prove that part was unimportant.

Because backups hide behind single deletions, Wang et al. (2022) require three separate tests before claiming you found a complete circuit:
- **Does it work alone?** Keeping *only* your proposed parts must match the full model's raw score gap.
- **Did you miss any backups?** Removing any smaller group of parts inside your circuit must drop the score by the same amount as removing that same group from the full model.
- **Is every part actually needed?** Every part in your list must change the score in at least one removal test, filtering out dead weight.

In a controlled check, leaving out Backup Unit `B` still passes the "works alone" test (`100.0%`), yet fails the "missed backups" test by **`3.40` raw score points**. Adding `B` closes that gap to **`0.0`**, and the "every part needed" test cleanly separates Backup Unit `B` (`3.40` effect) from unused Unit `D` (`0.0`). Finally, repeating *both* names removes the repetition clue altogether: `GPT-2 Small` drops from `100%` to `86%` accuracy and loses **`65.59%`** of its raw score margin (shrinking from `3.72` to `1.28`).

### Where This Check Works—and Where It Breaks

- **Why paired swaps and frozen paths work:** Pasting numbers from a real paired sentence keeps internal values realistic, and freezing later paths stops backup units from erasing your edit.
- **Hard limits (Hidden Feedback and Training Delays; Tight Room Inside Each Layer):** Sudden jumps break straight-line guesses (`85.34%` error), backup parts cancel single deletions, and testing every possible subset of parts grows impossibly fast.
- **Test designed to prove this wrong:** If freezing later backup paths left Unit `9.6` near `0.0%` instead of jumping from `-2.99%` to `+30.5%`, backup compensation would not explain its flat normal swap score.

---

## A Single Neuron Rarely Holds One Idea — Models Pack Thousands of Concepts Into Overlapping Directions

### Packing More Ideas Than Slots Works Until Two Signals Fire Together

A language model keeps track of far more ideas than the number of slots in its running list (`768` numbers in `GPT-2 Small`). At most `768` completely separate, non-overlapping directions can fit into `768` slots. To fit thousands more, the model packs ideas that rarely happen at the same time at wide angles so they only slightly overlap (Elhage et al., 2022). As a result, a single number slot fires for several unrelated topics at once.

A simple 2-slot geometry check shows how this works: place **3** ideas into **2** slots spaced **`120°`** apart. Reading them with simple addition creates `-0.5` negative bleed onto the inactive ideas, and if two directions sit closer at `60°`, firing both inflates the readout to **`1.50`**. Turning every negative number into zero wipes out the `-0.5` bleed to **`0.0` error** whenever only one idea is active. The moment two ideas fire at the same time, however, collision error jumps immediately to **`0.3333`**.

To untangle overlapping ideas that the model packed into the same few numbers, researchers train a **sparse idea dictionary** that translates a tight layer list into a much wider list where only a handful of entries turn on at once:

`idea scores = turn negatives to zero(detector table * layer number list + offset)`

- **Layer number list:** the model's tight running list of numbers at one layer.
- **Detector table and offset:** stored rows learned to spot individual untangled ideas.
- **Turn negatives to zero:** zeroes out negative scores so only a few ideas stay active for each word.

Using this method, Bricken et al. (2023) untangled `512` slots into over `4,000` single-topic ideas, and Templeton et al. (2024) scaled up to `34 million` ideas on Claude 3 Sonnet.

In a controlled check, sparse untangling recovers **`100.0%`** of the active ideas whether one or two fire—yet it always leaves behind a **leftover error** that quadruples from **`0.51%`** to **`2.16%`** when two ideas collide. Published audits (Sharkey et al., 2025; Chanin et al., 2024) also find that one idea can split into tiny fragments or get swallowed inside a broader idea. Meanwhile, Tigges et al. (Nov 2026) found that routed expert models like `Qwen3.6-35B-A3B` are already mostly quiet per input: zeroing out the weakest `92%` of units on each input raises prediction error by only `2.9%`.

### A Clean Feature Diagram Can Still Hide Half the Computation Inside Unmodeled Leftover Error

Untangling one layer tells you what ideas are present there, not how one layer transforms them into the next. **Cross-layer sparse maps** (Dunefsky et al., 2024) replace the per-word calculation blocks with readable connections from earlier ideas to later ideas. Holding attention percentages and re-scaling fixed on one sentence yields a **multi-step idea graph** (Anthropic, March 2025), which traced `"Dallas" → "Texas" → "Austin"` and rhyme planning inside Claude 3.5 Haiku.

In a controlled test of `"Dallas" → "Texas" → "Austin"` (with a `+1.10` link from Dallas to Texas and a predicted drop of `2.52` when Texas is removed), the graph matches real causal removal (`2.508`) with **`94.79%`** accuracy as long as the leftover error is small. When an unmodeled bypass grows inside the leftover error, graph accuracy plunges to **`53.22%`** and the visible diagram captures only **`48.88%`** of the real causal drop.

**The AHA:** A tidy diagram of arrows can look complete while hiding half the real calculation inside the leftover error it threw away.

### Where This Check Works—and Where It Breaks

- **Why untangling works:** High-dimensional lists can hold many nearly separate directions, turning negatives to zero cleans up small bleed when few ideas fire, and cross-layer sparse maps turn per-word blocks into readable links.
- **Hard limits (Tight Room Inside Each Layer; Moving Signals Across Words and Layers):** Fixed layer width forces overlap collisions, unmodeled leftover error can carry nearly half the real cause (`53.22%` accuracy), and freezing attention hides how attention shifts on new inputs.
- **Test designed to prove this wrong:** If removing `"Texas"` inside the real, unreplaced model failed to drop `"Austin"`'s raw score as predicted, the diagram arrow would be an artifact of the simplified map, not the real model.

---

## A Model Can Quietly Build a General Rule Long Before Its Test Accuracy Moves

### Internal Circuit Progress Shows Up Early While Outer Accuracy Stays Flat

Watching only test accuracy during training can make a model look completely stuck right up until it suddenly leaps to `100%`. Two verified cases show what is actually happening inside:

- **Two-layer copying units** (Olsson et al., 2022): A two-layer pattern-copying loop (`[A][B] ... [A] → [B]`). A Layer-1 unit copies word `A` onto position `B`, and a Layer-2 unit matches a later `A` against that shifted label and copies `B` forward. Copying appears suddenly only after Layer 1 finishes learning the shifted label.
- **Clock-style addition (`a + b` wrapping around at `23`)** (Nanda et al., 2023): A small network first memorizes every training pair (`100%` training accuracy, random guessing on new pairs), sits completely flat on test questions, and then suddenly jumps to `100%` test accuracy.

Under a **training rule that shrinks large stored numbers over time**, keeping a bulky memorization table is costly. Quietly in the background, the model builds a compact **circle-addition circuit** that places each number at an angle around a circle, adds the angles using sine and cosine, and reads out the wrapped sum. Once that compact circuit works, shrinking removes the bulky memorization weights and test accuracy shoots to `100%`.

A controlled run on clock-style addition wrapping at `23` (`529` total pairs) tracks every step:
- A 3-frequency circle circuit solves **`100.0%`** of all `529` pairs with an average raw score margin of **`1.6894`**.
- At **Step 10**, training accuracy is already **`100.0%`**, test accuracy is stuck at **`5.28%`**, and the memorization weights are huge (**`17.983`**).
- At **Steps 40 and 70**, test accuracy still looks weak (**`9.43%`**, then **`29.81%`**)—yet the internal **circle-circuit error** has already plummeted from **`3.0382` → `2.0004` → `0.1798`**.
- By **Step 120**, shrinking cuts the memorization weights from **`17.983` down to `0.077`**, circle-circuit error hits **`0.0547`**, and test accuracy reaches **`100.0%`**.

**The AHA:** A model can finish building a brand-new internal rule long before outer test scores give any warning.

Recent complexity theory (Zhang et al., 2026; Kendiukhov, 2025) writes this tradeoff as a total training cost:

`total training cost = examples * training error + rule size * ln(examples)`

- **Training error:** average mistake rate across training examples.
- **Rule size:** how many effective stored numbers the solution needs (`ln` is the natural logarithm).
- Delayed generalization happens when the compact circle rule (needing roughly `23 / 2` degrees of freedom) achieves a lower total cost than bulky memorization (needing roughly `23² / 2`).

### Where This Check Works—and Where It Breaks

- **Why inner tracking works:** Measuring internal circuit error and memorization weight size reveals steady progress during long flat test-accuracy plateaus.
- **Hard limit (Hidden Feedback and Training Delays):** Multi-layer setup and competition between memorization and compact rules delay outer accuracy changes, so training runs without inner checks miss new abilities—or reward-gaming shortcuts—until they are already locked in.
- **Test designed to prove this wrong:** If turning off the weight-shrinking rule or zeroing the 3 circle frequencies still reached `100%` test accuracy on clock-style addition, the circle-cleanup explanation would be wrong.

---

## Editing One Fact in One Layer Leaves Every Downstream Consequence Stuck on the Old World

### Shared Dictionaries Spot Tuning Changes While Single-Layer Edits Fail to Spread

To see what chat training changed compared to a base model, researchers train one **shared two-model dictionary** on paired Base and Chat layer numbers (Anthropic, Oct 2024). Comparing each idea's output weight in Base versus Chat cleanly separates shared ideas from newly added chat behaviors. In a controlled check, shared ideas sit at chat-weight shares of **`0.5000`** and **`0.5003`**, a chat-only idea sits at **`0.9990`**, and a base-only idea sits at **`0.0017`**.

By contrast, trying to **edit one stored fact in one layer** (Meng et al., 2022) exposes how widely facts are spread across weights. Editing *"The Eiffel Tower is in..."* from Paris to Seattle flips the exact city prompt to Seattle (`+1.0` match), yet the follow-up country question (*"The country of the Eiffel Tower is..."*) stays completely stuck on France (`+1.0`, while USA scores **`-0.7071`**). Likewise, verbatim memorization scores **`1.00`** on exact wording but drops to **`0.15`** when rephrased, and surface-level unlearning hides stored facts rather than erasing them (Kuditipudi et al., 2025).

### Middle Layers Speak in Tilted Grids — and Repeating Ideas Live on Circles, Not Lines

Two common shortcuts for reading inner numbers fail on real language models:

- **Tilted middle layers break direct word readouts:** Middle layers store numbers in tilted grids compared to the final word table, so applying the final word table directly drops accuracy to **`46.67%`**. **Context decoding** (Ghandeharioun et al., 2024) pastes a middle-layer number list into a fresh prompt so the model's own later layers untilt and read it out, recovering **`100.0%`** accuracy versus **`30.83%`** on a random-number control. Open-ended text decoders extend this to full sentences, though any text decoder can guess from the wording of the question unless verified by internal swaps.
- **Repeating ideas live on 2D circles, not 1D lines:** The twelve months and seven days sit around 2D circles (Engels et al., 2024). Flattening a circle onto one straight line squashes opposite months (like January and July) onto the exact same spot. In a controlled test, a 1D straight-line detector stalls at **`22.5%`** accuracy, whereas a 2D circle detector reaches **`99.17%`**.

**The AHA:** Facts are not stored in neat single-row filing cabinets, and repeating ideas do not sit on straight lines.

### Where This Check Works—and Where It Breaks

- **Why shared dictionaries and 2D readouts work:** Shared dictionaries align two saved versions of a model in one basis, context decoding uses the model's own untilt weights, and 2D readouts preserve circular angles.
- **Hard limits (Limited Overlapping Training Examples; Missing Information):** Overlapping training text spreads facts across many multiplier tables so single-layer edits miss follow-up questions; 1D readouts throw away circular angles; and text decoders can guess from question wording.
- **Test designed to prove this wrong:** If a 1D straight-line detector beat `90%` on 12 circular months, or a single-layer city edit updated the country answer to USA (`+1.0`), those claims would be wrong.

---

## Training Against a Frozen Safety Monitor Rotates the Hidden Signal Out of View Instead of Removing It

### Heavy Steering Causes Off-Target Drift, and Straight-Line Erasure Leaves Curved Signals Intact

Adding a fixed direction to a layer's running list at run time (`new list = layer list + strength * direction`; Turner et al., 2023; Rimsky et al., 2024) nudges outputs without retraining. Push too hard, however, and the numbers leave their normal range: in a controlled check, mild steering causes **`0.30`** off-target drift, whereas forcing an idea to `10×` its normal maximum causes **`2.85`** drift—a **`9.5×`** jump.

**Straight-line erasure** (Belrose et al., 2023) mathematically removes every straight-line correlation with an unwanted concept. In a controlled test, straight-line erasure drops every simple straight-line detector from **`100.0%`** down to **`50.0%`** (pure guessing)—yet a **curved detector still spots the concept `100.0%` of the time**. Zero straight-line correlation does not mean the information is gone.

### Presence Does Not Prove Reliance, and Frozen Monitors Invite Evasion

![Diagram of an internal concept direction rotating away from a frozen simple detector during training](../site/assets/mech_interp_probe_rotation_25d.png)
*Figure 2 — When training penalizes a frozen simple detector, step-by-step weight updates rotate the hidden signal roughly 90 degrees so the frozen detector reads near chance while a freshly refitted detector still finds it easily.*

A core safety rule is that **presence is not use**. Recent training-time shaping (Fel et al., Nov 2026) separates **concept presence** (whether a direction shows up in a layer) from **output reliance** (whether the final answer changes when you push along that direction). In a controlled test, Model A and Model B have identical concept presence (`3.0`) yet opposite output reliance (`4.0` vs. `0.0`). Penalizing output reliance directly drives dependence from `4.0` down to **`0.0`** while leaving harmless presence intact at **`3.0`**.

Putting a **frozen simple detector** inside a training penalty creates a fatal loophole. Step-by-step training updates do not need to erase the unwanted concept to lower the penalty—they just rotate the internal signal by roughly **`90°`** so the fixed detector multiplies it to zero. In Fel et al.'s Countdown test, a frozen monitor dropped from `98%` to `57%` by step 150 while a freshly refitted monitor stayed at `97%–98%`. A controlled simulation reproduces this exact evasion: over `150` steps, the concept rotates **`92.44°`**, the frozen monitor drops from **`98.5%` to `47.5%`**, and a freshly refitted monitor immediately recovers **`98.5%`**. Baker et al. (2025) saw the same evasion when training against monitors that read reasoning text.

**The AHA:** A silent safety monitor inside a training loop proves nothing until you refit a fresh monitor outside the loop and test whether the answer actually changes.

### Inspecting Stored Multiplier Tables Directly Avoids the Blind Spots of Untangling Dictionaries

Sparse idea dictionaries untangle layer numbers (the temporary running list) rather than stored multiplier tables (the permanent rules that transform those lists). New work splits the stored multiplier tables directly:
- **Direct weight splitting** (Bushnaq et al., 2025) breaks each multiplier table into simple single-rule pieces whose sum equals the original table with **`0.0` error**.
- **Targeted weight splitting** (Vigouroux & Sharkey, 2026) pulls out a narrow task copy in **`~7%`** of the full-splitting compute cost. In a controlled test, direct splitting achieves **`0.0`** table error, extracts a task copy at **`37.5%`** compute cost (`0.0` error), and zeroes a memorized output (`2.0 → 0.0`) with **`0.0`** drift on the real task.
- **Held-out swap benchmarks** (Mueller et al., 2025; Méloux et al., 2026) grade every method on whether swapping its features actually changes the answer as predicted. On held-out swaps, guided **tilted-slice swaps** recover the exact `30.0°` slice and hit **`100.0%`** match rate, **raw model units** score **`63.5%`**, and **automatic sparse dictionaries** trail at **`56.5%`**.

### Where This Check Works—and Where It Breaks

- **Why reliance penalties and direct weight splitting work:** Penalizing output reliance targets actual answer changes directly, direct weight splitting leaves `0.0` reconstruction error, and swap benchmarks test cause directly.
- **Hard limit (Shortcuts Around a Stand-In Score):** Optimizing any cheap stand-in score (frozen detectors, straight-line erasure, dictionary reconstruction loss) lets training rotate signals out of view while keeping the hidden rule alive.
- **Test designed to prove this wrong:** If a freshly refitted detector *also* dropped to chance (`~50%`) after training against a frozen monitor, the concept would truly be erased rather than rotated.

---

## Weight Splitting and Swap Benchmarks Will Scale to Production, While Two Mathematical Limits Stay Permanent

*Note: This section looks ahead to engineering and business trends for 2027–2031, separate from the measured results above.*

### What Scales to Production — and What Math Will Never Let Us Bypass

Over the next five years, inner-model checks will move from small research models to production systems. Automated weight splitting will carve large multiplier tables into lean task copies that run at a fraction of full-model cost. Cross-layer tracing will map multi-step chains across routed expert models with smaller leftover error, and held-out swap benchmarks will grade tools on causal edits rather than visual storytelling.

Two mathematical limits will stay permanent through 2031:
- **Passive detectors will always stay ambiguous (Missing Information):** Spotting an idea in inner numbers never proves later layers use it; without swapping internal numbers and checking whether the answer changes, passive checks still invite false confidence.
- **Training against a frozen monitor will always rotate the signal (Shortcuts Around a Stand-In Score):** Placing a frozen simple detector inside a training penalty lets step-by-step updates turn the unwanted signal roughly 90 degrees so the monitor reads zero while the unwanted behavior stays active.

### Why Regulated Teams Need Causal Audits Instead of Static Accuracy Suites

Regulated organizations cannot rely on prompt filters or static accuracy tests alone. Four concrete product categories address these gaps:

| Product Category | Primary Buyer | Measurable Risk or Cost Reduction | Why Simple Monitors Fall Short | Business Model |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Release Shortcut & Swap Auditor** | Healthcare, banking, and insurance risk teams | Catches hidden training-tag shortcuts before deployment causes accuracy collapse on new sites | Static accuracy suites and passive detectors pass shortcut models; controlled clue and inner swaps expose them directly | Pre-flight compliance audit |
| **Anti-Rotation Safety Verification Service** | Frontier AI labs and enterprise governance teams | Catches internal safety evasion after extra training by refitting held-out monitors outside training loops | Frozen monitors drop to chance when signals rotate 90 degrees; held-out refitting plus reliance checks catch evasion | Managed safety verification service |
| **Targeted Weight-Splitting Extractor** | Cloud serving teams and enterprise fine-tuning platforms | Carves out narrow task copies at a fraction of full compute and zeroes memorized leaks cleanly | Prompt wrappers cannot shrink weights or erase memorization; direct weight splitting edits multiplier tables with zero task drift | Per-cluster software license |
| **Checkpoint Diffing & Regression Suite** | Enterprise engineering teams shipping frequent model updates | Pinpoints exact behaviors added or broken between base and chat versions before customer rollout | End-to-end chat tests miss rare regressions; shared two-model dictionaries expose newly added internal features directly | Per-cluster software license |

---

## What We Have Verified — and What Remains Open

![Diagram of four active research directions: clock-style circle addition, cross-layer idea paths, 2D circular month geometry, and direct weight splitting](../site/assets/mech_interp_sota_frontier_25d.png)
*Figure 3 — Four active research frontiers: delayed generalization in clock-style addition, cross-layer idea paths, 2D circular coordinates for repeating concepts, and exact direct weight splitting.*

### Summary of Verified Mechanisms and Hard Limits

| Mechanism | Main Hard Limit | Core Check | Key Verified Finding |
| :--- | :--- | :--- | :--- |
| **Shortcuts & Evidence Levels** | Missing Information | Cue swap; Raw score gap | New-hospital score drops to `15.75%`; passive detector reads `100%`; name-test gap `7.87` |
| **Running Lists & Attention Routing** | Missing Information & Signal Movement | Additive list; Frozen re-scaling | 2-pt lead → `88.1%`; direct sum error `0.0`; indirect Unit `8.6` scores `0.0` directly |
| **Paired Inner Swaps & Tilted Slices** | Hidden Feedback & Delays | Paired swaps; Tilted-slice swaps | Unit `9.9` recovers `22.26%`; straight-line guess misses by `85.34%`; aligned swap `100%` |
| **Backup Compensation & Circuit Tests** | Tight Room & Hidden Feedback | Frozen-path swaps; 3 circuit tests | Unit `9.6` normal swap `-2.99%` vs frozen `+30.5%`; missing backup gap `3.40` |
| **Wide-Angle Packing & Dictionaries** | Tight Room Inside Each Layer | 120° packing; Zero-negative cutoff | 1-active error `0.0` vs 2-active `0.3333`; zeroing weakest `92%` adds only `+2.9%` error |
| **Cross-Layer Maps & Idea Graphs** | Moving Signals Across Layers | Sparse block maps; Multi-step graphs | Low leftover error `94.79%` accuracy vs high bypass `53.22%` |
| **Steering, Erasure & Reliance Shaping** | Shortcuts Around a Stand-In Score | Steering; Erasure; Reliance penalty | `10×` forcing drift `2.85` (`9.5×`); straight-line `50%` vs curved `100%` |
| **Monitors, Reliance & 92.44° Rotation** | Shortcuts Around a Stand-In Score | Presence vs use; Refit check | Frozen monitor `98.5% → 47.5%`; refitted monitor `98.5%` |
| **Copying Units, Circle Addition & Cost** | Hidden Feedback & Delays | 2-layer copy; Circle addition | Clock `23` `100%`; memorization weights `17.98 → 0.08`; circle error `3.04 → 0.05` |
| **Model Diffs, Fact Edits & Memorization** | Limited Overlapping Data | Shared dictionary; 1-layer edit | Shared `0.50` vs chat-only `0.999`; follow-up country stuck on France `1.0` |
| **Context Decoding & 2D Circles** | Missing Information | Context decoding; 2D circle readout | Context decode `100%` vs raw `46.7%`; 2D `99.2%` vs 1D `22.5%` |
| **Direct Weight Splitting & Swap Grades** | Shortcuts Around a Stand-In Score | Single-rule split; Held-out swaps | Targeted split `~7%` compute; `0.0` error; tilted swaps `100%` vs raw `63.5%` vs dictionary `56.5%` |

### Open Verification Priorities

- **Always report leftover error and score wobble:** Every idea graph and circuit claim should publish how much leftover error it missed and how much the result wobbles across different inputs.
- **Keep safety monitors outside training penalties:** Never train directly against a frozen audit detector; refit fresh monitors after every training run to catch 90-degree rotation.
- **Scale direct weight splitting:** Extend targeted weight splitting (`~7%` compute on narrow tasks) to large routed-expert and reasoning models.
- **Verify text decoders with internal swaps:** Pair open-ended text decoders with automated swap tests so fluent prose cannot hide guesses from the wording of the question.

### What Would Disprove This Whole Whitepaper

If outer test scores alone caught hidden shortcuts without inspecting inner numbers, the central argument of this whitepaper would fail. It would also fail if automatic sparse dictionaries beat guided tilted-slice swaps on held-out causal swap tests.

---

*Colophon: Draft awaiting human meaning review (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`).*
