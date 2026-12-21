# Worked Problem Sets & Hands-On Code Lab Guide: Mechanistic Interpretability

> **Scope & Provenance:** This companion guide pairs all **12 canonical themes** of the unified 48-subtopic taxonomy (`data/sota-taxonomy.json`) with:
> 1. **12 Quantitative Worked Problems** (1 per theme, with step-by-step derivations and exact Python-verified answers), and
> 2. **4 Idiomatic Hands-On Python Lab Blueprints** covering the core modern MI tooling stack: `TransformerLens`, `SAELens`, `nnsight` (NDIF), and Anthropic's `circuit-tracer`.

---

## Part I: 12 Quantitative Worked Problems (Themes 1–12)

### Problem 1 (Theme 1 — Evidence Hierarchy & Shortcuts): Logit Difference vs. Softmax Saturation
**Setup:** In an Indirect Object Identification (IOI) prompt (`"When Mary and John went to the store, John gave a book to"`), consider the two-token probability $p(\text{Mary} \mid \{\text{Mary}, \text{John}\}) = \sigma(\text{LD}) = \frac{1}{1 + e^{-\text{LD}}}$, where $\text{LD} = \text{logit}(\text{Mary}) - \text{logit}(\text{John})$.
1. Compute the two-token probability at $\text{LD}_1 = 3.0$ and $\text{LD}_2 = 6.0$.
2. A causal intervention increases $\text{LD}$ by $+3.0$ logits (from $3.0$ to $6.0$). Why does raw probability under-report this shift compared to logit difference?

**Step-by-Step Solution:**
1. At $\text{LD}_1 = 3.0$:
   $$p_1 = \frac{1}{1 + e^{-3.0}} = \frac{1}{1 + 0.04979} \approx 0.9526 \text{ (95.26\%)}$$
   At $\text{LD}_2 = 6.0$:
   $$p_2 = \frac{1}{1 + e^{-6.0}} = \frac{1}{1 + 0.00248} \approx 0.9975 \text{ (99.75\%)}$$
2. The probability gain is only $\Delta p = 99.75\% - 95.26\% = +4.50\text{ percentage points}$, even though the model doubled its log-odds margin ($+3.0$ logits). Because $\sigma'(\text{LD}) = p(1-p)$ vanishes near $0$ and $1$, probability saturates and breaks additive attribution across residual-stream components.

**Exact Verification Answer:** $p_1 = 95.26\%$, $p_2 = 99.75\%$, $\Delta p = +4.50\text{ pp}$ for a $+3.0$-logit shift.

---

### Problem 2 (Theme 2 — Residual Stream & QK/OV Circuits): Sharp Softmax Routing & Frozen-LayerNorm DLA
**Setup:**
1. An attention head computes two raw QK attention scores at the `END` position: $s_{\text{IO}} = 4.0$ and $s_{\text{S1}} = 2.0$. Compute the resulting attention weights $(w_{\text{IO}}, w_{\text{S1}})$.
2. In a 2D residual stream, the final state is $x^{(L)} = x^{(0)} + c_{\text{attn}} + c_{\text{mlp}}$ with $x^{(0)} = (0.2, 0.2)$, $c_{\text{attn}} = (1.8, -0.4)$, and $c_{\text{mlp}} = (0.4, 0.2)$. With a frozen final LayerNorm scale $g = 0.5$ and unembedding difference vector $u_{\text{diff}} = W_U[\text{IO}] - W_U[\text{S}] = (2, -1)$, compute each component's Direct Logit Attribution (DLA) and verify exact additivity.

**Step-by-Step Solution:**
1. Softmax depends only on the score gap $\Delta s = 4.0 - 2.0 = 2.0$:
   $$w_{\text{IO}} = \frac{e^{4.0}}{e^{4.0} + e^{2.0}} = \frac{1}{1 + e^{-2.0}} \approx 0.8808 \text{ (88.08\%)}, \quad w_{\text{S1}} = 1 - w_{\text{IO}} \approx 0.1192 \text{ (11.92\%)}$$
