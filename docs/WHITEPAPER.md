---
title: "Reading and Testing the Inner Computations of Language Models Without Fooling Ourselves"
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# An Inner Explanation Is Only as Trustworthy as the Controlled Edit That Could Prove It Wrong

> **Status & Provenance:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`
> Grounded strictly in the 12 local surveys (`research/deep-surveys/*.md`) and 12 deterministic local verification scripts (`labs/lab01`–`lab12`, recorded in `data/exports/lab-verification-results.json`). Throughout this whitepaper, **[Lab Check]** marks numbers from local deterministic scripts and **[Published Paper]** marks figures from inspected primary sources; the two are never mixed.

**Why** can a neural network achieve high test accuracy while hiding brittle shortcuts, and why do passive probes, sparse dictionaries, and single-site knockouts all fail unless paired with controlled causal edits?

---

## 1. Five Arithmetic Operations Run Every Next-Word Prediction

No prior background in machine learning is needed to follow how a modern language model works. Every prediction comes from repeating five basic arithmetic operations:

1. **Each input word becomes a fixed list of numbers.** In GPT-2 Small (12 layers, 144 attention heads, 124M weights, 50,257 vocabulary words; **[Published Paper]**), each word starts as a list of `768` numbers.
2. **Attention heads move numbers between word positions.** Each head splits into a **QK circuit** (scoring where to look) and an **OV circuit** (deciding what numbers to copy and add into the current word's list).
3. **Per-word calculation blocks (MLPs) transform each list.** Each block expands `768` numbers to `3,072` hidden units, applies a nonlinearity, and adds the result back into the running list.
4. **Rescaling keeps number spreads steady.** Layer normalization subtracts the mean and divides by the spread so values do not explode or vanish across layers.
5. **A final word table turns the last list into next-word scores.** Multiplying the final list by the unembedding table produces one raw score per vocabulary word, converted to probabilities via softmax.

Because every layer **adds** its update to the same running sum (the residual stream), the final vector is the literal sum of all block outputs—yet each block's output depends nonlinearly on earlier blocks (`research/deep-surveys/residual-stream-and-qk-ov-circuits.md`).

---

## 2. The Five-Rung Evidence Ladder and Shortcut Detection

High test accuracy does not reveal *how* a model computes its answer. In chest X-ray classification, a model can match genuine lung-based accuracy (`94.75%` vs. `100%` in-distribution; **[Lab Check]**, `lab01`) by reading a hospital tag, then collapse to `15.75%` on a new hospital (`lab01`) while lung-state edits flip `0%` of predictions and tag edits flip `100%` (`lab01`).

To prevent mistaking correlation for mechanism, the local curriculum enforces a **five-rung evidence ladder** (`research/deep-surveys/evidence-hierarchy-and-shortcuts.md`):
- **Rung 1 (Behavior):** Output accuracy on test prompts. Cannot separate shortcuts from genuine algorithms.
- **Rung 2 (Input Attribution):** Highlights which input words mattered without naming internal variables.
- **Rung 3 (Probing):** Tests whether a small classifier can decode a property from activations (`1.0` lung decodability even in the shortcut model; **[Lab Check]**, `lab01`). Proves information is *present*, not *used*.
- **Rung 4 (Features):** Identifies directions or sparse dictionary units, still observational.
- **Rung 5 (Causal Mechanism):** Swaps or edits internal activations to verify which computation drives the output.

On the **Indirect Object Identification (IOI)** task (*"When Mary and John went to the store, John gave a book to"* $\rightarrow$ `Mary`), GPT-2 Small scores `160/160` clean and `160/160` counterfactual prompts correctly, with mean score difference `+3.90` clean vs. `-3.97` counterfactual (`7.86`-point reference gap; **[Published Paper]**). Measuring raw score difference rather than probability avoids saturation: a `+2.0` score shift moves probability by `0.3808` near `0` but only `0.0058` near `5` (**[Lab Check]**, `lab01`).

---

## 3. Reading the Stream: Layer Word Readout, Direct Attribution, and Attention

Observational tools locate candidate components before causal testing (`research/deep-surveys/residual-stream-and-qk-ov-circuits.md`):
- **Softmax sharpness:** A QK score gap of `2.0` (`4.0` vs. `2.0`) puts `88.08%` of attention weight on `Mary` and `11.92%` on `John` (**[Lab Check]**, `lab02`).
- **Layer Word Readout:** Applying the final word table after each layer shows the IOI signal stays near `0.0` through layer 8, peaks at `16.8` after layer 9 attention (**[Published Paper]**; `2.6883` vs. `0.4226` final in `lab02` **[Lab Check]**), and settles to `3.90`. Because layer normalization rescales each layer's spread independently (`0.4744` std ratio in `lab02`), this readout safely shows *where* the answer emerges, not its calibrated strength.
- **Direct Score Attribution (DLA):** Freezing the final normalization scale decomposes the score difference additively across heads (`0.0` sum error in `lab02` **[Lab Check]**): Head `9.9` (`+3.06`), Head `9.6` (`+1.18`), Head `10.0` (`+0.69`), opposed by negative name movers `10.7` (`-2.15`) and `11.10` (`-0.87`) (**[Published Paper]**). Head `9.9` places `83.1%` of its attention on `Mary` (**[Published Paper]**).

Yet **causal evidence at this stage is still zero**: DLA credits only direct writes to the final word table, giving `0.0` credit to earlier heads (`8.6`, `0.1`) that steer where later heads look.

---

## 4. Climbing to Causality: Activation Patching, Self-Repair, and Circuit Faithfulness

**Activation patching** swaps one activation from a clean run into a counterfactual run, keeping all activations inside the model's normal operating range (`research/deep-surveys/activation-patching-and-causal-abstraction.md`):
- **Residual-stream map (180 experiments):** Through layer 7, patching restores the answer only at `S2` (`~0.9–1.0`); between layers 7 and 9, attention moves the signal to `END` (`0.93` at layer 9; **[Published Paper]**; `1.0` exact in `lab03` **[Lab Check]**).
- **Head-level patching at `END`:** S-inhibition heads (`8.6` `+0.29`, `8.10` `+0.26`, `7.9` `+0.19`, `7.3` `+0.11`) and name movers (`9.9` `+0.22`, `10.0` `+0.11`; `0.2226` in `lab03` **[Lab Check]**) carry the effect, while negative name movers (`10.7` `-0.49`, `11.10` `-0.23`) oppose it (**[Published Paper]**).
- **Two patching traps:** (1) Attribution patching's linear approximation (`0.1466`) can miss softmax nonlinearity (`0.8534` error in `lab03` **[Lab Check]**); (2) patching at the wrong position (`0.1` at `END`) gives `0.0` even when `0.1` is active at `S2`.
- **Causal abstraction:** Swapping the internal carry variable on `17 + 25` yields `32` (`lab03` **[Lab Check]**), and aligned subspaces achieve `1.0` Interchange Intervention Accuracy (IIA) vs. `0.3333` for misaligned axes (`lab03`).

Single-site patching also exposes **backup and self-repair** (`research/deep-surveys/ioi-circuit-self-repair-and-faithfulness.md`): Head `9.6` has `+1.18` DLA (`2.4` score swing in `lab04` **[Lab Check]**) yet recovers `-0.03` (`-0.0299` in `lab04`) when patched alone, rising to `0.305` only when downstream self-repair is frozen via path patching (`lab04`). Testing the IOI algorithm ("suppress the repeated name") under distribution shift—repeating *both* names—drops accuracy from `100%` to `86%` and cuts the score margin by `65.6%` (`3.72` $\rightarrow$ `1.28` **[Published Paper]**; `0.6559` drop in `lab04` **[Lab Check]**). Complete circuits must pass **faithfulness**, **completeness** (`0.0` gap when backup heads are included vs. `3.4` when omitted in `lab04`), and **minimality** (`0.0` effect for dead heads in `lab04`).

---

## 5. Superposition, Sparse Dictionaries, Transcoders, and Curved Geometry

Why do individual neurons fire on unrelated concepts (e.g., cat faces and car fronts)? Because models face a hard **boundary constraint** on width (`768` dimensions vs. hundreds of thousands of concepts; `research/deep-surveys/linear-representation-superposition-and-saes.md`). By exploiting **sparsity**, models pack more features than dimensions using nearly perpendicular directions:
- **Interference vs. Superposition:** Two directions $60^\circ$ apart leak `0.5` into each other (`1.5` readout when both fire; **[Lab Check]**, `lab05`). Three directions $120^\circ$ apart in 2D (`-0.5` cosine overlap) yield `0.0` false positive after ReLU when 1 feature is active, but `0.3333` mean error when 2 fire together (`lab05`).
- **Sparse Autoencoders (SAEs):** Expand activations into an overcomplete sparse code (`512` $\rightarrow$ `4,000+` small scale; `1M–34M` in Claude 3 Sonnet **[Published Paper]**). In `lab05`, sparse recovery achieves `1.0` support recovery with `0.0051`–`0.0216` leftover unmodeled signal (**[Lab Check]**), though real SAEs suffer feature splitting, feature absorption, and unmodeled residual signal. Meanwhile, sparsely routed expert models (`Qwen3.6-35B-A3B`) show cleaner neurons (`92%` pruned for `2.9%` loss rise **[Published Paper]**), keeping the right unit of analysis open.
- **Transcoders and Attribution Graphs:** Transcoders imitate an MLP block's input-to-output map through a sparse bottleneck, tracing multi-hop chains (e.g., `"Dallas"` $\rightarrow$ `"Texas"` $\rightarrow$ `"Austin"` and poetry rhyme look-ahead in Claude 3.5 Haiku **[Published Paper]**; `research/deep-surveys/transcoders-crosscoders-and-attribution-graphs.md`). High unmodeled residual signal degrades graph faithfulness from `0.9479` to `0.5322` (`lab06` **[Lab Check]**).
- **Hidden-State Decoders and 2D Circles:** Fixed word-table lenses miss multi-word concepts and rotated middle layers (`0.4667` accuracy vs. `1.0` for contextual decoders in `lab11` **[Lab Check]**). Contextual decoders (Patchscopes, LatentQA, Activation Oracles, PatchLens) require null-vector controls (`0.3083` baseline in `lab11`). Moreover, cyclic concepts (months, days) sit on **2D circles**, where 1D linear probes score `0.225` vs. `0.9917` for 2D subspace probes (`lab11` **[Lab Check]**; `research/deep-surveys/hidden-state-decoding-and-feature-geometry.md`).

---

## 6. Control, Monitoring, and Safety Limits Under Optimization Pressure

Turning internal readings into control exposes an **incentive or proxy gap** (`research/deep-surveys/steering-concept-erasure-and-mechanistic-shaping.md`, `research/deep-surveys/probe-monitors-reliance-and-safety-limits.md`):
- **Steering and Clamping:** Adding a difference-in-means vector steers behavior (and ablating a single refusal direction removes refusal **[Published Paper]**), while clamping a feature to `10x` max causes `2.85` collateral drift vs. `0.3` for mild steering (`lab07` **[Lab Check]**).
- **Linear Concept Erasure (INLP / LEACE):** Drops linear probe accuracy from `1.0` to `0.5`, yet nonlinear classifiers still recover `1.0` (`lab07` **[Lab Check]**).
- **Expression vs. Reliance:** Two models can both express a concept at `3.0` while one relies on it (`4.0`) and the other ignores it (`0.0`; `lab07`, `lab08` **[Lab Check]**). Penalizing expression erases awareness; penalizing reliance (`0.0` final reliance while keeping `3.0` expression in `lab07`) lets a model recognize a hospital tag without basing its diagnosis on it.
- **Goodhart's Law on Probe Monitors:** When gradients flow through a frozen probe in Countdown arithmetic, probe accuracy collapses from `0.98` to `0.57` by update `150` while a refitted probe recovers `0.97–0.98` (**[Published Paper]**). In `lab08`, frozen accuracy drops from `0.985` to `0.475` as the concept rotates `92.44°`, while refitted accuracy stays `0.985` (**[Lab Check]**).

---

## 7. Learning Dynamics, Model Diffing, Weight Splitting, and Causal Benchmarks

- **Induction Heads and Grokking:** Sudden jumps in in-context learning (up to `13B` models **[Published Paper]**) and modular-addition grokking reflect continuous internal circuit formation masked by high-norm memorization (`research/deep-surveys/induction-heads-grokking-and-learning-dynamics.md`). In `lab09` (`p = 23`), test accuracy lags at `0.0528` (step 10) while the Fourier circuit forms (`3.0382` $\rightarrow$ `0.1798` restricted loss by step 70) and memorization norm decays (`17.983` $\rightarrow$ `0.077`), snapping test accuracy to `1.0` at step 120 (**[Lab Check]**).
- **Model Diffing and Surgical Unlearning:** Shared crosscoders separate base-only (`0.0017` chat ratio in `lab10`), chat-only (`0.999`), and shared features (`0.50` **[Lab Check]**; `research/deep-surveys/model-diffing-memorization-and-unlearning.md`). Meanwhile, local rank-one edits (ROME) flip the exact prompt (`1.0` cosine in `lab10`) while leaving multi-hop queries unchanged (`1.0` old fact, `-0.7071` updated), and memorization drops from `1.0` to `0.15` under paraphrase (`lab10`).
- **Weight-Space Decomposition and Benchmarks:** Factoring weight matrices directly (`SPD`, `tPD`) exposes dormant circuits, extracting a `28M` submodel at `~7%` FLOPs (**[Published Paper]**) and ablating memorized outputs (`2.0` $\rightarrow$ `0.0` with `0.0` target drift in `lab12` **[Lab Check]**; `research/deep-surveys/weight-space-interpretability-and-eval-benchmarks.md`). On **MIB** Track 2, unsupervised SAEs (`0.565` IIA in `lab12`) do not beat raw neurons (`0.635`), whereas supervised alignment (`DAS`) recovers the `30.0°` rotated subspace with `1.0` IIA (`lab12` **[Lab Check]**).

---

## 8. Six Fundamental Limits and Open Boundaries

Every failure mode across circuit discovery, feature geometry, and safety monitoring bottoms out in six limits:
1. **Information:** Fixed word-table lenses and 1D probes miss multi-word thoughts and 2D circular concepts.
2. **Waiting or Movement:** Multi-step reasoning moves signals across positions (`S2` $\rightarrow$ `END`) and layers, invisible to single-site direct attribution.
3. **Feedback or Delay:** External test accuracy lags behind internal circuit formation (grokking) and downstream self-repair masks single-site knockouts.
4. **Sample Support:** Rare-prefix memorization, shortcut cues, and multiple-comparisons selection bias overfit narrow samples.
5. **Boundary Constraint:** Narrow residual width forces superposition and polysemanticity.
6. **Incentive or Proxy Gap:** Optimizing frozen probes or unsupervised reconstruction proxies breaks under Goodhart's Law and fails causal benchmarks.
