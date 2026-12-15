# mechanistic-interpretability-unified-concepts-research — Why can removing a major active part of a system leave the final answer almost unchanged?

# The IOI Circuit, Direct vs. Total Effects, Self-Repair, and Circuit Faithfulness

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 20–24)
> - `raw-material/auto-ingested/05-slides.txt` (Stanford CS 221M Lecture 5: Causal Paradigm & Benchmarks)
> - `raw-material/auto-ingested/08-slides.txt` (Stanford CS 221M Lecture 8: Causal Mediation Analysis)
> - `raw-material/auto-ingested/09-slides.txt` (Stanford CS 221M Lecture 9: IOI Pointer Mechanism)

---

## 1. The Head 9.6 Paradox: Large Direct Effect, Near-Zero Total Effect

When Direct Logit Attribution (Slide 12) and single-head activation patching (Slide 18) are compared side by side, one head breaks the expected agreement (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 20):

- **Direct Logit Attribution (DLA) of Head 9.6:** **`+1.18`** logits toward the right name — the **third largest** direct writer in the entire model. On clean prompts it writes about `+1.2` logits; on mirrored counterfactuals about `-1.2` logits.
- **Single-head patching of Head 9.6 at `END`:** Recovered fraction **`R = -0.03`** (95% bootstrap CI `[-0.04, -0.02]`).

Patching Head 9.6 changes its direct write to the residual stream by roughly **`2.4` logits**, yet the final output barely moves. Something downstream cancels the change.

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
| **1. Detect repetition** | `S2` (early layers) | **Duplicate-token** (e.g., `0.1`) & **Induction** heads | Attend from `S2` back to `S1`, marking that `John` has appeared twice. Invisible to patching at `END`. |
| **2. Move inhibition signal** | `S2` $\rightarrow$ `END` (Layers 7–8) | **S-inhibition heads** (`8.6` `+0.29`, `8.10` `+0.26`, `7.9` `+0.19`, `7.3` `+0.11`) | Carry *"S is repeated"* (and positional pointer info; `09-slides.txt`, Pages 8–12) from `S2` to `END`, reducing name movers' attention to `John`. |
| **3. Copy unrepeated name** | `END` (Layers 9–10) | **Name movers** (`9.9` `+0.22`, `10.0` `+0.11`, and `9.6` with Slide 20 caveat) | Attend to `Mary` (e.g., Head `9.9` puts `83.1%` attention on `IO`) and copy her into the output logits. |
| **4. Calibrate / oppose** | `END` (Layers 10–11) | **Negative name movers** (`10.7` `-0.49`, `11.10` `-0.23`) | Write *against* the attended name, dampening overconfidence. |
| **5. Backup reserve** | `END` (Layers 9–11) | **Backup name movers** (`9.7`, `10.6`, `10.10`, `11.2`; each moves $R$ by `< 0.08` alone) | Activate and take over when the primary name movers are knocked out. |

In Wang et al. (2023), the full circuit comprises **26 heads across 7 classes**. In plain summary: **find the repeated name, suppress it, copy the other one.**