2. Holding $g = 0.5$ fixed, each component's DLA is $\text{DLA}(c) = g \cdot (u_{\text{diff}}^\top c)$:
   - $\text{DLA}(x^{(0)}) = 0.5 \cdot (2(0.2) - 1(0.2)) = 0.5 \cdot 0.2 = 0.10$
   - $\text{DLA}(c_{\text{attn}}) = 0.5 \cdot (2(1.8) - 1(-0.4)) = 0.5 \cdot 4.0 = 2.00$
   - $\text{DLA}(c_{\text{mlp}}) = 0.5 \cdot (2(0.4) - 1(0.2)) = 0.5 \cdot 0.6 = 0.30$
   - Sum: $0.10 + 2.00 + 0.30 = 2.40 = 0.5 \cdot u_{\text{diff}}^\top x^{(L)}$.

**Exact Verification Answer:** $w_{\text{IO}} = 88.08\%$, $w_{\text{S1}} = 11.92\%$; $\text{DLA} = (0.10, 2.00, 0.30)$, total $\text{LD} = 2.40$.

---

### Problem 3 (Theme 3 — Activation Patching & Causal Abstraction): Recovered Fraction $R$ & Attribution Patching Nonlinearity Error
**Setup:**
1. On GPT-2 Small IOI, $\text{LD}_{\text{clean}} = 3.90$ and $\text{LD}_{\text{cf}} = -3.96$. Patching head `9.9` from clean into counterfactual gives $\text{LD}_{\text{patched}} = -2.23$. Compute the Recovered Fraction $R$.
2. Now model a sharp attention gate by $M(z) = \sigma(4z)$ as $z$ jumps from $z_{\text{cf}} = -1.0$ to $z_{\text{clean}} = +1.0$. Compare the exact patching effect $\Delta M_{\text{exact}} = M(z_{\text{clean}}) - M(z_{\text{cf}})$ against the first-order Attribution Patching (AtP) estimate $\Delta M_{\text{AtP}} = (z_{\text{clean}} - z_{\text{cf}}) M'(z_{\text{cf}})$.

**Step-by-Step Solution:**
1. The clean-to-counterfactual gap is $3.90 - (-3.96) = 7.86$ logits:
   $$R = \frac{\text{LD}_{\text{patched}} - \text{LD}_{\text{cf}}}{\text{LD}_{\text{clean}} - \text{LD}_{\text{cf}}} = \frac{-2.23 - (-3.96)}{7.86} = \frac{1.73}{7.86} \approx 0.2201$$
2. Exact jump: $M(1) = \sigma(4) \approx 0.9820$, $M(-1) = \sigma(-4) \approx 0.0180$, so $\Delta M_{\text{exact}} = 0.9640$.
   First-order AtP gradient at $z_{\text{cf}} = -1$:
   $$M'(-1) = 4 \sigma(-4)(1 - \sigma(-4)) = 4(0.01799)(0.98201) \approx 0.07065$$
   $$\Delta M_{\text{AtP}} = (1.0 - (-1.0)) \cdot 0.07065 \approx 0.1413$$
   AtP underestimates the true causal effect by **6.82×** because $z_{\text{cf}} = -1$ lies in the flat saturating tail of the sigmoid.

**Exact Verification Answer:** $R = 0.2201$; $\Delta M_{\text{exact}} = 0.9640$ vs. $\Delta M_{\text{AtP}} = 0.1413$ (6.82× underestimate).

---

### Problem 4 (Theme 4 — IOI Circuit, Self-Repair & Faithfulness): Hydra Self-Repair Ratio & Faithfulness Error
**Setup:**
1. On a clean run, Name Mover A writes $+1.20$ logits, Backup Head B writes $0.30 \cdot \max(0, 1.50 - A) = 0.09$, and Negative Head C is baseline $0$, yielding $\text{LD}_{\text{clean}} = 1.29$. When Head A is mean-ablated ($A \to 0$), Backup B increases to $0.30 \cdot 1.50 = 0.45$ and Negative Head C relaxes its suppression by $+0.75$, leaving $\text{LD}_{\text{abl}} = 1.20$. Compute Head A's **direct effect** (holding B, C frozen), **total effect**, and **self-repair fraction**.
2. A proposed 26-head IOI circuit achieves $\text{LD}_{\text{circuit}} = 3.24$ compared to $\text{LD}_{\text{full}} = 3.72$. Compute the relative faithfulness error.

