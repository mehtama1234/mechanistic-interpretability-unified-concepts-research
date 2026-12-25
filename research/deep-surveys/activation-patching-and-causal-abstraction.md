---
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Swapping One Internal Activation Proves Causation Only When Downstream Paths Are Controlled

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 15–19)
> - `raw-material/auto-ingested/05-slides.txt` (Stanford CS 221M Lecture 5: Atticus Geiger — Causal Mediation, Causal Abstraction, DAS, DBM)
> - `raw-material/auto-ingested/06-slides.txt` (Stanford CS 221M Lecture 5/6: Surgical Interventions)
> - `raw-material/auto-ingested/08-slides.txt` (Stanford CS 221M Lecture 8: Causal Mediation Analysis)
> - `raw-material/auto-ingested/09-slides.txt` (Stanford CS 221M Lecture 9: Designing Counterfactuals for Causal Abstraction)

**Why** can a model component show strong correlation with the right answer yet still fail to prove the model relies on it—and why can swapping a single internal activation return zero effect even when that component is actively writing to the output?

---

## 1. From Observing Activations to Intervening on Them

Observational tools (Logit Lens, Direct Logit Attribution, attention maps) cannot tell whether a model *relies* on an internal activation or whether the activation merely correlates with the output. To establish causal evidence, **activation patching** (also called **interchange intervention** in Geiger et al., 2020; `05-slides.txt`, Page 23; `08-slides.txt`, Page 2) compares two normal runs that differ in exactly one semantic variable (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 15; Vig et al., 2020; Meng et al., 2022; Chan et al., 2022):

1. Run the model on a **clean** prompt (`...John gave a book to` $\rightarrow$ `Mary`) and cache every internal activation.
2. Run the model on a **counterfactual** prompt (`...Mary gave a book to` $\rightarrow$ `John`) and cache its activations.
3. Re-run the counterfactual prompt while swapping in **one activation** from the clean run, leaving everything else unchanged.

If the output shifts back toward the clean answer, that activation carries causal information that the output depends on.

### Why Targeted Patching Beats Crude Ablation
`Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 15–16) contrasts three cruder ablations with targeted patching:
- **Zero ablation:** Sets an activation to zero, which can push downstream blocks into out-of-distribution states never seen in normal operation.
- **Mean ablation:** Replaces the activation with its dataset average.
- **Resample ablation:** Replaces it with an activation from a random other input.
- **Activation patching:** A targeted resample ablation whose replacement comes from a valid **counterfactual** input (preferred over the older word "corrupted", since the sentence is completely grammatical) that differs in *exactly* the variable of interest. Every activation stays inside the model's real operating range.

---

## 2. Quantifying Causal Effect: Recovered Fraction and Attribution Patching

### The Recovered Fraction ($R$)
To put every intervention on a common scale, `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 16; Heimersheim & Nanda, 2024; Zhang & Nanda, 2024) defines the **recovered fraction**:
$$R = \frac{\text{LD}_{\text{patched}} - \text{LD}_{\text{cf}}}{\text{LD}_{\text{clean}} - \text{LD}_{\text{cf}}}$$
- $R = 1$: Patching that single activation restores the entire **7.86-logit** gap (`+3.90` vs `-3.97`).
- $R = 0$: Patching does nothing.
- $R > 1$ or $R < 0$: Overshoots or pushes against the clean answer (as negative name movers do).

**Denoising vs. Noising:**
- **Denoising** copies clean activations into the counterfactual run (asks whether a site carries enough signal to restore the clean answer).
- **Noising** copies counterfactual activations into the clean run (asks whether the clean behavior breaks without that site).

Neither is a strict test of sufficiency or necessity on its own because of redundancy and self-repair (Slide 20). Moreover, on the 160 mirror-symmetric IOI pairs (where every clean prompt is another pair's counterfactual), noising matched denoising within `0.003` — which Slide 18 explicitly notes is *not* independent confirmation, because symmetry makes the two directions nearly the same experiment.

### Fast Screening: Attribution Patching
When scanning hundreds or thousands of components, **attribution patching** (Nanda, 2023; Kramár et al., 2024 / AtP*) approximates every patch effect simultaneously using a first-order Taylor expansion in **one forward pass and one backward pass** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 16, Pages 17–18):
$$\Delta M \approx (a_{\text{clean}} - a_{\text{cf}})^\top \left.\frac{\partial M}{\partial a}\right|_{a = a_{\text{cf}}}$$
Because this linear approximation can fail sharply across strongly nonlinear operations — especially **attention softmax** — it is used to shortlist candidates that are then verified by exact activation patching.

---

## 3. Locating Information Flow in GPT-2 Small (IOI)

### Residual-Stream Patching Map (180 Experiments)
Patching the residual stream entering each of the **12 layers** across all **15 word positions** produces 180 measurements (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 17). Only two position columns light up — `S2` (where the prompts differ) and `END` (where the prediction is made):

| Entering Layer | Patch at `S2` ($R$) | Patch at `END` ($R$) |
| :--- | :---: | :---: |
| **Layers 0 to 7** | `~0.9` to `1.0` | `~0` |
| **Layer 8** | **`0.67`** | **`0.30`** |
| **Layer 9** | **`0.04`** | **`0.93`** |
| **Layers 10 to 11** | `~0` | `~1.0` |

Before inspecting a single head, this map localizes the computation: through layer 7, the distinguishing signal stays at `S2`; between layers 7 and 9, attention heads move it to `END` (noise cells are at most `-0.03`).

