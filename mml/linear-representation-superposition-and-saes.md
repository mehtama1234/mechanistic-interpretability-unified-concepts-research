# How can a small set of wires store far more ideas than there are wires?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wires, directions, overlap, rare, filter

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a small bundle of shared wires hold thousands of separate ideas without mixing them into noise?

A small bundle of wires stores extra ideas by pointing each idea along its own slanted directions instead of giving each idea a private wire. Because most ideas are rare on any single sentence, slight overlap between slanted directions stays quiet after a simple cutoff filter. This packing breaks down whenever two overlapping ideas fire at the same time and their signals collide.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Trained an overcomplete sparse dictionary (Sparse Autoencoder) with an L1 sparsity penalty and unit-norm decoder columns to unpack dense activations into many rarely firing linear directions, instead of reading individual MLP neurons directly.
2. **Why it helps:** Individual neurons participate in multiple overlapping concept directions at once, so reading raw neuron values mixes unrelated triggers. Expanding activations into a wider sparse code isolates directions that fire only when a single coherent concept is present.
3. **Why that matters:** A transformer layer faces a strict channel-width boundary constraint (for example, 768 numbers per position in GPT-2 Small for hundreds of thousands of concepts). Unpacking overlapping directions reveals the stored concepts that were compressed inside that fixed width.
4. **Simple picture:** Three friends share a two-lane desk by angling three folders at 120 degrees. As long as only one friend puts a folder down at a time, a small guard rail ignores the slight negative bump on the other two angles; if two friends drop folders together, the stack jams.
5. **What would disprove it:** If an SAE dictionary fails to reduce activation reconstruction error without losing causal behavior—or if concepts such as days of the week lie on a curved loop where no sparse linear sum reproduces causal interventions—then linear sparse unpacking is insufficient for that concept.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A small radio tower with only a few frequency bands lets dozens of quiet emergency crews share overlapping channels because almost all crews stay silent at any given minute, and a squelch filter blocks faint bleed-through.
- **Where the analogy breaks:** Radio crews use fixed pre-assigned frequencies, whereas neural networks learn continuous high-dimensional vector directions whose overlap geometry changes with feature importance and sparsity—and some neural concepts form nonlinear circles rather than straight lines.
- **Boundary / counterexample:** Superposition fails when overlapping concepts co-occur frequently; linear decomposition misses nonlinear features like circular days of the week; and SAE dictionaries still leave unrecovered 'dark matter' residual error, feature splitting, and feature absorption.
- **Transfer puzzle:** A warehouse uses 10 barcode scanners to track 60 rare chemical hazards by assigning each hazard an overlapping pattern across scanners, with a threshold that ignores weak stray reflections. A new factory process starts shipping four hazards in the same crate every day. *What happens to the warehouse alarm system, and what guard or redesign is needed?*
  - *Strong answer:* Predicts that simultaneous co-occurrence will cause overlapping scanner patterns to add up past the threshold, triggering false or distorted alarms, because overlapping codes rely on rarity; proposes dedicating orthogonal channels to frequently co-occurring hazards or widening the decoding dictionary.
  - *Common misconception:* Assumes raising the threshold alone will cleanly separate all four co-occurring hazards without missing real signals.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Linear Representation Hypothesis** (storing concepts as fixed slanted directions summed across shared wires), **Polysemanticity** (one wire responding to several unrelated ideas because directions overlap), **Superposition** (packing more rare ideas than available wires using nearly perpendicular directions and a cutoff filter), **Sparse Autoencoder (SAE)** (an extra wide translator trained to rebuild activations using only a few active directions per input), **Dark Matter & Feature Absorption** (leftover signal the translator misses or a narrow label swallowing a broader one)
- **Source:** `research/deep-surveys/linear-representation-superposition-and-saes.md` (SHA-256: `873b13425a680b89…`)
- **What proof does not establish:** SAE feature dashboards prove correlation with text or image triggers, not causal use by the model; SAEs do not guarantee a unique ground-truth basis, and MoE neuron sparsity results in Qwen3.6-35B-A3B do not automatically generalize to dense transformers.
