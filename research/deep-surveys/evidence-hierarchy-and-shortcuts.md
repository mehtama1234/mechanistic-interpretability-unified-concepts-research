---
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# High Test Accuracy Hides Shortcuts Until Controlled Interventions Test Internal Use

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 1–6, 14)
> - `raw-material/auto-ingested/04-slides.txt` (Stanford CS 221M Lecture 4: Probes)
> - `raw-material/auto-ingested/05-slides.txt` (Stanford CS 221M Lecture 5: Atticus Geiger — Causal Intervention Methods)
> - `raw-material/auto-ingested/06-slides.txt` (Stanford CS 221M Lecture 5/6: Surgical Interventions)
> - `raw-material/auto-ingested/08-slides.txt` (Stanford CS 221M Lecture 8: Causal Mediation Analysis)

**Why** do models that achieve near-perfect accuracy on held-out test sets still fail on new data, and why can reading internal numbers or training probes never prove which signal the model actually relies on?

---

## 1. The Core Problem: Right Answer, Wrong Reason

A high test-set score does not reveal how a neural network computes its answer. As documented in `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 2, citing Geirhos et al., 2020; DeGrave, Janizek, & Lee, 2021), two models trained to classify chest X-rays can achieve identical held-out accuracy while relying on completely different internal computations:

1. **Genuine computation:** Uses the medically relevant evidence — the appearance of the lungs.
2. **Shortcut computation:** Exploits a spurious cue that correlates with the label in the training distribution, such as a hospital tag printed on images from facilities whose patients are on average sicker.

On any test set drawn from the same hospitals, the shortcut matches the accuracy of the genuine computation. On images from a new hospital, the shortcut fails. Language models exhibit the same vulnerability: a model can output the right word because of a memorized surface phrase or a positional regularity rather than because it tracked the grammatical or semantic structure of the sentence.

Behavioral testing alone cannot reliably close this gap. A behavioral test catches a shortcut only if the evaluator *guesses the shortcut in advance* and designs inputs that break it. Inspecting the internal computation directly removes the requirement to guess every spurious cue beforehand.

---

## 2. What Makes an Explanation "Mechanistic"?

A trained language model such as GPT-2 Small (Radford et al., 2019) is completely specified by its **124 million** learned weights (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 3). No human wrote an explicit algorithm into those weights; gradient descent discovered one. Mechanistic interpretability aims to decompile those weights into human-readable variables and operations (Olah, 2022; Olah et al., 2020).

Stanford CS 221M (`05-slides.txt`, Page 2, citing Saphra & Wiegreffe, 2024) distinguishes four uses of the word "mechanistic":
- **Narrow Cultural Definition:** AI safety researchers motivated by philosophical arguments for interpretability.
- **Broad Cultural Definition:** AI researchers interested in model internals.
- **Broad Technical Definition:** Any research that describes the internals of a model.
- **Narrow Technical Definition:** Understanding neural networks through their *causal mechanisms*.

The lecture notes adopt the narrow technical bar (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 3): **an explanation that cannot predict the effect of an intervention is a story, not a mechanism.** Unlike biological neuroscience, neural networks give researchers exact access to every internal activation and bit-identical repeatability for every intervention.

---

## 3. The 5-Rung Hierarchy of Evidence

Because interpretability tools provide evidence of very different causal strength, `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 4, citing Barez et al., 2026; Sundararajan, Taly, & Yan, 2017) organizes methods along a five-rung ladder from correlational at the bottom to causal at the top:

| Rung | Method Class | Question Answered | Evidence Limit |
| :--- | :--- | :--- | :--- |
| **1 (Bottom)** | **Behavior** | What does the model output on given inputs? | Cannot separate genuine computation from in-distribution shortcuts. |
| **2** | **Input attribution** | Which input words mattered (e.g., input gradients)? | Highlights surface sensitivity without identifying internal variables or operations. |
| **3** | **Probing** | What property can a small classifier decode from internal activations? | Proves information is *present and decodable*, **not** that the model actually *uses* it (`04-slides.txt`; `08-slides.txt`, Page 2). |
| **4** | **Features** | What concepts are represented internally as distinct units or directions? | Identifies representation geometry, still observational until intervened on. |
| **5 (Top)** | **Causal mechanism** | Which internal computation is *used* to produce the behavior, verified by intervention? | Shows an effect *under that specific intervention*; does not automatically establish completeness or out-of-template generality. |

As Slide 4 notes, the ladder is a practical discipline rather than a rigid linear ordering: some attribution methods are themselves interventions, and even a clean causal intervention only proves what happens under that intervention. Its operational value is forcing a single check on every claim: *which rung does this evidence actually stand on?*

