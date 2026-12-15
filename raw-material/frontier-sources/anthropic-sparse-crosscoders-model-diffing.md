# Frontier Source Brief: Anthropic Sparse Crosscoders for Cross-Layer Features and Model Diffing (2024–2025)

- **Primary Source:** Jack Lindsey*, Adly Templeton*, Jonathan Marcus*, Thomas Conerly*, Joshua Batson, Christopher Olah (Anthropic), *Sparse Crosscoders for Cross-Layer Features and Model Diffing*, Transformer Circuits Thread, October 25, 2024.
- **Primary URL:** https://transformer-circuits.pub/2024/crosscoders/index.html
- **Follow-Up Updates on Transformer Circuits Thread:**
  - *Stage-Wise Model Diffing* (Trenton Bricken et al., Oct 2024) — https://transformer-circuits.pub/2024/model-diffing/index.html
  - *Insights on Crosscoder Model Diffing* (2025) — https://transformer-circuits.pub/2025/crosscoder-diffing-update/index.html

## 1. Core Architectural Shift: From Per-Layer SAEs to Crosscoders
Single-layer Sparse Autoencoders (SAEs) encode and reconstruct activations at one layer, and single-layer transcoders map one layer's input to its output. **Sparse Crosscoders** generalize both by reading from and writing to **multiple layers** (or **multiple models**) simultaneously:
- **Encoder:** $f(x_j) = \text{ReLU}\!\left(\sum_{l \in L} W_{\text{enc}}^l a^l(x_j) + b_{\text{enc}}\right)$
- **Per-Layer Decoder Reconstruction:** $a^{l'}(x_j) = W_{\text{dec}}^l f(x_j) + b_{\text{dec}}^l$
- **Loss & L1-of-Norms Sparsity Penalty:**
  $$\mathcal{L} = \sum_{l \in L} \|a^l(x_j) - a^{l'}(x_j)\|_2^2 + \sum_i f_i(x_j)\left(\sum_{l \in L} \|W_{\text{dec}, i}^l\|_2\right)$$
- **Why L1-of-Norms (instead of L2-of-Norms)?**
  1. Enables apples-to-apples loss comparison against the sum of per-layer SAEs.
  2. Avoids artificially rewarding features for spreading across layers—critically surfacing **both shared and layer-/model-specific features** during model diffing (whereas L2-of-norms collapses toward only shared features).

## 2. Three Primary Applications & Empirical Results
1. **Resolving Cross-Layer Superposition & Persistent Features:**
   - Because the transformer residual stream is additive, a computation can be split across multiple layers in "almost parallel branches," and computed features persist across many layers.
   - On an 18-layer model, global acausal crosscoders substantially outperformed 18 per-layer SAEs on eval loss at a fixed total feature budget and achieved a much more concise whole-model `(MSE, L0)` decomposition—at the cost of roughly ~2x more training FLOPs at large compute budgets.
   - **Feature Drift:** Tracking decoder vector norms and cosine similarities across layers revealed that while feature directions are far more stable than chance, many persistent features **drift in direction across layers** (consistent with pre-/post-MLP crosscoder findings that MLPs often relay features along rotated axes).
2. **Circuit Simplification (Causal & Cross-Layer Transcoder Variants):**
   - **Weakly causal** crosscoders (encoder reads layer $i$; decoder writes layers $\ge i$) and **strictly causal cross-layer transcoders (CLTs)** (encoder reads layer $L$ residual stream; decoder predicts MLP outputs at layers $L, L+1, \dots$) allow downstream features to "hop back" directly to where an upstream feature was originally computed, eliminating redundant identity-relay chains. This directly laid the foundation for Anthropic's March 2025 *Circuit Tracing* attribution graphs.
3. **Model Diffing (Base vs. Fine-Tuned / Chat Models & Cross-Architecture Comparison):**
   - Training a shared crosscoder jointly on activations from two models (e.g., a base pretrained model and its instruction-tuned / chat counterpart, or even two models with different architectures) separates **shared features** from **model-specific features** (such as refusal, persona, or fine-tuning-induced behaviors) via the relative decoder weight norms across the two models.

## 3. Explicit Caveats Reported by the Authors
- The October 2024 note is explicitly framed as a preliminary research update: crosscoder model diffing shows clear signs of life (surfacing chat-specific vs. base-specific features) but also produces many features that remain poorly understood, and causal simplification via crosscoders carries the risk that the simplified graph's causal structure diverges from the underlying model's exact implementation.
