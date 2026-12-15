# Why does pushing a model away from a bad habit sometimes break unrelated skills or hide the habit? — Clean Companion Writeup

> **Domain:** `mechanistic-interpretability-unified-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can nudging or erasing an internal signal either spill over into unrelated answers or leave the unwanted habit alive?

A strong nudge along one internal direction can steer a habit fast, yet cause spillover when other skills share that space. Trying to erase a concept linearly only hides it from flat detectors while curved paths still read it. Teaching the model not to depend on that direction during training keeps the fact visible without letting it drive the answer.

## 2. 5-Rung Why-Ladder
1. **What changed:** Moved from inference-time activation steering, directional ablation, and linear concept erasure (INLP/LEACE) to training-time mechanistic shaping that penalizes either concept expression or output reliance along a concept direction.
2. **Why it helps:** Inference-time nudges and clamping can hijack unrelated text (as in Golden Gate Claude at 10x activation), and linear erasure leaves nonlinear readouts intact. Penalizing output reliance directly reduces the gradient of the model's answer with respect to the unwanted direction without deleting awareness of the concept.
3. **Why that matters:** Behavior control suffers from an incentive or proxy gap: penalizing a surface proxy or zeroing a single axis breaks unrelated skills or invites bypasses, whereas targeting causal reliance aligns the training signal with whether the output actually uses the shortcut.
4. **Simple picture:** Instead of blindfolding a doctor so they cannot see a hospital's logo on an X-ray—or taping over the screen so they miss real fractures—you train the doctor to recognize the logo while making sure their diagnosis never changes when the logo changes.
5. **What would disprove it:** After shaping or erasing a concept, test both capability retention on unrelated benchmarks (like AxBench coherence and prompt following) and nonlinear or counterfactual reliance tests: if swapping the concept still shifts the output or unrelated skills collapse, the control method failed.

## 3. Analogy & Where It Breaks
- **Familiar example:** A sound engineer turning down a single loud frequency band on a mixing board to remove microphone hum, which also dulls the singer's voice sharing that band—versus rewiring the faulty cable so the hum no longer feeds the speaker.
- **Where it breaks:** Audio frequencies are fixed physical waves that do not adapt, whereas a neural network trained with a penalty actively changes its internal weights and can route around a linear constraint via nonlinear paths.

## 4. Active-Recall Transfer Check
- **Scenario:** A loan-scoring model uses both income and zip code. Engineers erase zip code with a linear projection so no flat classifier can read zip code from the hidden layer, then deploy the model without further checks.
- **Question:** *Could the model still base loan decisions on zip code, and what stronger training check addresses this?*
- **Strong answer:** Explains that linear erasure only blocks linear readouts while nonlinear combinations of remaining features can still encode and feed zip code into the score; recommends testing counterfactual zip-code swaps and shaping output reliance rather than trusting linear undetectability alone.
- **Common misconception:** Assumes that once no linear classifier can detect zip code in the hidden layer, the model cannot possibly use zip code in its decision.
