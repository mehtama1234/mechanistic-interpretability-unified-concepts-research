# Why can a network seem stuck at guessing and then suddenly master a rule?

> Why can test scores stay flat for a long time after practice answers are memorized, and then jump all at once?

## The Core Answer

At first, the learner chooses to cram every practice answer by memory, which fails on new questions. Underneath, a simple rule is quietly taking shape, even though it stays hidden behind the louder memorized answers. A steady pull to shrink heavy memory habits slowly clears them away, so the rule takes over after a long delay.

## Five Steps Down to the Root Limit (Feedback Or Delay)
1. **What changed:** Tracked internal progress measures—Fourier frequency restricted/excluded loss, weight-norm concentration, two-layer induction-head attention scores, and Singular Learning Theory Local Learning Coefficients (LLC)—across training checkpoints instead of watching only external validation accuracy.
2. **Why it helps:** Measuring internal circuit strength directly separates fast high-norm memorization from slow low-norm rule formation, exposing continuous structural growth while external test scores remain flat.
3. **Why that matters:** Training dynamics hit a feedback or delay limit: external validation accuracy lags behind internal circuit formation because oversized memorizing weights mask the emerging generalizing subnetwork until weight decay or loss-landscape volume tips the balance.
4. **Concrete picture:** A student memorizes an answer key for fifty practice math problems while slowly figuring out the actual addition rule on scratch paper; on new tests the student keeps guessing until the teacher bans the answer sheet, and the student's score jumps overnight.
5. **What would disprove it:** Track restricted Fourier loss (keeping only key frequencies) and weight norms during modular-addition training: if restricted loss drops smoothly long before test accuracy jumps and removing weight decay prevents the jump, then the delay came from cleanup rather than a sudden epiphany.

## Where This Applies — and Where It Stops
- **Familiar situation:** A new commuter memorizes turn-by-turn landmarks for one route while gradually learning the city's grid layout; only when construction blocks the memorized landmarks does the driver switch to the grid and suddenly navigate any detour.
- **Where this stops matching:** A human driver consciously notices roadblocks and decides to use a map, whereas gradient descent with weight decay shifts automatically from high-norm memorization to lower-norm trigonometric or compositional circuits purely through loss minimization and basin volume.
- **Boundary / counterexample:** Exact per-neuron Fourier reverse-engineering holds on algorithmic tasks like modular addition; at 13B+ LLM scale, developmental indicators such as Local Learning Coefficients and induction scores track macroscopic transitions and must be corroborated with causal ablations.
- **Transfer check:** A robotics team trains a small policy with mild weight decay on 40% of possible warehouse grid layouts. After 1,000 updates, training success hits 100% while held-out layout success stays at 5% for the next 8,000 updates. A junior engineer wants to stop training early. *Before stopping training, what internal signals should the team inspect to tell whether a general navigation rule is quietly forming underneath memorization?*
  - *Strong answer:* Recommends tracking internal progress measures—such as parameter-norm decay, low-dimensional coordinate/frequency structure, or local geometric complexity (LLC)—to check whether a lower-norm general rule is growing underneath flat test scores while weight decay cleans up memorizing weights.
  - *Common misconception:* Assumes flat validation accuracy after zero training loss proves internal learning has stopped and no general circuit can be forming.

## Technical Terms & Sources
- **Technical terms:** **Grokking** (a long delay after cramming training answers where test scores suddenly jump once a compact rule takes over), **Fourier Multiplication Algorithm** (the trigonometric wave rule that adds angles on circles to compute modular sums with small weights), **Induction Head** (a two-step copying rule that looks for an earlier matching cue and repeats what followed it), **Local Learning Coefficient (RLCT / LLC)** (a geometric complexity score from Singular Learning Theory measuring how compact and favored a hidden rule basin is)
- **Source:** `research/deep-surveys/induction-heads-grokking-and-learning-dynamics.md` (SHA-256: `da40366d9d4ec6d5…`)
- **Scope limits:** Macroscopic LLC trajectories and loss bumps in large language models do not by themselves prove every neuron's exact algorithm without targeted causal ablations.

*Draft under human review.*
