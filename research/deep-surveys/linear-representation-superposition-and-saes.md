---
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Models Pack More Concepts Than Dimensions by Exploiting Sparsity and Near-Orthogonality

> **Primary Local Sources:**
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 25–28, 32, 36, 38)
> - `raw-material/auto-ingested/04-slides.txt` (Pages 13–22: Unsupervised dimensionality reduction with PCA/UMAP)

**Why** does a single neuron fire for unrelated concepts such as cat faces and car fronts—and why do sparse dictionaries recover cleaner concepts while still leaving unmodeled leftover signal?

---

## 1. Core Problem: Finding the Right Unit of Analysis for Concepts

In narrow tasks such as Indirect Object Identification (IOI), whole attention heads can be tested one at a time because the computation is localized to moving words between positions (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 25). Most factual knowledge and abstract properties—such as "the Golden Gate Bridge is in San Francisco" or "this statement is false"—are instead stored inside activations themselves, largely written by MLP blocks.

The naive unit of analysis is the individual MLP neuron. However, empirical inspection shows that many neurons are **polysemantic**: a single neuron activates on several unrelated concepts. The lecture notes cite two concrete examples (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 25):
- In a small language model (Bricken et al., 2023), a single neuron responded to academic citations, English dialogue, HTTP requests, and Korean text.
- In the vision model Inception v1 (Olah et al., 2020), a single neuron responded to both cat faces and the fronts of cars.

By contrast, a **monosemantic** neuron responds to a single coherent concept. Polysemanticity breaks naive neuron-by-neuron labeling and forces a deeper question: how are concepts actually encoded inside activation vectors?

---

## 2. The Linear Representation Hypothesis and Interference

The **linear representation hypothesis** proposes that concepts are stored as fixed directions in activation space (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 25). An activation vector $h \in \mathbb{R}^d$ is approximated as a weighted sum of concept directions $d_i$ with strengths $a_i$:

$$h \approx \sum_i a_i d_i$$

Early evidence came from word embeddings (Mikolov et al., 2013), where the vector offset from "man" to "woman" approximates the offset from "king" to "queen," and more recent geometric analyses of large language models (Park, Choe, & Veitch, 2024; also cited in `raw-material/auto-ingested/04-slides.txt`, Page 22, alongside unsupervised PCA/UMAP structure in Sofroniew et al., 2026 and Orhan et al., 2026).

### The Non-Orthogonal Interference Catch
When concept directions are not mutually perpendicular, reading concept $i$ via the dot product $d_i^\top h$ introduces cross-talk:

$$d_i^\top h \approx a_i + \sum_{j \neq i} a_j (d_i^\top d_j)$$

The second term is **interference**: every other active concept $j$ leaks into the readout of concept $i$ in proportion to the cosine overlap $d_i^\top d_j$. For example, two unit directions $60^\circ$ apart have $\cos 60^\circ = 0.5$; if both are active with strength $1$, reading either direction yields $1.5$ instead of $1.0$ (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 25). In practice, models often use separately learned readout directions rather than the exact write directions.

### Nonlinear Boundary Condition
Not every concept obeys a single straight line. The lecture notes explicitly flag that some concepts are stored nonlinearly—for example, days of the week sit on a circle rather than along a single linear axis (Engels et al., 2024; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 25).

---

## 3. Superposition: Packing More Features Than Dimensions

Why do concept directions overlap at all? Because a model faces a hard **boundary constraint** on channel width: GPT-2 Small has only $d = 768$ numbers per word position yet plausibly tracks hundreds of thousands of concepts (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 26). In $n$ dimensions there are at most $n$ mutually perpendicular directions, but there are exponentially many *nearly* perpendicular directions.

### Worked Example C: Three Features in Two Dimensions
Consider three unit feature directions $d_1, d_2, d_3$ placed $120^\circ$ apart in a 2D plane (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 26):
- Every pair overlaps by $\cos 120^\circ = -0.5$.
- Suppose only feature 2 is active with strength $a_2 = 1$ (and $a_1 = a_3 = 0$). Reading feature 1 gives:
  $$d_1^\top h = 0 + (-0.5)(1) = -0.5$$
- Passing this through a ReLU ($\max(0, \cdot)$) with a small bias turns $-0.5$ into $0$, yielding zero false detection.
- **Failure mode:** The scheme fails when two or more features fire simultaneously, because their interference terms add up and corrupt the readout.

Because most real-world concepts are **sparse** (rarely active on any given word), collisions are rare and cheap. Elhage et al. (2022) demonstrated this **superposition** phenomenon in toy models reconstructing sparse inputs through a narrow bottleneck: whether a feature gets a dedicated dimension, shares a subspace, or is dropped depends on its importance and sparsity, with sharp phase transitions (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 26). Because natural neurons do not align with the packed directions, each neuron participates in many features and appears polysemantic.

