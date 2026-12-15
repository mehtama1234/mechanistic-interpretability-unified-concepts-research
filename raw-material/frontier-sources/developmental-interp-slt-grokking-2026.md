# Frontier Source Brief: Developmental Interpretability, Singular Learning Theory, Grokking, and Induction Heads (2022–2026)

- **Scope:** Canonical and 2025–2026 frontier literature on how neural circuits form over training, sudden phase transitions, grokking, induction-head emergence, and Singular Learning Theory (SLT).
- **Primary Sources Pinned:**
  1. **Nanda, Chan, Lieberum, Smith & Steinhardt (2022/2023):** *Progress Measures for Grokking via Mechanistic Interpretability*, ICLR 2023 (`arXiv:2301.05217`).
  2. **Olsson, Elhage, Nanda, Joseph, DasSarma, Henighan, Mann, Askell, Bai, Chen, Conerly, Drain, Ganguli, Hatfield-Dodds, Hernandez, Johnston, Jones, Kernion, Lovitt, Ndousse, Amodei, Brown, Clark, Kaplan, McCandlish & Olah (2022):** *In-Context Learning and Induction Heads*, Transformer Circuits Thread (scaled to multi-billion-parameter transformers, up to 13B parameters).
  3. **Developmental Interpretability Review (2025):** *A Review of Developmental Interpretability in LLMs* (`arXiv:2508.15841`, August 2025).
  4. **Grokking & SLT Synthesis (2026):** *Grokking: From Abstraction to Intelligence* (`arXiv:2603.29262`, March 2026).
- **Cross-References in Local Course Corpus:**
  - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 21: Induction heads, two-layer composition, sudden transition early in training)
  - `raw-material/auto-ingested/02-slides.txt` (Page 40: Induction head copying previous tokens)
  - `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md` (Section on Developmental Interpretability, SLT, saddle-to-saddle dynamics, internal progress measures)

---

## 1. Modular Addition Grokking: The Fourier Multiplication Algorithm (Nanda et al., 2022/2023)

When a small one-layer transformer is trained with weight decay on modular addition $(a + b) \bmod P$ (e.g., $P = 113$) on a fraction of the $P^2$ pairs, test accuracy stays near chance long after training loss hits zero, then abruptly jumps to near 100% ("grokking"). Nanda et al. reverse-engineered the generalizing circuit and found a **Fourier Multiplication Algorithm**:
1. **Embedding into trigonometric frequencies:** Token embeddings map integers $a, b \in \{0, \dots, P-1\}$ onto circular coordinates $\cos(\omega_k a), \sin(\omega_k a)$ and $\cos(\omega_k b), \sin(\omega_k b)$ at a small set of key frequencies $\omega_k = 2\pi k / P$.
2. **Trigonometric angle-addition in attention and MLP:** Nonlinear MLP neurons compute products that combine into trigonometric identities:
   $$\cos(\omega_k (a + b)) = \cos(\omega_k a)\cos(\omega_k b) - \sin(\omega_k a)\sin(\omega_k b)$$
   $$\sin(\omega_k (a + b)) = \sin(\omega_k a)\cos(\omega_k b) + \cos(\omega_k a)\sin(\omega_k b)$$
3. **Unembedding projection (DFT readout):** Output logits project onto $\cos(\omega_k (a + b - c))$ summed across the key frequencies $\omega_k$, peaking sharply at the true sum $c \equiv (a + b) \bmod P$.
4. **Three Continuous Phases Hidden Behind a Sudden Test Jump:** Using internal progress measures (restricted loss keeping only key Fourier frequencies, excluded loss removing them, and Gini coefficient of weight norms), Nanda et al. showed grokking is **not** a sudden lucky insight at test-jump time. Instead, training passes through three overlapping phases:
   - **Memorization:** Rapidly fits training pairs with high-norm lookup weights.
   - **Circuit Formation:** The generalizing Fourier circuit steadily grows underneath the memorization weights while test loss still looks flat.
   - **Cleanup:** Weight decay prunes the larger-norm memorization weights because the generalizing trigonometric circuit achieves zero training loss with strictly lower parameter norm, causing test accuracy to jump abruptly.

---

## 2. Induction Heads Phase Change Up to 13B Transformers

Olsson et al. (2022) and subsequent developmental studies track how two-layer **induction circuits** (a previous-token head in an earlier layer composing with an induction head in a later layer via K-composition to predict `[A][B] ... [A] -> [B]`) emerge during pretraining:
- Across small models and large transformers up to **13B parameters**, induction heads form during a **sharp, localized phase change** early in training, producing a visible bump in the training loss curve.
- Simultaneously, the model's **in-context learning (ICL) score**—measured as the loss reduction on later tokens in a context window relative to earlier tokens—jumps dramatically.
- Knocking out induction heads collapses most of this in-context learning gain in small models and remains a major causal contributor in larger models, tying a sudden capability shift directly to a multi-layer compositional circuit.

---

## 3. Developmental Interpretability & Singular Learning Theory (2025–2026)

*A Review of Developmental Interpretability in LLMs* (`arXiv:2508.15841`, 2025) and *Grokking: From Abstraction to Intelligence* (`arXiv:2603.29262`, March 2026) unify circuit formation and grokking under **Singular Learning Theory (SLT)** (Watanabe):
- **Why Standard Parameter Counts Fail:** Neural networks are *singular* statistical models—many distinct weight configurations compute identical functions, creating degenerate valleys in the loss landscape.
- **Local Learning Coefficient (LLC) / Real Log Canonical Threshold (RLCT):** In SLT, the effective geometric complexity of a solution is governed by Watanabe's **RLCT** ($\lambda$), estimated locally during training as the **Local Learning Coefficient (LLC)**. Lower-complexity, more degenerate/compressible circuits have larger basin volume (lower RLCT) and are favored by Bayesian free energy and implicit/explicit regularization (such as weight decay).
- **Stagewise / Saddle-to-Saddle Development:** Training proceeds through discrete developmental stages separated by phase transitions where the model transitions from higher-complexity memorizing basins to lower-complexity, structured generalizing basins (implicit simplification). Internal progress measures (LLC trajectories, Fourier restricted loss, induction-head attention scores) detect structure forming *before* external validation metrics move.

---

## 4. Evidence Boundaries & Open Limits
- Exact trigonometric Fourier reverse-engineering is established on algorithmic toy tasks (modular arithmetic); in frontier LLMs, developmental interpretability relies on macroscopic indicators (LLC estimates, induction scores, loss-bump tracking) rather than full per-neuron circuit proofs.
- LLC estimation is sensitive to hyperparameters (sampling step size, localization strength, and data batching), so developmental stage boundaries must be corroborated with causal ablations on the emerging circuits.
