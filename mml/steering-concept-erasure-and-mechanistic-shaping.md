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