---

## 4. Sparse Autoencoders (SAEs): Undoing Superposition

To recover overlapping sparse features from dense activations, interpretability borrowed **dictionary learning / sparse coding** from neuroscience (Olshausen & Field, 1996) and applied it to LLM activations as **Sparse Autoencoders (SAEs)** (Bricken et al., 2023; Cunningham et al., 2023; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27).

An SAE is a separate single-hidden-layer network trained on activations $x \in \mathbb{R}^d$ from one model layer, expanding into an overcomplete code $f(x) \in \mathbb{R}^m$ with $m \gg d$:

$$f(x) = \mathrm{ReLU}(W_{\mathrm{enc}} x + b_{\mathrm{enc}}), \qquad \hat{x} = W_{\mathrm{dec}} f(x) + b_{\mathrm{dec}}$$

Training minimizes reconstruction error plus an $L_1$ sparsity penalty, with unit-norm decoder columns:

$$\min \;\mathbb{E}\!\left[\|x - \hat{x}\|_2^2 + \lambda \|f(x)\|_1\right] \quad \text{subject to } \|W_{\mathrm{dec}}[:, i]\|_2 = 1$$

- The $L_1$ penalty pushes most code entries to exact zero so each activation is explained by a few dictionary features.
- The unit-norm constraint prevents the network from dodging the $L_1$ penalty by shrinking $f(x)$ and inflating $W_{\mathrm{dec}}$.
- Each code unit $i$ is a candidate feature and column $W_{\mathrm{dec}}[:, i]$ is its direction in activation space.

### Empirical Scale and Architectural Variants
- **Small scale (Bricken et al., 2023):** A 512-neuron layer in a one-layer network decomposed into over 4,000 features, many monosemantic (DNA sequences, legal language, Hebrew text, HTTP requests; Slide 27).
- **Production scale (Templeton et al., 2024):** SAEs trained on a middle-layer residual stream of Claude 3 Sonnet with 1M, 4M, and 34M features extracted abstract multilingual and multimodal features—famously the **Golden Gate Bridge** feature (firing on English mentions, multilingual Wikipedia openings, and bridge photographs) alongside DNA sequences, Arabic script, base64 strings, code bugs, and safety-relevant features (deception, sycophancy, dangerous content; Slide 28).
- **Sparsity variants:** TopK SAEs keep exactly the $k$ largest activations (Gao et al., 2024); JumpReLU SAEs learn an explicit firing threshold (Rajamanoharan et al., 2024; Slide 27).

---

## 5. Known Limitations and the Reopened Neuron Debate

The lecture notes emphasize that SAE features are **reconstructions under a sparsity assumption, not ground-truth readouts** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 27–28, 32, 38):
1. **Unmodeled leftover signal (reconstruction residual):** The reconstruction error $x - \hat{x}$ that the SAE fails to capture can still carry behaviorally important signal.
2. **Feature splitting:** Increasing dictionary width $m$ splits one coherent feature into several finer-grained sub-features.
3. **Feature absorption (Chanin et al., 2024):** A general feature can stop firing on cases where a more specific feature "absorbs" its activation.
4. **Observation is not causation:** Reading a feature dashboard (top activating passages, highlighted words, sparse document trace) only proves correlation; causal use must be tested via intervention (Slide 28).
5. **Neurons revisited in sparsely routed expert architectures (Tigges et al., 2026):** In `Qwen3.6-35B-A3B` (a sparsely routed expert network), zeroing the weakest 92% of routed activations per input raised language-modeling loss by only 2.9%. Splitting each neuron into positive/negative poles, a single mode accounted for $\ge 90\%$ of ablation damage in 69% of studied poles (though averaging 2.8 modes overall). A judge model predicted firing passages from text descriptions with 95% accuracy and simulation recovered 73% of recoverable ablation damage (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 32). This does not refute superposition, but shows architectural routing may encourage cleaner neurons and leaves the optimal unit of analysis an open question (Slide 38).

---

## 6. Evidence Boundaries
- All mathematical formulations, toy-model numbers ($60^\circ$/$\cos 60^\circ = 0.5$, $120^\circ$/$\cos 120^\circ = -0.5$), dictionary sizes (512 $\to$ 4,000+; 1M/4M/34M), and sparsely routed expert neuron metrics (92%, 2.9%, 69%, 2.8 modes, 95%, 73%) are directly pinned to `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 25–28, 32) and `raw-material/auto-ingested/04-slides.txt` (Pages 13–22).
- This survey does not claim that all concepts are linear, that SAEs recover a unique canonical basis, or that routed-expert neuron cleanliness generalizes to dense networks.
