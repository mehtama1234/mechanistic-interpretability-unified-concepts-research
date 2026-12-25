---
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Sudden Capability Jumps Reflect Continuous Internal Circuit Formation Under Weight Decay

> **Primary Local Sources:**
> - `raw-material/frontier-sources/developmental-interp-slt-grokking-2026.md` (Nanda et al. 2022/2023 modular addition Fourier Multiplication Algorithm; Olsson et al. 2022 induction heads up to 13B; `arXiv:2508.15841` Developmental Interpretability Review; `arXiv:2603.29262` Grokking & SLT)
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 21: Induction heads, two-layer composition, sudden transition early in training)
> - `raw-material/auto-ingested/02-slides.txt` (Page 40: Induction head copying previous words via attention)
> - `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md` (Developmental interpretability, saddle-to-saddle dynamics, Singular Learning Theory, internal progress measures)

**Why** do test accuracy and in-context learning jump suddenly during training long after training loss has stabilized, and what internal circuit changes are happening quietly before the jump appears?

---

## 1. Core Problem: Why Sudden Capability Jumps Hide Continuous Internal Formation

Standard training curves plot only external scalars—training loss and validation accuracy. Those external curves make major capability shifts look like sudden, mysterious jumps:
1. In **grokking**, test accuracy remains stuck at chance long after training loss hits zero, then suddenly leaps to near 100% (`developmental-interp-slt-grokking-2026.md`, Section 1).
2. In **language model pretraining**, in-context learning (ICL) jumps abruptly during a narrow early training window accompanied by a small bump in the loss curve (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 21; `developmental-interp-slt-grokking-2026.md`, Section 2).

Developmental interpretability explains this paradox through the **feedback or delay** limit: external validation accuracy lags far behind internal circuit formation because fast, high-norm memorization initially dominates the output raw answer scores, masking a slower, lower-norm generalizing circuit until regularization or loss-landscape volume tips the balance.

---

## 2. Two-Layer Composition: How Induction Heads Emerge Across Scale

An **induction head** implements in-context pattern completion: given `[A][B] ... [A]`, predict `[B]` (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 21; `02-slides.txt`, Page 40). It cannot be built by a single attention layer alone; it requires **K-composition across two layers**:
1. **Previous-word head (earlier layer):** Attends from each position $t$ to position $t-1$ and writes information about the preceding item (`[A]`) into the residual stream at position `[B]`.
2. **Induction head (later layer):** Uses that written previous-item tag in its keys. From the current query (`[A]`), it attends to earlier positions whose previous item was also `[A]` (landing on `[B]`), and copies `[B]` through its OV circuit into the output raw answer scores (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 21).

Across small multi-layer networks and frontier-scale models up to **13B parameters**, Olsson et al. (2022) showed that induction heads form during a sharp phase change early in training—precisely coinciding with a jump in the model's in-context learning score (`developmental-interp-slt-grokking-2026.md`, Section 2). Ablating these heads removes most of the ICL jump in small models and remains a major causal driver in larger attention-based networks.

---

## 3. Grokking and the Fourier Multiplication Algorithm (Nanda et al., 2022/2023)

On modular addition $(a + b) \bmod P$ (e.g., $P = 113$), a one-layer attention network trained with weight decay memorizes training pairs first, yet later discovers an exact **Fourier Multiplication Algorithm** (`developmental-interp-slt-grokking-2026.md`, Section 1):
1. **Circular embedding:** Inputs $a, b$ are mapped onto trigonometric waves $\cos(\omega_k a), \sin(\omega_k a)$ and $\cos(\omega_k b), \sin(\omega_k b)$ at a small set of key frequencies $\omega_k = 2\pi k / P$.
2. **Trigonometric angle addition:** Nonlinear MLP neurons multiply these components to compute:
   $$\cos(\omega_k(a + b)) = \cos(\omega_k a)\cos(\omega_k b) - \sin(\omega_k a)\sin(\omega_k b)$$
   $$\sin(\omega_k(a + b)) = \sin(\omega_k a)\cos(\omega_k b) + \cos(\omega_k a)\sin(\omega_k b)$$
3. **DFT unembedding readout:** Output scores project onto $\cos(\omega_k(a + b - c))$ summed over the key frequencies, peaking sharply at the true modular sum $c \equiv (a + b) \bmod P$.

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
- Complete per-neuron trigonometric reverse-engineering is verified on algorithmic tasks like modular addition; at 13B+ LLM scale, developmental tracking relies on macroscopic circuit scores (induction scores, loss-bump timing, LLC estimates) rather than full from start to finish weight proofs (`developmental-interp-slt-grokking-2026.md`, Section 4).
- LLC estimates depend on sampling hyperparameters and batch geometry, so inferred developmental transitions must be paired with causal ablations on the emerging heads or subcircuits.