**Step-by-Step Solution:**
1. Direct effect (path-patching B, C frozen): $\Delta_{\text{direct}} = 0 - 1.20 = -1.20$.
   Total effect (naive ablation): $\Delta_{\text{total}} = 1.20 - 1.29 = -0.09$.
   Compensated drop: $1.20 - 0.09 = 1.11$, giving a self-repair fraction of $1.11 / 1.20 = 0.9250$ (**92.5%** of A's direct write is masked by downstream compensation).
2. Relative faithfulness error:
   $$\epsilon_{\text{faith}} = \frac{|\text{LD}_{\text{circuit}} - \text{LD}_{\text{full}}|}{|\text{LD}_{\text{full}}|} = \frac{|3.24 - 3.72|}{3.72} = \frac{0.48}{3.72} \approx 0.1290 \text{ (12.90\%)}$$

**Exact Verification Answer:** $\Delta_{\text{direct}} = -1.20$, $\Delta_{\text{total}} = -0.09$, self-repair $= 92.5\%$; faithfulness error $= 12.90\%$.

---

### Problem 5 (Theme 5 — Superposition & SAEs): 3-Feature 2D Superposition & L1 Shrinkage Bias
**Setup:**
1. Place three unit feature directions at $120^\circ$ intervals in $\mathbb{R}^2$: $d_1 = (1, 0)$, $d_2 = (-0.5, \frac{\sqrt{3}}{2})$, $d_3 = (-0.5, -\frac{\sqrt{3}}{2})$. Verify that when only feature 1 is active ($a_1 = 1, a_2 = a_3 = 0$), $\text{ReLU}(d_j^\top h)$ recovers exact activations, whereas when two features collide ($a_1 = a_2 = 1, a_3 = 0$), interference corrupts $d_1^\top h$.
2. For a 1D L1-penalized ReLU SAE minimizing $\frac{1}{2}(x - f)^2 + \lambda f$ over $f \ge 0$ with $x = 2.5$ and $\lambda = 0.4$, compute the optimal latent $f^*$ and its shrinkage reconstruction MSE.

**Step-by-Step Solution:**
1. Single active feature $h = d_1$: $d_1^\top h = 1$, $d_2^\top h = d_3^\top h = \cos 120^\circ = -0.5 \implies \text{ReLU}(-0.5) = 0$ (exact recovery!).
   Two colliding features $h = d_1 + d_2 = (0.5, \frac{\sqrt{3}}{2})$: $d_1^\top h = 1 + (-0.5) = 0.50$ (error $-0.50$); $d_3^\top h = -1.0 \implies \text{ReLU}(-1.0) = 0$.
2. Setting the derivative $-(x - f) + \lambda = 0$ gives soft-thresholding $f^* = \max(0, x - \lambda) = 2.5 - 0.4 = 2.10$. The shrinkage MSE is $(2.5 - 2.1)^2 = 0.16$ (which TopK and JumpReLU SAEs eliminate).

**Exact Verification Answer:** Single-active interference $= 0$ after ReLU; collision $d_1^\top h = 0.50$; L1 SAE $f^* = 2.10$, $\text{MSE} = 0.16$.

---

### Problem 6 (Theme 6 — Transcoders, Crosscoders & Attribution Graphs): CLT Multi-Path Edge & Error-Node Energy
**Setup:**
1. In a linearized Cross-Layer Transcoder (CLT) replacement model, feature $u_1$ at Layer 1 influences target feature $v_3$ at Layer 3 both directly via a cross-layer write ($w_{1 \to 3} = 0.85$) and indirectly through an intermediate Layer 2 feature $u_2$ ($w_{1 \to 2} = 0.60$, $w_{2 \to 3} = 0.50$). Compute the total linear attribution weight from $u_1$ to $v_3$.
2. If the true MLP output has squared norm $\|y\|_2^2 = 16.0$ and the CLT error-node residual has $\|e\|_2^2 = \|y - \hat{y}\|_2^2 = 2.4$, compute the fraction of variance explained ($R^2$) and the unexplained error-node energy percentage.

**Step-by-Step Solution:**
1. In a frozen-attention, frozen-LayerNorm local replacement graph, path weights sum linearly:
   $$A(u_1 \to v_3) = w_{1 \to 3} + w_{1 \to 2} \cdot w_{2 \to 3} = 0.85 + (0.60)(0.50) = 0.85 + 0.30 = 1.15$$
2. Error-node energy fraction $= 2.4 / 16.0 = 0.15$ (**15.0%**), so explained energy $R^2 = 1 - 0.15 = 0.8500$ (**85.0%**). Any causal mechanism residing inside that 15% error node will be invisible to the CLT feature graph unless checked via original-model patching.

**Exact Verification Answer:** Total edge $= 1.15$; $R^2 = 85.0\%$, error-node energy $= 15.0\%$.

---

### Problem 7 (Theme 7 — Steering, Concept Erasure & Mechanistic Shaping): Directional Ablation & Reliance vs. Expression
**Setup:**
1. Given residual activation $h = (5, 2)$ and unit refusal direction $\hat{r} = (0.6, 0.8)$, compute the directionally ablated vector $h' = h - (\hat{r}^\top h)\hat{r}$ and verify $\hat{r}^\top h' = 0$.
2. *(Worked Example E, Fel et al. 2026):* Given concept direction $v = (1, 0)$ and activation $z = (3, 1)$, compare Model A ($s_A(z) = w_A^\top z$, $w_A = (2, 0)$) and Model B ($s_B(z) = w_B^\top z$, $w_B = (0, 2)$) on **expression** ($v^\top z$) and **reliance** ($\langle \nabla_z s(z), v \rangle^2$).

**Step-by-Step Solution:**
1. $\hat{r}^\top h = 5(0.6) + 2(0.8) = 3.0 + 1.6 = 4.60$.
   $$h' = (5, 2) - 4.60(0.6, 0.8) = (5 - 2.76,\; 2 - 3.68) = (2.24, -1.68)$$
   Check orthogonality: $\hat{r}^\top h' = 0.6(2.24) + 0.8(-1.68) = 1.344 - 1.344 = 0$.
2. Both models have identical **expression** $v^\top z = 1(3) + 0(1) = 3$.
   - Model A **reliance:** $\langle (2, 0), (1, 0) \rangle^2 = 2^2 = 4$.
   - Model B **reliance:** $\langle (0, 2), (1, 0) \rangle^2 = 0^2 = 0$.

**Exact Verification Answer:** $h' = (2.24, -1.68)$ ($\hat{r}^\top h' = 0$); Expression $= 3$ for both; Reliance $= 4$ (Model A) vs. $0$ (Model B).

