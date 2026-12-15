# How do we prove which internal step actually carries a decision instead of just moving along with it?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** pair, swap, shift, path, check

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can you prove which inner part of a machine actually carries a decision rather than merely moving in step with it?

Take a pair of normal inputs that differ in one detail and lead to opposite answers. Run one input, swap in a single inner value from the other run, and check how much the final answer shifts back. Tracking where that swap restores the answer maps the true path of the decision through layers and positions. This answer changes when a swap tests the wrong spot or when a backup part cancels the shift downstream.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Replacing crude zero-ablation with counterfactual activation patching (interchange interventions) normalized by recovered fraction R, paired with formal causal abstraction alignment and three-criterion counterfactual design.
2. **Why it helps:** Swapping an activation from a valid minimal-contrast run keeps every number inside the model's real operating range and isolates the exact causal mediator carrying the single differing variable from its source token to the final prediction.
3. **Why that matters:** In deep multi-layer networks, a signal can sit at one token for seven layers before moving to the output position and passing through nonlinear feedback; without targeted swaps at each layer and position, we cannot trace when and where causal influence actually propagates.
4. **Simple picture:** Two identical thermostats are set to different rooms; instead of ripping out wires, you swap one circuit board from the warm thermostat into the cool one and watch whether the heater clicks on, proving that board carries the temperature setting.
5. **What would disprove it:** If swapping the proposed causal variable between base and source inputs that satisfy all three counterfactual criteria fails to match the high-level algorithm's predicted output shift (low Interchange Intervention Accuracy), the proposed causal alignment is disproven.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Troubleshooting two identical audio mixers with different EQ settings by swapping one plug-in filter card from mixer A into mixer B to see whether the sound changes, rather than yanking the card out and shorting the circuit to silence.
- **Where the analogy breaks:** Swapping a physical mixer card usually adds linearly with other cards, whereas in a neural network patching multiple heads together need not equal the sum of their separate effects (three name movers together recover 0.36 versus a 0.31 sum), and first-order linear approximations break near sharp softmax switches.
- **Boundary / counterexample:** A zero recovered fraction at the final token does not rule out a head that acts at an earlier token (head 0.1 scores 0.00 at END while acting at S2), and symmetric denoising/noising pairs do not provide independent confirmation.
- **Transfer puzzle:** A logistics warehouse processes orders across three stations: intake, sorting, and packing. To test whether Station 2's barcode scanner controls the shipping label, an engineer unplugs Station 2's power cable, halting the entire belt, and concludes the scanner computes the whole route. Meanwhile, a second engineer only checks the scanner at Station 3 after packing. *Why are both tests flawed, and what minimal swap test would actually isolate whether Station 2's scanner carries the destination code?*
  - *Strong answer:* Identifies that unplugging power is like zero ablation (breaking downstream operation out of distribution) while checking Station 3 tests the wrong position; proposes swapping the scanner's valid destination signal from a twin order at Station 2 and checking whether the final label flips cleanly.
  - *Common misconception:* Accepts that halting the belt proves Station 2 computes the entire route, or that finding no signal at Station 3 proves the scanner is unused.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Activation Patching (Interchange Intervention)** (swapping one internal activation from a valid paired run to measure causal shift), **Recovered Fraction (R)** (the fraction of the full clean-to-counterfactual answer gap restored by a swap), **Attribution Patching** (a fast linear approximation to all swaps at once that must be checked by exact patching near sharp switches), **Causal Abstraction** (checking whether swapping a neural subspace matches swapping a variable in a clear step-by-step rule), **Distributed Alignment Search (DAS)** (finding a rotated internal direction whose swaps match the target rule while keeping model weights frozen)
- **Source:** `research/deep-surveys/activation-patching-and-causal-abstraction.md` (SHA-256: `c687ab11b811d505…`)
- **What proof does not establish:** Single-site patching cannot by itself distinguish redundancy from downstream self-repair, and causal abstraction criteria are always relative to the candidate symbolic algorithm being tested.