### Induction Heads as a Canonical Example of Composition
`Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 21, Page 23; Olsson et al., 2022) highlights **induction heads** because they appear across nearly all studied transformers and demonstrate cross-layer head composition directly:
- **Rule:** Given `"A B ... A"`, predict `"B"` (e.g., `"Mr Dursley was ... Mr"` $\rightarrow$ `"Dursley"`).
- **Two-head mechanism:** An earlier **previous-token head** writes information about the preceding token at every position. A later **induction head** uses that written signal in its keys: from the second `"Mr"`, it matches earlier positions whose previous token was `"Mr"`, lands on `"Dursley"`, and copies `"Dursley"` via its OV circuit.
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

---

# Why can removing a major active part of a system leave the final answer almost unchanged?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** backup, offset, cancel, freeze, break

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can a part that pushes strongly toward the right answer show almost zero change when you swap or remove it?

A single knockout looks silent whenever a backup part steps in or a later part adjusts to cancel the edit. Because that hidden offset hides an active worker, a zero effect does not mean the part is unused. To tell a backup from a later offset, you freeze downstream parts while editing one route at a time, and you test where the rule should break. This answer changes when a system has no parallel backup and no downstream feedback, so every active part shows up on a single knockout.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Comparing Direct Logit Attribution against single-head patching to uncover the Head 9.6 paradox (+1.18 direct logits vs R = -0.03 total), then adding path patching, distribution-shift failure prediction, and Wang et al.'s three circuit criteria (faithfulness, completeness, minimality).
2. **Why it helps:** Separating direct effects from total effects exposes backup heads and downstream self-repair that mask active components, while testing a predicted failure mode (repeating both names shrinks the margin from 3.72 to 1.28) verifies that the circuit relies on the exact cue claimed.
3. **Why that matters:** Over-parameterized networks contain redundant backup paths and self-repairing downstream heads that impose a strict boundary constraint on single-site ablation: any circuit claim that ignores completeness, minimality, or failure prediction will misclassify active components or miss hidden backups.
4. **Simple picture:** Two generators power a hospital wing with an automatic voltage regulator downstream; shutting off one generator leaves the lights steady either because the backup generator carries the load or because the regulator boosts output to cancel the drop, so you only see the generator's real load when you freeze the regulator or test both generators together.
5. **What would disprove it:** If isolating the proposed circuit while mean-ablating everything outside fails to reproduce the model's score gap (low faithfulness), or if knocking out a subset hurts the isolated circuit much more than the full model (low completeness), or if removing the supposed cue fails to weaken the margin under distribution shift, the circuit claim is disproven.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A rowing crew where one strong rower stops pulling, yet the boat barely slows because a reserve rower pulls harder and the coxswain adjusts the stroke to offset the imbalance.
- **Where the analogy breaks:** In a rowing boat you can literally see the reserve rower lean in, whereas inside a transformer backup heads and negative name movers interact through continuous 768-dimensional vector sums, requiring path patching and subset ablations to separate parallel backup from active downstream cancellation.
- **Boundary / counterexample:** Wang et al.'s three criteria (faithfulness, completeness, minimality) are measured on a chosen task template and do not by themselves establish whether the circuit holds across other templates, training seeds, or model families.
- **Transfer puzzle:** A cloud service has a primary cache node that logs 35% of all direct reads, plus a warm standby replica and an auto-scaler downstream. When an SRE kills the primary cache node alone during a drill, customer latency barely changes, so the SRE concludes the primary cache node is unused dead weight and deletes it from the architecture diagram. *Why is the SRE's conclusion wrong, and what two tests would reveal the true role of the primary node and the standby?*
  - *Strong answer:* Explains that near-zero latency change on a single knockout can be caused by backup takeover or downstream auto-scaler offset rather than non-use; proposes freezing the auto-scaler (analogous to path patching) to measure the direct drop and knocking out primary plus standby together (completeness check).
  - *Common misconception:* Agrees that because killing the primary node caused no latency spike, it was unused and safe to omit from the system map.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Direct Effect vs. Total Effect** (a part's own direct write versus the net output change after later parts offset or cancel it), **Self-Repair (Hydra Effect)** (downstream components reading a perturbation and adjusting to cancel its effect), **Path Patching** (editing one component while freezing chosen downstream routes to isolate a single pathway), **Faithfulness, Completeness, and Minimality** (three ablation checks testing whether a circuit alone reproduces the task, misses no backups, and contains no dead weight), **Induction Head** (a two-layer head pair that copies the token after an earlier match (A B ... A -> B))
- **Source:** `research/deep-surveys/ioi-circuit-self-repair-and-faithfulness.md` (SHA-256: `82c9e282a3c13e10…`)
- **What proof does not establish:** The lecture's single-head measurements do not settle whether Head 9.6's cancellation is redundancy or self-repair (path patching is required), do not individually patch heads at S2, and do not verify template-generalization.