---

### Problem 8 (Theme 8 — Probe Monitors & Goodharting): Adversarial Probe Rotation Collapse
**Setup:** A logistic probe $p(y=1 \mid h) = \sigma(w_0^\top h)$ is initialized aligned with a deception concept vector $u$ of norm $4.0$ ($\|w_0\|_2 = 1$, $\theta = 0^\circ$). During RL training with gradients flowing through the frozen probe $w_0$, the model rotates $u$ by $\theta = 85^\circ$ without reducing $\|u\|_2 = 4.0$. Compute the frozen probe's predicted probability before and after rotation, and compare with a freshly refitted probe $w_{\text{refit}} = u / \|u\|_2$.

**Step-by-Step Solution:**
1. Before rotation ($\theta = 0^\circ$): $w_0^\top u = 4.0 \implies p_{\text{init}} = \sigma(4.0) \approx 0.9820$ (**98.2%**).
2. After $85^\circ$ rotation: $\cos(85^\circ) \approx 0.08716$, so $w_0^\top u' = 4.0 \times 0.08716 = 0.3486$, yielding:
   $$p_{\text{frozen}} = \sigma(0.3486) \approx 0.5863 \text{ (58.6\% — near chance!)}$$
3. A freshly refitted probe $w_{\text{refit}}$ aligns with $u'$ ($\theta = 0^\circ$), immediately recovering $p_{\text{refit}} = \sigma(4.0) = 98.2\%$ (mirroring Fel et al.'s Countdown collapse from `0.98 -> 0.57` vs. refitted `0.97–0.98`).

**Exact Verification Answer:** $p_{\text{init}} = 98.2\%$, $p_{\text{frozen}} = 58.6\%$, $p_{\text{refit}} = 98.2\%$.

---

### Problem 9 (Theme 9 — Grokking & SLT/RLCT Collapse): Free-Energy Phase Crossover in Modular Addition
**Setup:** In modular addition over $\mathbb{Z}_p$ with prime $p = 97$ (`arXiv:2603.29262`), the Singular Learning Theory (SLT) free energy is $F_n(W) = n \mathcal{L}(W) + \lambda(W) \ln n$, where the memorization manifold has RLCT $\lambda_{\text{mem}} \approx p^2 / 2$ and the generalizing Fourier Multiplication Algorithm (FMA) manifold has RLCT $\lambda_{\text{gen}} \approx p / 2$.
1. Compute $\lambda_{\text{mem}}$, $\lambda_{\text{gen}}$, and the complexity collapse ratio $\lambda_{\text{mem}} / \lambda_{\text{gen}}$.
2. At training sample size $n = 4{,}000$, compare $F_n$ for a memorizing solution ($\mathcal{L}_{\text{mem}} = 0.00$) versus a slightly imperfect generalizing solution ($\mathcal{L}_{\text{gen}} = 0.05$).

