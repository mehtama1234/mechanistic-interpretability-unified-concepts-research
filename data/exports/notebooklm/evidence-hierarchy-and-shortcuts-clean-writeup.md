# Why can two models score the same on a test while one breaks in a new setting? — Clean Companion Writeup

> **Domain:** `mechanistic-interpretability-unified-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can two models give the exact same right answers on a practice test while one falls apart in a new place?

A test score only shows what a system guessed, not which clue it used. One system may read the real cause while another uses a hidden shortcut that happens to match in the same room. Making a deliberate change to an inner step is the only proof that the system truly relies on that clue. This answer changes when the shortcut cue stays locked to the true label in every future setting, which rarely holds in real life.

## 2. 5-Rung Why-Ladder
1. **What changed:** Moving from output-only accuracy checks and passive decoding probes up a five-rung evidence ladder to controlled internal interventions measured with linear score gaps on minimal single-word prompt pairs.
2. **Why it helps:** Comparing two normal prompts that differ by one word isolates the exact internal signal carrying the decision, and swapping that internal value directly separates cues the model actually reads from cues that merely sit alongside the answer.
3. **Why that matters:** Output scores and passive probes cannot reveal whether a model depends on genuine evidence or a brittle background cue, leaving an information blind spot that breaks when the environment shifts.
4. **Simple picture:** Two students ace the same spelling quiz, one by knowing the words and one by peeking at a corner mark on the teacher's flashcards; only removing or swapping that corner mark reveals who actually learned to spell.
5. **What would disprove it:** If swapping an internal activation claimed to carry the genuine signal leaves the model's output unchanged across minimal prompt pairs while swapping an unrelated background marker flips the answer, the genuine-mechanism claim is disproven.

## 3. Analogy & Where It Breaks
- **Familiar example:** A doctor reads lung shadows on a chest X-ray, while a second reader only checks a stamped hospital label from a ward with sicker patients; both score the same inside that hospital network, yet the label-reader fails at a new clinic.
- **Where it breaks:** In a neural network, genuine evidence and shortcut cues are not separate printed stamps on paper; both are mixed across millions of continuous weights and shared internal numbers, so finding them requires targeted internal swaps rather than visual inspection.

## 4. Active-Recall Transfer Check
- **Scenario:** A loan-screening model achieves 96% accuracy on historical branch data, and a classifier trained on its middle-layer activations easily decodes applicant income. However, every high-approval branch in the training data also used a distinct four-digit form prefix.
- **Question:** *What could go wrong when deploying the model to a newly acquired branch with a different form prefix, and what check is missing before trusting the middle-layer income readout?*
- **Strong answer:** Predicts that accuracy can collapse at the new branch if the model relies on the form-prefix shortcut, notes that decodable income in middle layers does not prove causal use, and requires an intervention swapping the form prefix versus income activations.
- **Common misconception:** Assumes 96% historical accuracy plus a 99% middle-layer income readout guarantees the model uses income rather than the form prefix.
