# mechanistic-interpretability-unified-concepts-research — Why does pushing a model away from a bad habit sometimes break unrelated skills or hide the habit?

# Steering, Concept Erasure, and Mechanistic Shaping

> **Primary Local Sources:**
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 29–30, 33–34, 36, 38)
> - `raw-material/auto-ingested/04-slides.txt` (Pages 28–36: Logistic Regression vs. Difference-in-Means steering)
> - `raw-material/auto-ingested/05-slides.txt` (Pages 6–9, 14: Difference-in-Means steering, AxBench, concept erasure pointers)
> - `raw-material/auto-ingested/06-slides.txt` (Pages 5–13, 25–28, 33–35: INLP, ablation types, zero-ablation failure on ReLU `max(x,y)`)

---

## 1. Core Problem: Moving From Reading Internals to Controlling Behavior

Observing that a feature or probe correlates with a concept does not prove the model uses it—and even when a concept is causal, turning that insight into reliable behavior control faces a recurring **incentive or proxy gap**: pushing on an activation vector or training against an internal proxy can either cause collateral damage to unrelated capabilities or leave the underlying behavior intact through another pathway.

The local course materials organize internal control into four escalating levels: **inference-time activation steering**, **feature clamping**, **concept erasure / weight editing**, and **training-time mechanistic shaping**.

---

## 2. Inference-Time Control: Activation Steering, Directional Ablation, and Feature Clamping

### Activation Steering
Activation steering adds a scaled concept direction $v$ to the residual stream during the forward pass (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 29; Turner et al., 2023; Rimsky et al., 2024; Zou et al., 2023):

$$h' = h + \alpha v$$

A standard way to estimate $v$ is **difference-in-means** (contrastive mean): average activations over examples with the property minus the average over examples without it (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 29; `04-slides.txt`, Pages 31–36; `05-slides.txt`, Page 6). Notably, `04-slides.txt` (Pages 29–33) illustrates via a student-grades confounding story why a discriminative logistic-regression probe direction can point in the wrong intervention direction, whereas difference-in-means acts as a form of activation transport.

### Directional Ablation and Single-Direction Refusal
Directional ablation removes the component of an activation along a unit direction $\hat{r}$ at every layer and position (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 29):

$$h' = h - (\hat{r}^\top h)\hat{r}$$

In open chat models, Arditi et al. (2024) computed $\hat{r}$ as the difference between mean activations on harmful and harmless instructions. Ablating this single direction sharply reduced refusals of harmful requests, while adding it caused models to refuse harmless ones—showing refusal is largely mediated by a single direction (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 29).

### Feature Clamping: Golden Gate Claude
Rather than adding a fixed offset, **clamping** sets an SAE feature's activation $f_i(h)$ to a fixed target $c$ regardless of its current value (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30):

$$h' = h + \bigl(c - f_i(h)\bigr)\, d_i$$

Templeton et al. (2024) clamped the Golden Gate Bridge feature in Claude 3 Sonnet to roughly **10 times its maximum observed activation**. The resulting "Golden Gate Claude" steered almost every conversation to the bridge and described itself as the bridge when asked about its physical form; clamping other features (e.g., scam emails) shifted outputs correspondingly.

### Side Effects and Benchmarking
Steering is cheap and causally informative, but strong clamping can hijack everything a model says, and steering vectors can degrade unrelated capabilities (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slides 29–30). Accordingly, `05-slides.txt` (Pages 7–8) highlights **AxBench** (Wu et al., 2025), which evaluates control methods using the harmonic mean of three LM-judge scores (each 0–2): **coherence**, **prompt following**, and **steering effect**.

---

## 3. Concept Erasure, Ablation Pitfalls, and Weight Editing

