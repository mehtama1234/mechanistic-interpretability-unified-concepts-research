# mechanistic-interpretability-unified-concepts-research — Why can a network seem stuck at guessing and then suddenly master a rule?

# Induction Heads, Grokking, and Learning Dynamics

> **Primary Local Sources:**
> - `raw-material/frontier-sources/developmental-interp-slt-grokking-2026.md` (Nanda et al. 2022/2023 modular addition Fourier Multiplication Algorithm; Olsson et al. 2022 induction heads up to 13B; `arXiv:2508.15841` Developmental Interpretability Review; `arXiv:2603.29262` Grokking & SLT)
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 21: Induction heads, two-layer composition, sudden transition early in training)
> - `raw-material/auto-ingested/02-slides.txt` (Page 40: Induction head copying previous tokens via attention)
> - `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md` (Developmental interpretability, saddle-to-saddle dynamics, Singular Learning Theory, internal progress measures)

---

## 1. Core Problem: Why Sudden Capability Jumps Hide Continuous Internal Formation

Standard training curves plot only external scalars—training loss and validation accuracy. Those external curves make major capability shifts look like sudden, mysterious jumps:
1. In **grokking**, test accuracy remains stuck at chance long after training loss hits zero, then suddenly leaps to near 100% (`developmental-interp-slt-grokking-2026.md`, Section 1).
2. In **language model pretraining**, in-context learning (ICL) jumps abruptly during a narrow early training window accompanied by a small bump in the loss curve (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 21; `developmental-interp-slt-grokking-2026.md`, Section 2).

Developmental interpretability explains this paradox through the **feedback or delay** limit: external validation accuracy lags far behind internal circuit formation because fast, high-norm memorization initially dominates the output logits, masking a slower, lower-norm generalizing circuit until regularization or loss-landscape volume tips the balance.

---

## 2. Two-Layer Composition: How Induction Heads Emerge Across Scale

An **induction head** implements in-context pattern completion: given `[A][B] ... [A]`, predict `[B]` (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 21; `02-slides.txt`, Page 40). It cannot be built by a single attention layer alone; it requires **K-composition across two layers**:
1. **Previous-token head (earlier layer):** Attends from each position $t$ to position $t-1$ and writes information about the preceding token (`[A]`) into the residual stream at position `[B]`.
2. **Induction head (later layer):** Uses that written previous-token tag in its keys. From the current query (`[A]`), it attends to earlier positions whose previous token was also `[A]` (landing on `[B]`), and copies `[B]` through its OV circuit into the output logits (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 21).

Across small transformers and frontier-scale models up to **13B parameters**, Olsson et al. (2022) showed that induction heads form during a sharp phase change early in training—precisely coinciding with a jump in the model's in-context learning score (`developmental-interp-slt-grokking-2026.md`, Section 2). Ablating these heads removes most of the ICL jump in small models and remains a major causal driver in larger transformers.

---

## 3. Grokking and the Fourier Multiplication Algorithm (Nanda et al., 2022/2023)

On modular addition $(a + b) \bmod P$ (e.g., $P = 113$), a one-layer transformer trained with weight decay memorizes training pairs first, yet later discovers an exact **Fourier Multiplication Algorithm** (`developmental-interp-slt-grokking-2026.md`, Section 1):
1. **Circular embedding:** Inputs $a, b$ are mapped onto trigonometric waves $\cos(\omega_k a), \sin(\omega_k a)$ and $\cos(\omega_k b), \sin(\omega_k b)$ at a small set of key frequencies $\omega_k = 2\pi k / P$.
2. **Trigonometric angle addition:** Nonlinear MLP neurons multiply these components to compute:
   $$\cos(\omega_k(a + b)) = \cos(\omega_k a)\cos(\omega_k b) - \sin(\omega_k a)\sin(\omega_k b)$$
   $$\sin(\omega_k(a + b)) = \sin(\omega_k a)\cos(\omega_k b) + \cos(\omega_k a)\sin(\omega_k b)$$
3. **DFT unembedding readout:** Output logits project onto $\cos(\omega_k(a + b - c))$ summed over the key frequencies, peaking sharply at the true modular sum $c \equiv (a + b) \bmod P$.

### Three Continuous Internal Phases
By measuring **restricted loss** (keeping only the key Fourier frequencies), **excluded loss** (removing those frequencies), and weight-norm concentration, Nanda et al. proved that grokking is not a single-step epiphany. It unfolds in three overlapping phases (`developmental-interp-slt-grokking-2026.md`, Section 1):
- **Phase 1 — Memorization:** Fast lookup weights fit the training split to zero loss, while test loss stays high.
- **Phase 2 — Circuit Formation:** The generalizing trigonometric circuit forms continuously underneath the memorization weights even while test accuracy looks flat.
- **Phase 3 — Cleanup:** Weight decay steadily shrinks the larger-norm memorizing weights because the Fourier circuit achieves zero training loss with strictly lower parameter norm. Once the memorizing weights decay below the Fourier circuit's margin, test accuracy snaps upward.

---

## 4. Singular Learning Theory (SLT) and Internal Progress Measures (2025–2026)