In `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 14), this discipline is applied directly to observational language-model analyses (Logit Lens, Direct Logit Attribution, and Head 9.9's attention pattern): even when a head looks at the right name 83.1% of the time and writes +3.06 raw answer scores toward it, **causal evidence is still zero** until an intervention changes that internal activation and tests the predicted shift.

---

## 4. The Benchmark Case Study: Indirect Object Identification (IOI)

To move systematically up the evidence ladder, the course uses **Indirect Object Identification (IOI)** in **GPT-2 Small** (12 layers, 12 attention heads per layer = 144 heads, 50,257-word vocabulary; Wang et al., 2023; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 5):

> *"When **Mary** (IO) and **John** (S1) went to the store, **John** (S2) gave a book to"* $\rightarrow$ **Mary** (`END`)

Every prompt follows a fixed role structure:
- **IO:** Indirect object (`Mary`), the recipient who is *not* repeated.
- **S1 / S2:** First and second mentions of the subject (`John`), where `S2` sits immediately before `"gave"`.
- **END:** Final word position (`"to"`), where the model outputs its next-word prediction.

IOI is chosen because it is real natural language rather than a synthetic toy, small enough to analyze thoroughly, and backed by a published circuit analysis (Wang et al., 2023) to verify against.

---

## 5. Measurement Design: Logit Difference and Minimal Counterfactual Pairs

### Why Logit Difference Beats Raw Probability
At each position, the model assigns every vocabulary entry $i$ a raw score (logit) $z_i$, converted to probabilities by softmax:
$$p(\text{entry } i) = \frac{e^{z_i}}{\sum_j e^{z_j}}$$
Rather than tracking raw probability, IOI experiments measure the **logit difference** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 6):
$$\text{LD} = \text{logit}(\text{Mary}) - \text{logit}(\text{John})$$
Restricted to the two candidate names, softmax reduces to the logistic function $1 / (1 + e^{-\text{LD}})$. In **Worked Example A** (Slide 6), $\text{LD} = 3$ yields:
$$\frac{1}{1 + e^{-3}} = \frac{1}{1 + 0.0498} = 0.953$$
meaning a 3-logit gap already places 95.3% of the two-name probability on Mary.

Logit difference is preferred over probability for two structural reasons:
1. **No saturation:** Probabilities flatten out near 0 and 1, hiding large internal shifts.
2. **Linearity in the final residual vector:** Because raw answer scores are a linear projection of the normalized final residual stream, $\text{LD}$ decomposes additively into component-by-component contributions.

### Minimal-Pair Experimental Baseline (160 Prompt Pairs)
All quantitative measurements in Slides 6–24 come from **160 prompt pairs** built from one template using **40 name pairs**, both name orders (`Mary and John` vs `John and Mary`), and both choices of which name repeats (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 6). Each **clean** prompt is paired with a **counterfactual** twin that changes **exactly one word (`S2`)**, flipping the correct answer:
- Clean: `When Mary and John went to the store, John gave a book to` $\rightarrow$ `Mary`
- Counterfactual: `When Mary and John went to the store, Mary gave a book to` $\rightarrow$ `John`

Because the two prompts differ by a single word, every internal difference between the two runs traces causally back to `S2`.

Measured baseline on GPT-2 Small (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 6, Page 7):
- **Behavioral accuracy:** 160/160 clean prompts and 160/160 counterfactual prompts answered correctly.
- **Clean mean $\text{LD}$:** `+3.90` (sd `1.43`).
- **Counterfactual mean $\text{LD}$** (scored using clean prompt's names): `-3.97` (sd `1.44`).
- **Mean two-name probability of right name:** `0.958` (`93.8%` single most likely entry over the full 50,257-word vocabulary).
- **Reference normalization gap:** `3.90 - (-3.97) = 7.86` score units (reported after rounding from unrounded means).

---

## 6. Evidence Boundaries and Open Questions

- **Single-template scope:** The 160-pair baseline tests one syntactic template in one model (GPT-2 Small). Passing behavioral tests on this template does not by itself prove the mechanism generalizes to other templates or models (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 24).
- **Probing vs. causal use:** Linear probes and lenses (`04-slides.txt`) show what information is decodable from activations, not whether downstream layers read it.
- **Intervention specificity:** Climbing to Rung 5 requires specifying *which* counterfactual contrast is tested (`06-slides.txt`, `08-slides.txt`), because every intervention only certifies causal dependence relative to the chosen contrast.