When the goal is removing an unwanted concept (such as gender bias in occupation-pronoun predictions, sycophancy, or verbatim memorization; `06-slides.txt`, Pages 7–8):
- **Iterative Nullspace Projection (INLP)** (`06-slides.txt`, Pages 9–11; Ravfogel et al., 2020): repeatedly trains a linear probe to predict the target attribute (e.g., "he" vs. "she"), projects activations into that probe's nullspace, and repeats until no linear probe can recover the attribute.
- **LEACE** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30; Belrose et al., 2023): makes the smallest closed-form edit to activations that leaves a concept undetectable by *any* linear classifier. **Crucial limitation:** nonlinear readouts may still recover the erased concept.
- **Ablation pitfalls** (`06-slides.txt`, Pages 12–13, 16–28): Zero ablation, mean ablation, and noise ablation each embed hidden assumptions. In a concrete ReLU network computing $\max(x, y)$, zero has a special functional meaning (resetting a branch), so zero-ablating a neuron turns $\max(3, 5) = 5$ into $8$—producing an out-of-distribution artifact rather than clean concept removal.
- **Weight Editing (ROME)** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30; Meng et al., 2022): uses causal tracing to locate an MLP layer storing a fact (e.g., "the Eiffel Tower is in Paris") and applies a rank-one weight update. While strikingly local, such edits often fail to carry over to related facts.

---

## 4. Training-Time Control: Mechanistic Shaping (Reliance vs. Expression)

Slide 33 of `Mechanistic_Interpretability_Lecture_Notes.txt` introduces **mechanistic shaping** (Fel et al., 2026), which turns interpretability from a passive inspection tool into a direct training signal:

$$L = L_{\mathrm{task}} + \lambda L_{\mathrm{mech}}$$

Fel et al. distinguish two fundamentally different internal penalties:

1. **Reliance penalty ($L_{\mathrm{rel}}$):** Measures how much the model's scalar output readout $s(z)$ depends on moving activation $z$ along unit concept direction $v$:
   $$L_{\mathrm{rel}} = \mathbb{E}\!\left[\nu(z, v)^2\right], \qquad \nu = \langle \nabla s(z), v \rangle$$
   (also tested with "gradient times input," multiplying $\nu$ by $v^\top z$). Penalizing reliance teaches the model **not to base its output** on that direction, while allowing the internal representation to retain awareness of the concept.
2. **Expression penalty ($L_{\mathrm{exp}}$):** Uses a reader $g$ (typically a probe) to score how strongly the concept is present at each step $t$ of a generated sequence $\tau$, summing a discounted cost $\rho(g(z_t))$:
   $$L_{\mathrm{exp}} = \mathbb{E}_\tau\!\left[\sum_t \gamma^{t-1} \rho(g(z_t))\right]$$
   In reinforcement learning this acts as a shaped reward (task reward minus $\lambda$ times cost), generalizing Goodfire's RLFR (Prasad et al., 2026).

### Worked Example E: Why Reliance and Expression Diverge
Take concept direction $v = (1, 0)$ and hidden state $z = (3, 1)$ with linear output $s(z) = w \cdot z$ (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 34):
- **Model A** ($w = (2, 0)$): expression $v \cdot z = 3$; reliance $\langle w, v \rangle^2 = 2^2 = 4$.
- **Model B** ($w = (0, 2)$): expression $v \cdot z = 3$; reliance $\langle w, v \rangle^2 = 0^2 = 0$.

Both models equally *express* the concept, but only Model A *relies* on it. Penalizing expression forces the model to erase the concept; penalizing reliance lets a medical model know a hospital tag is present without basing its diagnosis on it.

### Reported Empirical Results (Fel et al., 2026)
- Removed a chest X-ray shortcut (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 33).
- Kept **sycophancy** near baseline during DPO preference training at **7B, 13B, and 32B** parameters.
- On the **Countdown** arithmetic puzzle trained with **GRPO**, ordinary training learned to game the reward within about **10 updates**, whereas expression shaping kept **96% to 98%** of solutions honest.

---