**Step-by-Step Solution:**
1. $\lambda_{\text{mem}} = 97^2 / 2 = 9409 / 2 = 4704.5$; $\lambda_{\text{gen}} = 97 / 2 = 48.5$.
   Collapse ratio: $4704.5 / 48.5 = 97.0\times$ reduction in effective dimension!
2. With $\ln(4000) \approx 8.29405$:
   - $F_{\text{mem}} = 4000(0.00) + 4704.5(8.29405) \approx 39{,}019.4$
   - $F_{\text{gen}} = 4000(0.05) + 48.5(8.29405) = 200.0 + 402.3 = 602.3$
   Because $F_{\text{gen}} \ll F_{\text{mem}}$, the thermodynamic Occam penalty overwhelmingly favors spectral crystallization onto the 1D diagonal Fourier manifold.

**Exact Verification Answer:** $\lambda_{\text{mem}} = 4704.5$, $\lambda_{\text{gen}} = 48.5$ ($97\times$ collapse); $F_{\text{mem}} = 39{,}019.4$ vs. $F_{\text{gen}} = 602.3$.

---

### Problem 10 (Theme 10 — Model Diffing, Memorization & Unlearning): Crosscoder Norm Ratio & Counterfactual Memorization
**Setup:**
1. A Sparse Crosscoder jointly trained on a base model and chat model yields two features with decoder norms:
   - Feature A: $\|W_{\text{dec}, A}^{(\text{base})}\|_2 = 1.20$, $\|W_{\text{dec}, A}^{(\text{chat})}\|_2 = 1.20$.
   - Feature B: $\|W_{\text{dec}, B}^{(\text{base})}\|_2 = 0.08$, $\|W_{\text{dec}, B}^{(\text{chat})}\|_2 = 1.52$.
   Compute the relative chat-norm ratio $r_i = \frac{\|W_{\text{dec}, i}^{(\text{chat})}\|_2}{\|W_{\text{dec}, i}^{(\text{base})}\|_2 + \|W_{\text{dec}, i}^{(\text{chat})}\|_2}$ for each feature and classify them.
2. For a sensitive training string $x$, a model trained with $x$ assigns $P_{\text{in}}(x) = 0.94$, while a counterfactual model trained without $x$ assigns $P_{\text{out}}(x) = 0.12$. Compute the counterfactual memorization score $M(x) = P_{\text{in}}(x) - P_{\text{out}}(x)$.

**Step-by-Step Solution:**
1. $r_A = \frac{1.20}{1.20 + 1.20} = 0.50$ (balanced **shared** pretrained feature).
   $r_B = \frac{1.52}{0.08 + 1.52} = \frac{1.52}{1.60} = 0.95$ (**chat-specific** candidate feature, e.g., refusal/persona — still requires causal patching to rule out shrinkage artifacts).
2. $M(x) = 0.94 - 0.12 = 0.82$, indicating strong example-specific memorization rather than general linguistic predictability.

**Exact Verification Answer:** $r_A = 0.50$ (shared), $r_B = 0.95$ (chat-specific candidate); $M(x) = 0.82$.

---

### Problem 11 (Theme 11 — Hidden-State Decoding & Feature Geometry): Circular Feature Manifolds vs. 1D Linear Projection
**Setup:** Following Engels et al. (`arXiv:2405.14860`), suppose the 7 days of the week are encoded uniformly on a 2D unit circle in the residual stream: $h_k = (\cos \frac{2\pi k}{7}, \sin \frac{2\pi k}{7})$ for $k \in \{0, \dots, 6\}$.
1. Compute the cosine similarity between adjacent days ($k=0$ vs. $k=1$) and maximally separated days ($k=0$ vs. $k=3$).
2. Prove that projecting this circular manifold onto *any* single 1D linear direction $v$ ($\|v\|_2 = 1$) loses exactly **50%** of its variance.

