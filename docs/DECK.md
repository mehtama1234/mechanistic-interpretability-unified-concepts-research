---
title: "Reading and Testing the Inner Computations of Language Models Without Fooling Ourselves"
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Every Inner Explanation Must Survive a Controlled Edit That Could Prove It Wrong

> **Status & Provenance:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`
> Grounded strictly in `research/deep-surveys/*.md` (12 surveys) and `data/exports/lab-verification-results.json` (12 deterministic scripts, `labs/lab01`–`lab12`). **[Lab Check]** = local deterministic script; **[Published Paper]** = inspected primary source.

**Why** do models with near-perfect test scores fail on new distributions, and why do passive probes, sparse dictionaries, and single-site knockouts all mislead us unless tested by controlled causal edits?

---

## Slide 1 — Five Arithmetic Operations Build Every Next-Word Prediction

- Every prediction repeats five operations: word-table lookup (`768` numbers in GPT-2 Small), attention movement (**QK** where to look, **OV** what to copy), per-word MLP blocks (`768` $\rightarrow$ `3,072` $\rightarrow$ `768`), rescaling (LayerNorm), and final vocabulary scoring (`50,257` words **[Published Paper]**).
- Every block **adds** its update to the running residual sum—so the final list is a literal sum, even though each block depends nonlinearly on earlier blocks.

**Speaker Notes:** No prior machine-learning background is needed. Every method in this deck reads, swaps, or edits those exact number lists and weight tables.

---

## Slide 2 — High Test Accuracy Conceals Shortcuts Until Interventions Test Use

- In-distribution, a hospital-tag shortcut achieves `94.75%` vs. `100%` genuine accuracy, then collapses to `15.75%` at a new hospital (**[Lab Check]**, `lab01`).
- Lung edits flip `0%` of shortcut predictions while tag edits flip `100%`, even though a probe decodes lung state at `1.0` (**[Lab Check]**, `lab01`).
- **5-Rung Evidence Ladder:** Behavior $\rightarrow$ Input Attribution $\rightarrow$ Probing $\rightarrow$ Features $\rightarrow$ Causal Mechanism.

**Speaker Notes:** Probing proves information is decodable, never that the model uses it. On IOI (`+3.90` clean vs. `-3.97` counterfactual logit gap, `7.86` total **[Published Paper]**), logit difference avoids softmax probability saturation (`0.3808` shift at `0` vs. `0.0058` at `5` **[Lab Check]**, `lab01`).

---

## Slide 3 — Observational Lenses Locate Candidates With Zero Causal Proof

- Softmax sharpens small QK gaps: a `2.0` score gap puts `88.08%` weight on `Mary` (**[Lab Check]**, `lab02`).
- **Logit Lens** peaks at `16.8` after layer 9 (**[Published Paper]**; `2.6883` vs. `0.4226` final in `lab02` **[Lab Check]**), showing *where* the answer emerges (`0.4744` std ratio).
- **Direct Logit Attribution (DLA)** credits `9.9` (`+3.06`) and `9.6` (`+1.18`) while giving `0.0` to indirect heads like `8.6` (**[Published Paper]**; `0.0` sum error in `lab02`).

**Speaker Notes:** Head `9.9` puts `83.1%` attention on `Mary` (**[Published Paper]**), yet causal evidence remains zero until we intervene.

---

## Slide 4 — Activation Patching Maps Information Movement Across Layers

- **180-experiment residual map:** Signal sits at `S2` through layer 7 (`~0.9–1.0`), then moves to `END` by layer 9 (`0.93` **[Published Paper]**; `1.0` in `lab03`).
- **Head patching at `END`:** S-inhibition (`8.6` `+0.29`) and name movers (`9.9` `+0.22`; `0.2226` in `lab03`) drive the output, opposed by negative name movers (`10.7` `-0.49`).
- **Pitfalls:** Linear attribution patching misses softmax (`0.8534` error in `lab03`), and `0.0` at `END` misses `0.1` acting at `S2`.
- **Causal Abstraction:** Aligned carry-bit subspaces hit `1.0` IIA vs. `0.3333` misaligned (`lab03` **[Lab Check]**).

**Speaker Notes:** Targeted counterfactual swaps keep activations inside the model's normal operating range, unlike zero ablation.

---

## Slide 5 — Backup Heads and Self-Repair Mask Real Components

- Head `9.6` writes `+1.18` DLA (`2.4` logit swing in `lab04` **[Lab Check]**) yet recovers `-0.03` (`-0.0299` in `lab04`) when patched alone; freezing downstream self-repair via path patching recovers `0.305` (`lab04`).
- Repeating *both* names breaks the IOI repetition cue: accuracy drops `100%` $\rightarrow$ `86%` and margin drops `65.6%` (`3.72` $\rightarrow$ `1.28` **[Published Paper]**; `0.6559` in `lab04`).
- **Circuit criteria:** Faithfulness, Completeness (`0.0` gap vs. `3.4` missing backups in `lab04`), and Minimality.

**Speaker Notes:** A near-zero single-site patch never proves a component is inactive; downstream self-repair and backup heads compensate.

---

## Slide 6 — Superposition Packs More Features Than Dimensions

- Narrow width (`768` numbers) forces **superposition**: three features $120^\circ$ apart in 2D (`-0.5` overlap) give `0.0` false positive after ReLU for 1 active feature, but `0.3333` mean error when 2 fire (`lab05` **[Lab Check]**).
- **Sparse Autoencoders (SAEs)** expand into sparse overcomplete codes (`1.0` support recovery, `0.0051`–`0.0216` leftover signal in `lab05`), yet face feature splitting, absorption, and unmodeled residual error.
- Sparsely routed expert networks (`Qwen3.6-35B-A3B`) show cleaner neurons (`92%` pruned for `2.9%` loss rise **[Published Paper]**).

**Speaker Notes:** Superposition explains why individual neurons appear polysemantic, while routed experts reopen the question of the right unit of analysis.

---

## Slide 7 — Transcoders and Curved Geometry Reveal Multi-Step and Circular Structure

- **Transcoders** imitate an MLP block's input-to-output map to build **attribution graphs** (e.g., `"Dallas"` $\rightarrow$ `"Texas"` $\rightarrow$ `"Austin"` **[Published Paper]**), but high unmodeled signal drops faithfulness `0.9479` $\rightarrow$ `0.5322` (`lab06` **[Lab Check]**).
- **Contextual decoders** (Patchscopes, LatentQA, Activation Oracles, PatchLens) decode multi-word states (`1.0` vs. `0.4667` Logit Lens in `lab11`), requiring null-vector controls (`0.3083` in `lab11`).
- **2D Circles:** Months and days form circles where 1D linear probes score `0.225` vs. `0.9917` for 2D subspace probes (`lab11` **[Lab Check]**).

**Speaker Notes:** Assuming every concept is a 1D ray or single-word readout misses both multi-step pathways and circular manifolds.

---

## Slide 8 — Shaping Reliance Beats Erasing Expression Under Goodhart's Law

- Mild steering causes `0.3` collateral drift vs. `2.85` for `10x` clamping (`lab07` **[Lab Check]**).
- Linear erasure (INLP / LEACE) drops linear probe accuracy `1.0` $\rightarrow$ `0.5`, while nonlinear probes still hit `1.0` (`lab07`).
- **Expression vs. Reliance:** Models A and B both express a concept at `3.0`, but reliance is `4.0` vs. `0.0` (`lab07`, `lab08`); reliance shaping drops reliance to `0.0` while keeping expression `3.0` (`lab07`).
- **Goodhart's Law:** Penalizing a frozen probe collapses its accuracy `0.98` $\rightarrow$ `0.57` by update `150` while a refitted probe recovers `0.97–0.98` (**[Published Paper]**; `92.44°` rotation in `lab08` **[Lab Check]**).

**Speaker Notes:** A quiet probe monitor proves neither erasure nor safety; monitors must be refitted and causally tested.

---

## Slide 9 — Continuous Circuit Formation, Model Diffing, and Weight Splitting

- **Grokking (`lab09`, `p = 23`):** Test accuracy lags (`0.0528` at step 10) while the Fourier circuit forms (`3.0382` $\rightarrow$ `0.1798` restricted loss) and memorization norm decays (`17.983` $\rightarrow$ `0.077`), snapping to `1.0` at step 120 (**[Lab Check]**).
- **Model Diffing & Edits (`lab10`):** Crosscoders separate shared (`0.50`) vs. chat-only (`0.999`) features; ROME flips exact prompts (`1.0`) while leaving multi-hop queries unchanged (`-0.7071` updated); memorization drops `1.0` $\rightarrow$ `0.15` under paraphrase (**[Lab Check]**).
- **Weight Splitting & MIB (`lab12`):** `tPD` extracts a `28M` submodel at `~7%` FLOPs (**[Published Paper]**) and ablates memorized output `2.0` $\rightarrow$ `0.0` (`0.0` drift in `lab12`). On MIB Track 2, unsupervised SAEs (`0.565` IIA) trail raw neurons (`0.635`), while supervised `DAS` hits `1.0` (`lab12` **[Lab Check]**).

**Speaker Notes:** Direct weight splitting and causal benchmarks close the incentive gap between unsupervised proxy scores and real causal circuits.
