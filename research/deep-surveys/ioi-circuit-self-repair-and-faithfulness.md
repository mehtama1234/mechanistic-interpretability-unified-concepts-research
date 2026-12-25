---
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Backup Circuits and Downstream Self-Repair Mask Real Components During Single-Site Knockouts

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 20–24)
> - `raw-material/auto-ingested/05-slides.txt` (Stanford CS 221M Lecture 5: Causal Methods & Benchmarks)
> - `raw-material/auto-ingested/08-slides.txt` (Stanford CS 221M Lecture 8: Causal Mediation Analysis)
> - `raw-material/auto-ingested/09-slides.txt` (Stanford CS 221M Lecture 9: IOI Pointer Mechanism)

**Why** can knocking out a head that writes `+1.18` score units directly toward the right answer produce almost zero change in the final output—and what does that tell us about faithfulness, completeness, and minimality?

---

## 1. The Head 9.6 Paradox: Large Direct Effect, Near-Zero Total Effect

When Direct Logit Attribution (Slide 12) and single-head activation patching (Slide 18) are compared side by side, one head breaks the expected agreement (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 20):

- **Direct Score Attribution (DLA) of Head 9.6:** **`+1.18`** raw answer scores toward the right name — the **third largest** direct writer in the entire model. On clean prompts it writes about `+1.2` raw answer scores; on mirrored counterfactuals about `-1.2` raw answer scores.
- **Single-head patching of Head 9.6 at `END`:** Recovered fraction **`R = -0.03`** (95% bootstrap CI `[-0.04, -0.02]`).

Patching Head 9.6 changes its direct write to the residual stream by roughly **`2.4` score units**, yet the final output barely moves. Something downstream cancels the change.

### Two Mechanisms Behind Direct $\neq$ Total Effect (Worked Example D)
`Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 20, Pages 21–22) identifies two distinct causal structures that make a single-component knockout look like zero:

1. **Redundancy (OR-gate backup):** The behavior succeeds whenever *any* of several parallel components fires. Knock out component $A$ alone and backup component $B$ still completes the task ($R \approx 0$); knock out both $A$ and $B$ together and the behavior fails.
2. **Compensation / Self-Repair ("Hydra effect"):** A downstream component reads the perturbed residual stream and adjusts its own output in the opposite direction, offsetting the change so that $\text{total effect} < \text{direct effect}$ (McGrath et al., 2023; Rushing & Nanda, 2024).

**Key Diagnostic Conclusion:** A near-zero total effect on a single component does *not* prove the component is unused. Telling redundancy apart from self-repair on Head 9.6 requires **path patching** (Goldowsky-Dill et al., 2023) — patching Head 9.6 while freezing chosen downstream components so that one causal pathway is isolated at a time.

---

## 2. The Complete IOI Circuit and Head Composition

Combining residual-stream patching (Slide 17), head-level patching (Slide 18), and Wang et al. (2023) reconstructs the multi-stage IOI algorithm (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 21):

| Stage | Position / Layers | Head Class & Measured Heads | Causal Role |
| :--- | :--- | :--- | :--- |
| **1. Detect repetition** | `S2` (early layers) | **Repeated-word** (e.g., `0.1`) & **Induction** heads | Attend from `S2` back to `S1`, marking that `John` has appeared twice. Invisible to patching at `END`. |
| **2. Move inhibition signal** | `S2` $\rightarrow$ `END` (Layers 7–8) | **S-inhibition heads** (`8.6` `+0.29`, `8.10` `+0.26`, `7.9` `+0.19`, `7.3` `+0.11`) | Carry *"S is repeated"* (and positional pointer info; `09-slides.txt`, Pages 8–12) from `S2` to `END`, reducing name movers' attention to `John`. |
| **3. Copy unrepeated name** | `END` (Layers 9–10) | **Name movers** (`9.9` `+0.22`, `10.0` `+0.11`, and `9.6` with Slide 20 caveat) | Attend to `Mary` (e.g., Head `9.9` puts `83.1%` attention on `IO`) and copy her into the output raw answer scores. |
| **4. Calibrate / oppose** | `END` (Layers 10–11) | **Negative name movers** (`10.7` `-0.49`, `11.10` `-0.23`) | Write *against* the attended name, dampening overconfidence. |
| **5. Backup reserve** | `END` (Layers 9–11) | **Backup name movers** (`9.7`, `10.6`, `10.10`, `11.2`; each moves $R$ by `< 0.08` alone) | Activate and take over when the primary name movers are knocked out. |

In Wang et al. (2023), the full circuit comprises **26 heads across 7 classes**. In plain summary: **find the repeated name, suppress it, copy the other one.**

### Induction Heads as a Canonical Example of Composition
`Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 21, Page 23; Olsson et al., 2022) highlights **induction heads** because they appear across nearly all studied language models and demonstrate cross-layer head composition directly:
- **Rule:** Given `"A B ... A"`, predict `"B"` (e.g., `"Mr Dursley was ... Mr"` $\rightarrow$ `"Dursley"`).
- **Two-head mechanism:** An earlier **previous-word head** writes information about the preceding word at every position. A later **induction head** uses that written signal in its keys: from the second `"Mr"`, it matches earlier positions whose previous word was `"Mr"`, lands on `"Dursley"`, and copies `"Dursley"` via its OV circuit.
- **Training dynamics:** Induction heads emerge during a sudden phase transition early in training, coinciding with a sharp jump in in-context learning ability.