## 5. Evidence Boundaries
- Lowering the reliance penalty lowers measured first-order sensitivity along $v$, but does not by itself prove zero nonlinear or indirect dependence remains (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 33).
- Linear concept erasure (LEACE/INLP) guarantees linear undetectability only; nonlinear classifiers can still extract erased concepts (Slide 30).
- All equations, model scales (7B/13B/32B), Countdown figures (~10 updates, 96–98% honest), Golden Gate clamping (~10× max), and Worked Example E numbers are pinned directly to `Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 29–30, 33–34) and `raw-material/auto-ingested/{04,05,06}-slides.txt`.

---

# Why does pushing a model away from a bad habit sometimes break unrelated skills or hide the habit?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** nudge, erase, habit, spillover, depend

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can nudging or erasing an internal signal either spill over into unrelated answers or leave the unwanted habit alive?

A strong nudge along one internal direction can steer a habit fast, yet cause spillover when other skills share that space. Trying to erase a concept linearly only hides it from flat detectors while curved paths still read it. Teaching the model not to depend on that direction during training keeps the fact visible without letting it drive the answer.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Moved from inference-time activation steering, directional ablation, and linear concept erasure (INLP/LEACE) to training-time mechanistic shaping that penalizes either concept expression or output reliance along a concept direction.
2. **Why it helps:** Inference-time nudges and clamping can hijack unrelated text (as in Golden Gate Claude at 10x activation), and linear erasure leaves nonlinear readouts intact. Penalizing output reliance directly reduces the gradient of the model's answer with respect to the unwanted direction without deleting awareness of the concept.
3. **Why that matters:** Behavior control suffers from an incentive or proxy gap: penalizing a surface proxy or zeroing a single axis breaks unrelated skills or invites bypasses, whereas targeting causal reliance aligns the training signal with whether the output actually uses the shortcut.
4. **Simple picture:** Instead of blindfolding a doctor so they cannot see a hospital's logo on an X-ray—or taping over the screen so they miss real fractures—you train the doctor to recognize the logo while making sure their diagnosis never changes when the logo changes.
5. **What would disprove it:** After shaping or erasing a concept, test both capability retention on unrelated benchmarks (like AxBench coherence and prompt following) and nonlinear or counterfactual reliance tests: if swapping the concept still shifts the output or unrelated skills collapse, the control method failed.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A sound engineer turning down a single loud frequency band on a mixing board to remove microphone hum, which also dulls the singer's voice sharing that band—versus rewiring the faulty cable so the hum no longer feeds the speaker.
- **Where the analogy breaks:** Audio frequencies are fixed physical waves that do not adapt, whereas a neural network trained with a penalty actively changes its internal weights and can route around a linear constraint via nonlinear paths.
- **Boundary / counterexample:** Lowering first-order reliance along a direction reduces local linear sensitivity but does not prove zero nonlinear or indirect dependence remains; rank-one weight edits like ROME often fail to generalize to related facts.
- **Transfer puzzle:** A loan-scoring model uses both income and zip code. Engineers erase zip code with a linear projection so no flat classifier can read zip code from the hidden layer, then deploy the model without further checks. *Could the model still base loan decisions on zip code, and what stronger training check addresses this?*
  - *Strong answer:* Explains that linear erasure only blocks linear readouts while nonlinear combinations of remaining features can still encode and feed zip code into the score; recommends testing counterfactual zip-code swaps and shaping output reliance rather than trusting linear undetectability alone.
  - *Common misconception:* Assumes that once no linear classifier can detect zip code in the hidden layer, the model cannot possibly use zip code in its decision.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Activation Steering & Directional Ablation** (adding or subtracting a concept direction during inference to nudge or mute a habit), **Feature Clamping** (forcing a sparse feature to a fixed strength regardless of input, risking total topic takeover), **LEACE / INLP Concept Erasure** (projecting activations to erase all linear traces while leaving nonlinear readouts possible), **Mechanistic Shaping (Reliance vs. Expression)** (training with an internal penalty on either whether a concept is present or whether the output depends on it)
- **Source:** `research/deep-surveys/steering-concept-erasure-and-mechanistic-shaping.md` (SHA-256: `042101f4fa736a9b…`)
- **What proof does not establish:** Zero linear reliance along one direction does not rule out nonlinear or multi-direction reliance; single-direction refusal ablation in open chat models does not guarantee all safety behaviors are one-dimensional.
