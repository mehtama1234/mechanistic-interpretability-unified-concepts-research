# How can we trace which hidden steps pass a clue from one layer to the next?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** clues, bridge, steps, path, gaps

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can we map which early hidden clues actually feed into later clues across layers during a single answer?

A snapshot of one layer shows active clues, but not how they move forward. Replacing each hidden block with a sparse bridge maps input clues directly to output clues so we can trace a clear path of steps across layers. This traced path stays reliable only if leftover unmapped gaps do not carry the real answer.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Trained sparse transcoders to map each MLP block's input to its output through a sparse feature code, then stacked them across layers to build prompt-specific attribution graphs.
2. **Why it helps:** Standard SAEs only reconstruct activations at one point, leaving the nonlinear MLP transition opaque. Mapping MLP input directly to MLP output through sparse codes exposes explicit linear weights from earlier features to later features.
3. **Why that matters:** Multi-hop reasoning and forward planning depend on waiting and movement of intermediate information across layers (such as computing 'Texas' before 'Austin' or activating a rhyme word before the line ends). Attribution graphs trace that cross-layer movement directly on a single prompt.
4. **Simple picture:** Instead of taking separate photos of packages at two different warehouse doors, you install clear sorting chutes between the doors so you can watch each labeled box slide from the 'Dallas' chute into the 'Texas' chute and out to 'Austin'.
5. **What would disprove it:** Intervene directly on the traced intermediate feature (for example, suppress or swap the 'Texas' feature in the real model): if the final output ('Austin') does not shift as predicted by the attribution graph, then the traced edge was an artifact and the real computation traveled through unmodeled residual error.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A relay race handoff sheet that records which runner passed the baton to whom at each leg, rather than just listing which runners were on the track at each minute.
- **Where the analogy breaks:** In a relay race, one whole baton passes along a single track, whereas in a transformer many sparse features combine additively, attention heads route signals dynamically across token positions, and unmodeled residual 'dark matter' can bypass the sparse chutes.
- **Boundary / counterexample:** Attribution graphs are prompt-specific approximations whose fidelity depends on small transcoder error; the local corpus documents transcoders and attribution graphs but does not contain empirical specs for cross-layer/cross-model crosscoders, and full end-to-end causal validation across prompts remains an open problem.
- **Transfer puzzle:** A city water department builds a simplified pipe map linking pumping stations to neighborhood faucets, but 35% of total water flow runs through unmapped underground bypass tunnels. *If a technician uses only the simplified map to predict which valve shuts off a downtown leak, what will go wrong and what check is required?*
  - *Strong answer:* Predicts that closing the mapped valve may fail to stop the leak because the unmapped bypass tunnels ('dark matter' gaps) carry a large share of the real flow; requires measuring the unmapped flow fraction and directly testing the valve intervention in the real network.
  - *Common misconception:* Assumes that because the mapped pipes show a clear connected route from pump to faucet, shutting that pipe guarantees the leak will stop.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Transcoder** (a sparse bridge trained to imitate an MLP block by mapping its input to its output), **Attribution Graph** (a prompt-specific map of which earlier clues drive later clues and final outputs), **Causal Mediation Analysis** (swapping an intermediate clue between paired prompts to measure how much output shifts), **Dark Matter Error Node** (the unmodeled leftover gap between the sparse bridge output and the real MLP output)
- **Source:** `research/deep-surveys/transcoders-crosscoders-and-attribution-graphs.md` (SHA-256: `7c7ec584f18b863b…`)
- **What proof does not establish:** Prompt-specific attribution graphs show candidate pathways on one prompt under fixed attention and sparse MLP approximation; they do not prove circuit generalization across prompts or model families, and crosscoder benchmarks are outside the inspected local sources.
