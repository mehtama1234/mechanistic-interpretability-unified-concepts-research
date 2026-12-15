# Why can two models score the same on a test while one breaks in a new setting?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** clue, shortcut, test, change, proof

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can two models give the exact same right answers on a practice test while one falls apart in a new place?

A test score only shows what a system guessed, not which clue it used. One system may read the real cause while another uses a hidden shortcut that happens to match in the same room. Making a deliberate change to an inner step is the only proof that the system truly relies on that clue. This answer changes when the shortcut cue stays locked to the true label in every future setting, which rarely holds in real life.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Moving from output-only accuracy checks and passive decoding probes up a five-rung evidence ladder to controlled internal interventions measured with linear score gaps on minimal single-word prompt pairs.
2. **Why it helps:** Comparing two normal prompts that differ by one word isolates the exact internal signal carrying the decision, and swapping that internal value directly separates cues the model actually reads from cues that merely sit alongside the answer.
3. **Why that matters:** Output scores and passive probes cannot reveal whether a model depends on genuine evidence or a brittle background cue, leaving an information blind spot that breaks when the environment shifts.
4. **Simple picture:** Two students ace the same spelling quiz, one by knowing the words and one by peeking at a corner mark on the teacher's flashcards; only removing or swapping that corner mark reveals who actually learned to spell.
5. **What would disprove it:** If swapping an internal activation claimed to carry the genuine signal leaves the model's output unchanged across minimal prompt pairs while swapping an unrelated background marker flips the answer, the genuine-mechanism claim is disproven.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A doctor reads lung shadows on a chest X-ray, while a second reader only checks a stamped hospital label from a ward with sicker patients; both score the same inside that hospital network, yet the label-reader fails at a new clinic.
- **Where the analogy breaks:** In a neural network, genuine evidence and shortcut cues are not separate printed stamps on paper; both are mixed across millions of continuous weights and shared internal numbers, so finding them requires targeted internal swaps rather than visual inspection.
- **Boundary / counterexample:** Even a clean causal intervention only proves how the model behaves under that specific contrast and template; it does not automatically prove the same mechanism holds on unseen phrasing or other model families.
- **Transfer puzzle:** A loan-screening model achieves 96% accuracy on historical branch data, and a classifier trained on its middle-layer activations easily decodes applicant income. However, every high-approval branch in the training data also used a distinct four-digit form prefix. *What could go wrong when deploying the model to a newly acquired branch with a different form prefix, and what check is missing before trusting the middle-layer income readout?*
  - *Strong answer:* Predicts that accuracy can collapse at the new branch if the model relies on the form-prefix shortcut, notes that decodable income in middle layers does not prove causal use, and requires an intervention swapping the form prefix versus income activations.
  - *Common misconception:* Assumes 96% historical accuracy plus a 99% middle-layer income readout guarantees the model uses income rather than the form prefix.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Shortcut Learning** (relying on an easy background shortcut cue that breaks in a new setting), **Hierarchy of Evidence** (five-step ladder from watching test answers up to proof by internal change), **Linear Probe** (a small reader checking whether a clue can be read out, without proving the model uses it), **Indirect Object Identification (IOI)** (a sentence test where changing one repeated name flips which person receives the object), **Logit Difference (LD)** (the raw gap between two answer scores before probability squashing hides large shifts)
- **Source:** `research/deep-surveys/evidence-hierarchy-and-shortcuts.md` (SHA-256: `01d42d3c96db6c84…`)
- **What proof does not establish:** Passing behavioral checks on the 160 single-template IOI prompt pairs in GPT-2 Small does not establish which internal heads carry the answer or whether the same mechanism generalizes to other sentence templates.