Recent developmental syntheses (`arXiv:2508.15841`, 2025; `arXiv:2603.29262`, March 2026; `oxford-aigi-understanding-ai-from-inside-2026.md`) generalize grokking and induction-head emergence using **Singular Learning Theory (SLT)**:
- **Degenerate Loss Geometry:** Deep networks are *singular* models whose parameter-to-function map is many-to-one. Effective complexity is governed not by raw parameter count, but by Watanabe's **Real Log Canonical Threshold (RLCT, $\lambda$)**—estimated locally during training via the **Local Learning Coefficient (LLC)**.
- **Implicit Simplification & Saddle-to-Saddle Dynamics:** Solutions with lower effective complexity (lower RLCT / larger basin volume) are favored by free energy and regularization. Training moves across discrete developmental stages—passing through saddles from high-complexity memorization toward lower-complexity generalizing circuits (`developmental-interp-slt-grokking-2026.md`, Section 3).
- **Early Warning via Progress Measures:** Tracking internal progress measures (Fourier restricted loss, induction-head attention scores, LLC trajectories) reveals structural reorganization long before external validation loss registers a change.

---

## 5. Evidence Boundaries
- Complete per-neuron trigonometric reverse-engineering is verified on algorithmic tasks like modular addition; at 13B+ LLM scale, developmental tracking relies on macroscopic circuit scores (induction scores, loss-bump timing, LLC estimates) rather than full end-to-end weight proofs (`developmental-interp-slt-grokking-2026.md`, Section 4).
- LLC estimates depend on sampling hyperparameters and batch geometry, so inferred developmental transitions must be paired with causal ablations on the emerging heads or subcircuits.

---

# Why can a network seem stuck at guessing and then suddenly master a rule?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** cram, rule, shrink, hidden, delay

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can test scores stay flat for a long time after practice answers are memorized, and then jump all at once?

At first, the learner chooses to cram every practice answer by memory, which fails on new questions. Underneath, a simple rule is quietly taking shape, even though it stays hidden behind the louder memorized answers. A steady pull to shrink heavy memory habits slowly clears them away, so the rule takes over after a long delay.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Tracked internal progress measures—Fourier frequency restricted/excluded loss, weight-norm concentration, two-layer induction-head attention scores, and Singular Learning Theory Local Learning Coefficients (LLC)—across training checkpoints instead of watching only external validation accuracy.
2. **Why it helps:** Measuring internal circuit strength directly separates fast high-norm memorization from slow low-norm rule formation, exposing continuous structural growth while external test scores remain flat.
3. **Why that matters:** Training dynamics hit a feedback or delay limit: external validation accuracy lags behind internal circuit formation because oversized memorizing weights mask the emerging generalizing subnetwork until weight decay or loss-landscape volume tips the balance.
4. **Simple picture:** A student memorizes an answer key for fifty practice math problems while slowly figuring out the actual addition rule on scratch paper; on new tests the student keeps guessing until the teacher bans the answer sheet, and the student's score jumps overnight.
5. **What would disprove it:** Track restricted Fourier loss (keeping only key frequencies) and weight norms during modular-addition training: if restricted loss drops smoothly long before test accuracy jumps and removing weight decay prevents the jump, then the delay came from cleanup rather than a sudden epiphany.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A new commuter memorizes turn-by-turn landmarks for one route while gradually learning the city's grid layout; only when construction blocks the memorized landmarks does the driver switch to the grid and suddenly navigate any detour.
- **Where the analogy breaks:** A human driver consciously notices roadblocks and decides to use a map, whereas gradient descent with weight decay shifts automatically from high-norm memorization to lower-norm trigonometric or compositional circuits purely through loss minimization and basin volume.
- **Boundary / counterexample:** Exact per-neuron Fourier reverse-engineering holds on algorithmic tasks like modular addition; at 13B+ LLM scale, developmental indicators such as Local Learning Coefficients and induction scores track macroscopic transitions and must be corroborated with causal ablations.
- **Transfer puzzle:** A robotics team trains a small policy with mild weight decay on 40% of possible warehouse grid layouts. After 1,000 updates, training success hits 100% while held-out layout success stays at 5% for the next 8,000 updates. A junior engineer wants to stop training early. *Before stopping training, what internal signals should the team inspect to tell whether a general navigation rule is quietly forming underneath memorization?*
  - *Strong answer:* Recommends tracking internal progress measures—such as parameter-norm decay, low-dimensional coordinate/frequency structure, or local geometric complexity (LLC)—to check whether a lower-norm general rule is growing underneath flat test scores while weight decay cleans up memorizing weights.
  - *Common misconception:* Assumes flat validation accuracy after zero training loss proves internal learning has stopped and no general circuit can be forming.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Grokking** (a long delay after cramming training answers where test scores suddenly jump once a compact rule takes over), **Fourier Multiplication Algorithm** (the trigonometric wave rule that adds angles on circles to compute modular sums with small weights), **Induction Head** (a two-step copying rule that looks for an earlier matching cue and repeats what followed it), **Local Learning Coefficient (RLCT / LLC)** (a geometric complexity score from Singular Learning Theory measuring how compact and favored a hidden rule basin is)
- **Source:** `research/deep-surveys/induction-heads-grokking-and-learning-dynamics.md` (SHA-256: `da40366d9d4ec6d5…`)
- **What proof does not establish:** Macroscopic LLC trajectories and loss bumps in large language models do not by themselves prove every neuron's exact algorithm without targeted causal ablations.
