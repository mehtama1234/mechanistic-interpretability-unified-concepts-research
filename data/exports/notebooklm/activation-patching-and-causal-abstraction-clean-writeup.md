# How do we prove which internal step actually carries a decision instead of just moving along with it? — Clean Companion Writeup

> **Domain:** `mechanistic-interpretability-unified-concepts-research` · **Fundamental Limit:** `feedback_or_delay` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How can you prove which inner part of a machine actually carries a decision rather than merely moving in step with it?

Take a pair of normal inputs that differ in one detail and lead to opposite answers. Run one input, swap in a single inner value from the other run, and check how much the final answer shifts back. Tracking where that swap restores the answer maps the true path of the decision through layers and positions. This answer changes when a swap tests the wrong spot or when a backup part cancels the shift downstream.

## 2. 5-Rung Why-Ladder
1. **What changed:** Replacing crude zero-ablation with counterfactual activation patching (interchange interventions) normalized by recovered fraction R, paired with formal causal abstraction alignment and three-criterion counterfactual design.
2. **Why it helps:** Swapping an activation from a valid minimal-contrast run keeps every number inside the model's real operating range and isolates the exact causal mediator carrying the single differing variable from its source token to the final prediction.
3. **Why that matters:** In deep multi-layer networks, a signal can sit at one token for seven layers before moving to the output position and passing through nonlinear feedback; without targeted swaps at each layer and position, we cannot trace when and where causal influence actually propagates.
4. **Simple picture:** Two identical thermostats are set to different rooms; instead of ripping out wires, you swap one circuit board from the warm thermostat into the cool one and watch whether the heater clicks on, proving that board carries the temperature setting.
5. **What would disprove it:** If swapping the proposed causal variable between base and source inputs that satisfy all three counterfactual criteria fails to match the high-level algorithm's predicted output shift (low Interchange Intervention Accuracy), the proposed causal alignment is disproven.

## 3. Analogy & Where It Breaks
- **Familiar example:** Troubleshooting two identical audio mixers with different EQ settings by swapping one plug-in filter card from mixer A into mixer B to see whether the sound changes, rather than yanking the card out and shorting the circuit to silence.
- **Where it breaks:** Swapping a physical mixer card usually adds linearly with other cards, whereas in a neural network patching multiple heads together need not equal the sum of their separate effects (three name movers together recover 0.36 versus a 0.31 sum), and first-order linear approximations break near sharp softmax switches.

## 4. Active-Recall Transfer Check
- **Scenario:** A logistics warehouse processes orders across three stations: intake, sorting, and packing. To test whether Station 2's barcode scanner controls the shipping label, an engineer unplugs Station 2's power cable, halting the entire belt, and concludes the scanner computes the whole route. Meanwhile, a second engineer only checks the scanner at Station 3 after packing.
- **Question:** *Why are both tests flawed, and what minimal swap test would actually isolate whether Station 2's scanner carries the destination code?*
- **Strong answer:** Identifies that unplugging power is like zero ablation (breaking downstream operation out of distribution) while checking Station 3 tests the wrong position; proposes swapping the scanner's valid destination signal from a twin order at Station 2 and checking whether the final label flips cleanly.
- **Common misconception:** Accepts that halting the belt proves Station 2 computes the entire route, or that finding no signal at Station 3 proves the scanner is unused.
