# mechanistic-interpretability-unified-concepts-research — Why can two models score the same on a test while one breaks in a new setting?

# Evidence Hierarchy and Shortcut Learning in Mechanistic Interpretability

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 1–6, 14)
> - `raw-material/auto-ingested/04-slides.txt` (Stanford CS 221M Lecture 4: Probes)
> - `raw-material/auto-ingested/05-slides.txt` (Stanford CS 221M Lecture 5: Atticus Geiger — The Emerging Causal Paradigm)
> - `raw-material/auto-ingested/06-slides.txt` (Stanford CS 221M Lecture 5/6: Surgical Interventions)
> - `raw-material/auto-ingested/08-slides.txt` (Stanford CS 221M Lecture 8: Causal Mediation Analysis)

---

## 1. The Core Problem: Right Answer, Wrong Reason

A high test-set score does not reveal how a neural network computes its answer. As documented in `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 2, citing Geirhos et al., 2020; DeGrave, Janizek, & Lee, 2021), two models trained to classify chest X-rays can achieve identical held-out accuracy while relying on completely different internal computations:

1. **Genuine computation:** Uses the medically relevant evidence — the appearance of the lungs.
2. **Shortcut computation:** Exploits a spurious cue that correlates with the label in the training distribution, such as a hospital tag printed on images from facilities whose patients are on average sicker.

On any test set drawn from the same hospitals, the shortcut matches the accuracy of the genuine computation. On images from a new hospital, the shortcut fails. Language models exhibit the same vulnerability: a model can output the right token because of a memorized surface phrase or a positional regularity rather than because it tracked the grammatical or semantic structure of the sentence.

Behavioral testing alone cannot reliably close this gap. A behavioral test catches a shortcut only if the evaluator *guesses the shortcut in advance* and designs inputs that break it. Inspecting the internal computation directly removes the requirement to guess every spurious cue beforehand.

---

## 2. What Makes an Explanation "Mechanistic"?

A trained transformer such as GPT-2 Small (Radford et al., 2019) is completely specified by its **124 million** learned weights (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 3). No human wrote an explicit algorithm into those weights; gradient descent discovered one. Mechanistic interpretability aims to decompile those weights into human-readable variables and operations (Olah, 2022; Olah et al., 2020).

Stanford CS 221M (`05-slides.txt`, Page 2, citing Saphra & Wiegreffe, 2024) distinguishes four uses of the word "mechanistic":
- **Narrow Cultural Definition:** AI safety researchers motivated by philosophical arguments for interpretability.
- **Broad Cultural Definition:** AI researchers interested in model internals.
- **Broad Technical Definition:** Any research that describes the internals of a model.
- **Narrow Technical Definition:** Understanding neural networks through their *causal mechanisms*.

The lecture notes adopt the narrow technical bar (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 3): **an explanation that cannot predict the effect of an intervention is a story, not a mechanism.** Unlike biological neuroscience, neural networks give researchers exact access to every internal activation and bit-identical repeatability for every intervention.

---

## 3. The 5-Rung Hierarchy of Evidence

Because interpretability tools provide evidence of very different causal strength, `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 4, citing Barez et al., 2026; Sundararajan, Taly, & Yan, 2017) organizes methods along a five-rung ladder from correlational at the bottom to causal at the top:

| Rung | Method Class | Question Answered | Epistemic Limit |
| :--- | :--- | :--- | :--- |
| **1 (Bottom)** | **Behavior** | What does the model output on given inputs? | Cannot separate genuine computation from in-distribution shortcuts. |
| **2** | **Input attribution** | Which input tokens mattered (e.g., input gradients)? | Highlights surface sensitivity without identifying internal variables or operations. |
| **3** | **Probing** | What property can a small classifier decode from internal activations? | Proves information is *present and decodable*, **not** that the model actually *uses* it (`04-slides.txt`; `08-slides.txt`, Page 2). |
| **4** | **Features** | What concepts are represented internally as distinct units or directions? | Identifies representation geometry, still observational until intervened on. |
| **5 (Top)** | **Causal mechanism** | Which internal computation is *used* to produce the behavior, verified by intervention? | Shows an effect *under that specific intervention*; does not automatically establish completeness or out-of-template generality. |

As Slide 4 notes, the ladder is a practical discipline rather than a rigid linear ordering: some attribution methods are themselves interventions, and even a clean causal intervention only proves what happens under that intervention. Its operational value is forcing a single check on every claim: *which rung does this evidence actually stand on?*

