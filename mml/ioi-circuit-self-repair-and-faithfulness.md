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