### Head-Level Patching at `END` (144 Heads, 1,000-Bootstrap 95% CIs)
Patching each of the 144 heads individually at `END` reveals a sparse set of causal heads matching Wang et al. (2023) (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 18):

| Head | Role Class | Recovered Fraction ($R$) | 95% Bootstrap CI |
| :--- | :--- | :---: | :---: |
| **8.6** | S-inhibition | **`+0.29`** | `[+0.27, +0.30]` |
| **8.10** | S-inhibition | **`+0.26`** | `[+0.25, +0.28]` |
| **7.9** | S-inhibition | **`+0.19`** | `[+0.18, +0.20]` |
| **7.3** | S-inhibition | **`+0.11`** | `[+0.10, +0.11]` |
| **9.9** | Name mover | **`+0.22`** | `[+0.21, +0.24]` |
| **10.0** | Name mover | **`+0.11`** | `[+0.11, +0.12]` |
| **10.7** | Negative name mover | **`-0.49`** | `[-0.51, -0.47]` |
| **11.10** | Negative name mover | **`-0.23`** | `[-0.24, -0.22]` |

**Worked Calculation for Head 9.9** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 19): Patching Head 9.9's clean output at `END` moves counterfactual $\text{LD}$ from `-3.97` to `-2.22`:
$$R = \frac{-2.22 - (-3.97)}{3.90 - (-3.97)} = \frac{1.75}{7.86} = 0.22$$
Patching Head 9.9 across *every* position yields `0.23`, confirming its causal effect sits at `END`.

### Two Crucial Patching Pitfalls (Slide 19)
1. **Total effects do not add linearly:** Patching the three name movers (`9.6`, `9.9`, `10.0`) together recovers **`0.36`**, exceeding the **`0.31`** sum of their individual effects.
2. **A zero at the wrong position proves nothing:** Head `0.1` recovers **`0.00`** at `END`, yet Wang et al. identify it as a repeated-word head operating at **`S2`**, not `END`.

---

## 4. Causal Mediation, Causal Abstraction, and Counterfactual Design

Stanford CS 221M (`05-slides.txt`, `08-slides.txt`, `09-slides.txt`) situates activation patching inside a general formal theory:

1. **Causal Mediation Analysis (`08-slides.txt`; Robins & Greenland, 1992; Pearl, 2001; Vig et al., 2020; Meng et al., 2022):** Treats an internal component as a *mediator* between input and output, separating **direct** vs **indirect** effects using metrics such as $\text{LogOdds}(\text{France}, \text{Japan} \mid \text{Eiffel Tower})$ when patching between *"The Eiffel Tower is in the country of France"* and *"The Tokyo Tower is in the country of Japan"*.
2. **Causal Abstraction (`05-slides.txt`, Pages 16–28; Geiger et al., 2020, 2021, 2024, 2025a/b):** Formalizes what it means for a neural network $\mathcal{N}$ to implement a high-level symbolic algorithm $\mathcal{A}$. For two-digit addition ($17 + 25 = 42$ vs $30 + 47 = 77$), swapping the internal neural representation aligned with the high-level **carry variable** $C = [X_1 + Y_1 \ge 10]$ must produce the exact counterfactual sum predicted by $\mathcal{A}$ (measured by **Interchange Intervention Accuracy**, $\text{IIA}$; `09-slides.txt`, Page 18).
3. **Distributed Alignment Search (DAS) & Desiderata-Based Masking (DBM) (`05-slides.txt`, Pages 25–27):** Because neural variables often live in rotated linear subspaces rather than single neurons, DAS (Geiger et al., 2024) freezes the model weights and learns an orthogonal rotation $F$ via gradient descent so that interchange interventions match the causal model; DBM (Davies et al., 2023) trains masks over fixed frozen features.
4. **Three Criteria for Designing Counterfactuals (`09-slides.txt`, Page 19):** A base/source pair $(b, s)$ tests a target causal variable $X$ cleanly only if:
   - **Change variable:** $\mathcal{A}(b)[X] \neq \mathcal{A}(s)[X]$ (base and source assign different values to $X$).
   - **Change output:** Intervening on $X$ changes the high-level output ($\mathcal{A}_{X \leftarrow \mathcal{A}(s)[X]}(b) \neq \mathcal{A}(b)$).
   - **Rule out alternatives:** The predicted intervened output differs from what intervening on a rival variable $W$ would produce.

As a concrete example (`09-slides.txt`, Pages 8–12), CS 221M tests whether GPT-2 stores the IOI subject as a **literal name** (`Bob`) or as a **positional pointer** (`#3` vs `#1`) by swapping the subject pointer between *"Alice and Bob went to the library. Bob gave a book to"* and *"Bob and Alice went to the library. Bob gave a book to"*. Both prompts have the *same* literal subject (`Bob`) and *same* answer (`Alice`), yet patching the pointer flips `#3` to `#1` and flips the output to `Bob` — ruling out a literal-value-only hypothesis.

---

## 5. Evidence Boundaries

- **Single-site patching cannot separate redundancy from compensation:** As Slide 19–20 emphasize, an $R \approx 0$ score can mask an active head that is backed up or cancelled downstream.
- **Linear approximations break near sharp nonlinearities:** Attribution patching is a rough screening method, not a substitute for exact patching.
- **Counterfactuals are model-relative:** The three counterfactual design criteria (`09-slides.txt`, Page 19) are defined *relative to a candidate high-level algorithm $\mathcal{A}$*; if the true mechanism lies outside the candidate space, IIA remains incomplete.