In `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 14), this discipline is applied directly to observational transformer analyses (Logit Lens, Direct Logit Attribution, and Head 9.9's attention pattern): even when a head looks at the right name 83.1% of the time and writes +3.06 logits toward it, **causal evidence is still zero** until an intervention changes that internal activation and tests the predicted shift.

---

## 4. The Benchmark Case Study: Indirect Object Identification (IOI)

To move systematically up the evidence ladder, the course uses **Indirect Object Identification (IOI)** in **GPT-2 Small** (12 layers, 12 attention heads per layer = 144 heads, 50,257-token vocabulary; Wang et al., 2023; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 5):

> *"When **Mary** (IO) and **John** (S1) went to the store, **John** (S2) gave a book to"* $\rightarrow$ **Mary** (`END`)

Every prompt follows a fixed role structure:
- **IO:** Indirect object (`Mary`), the recipient who is *not* repeated.
- **S1 / S2:** First and second mentions of the subject (`John`), where `S2` sits immediately before `"gave"`.
- **END:** Final token position (`"to"`), where the model outputs its next-token prediction.

IOI is chosen because it is real natural language rather than a synthetic toy, small enough to analyze thoroughly, and backed by a published circuit analysis (Wang et al., 2023) to verify against.

---

## 5. Measurement Design: Logit Difference and Minimal Counterfactual Pairs

### Why Logit Difference Beats Raw Probability
At each position, the model assigns every vocabulary token $i$ a raw score (logit) $z_i$, converted to probabilities by softmax:
$$p(\text{token } i) = \frac{e^{z_i}}{\sum_j e^{z_j}}$$
Rather than tracking raw probability, IOI experiments measure the **logit difference** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 6):
$$\text{LD} = \text{logit}(\text{Mary}) - \text{logit}(\text{John})$$
Restricted to the two candidate names, softmax reduces to the logistic function $1 / (1 + e^{-\text{LD}})$. In **Worked Example A** (Slide 6), $\text{LD} = 3$ yields:
$$\frac{1}{1 + e^{-3}} = \frac{1}{1 + 0.0498} = 0.953$$
meaning a 3-logit gap already places 95.3% of the two-name probability on Mary.

Logit difference is preferred over probability for two structural reasons:
1. **No saturation:** Probabilities flatten out near 0 and 1, hiding large internal shifts.
2. **Linearity in the final residual vector:** Because logits are a linear projection of the normalized final residual stream, $\text{LD}$ decomposes additively into component-by-component contributions.

### Minimal-Pair Experimental Baseline (160 Prompt Pairs)
All quantitative measurements in Slides 6–24 come from **160 prompt pairs** built from one template using **40 name pairs**, both name orders (`Mary and John` vs `John and Mary`), and both choices of which name repeats (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 6). Each **clean** prompt is paired with a **counterfactual** twin that changes **exactly one token (`S2`)**, flipping the correct answer:
- Clean: `When Mary and John went to the store, John gave a book to` $\rightarrow$ `Mary`
- Counterfactual: `When Mary and John went to the store, Mary gave a book to` $\rightarrow$ `John`

Because the two prompts differ by a single token, every internal difference between the two runs traces causally back to `S2`.

Measured baseline on GPT-2 Small (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 6, Page 7):
- **Behavioral accuracy:** 160/160 clean prompts and 160/160 counterfactual prompts answered correctly.
- **Clean mean $\text{LD}$:** `+3.90` (sd `1.43`).
- **Counterfactual mean $\text{LD}$** (scored using clean prompt's names): `-3.97` (sd `1.44`).
- **Mean two-name probability of right name:** `0.958` (`93.8%` single most likely token over the full 50,257-token vocabulary).
- **Reference normalization gap:** `3.90 - (-3.97) = 7.86` logits (reported after rounding from unrounded means).

---

## 6. Evidence Boundaries and Open Questions

- **Single-template scope:** The 160-pair baseline tests one syntactic template in one model (GPT-2 Small). Passing behavioral tests on this template does not by itself prove the mechanism generalizes to other templates or models (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 24).
- **Probing vs. causal use:** Linear probes and lenses (`04-slides.txt`) show what information is decodable from activations, not whether downstream layers read it.
- **Intervention specificity:** Climbing to Rung 5 requires specifying *which* counterfactual contrast is tested (`06-slides.txt`, `08-slides.txt`), because every intervention only certifies causal dependence relative to the chosen contrast.

---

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