---

## 3. Predicting Failure Under Distribution Shift

A mechanistic explanation should predict *where the model breaks*, not just where it succeeds (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 22). If the IOI circuit relies on *"suppress the repeated name"*, then repeating **both** names should strip away its core cue:

> *"Mary and John met. Mary spoke twice, then John gave a drink to"* $\rightarrow$ right answer is still **Mary**, but both names now appear twice.

Measured across **80 both-repeated prompts** and **80 standard IOI controls** built from the same names (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 22):

| Condition | Right Name Wins | Mean Logit Difference |
| :--- | :---: | :---: |
| **Standard IOI (80 controls)** | **`100%`** | **`3.72`** |
| **Both names repeated (80 prompts)** | **`86%`** | **`1.28`** |

The model still chooses the right name in 86% of cases (likely leaning on secondary cues such as recency and phrasing), but the mean logit margin collapses by **about two-thirds** (`3.72` $\rightarrow$ `1.28`, a `65.6%` drop), exactly as predicted. Slide 22 notes the honest scope boundary: this is an exploratory single-template test (80 prompts per condition) that confirms behavioral weakening without yet patching which individual heads shift.

---

## 4. Formal Circuit Evaluation Criteria

To prevent hand-wavy circuit claims, Wang et al. (2023) defined **three ablation-based criteria** for evaluating any proposed circuit $C$ inside a full model $M$ (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 23):

1. **Faithfulness:** With everything *outside* $C$ mean-ablated, does $C$ alone reproduce the full model's logit difference? (Tests whether $C$ is sufficient to explain the behavior.)
2. **Completeness:** For any subset $K \subseteq C$ knocked out, do $C \setminus K$ and $M \setminus K$ lose roughly the same performance? If the full model loses *less* than the isolated circuit, the full model is using extra components (such as backup heads) that $C$ missed.
3. **Minimality:** For every component $v \in C$, does there exist some subset $K \subseteq C \setminus \{v\}$ whose removal makes $v$ measurably matter? If not, $v$ is dead weight and should be pruned.

### Beyond the Three Criteria
Slide 23 notes a **fourth question** not covered by Wang et al.'s criteria: whether the circuit generalizes across other templates, training runs, and model families. To evaluate circuit-finding methods systematically (such as automated circuit discovery / ACDC, Conmy et al., 2023), the community now uses shared benchmarks such as **MIB** (Mechanistic Interpretability Benchmark; Mueller et al., 2025).

---

## 5. Honest Scope of the Evidence (Slide 24)

After activation patching and the distribution-shift check, `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 24) summarizes the exact boundary of what is proven:
- **Supported conclusion:** On this template, in GPT-2 Small, the last-position computation runs through a small, identifiable set of attention heads with tight bootstrap confidence intervals, and weakens when its repetition cue is removed.
- **Open questions left unresolved:** (1) Whether Head `9.6`'s near-zero total effect is redundancy or self-repair (requires path patching); (2) which exact heads act at `S2` (not patched individually at `S2` in this lecture); and (3) whether the same circuit holds across diverse templates. A careful mechanistic claim states what it covers, and stops there.