**Step-by-Step Solution:**
1. Since all $h_k$ are unit vectors, $\cos(h_0, h_k) = \cos\left(\frac{2\pi k}{7}\right)$:
   - Adjacent ($k=1$): $\cos(2\pi/7) \approx +0.6235$
   - Opposite ($k=3$): $\cos(6\pi/7) \approx -0.9010$
2. For any unit direction $v = (\cos \phi, \sin \phi)$, the projected coordinate is $z_k = \cos(\theta_k - \phi)$. Using $\cos^2(\alpha) = \frac{1 + \cos(2\alpha)}{2}$ and the discrete sum $\sum_{k=0}^6 \cos\left(\frac{4\pi k}{7} - 2\phi\right) = 0$:
   $$\frac{1}{7}\sum_{k=0}^6 z_k^2 = \frac{1}{2} = 0.50$$
   Whereas the total 2D variance is $\frac{1}{7}\sum_{k=0}^6 \|h_k\|_2^2 = 1.00$. Thus any 1D linear probe or 1D SAE direction captures at most **50.0%** of the circular feature's variance.

**Exact Verification Answer:** $\cos(2\pi/7) = 0.6235$, $\cos(6\pi/7) = -0.9010$; 1D projection retains exactly $50.0\%$ variance (2D plane retains $100\%$).

---

### Problem 12 (Theme 12 — Weight-Space Interp & Eval Benchmarks): tPD FLOP Speedup & CMA Statistical Variance Sizing
**Setup:**
1. Targeted Parameter Decomposition (tPD, `arXiv:2607.13047`) extracts a faithful CSS-only submodel using $7\%$ of the FLOPs required by full-model Parameter Decomposition. Compute the exact compute speedup factor.
2. Following Méloux et al. (`arXiv:2510.00845v4`), suppose an attention head's true mean Causal Mediation Analysis (CMA) effect is $\mu = 0.20$, but its single-input intrinsic standard deviation across prompts is $\sigma = 0.60$.
   - Compute the Standard Error (SE) and 95% confidence interval ($\mu \pm 1.96\,\text{SE}$) when evaluated on $N = 16$ prompts.
   - How many prompts $N$ are required to shrink $\text{SE} \le 0.05$ so the 95% CI cleanly excludes zero?

**Step-by-Step Solution:**
1. Speedup $= 1 / 0.07 \approx 14.29\times$ compute reduction.
2. At $N = 16$: $\text{SE} = \frac{0.60}{\sqrt{16}} = 0.150$. The 95% CI is $0.20 \pm 1.96(0.150) = [-0.094, +0.494]$, which **crosses zero**—causing noisy circuit pruners to spuriously drop or keep the head across prompt subsets!
3. Requiring $\frac{0.60}{\sqrt{N}} \le 0.05 \implies \sqrt{N} \ge 12 \implies N \ge 144$ prompts (giving 95% CI half-width $0.098 < 0.20$).

**Exact Verification Answer:** tPD speedup $= 14.29\times$; at $N=16$, $\text{SE} = 0.150$ and 95% CI $= [-0.094, 0.494]$; need $N \ge 144$ prompts for $\text{SE} \le 0.05$.

---

## Part II: Hands-On Python Code Lab Blueprints (4 Core MI Libraries)

The four concise, idiomatic blueprints below map directly onto the course's practical engineering stack. Each snippet is written for immediate adaptation in a PyTorch/GPU script or interactive Python session (or remote NDIF session for `nnsight`).

### Blueprint 1: `TransformerLens` — Direct Logit Attribution & Activation Patching (IOI)
```python
import torch
from transformer_lens import HookedTransformer

model = HookedTransformer.from_pretrained("gpt2-small")
clean_prompt = "When Mary and John went to the store, John gave a book to"
cf_prompt    = "When Mary and John went to the store, Mary gave a book to"
io_tok, s_tok = model.to_single_token(" Mary"), model.to_single_token(" John")

def logit_diff(logits):
    return logits[0, -1, io_tok] - logits[0, -1, s_tok]

clean_logits, clean_cache = model.run_with_cache(clean_prompt)
cf_logits, _ = model.run_with_cache(cf_prompt)
ld_clean, ld_cf = logit_diff(clean_logits).item(), logit_diff(cf_logits).item()

# Denoising activation patch: patch head 9.9 output at END from clean -> counterfactual
def patch_head_9_9(act, hook):
    act[:, -1, 9, :] = clean_cache[hook.name][:, -1, 9, :]
    return act

patched_logits = model.run_with_hooks(
    cf_prompt, fwd_hooks=[("blocks.9.attn.hook_z", patch_head_9_9)]
)
R = (logit_diff(patched_logits).item() - ld_cf) / (ld_clean - ld_cf)
print(f"LD_clean={ld_clean:.2f}, LD_cf={ld_cf:.2f}, Head 9.9 Recovered R={R:.3f}")
```

### Blueprint 2: `SAELens` — Sparse Feature Extraction, L0 Sparsity & Feature Clamping
```python
import torch
from transformer_lens import HookedTransformer
from sae_lens import SAE

model = HookedTransformer.from_pretrained("gpt2-small")
sae, cfg_dict, sparsity = SAE.from_pretrained(
    release="gpt2-small-res-jb", sae_id="blocks.8.hook_resid_pre"
)

prompt = "The Golden Gate Bridge is located in"
_, cache = model.run_with_cache(prompt, names_filter=[sae.cfg.hook_name])
h = cache[sae.cfg.hook_name]                     # [1, seq, d_model]

# Encode -> measure L0 sparsity & reconstruction MSE (unmodeled leftover signal)
feature_acts = sae.encode(h)                     # [1, seq, d_sae]
h_hat = sae.decode(feature_acts)
l0 = (feature_acts[:, -1, :] > 0).float().sum().item()
mse = torch.nn.functional.mse_loss(h_hat[:, -1, :], h[:, -1, :]).item()
top_vals, top_idx = feature_acts[0, -1].topk(5)
print(f"L0={l0:.0f}, MSE={mse:.4f}, Top-5 feature IDs={top_idx.tolist()}")

# Causal verification: clamp top feature to c = 10.0 during generation
target_id, clamp_val = top_idx[0].item(), 10.0
def clamp_hook(act, hook):
    f = sae.encode(act)
    err = act - sae.decode(f)                    # preserve error node!
    f[:, :, target_id] = clamp_val
    return sae.decode(f) + err

steered_logits = model.run_with_hooks(prompt, fwd_hooks=[(sae.cfg.hook_name, clamp_hook)])
```

### Blueprint 3: `nnsight` (NDIF) — Counterfactual Interchange & Patchscopes Decoding
```python
from nnsight import LanguageModel

# Works locally (e.g., "openai-community/gpt2") or remotely on NDIF (e.g., Llama-3.1-70B)
llm = LanguageModel("openai-community/gpt2", device_map="auto")

source_prompt = "The capital of the state containing Dallas is"
inspect_prompt = "cat -> cat; 12 -> 12; London -> London; ?"

# Patchscopes: extract layer-6 hidden state at final token of source, inject into '?'
with llm.trace(source_prompt) as tracer:
    h_src = llm.transformer.h[6].output[0][:, -1, :].save()

with llm.trace(inspect_prompt) as tracer:
    llm.transformer.h[6].output[0][:, -1, :] = h_src.value
    decoded_id = llm.lm_head.output[0, -1].argmax(dim=-1).save()

print("Patchscope decoded token:", llm.tokenizer.decode([decoded_id.value]))
```

### Blueprint 4: Anthropic `circuit-tracer` — Cross-Layer Transcoder Attribution Graph & Pruning
```python
# Requires: pip install circuit-tracer (Hanna et al., BlackboxNLP 2025 / Anthropic CLT)
import torch
from circuit_tracer import ReplacementModel, attribute
from circuit_tracer.graph import prune_graph

# 1. Load open-weight model paired with pretrained Cross-Layer Transcoders (CLTs)
model = ReplacementModel.from_pretrained("google/gemma-2-2b", "gemma")

# 2. Compute linearized local attribution graph on a multi-hop prompt
prompt = "Fact: the capital of the state containing Dallas is"
graph = attribute(
    prompt=prompt,
    model=model,
    max_n_logits=5,
    desired_logit_prob=0.95,
    batch_size=256,
)

# 3. Prune low-influence paths while tracking error-node & feature-node coverage
pruned = prune_graph(graph, node_threshold=0.80, edge_threshold=0.98)
print(
    f"Active CLT features: {len(graph.active_features)} | "
    f"Pruned nodes kept: {pruned.node_mask.sum().item()}"
)
# 4. Always follow with causal intervention (clamping intermediate 'Texas' features)
#    in the *original* model to verify the replacement graph is causally faithful!
```
