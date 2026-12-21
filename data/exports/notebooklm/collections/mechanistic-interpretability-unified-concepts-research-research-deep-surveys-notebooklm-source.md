# mechanistic-interpretability-unified-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-21`) | Files: 12

## Source: `research/deep-surveys/activation-patching-and-causal-abstraction.md`

# Activation Patching, Causal Mediation, and Causal Abstraction

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 15–19)
> - `raw-material/auto-ingested/05-slides.txt` (Stanford CS 221M Lecture 5: Atticus Geiger — Causal Mediation, Causal Abstraction, DAS, DBM)
> - `raw-material/auto-ingested/06-slides.txt` (Stanford CS 221M Lecture 5/6: Surgical Interventions)
> - `raw-material/auto-ingested/08-slides.txt` (Stanford CS 221M Lecture 8: Causal Mediation Analysis)
> - `raw-material/auto-ingested/09-slides.txt` (Stanford CS 221M Lecture 9: Designing Counterfactuals for Causal Abstraction)

---

## 1. From Observing Activations to Intervening on Them

Observational tools (Logit Lens, DLA, attention maps) cannot tell whether a model *relies* on an internal activation or whether the activation merely correlates with the output. To establish causal evidence, **activation patching** (also called **interchange intervention** in Geiger et al., 2020; `05-slides.txt`, Page 23; `08-slides.txt`, Page 2) compares two normal runs that differ in exactly one semantic variable (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 15; Vig et al., 2020; Meng et al., 2022; Chan et al., 2022):

1. Run the model on a **clean** prompt (`...John gave a book to` $\rightarrow$ `Mary`) and cache every internal activation.
2. Run the model on a **counterfactual** prompt (`...Mary gave a book to` $\rightarrow$ `John`) and cache its activations.
3. Re-run the counterfactual prompt while swapping in **one activation** from the clean run, leaving everything else unchanged.

If the output shifts back toward the clean answer, that activation carries causal information that the output depends on.

### Why Targeted Patching Beats Crude Ablation
`Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 15–16) contrasts three cruder ablations with targeted patching:
- **Zero ablation:** Sets an activation to zero, which can push downstream blocks into out-of-distribution states never seen in normal operation.
- **Mean ablation:** Replaces the activation with its dataset average.
- **Resample ablation:** Replaces it with an activation from a random other input.
- **Activation patching:** A targeted resample ablation whose replacement comes from a valid **counterfactual** input (preferred over the older word "corrupted", since the sentence is completely grammatical) that differs in *exactly* the variable of interest. Every activation stays inside the model's real operating range.

---

## 2. Quantifying Causal Effect: Recovered Fraction and Attribution Patching

### The Recovered Fraction ($R$)
To put every intervention on a common scale, `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 16; Heimersheim & Nanda, 2024; Zhang & Nanda, 2024) defines the **recovered fraction**:
$$R = \frac{\text{LD}_{\text{patched}} - \text{LD}_{\text{cf}}}{\text{LD}_{\text{clean}} - \text{LD}_{\text{cf}}}$$
- $R = 1$: Patching that single activation restores the entire **7.86-logit** gap (`+3.90` vs `-3.97`).
- $R = 0$: Patching does nothing.
- $R > 1$ or $R < 0$: Overshoots or pushes against the clean answer (as negative name movers do).

**Denoising vs. Noising:**
- **Denoising** copies clean activations into the counterfactual run (asks whether a site carries enough signal to restore the clean answer).
- **Noising** copies counterfactual activations into the clean run (asks whether the clean behavior breaks without that site).

Neither is a strict test of sufficiency or necessity on its own because of redundancy and self-repair (Slide 20). Moreover, on the 160 mirror-symmetric IOI pairs (where every clean prompt is another pair's counterfactual), noising matched denoising within `0.003` — which Slide 18 explicitly notes is *not* independent confirmation, because symmetry makes the two directions nearly the same experiment.

### Fast Screening: Attribution Patching
When scanning hundreds or thousands of components, **attribution patching** (Nanda, 2023; Kramár et al., 2024 / AtP*) approximates every patch effect simultaneously using a first-order Taylor expansion in **one forward pass and one backward pass** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 16, Pages 17–18):
$$\Delta M \approx (a_{\text{clean}} - a_{\text{cf}})^\top \left.\frac{\partial M}{\partial a}\right|_{a = a_{\text{cf}}}$$
Because this linear approximation can fail sharply acros

## Source: `research/deep-surveys/evidence-hierarchy-and-shortcuts.md`

# Evidence Hierarchy and Shortcut Learning in Mechanistic Interpretability

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 1–6, 14)
> - `raw-material/auto-ingested/04-slides.txt` (Stanford CS 221M Lecture 4: Probes)
> - `raw-material/auto-ingested/05-slides.txt` (Stanford CS 221M Lecture 5: Atticus Geiger — Causal Intervention Methods)
> - `raw-material/auto-ingested/06-slides.txt` (Stanford CS 221M Lecture 5/6: Surgical Interventions)
> - `raw-material/auto-ingested/08-slides.txt` (Stanford CS 221M Lecture 8: Causal Mediation Analysis)

---

## 1. The Core Problem: Right Answer, Wrong Reason

A high test-set score does not reveal how a neural network computes its answer. As documented in `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 2, citing Geirhos et al., 2020; DeGrave, Janizek, & Lee, 2021), two models trained to classify chest X-rays can achieve identical held-out accuracy while relying on completely different internal computations:

1. **Genuine computation:** Uses the medically relevant evidence — the appearance of the lungs.
2. **Shortcut computation:** Exploits a spurious cue that correlates with the label in the training distribution, such as a hospital tag printed on images from facilities whose patients are on average sicker.

On any test set drawn from the same hospitals, the shortcut matches the accuracy of the genuine computation. On images from a new hospital, the shortcut fails. Language models exhibit the same vulnerability: a model can output the right token because of a memorized surface phrase or a positional regularity rather than because it tracked the grammatical or semantic structure of the sentence.

Behavioral testing alone cannot reliably close this gap. A behavioral test catches a shortcut only if the evaluator *guesses the shortcut in advance* and designs inputs that break it. Inspecting the internal computation directly removes the requirement to guess every spurious cue beforehand.

---

## 2. What Makes an Explanation "Mechanistic"?

A trained transformer such as GPT-2 Small (Radford et al., 2019) is completely specified by its **124 million** learned weights (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 3). No human wrote an explicit algorithm into those weights; gradient descent discovered one. Mechanistic interpretability aims to decompile those weights into human-readable variables and operations (Olah, 2022; Olah et al., 2020).

Stanford CS 221M (`05-slides.txt`, Page 2, citing Saphra & Wiegreffe, 2024) distinguishes four uses of the word "mechanistic":
- **Narrow Cultural Definition:** AI safety researchers motivated by philosophical arguments for interpretability.
- **Broad Cultural Definition:** AI researchers interested in model internals.
- **Broad Technical Definition:** Any research that describes the internals of a model.
- **Narrow Technical Definition:** Understanding neural networks through their *causal mechanisms*.

The lecture notes adopt the narrow technical bar (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 3): **an explanation that cannot predict the effect of an intervention is a story, not a mechanism.** Unlike biological neuroscience, neural networks give researchers exact access to every internal activation and bit-identical repeatability for every intervention.

---

## 3. The 5-Rung Hierarchy of Evidence

Because interpretability tools provide evidence of very different causal strength, `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 4, citing Barez et al., 2026; Sundararajan, Taly, & Yan, 2017) organizes methods along a five-rung ladder from correlational at the bottom to causal at the top:

| Rung | Method Class | Question Answered | Evidence Limit |
| :--- | :--- | :--- | :--- |
| **1 (Bottom)** | **Behavior** | What does the model output on given inputs? | Cannot separate genuine computation from in-distribution shortcuts. |
| **2** | **Input attribution** | Which input tokens mattered (e.g., input gradients)? | Highlights surface sensitivity without identifying internal variables or operations. |
| **3** | **Probing** | What property can a small classifier decode from internal activations? | Proves information is *present and decodable*, **not** that the model actually *uses* it (`04-slides.txt`; `08-slides.txt`, Page 2). |
| **4** | **Features** | What concepts are represented internally as distinct u

## Source: `research/deep-surveys/hidden-state-decoding-and-feature-geometry.md`

# Hidden-State Decoding and Feature Geometry

> **Primary Local Sources:**
> - `raw-material/frontier-sources/patchscopes-latentqa-activation-oracles-2026.md` (Patchscopes `arXiv:2401.06102`; LatentQA `arXiv:2412.08686v2`, March 2026; Activation Oracles `arXiv:2512.15674v2`, Jan 2026; PatchLens `arXiv:2611.28487`, Nov 2026; 2D circular feature manifolds)
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 11: Logit lens & Tuned lens—safe reading is *where* the answer appears, not *how strong* it is; Belrose et al., 2023)
> - `raw-material/auto-ingested/04-slides.txt` (Pages 6–12: Logit lens, Backward lens, Future lens, Diffusion lens)
> - `raw-material/auto-ingested/08-slides.txt` (Pages 6–9: Revisiting Logit Lens and moving to causal mediation)
> - `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` (Section 1: Multidimensional and nonlinear feature geometry)

---

## 1. Core Problem: The Information Bottleneck of Fixed Unembedding Readouts

To inspect what a transformer "knows" at intermediate layer $\ell$, early interpretability relied on the **Logit Lens** (nostalgebraist, 2020; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 11; `04-slides.txt`, Pages 6–11): apply the final unembedding matrix $W_U$ directly to an intermediate residual vector $h^{(\ell)}$ to read off next-token probabilities. The **Tuned Lens** (Belrose et al., 2023; Slide 11) improved this by learning a per-layer affine translator $A_\ell h^{(\ell)} + b_\ell$ before multiplying by $W_U$. Related lenses (Backward Lens, Future Lens, Diffusion Lens; `04-slides.txt`, Page 12) extended this projection method across gradients, future tokens, and diffusion steps.

Yet fixed linear unembedding lenses hit an **information** limit (`patchscopes-latentqa-activation-oracles-2026.md`, Section 1):
1. **Single-token output bottleneck:** Multiplying by $W_U$ forces every rich internal representation through a single next-token probability distribution. It cannot naturally verbalize multi-token entity descriptions, latent reasoning steps, or hidden personas.
2. **Coordinate-frame drift:** Early and middle layers use rotated or intermediate coordinate systems not yet aligned with the final vocabulary basis; Slide 11 warns that the safe reading of a logit lens is *where* the answer begins to appear, not *how strong* the internal signal truly is (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 11).

---

## 2. Patchscopes: Turning the Language Model Into Its Own Decoder (2024)

**Patchscopes** (Ghandeharioun et al., ICML 2024, `arXiv:2401.06102`; `patchscopes-latentqa-activation-oracles-2026.md`, Section 2) breaks the single-token bottleneck by replacing the fixed matrix $W_U$ with the language model itself:
- Extract an intermediate hidden vector $h$ from a **source prompt** at layer $\ell$ and token position $i$.
- Patch $h$ (optionally after a mapping $f$) into a **target inspection prompt**—for example, a few-shot description template ending in a placeholder token `x:`—at target layer $\ell^*$ of the same or a more capable target model.
- Allow the target model to generate a multi-token natural-language explanation of the entity or concept stored in $h$.

Because the target model's full nonlinear layers interpret $h$ in context, Patchscopes unifies Logit Lens and Tuned Lens as degenerate special cases while enabling multi-token entity resolution, multi-hop intermediate state decoding, and cross-layer error diagnosis (`patchscopes-latentqa-activation-oracles-2026.md`, Section 2).

---

## 3. Trained Activation Decoders: LatentQA, Activation Oracles, and PatchLens (2026)

By 2026, hidden-state decoding progressed from hand-engineered inspection prompts to dedicated trained decoders (`patchscopes-latentqa-activation-oracles-2026.md`, Section 3):
1. **LatentQA (`arXiv:2412.08686v2`, March 2026):** Trains a decoder LLM on `(activation, natural-language Q&A)` pairs so auditors can query arbitrary properties of a hidden state in plain English (e.g., latent persona, hidden objective, or intermediate belief) and even backpropagate through the decoder to steer activations.
2. **Activation Oracles (`arXiv:2512.15674v2`, January 2026):** Trains general-purpose activation-explainer LLMs and rigorously benchmarks whether verbalized readings generalize to held-out tasks, secret knowledge, and out-of-distribution states rather than parroting prompt cues.
3. **PatchLens (`arXiv:2611.28487`, November 2026):** Sy

## Source: `research/deep-surveys/induction-heads-grokking-and-learning-dynamics.md`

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
By measuring **restricted loss** (keeping only the key Fourier frequencies), **excluded loss** (removing those frequencies), and weight-norm conce

## Source: `research/deep-surveys/ioi-circuit-self-repair-and-faithfulness.md`

# The IOI Circuit, Direct vs. Total Effects, Self-Repair, and Circuit Faithfulness

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 20–24)
> - `raw-material/auto-ingested/05-slides.txt` (Stanford CS 221M Lecture 5: Causal Methods & Benchmarks)
> - `raw-material/auto-ingested/08-slides.txt` (Stanford CS 221M Lecture 8: Causal Mediation Analysis)
> - `raw-material/auto-ingested/09-slides.txt` (Stanford CS 221M Lecture 9: IOI Pointer Mechanism)

---

## 1. The Head 9.6 Paradox: Large Direct Effect, Near-Zero Total Effect

When Direct Logit Attribution (Slide 12) and single-head activation patching (Slide 18) are compared side by side, one head breaks the expected agreement (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 20):

- **Direct Logit Attribution (DLA) of Head 9.6:** **`+1.18`** logits toward the right name — the **third largest** direct writer in the entire model. On clean prompts it writes about `+1.2` logits; on mirrored counterfactuals about `-1.2` logits.
- **Single-head patching of Head 9.6 at `END`:** Recovered fraction **`R = -0.03`** (95% bootstrap CI `[-0.04, -0.02]`).

Patching Head 9.6 changes its direct write to the residual stream by roughly **`2.4` logits**, yet the final output barely moves. Something downstream cancels the change.

### Two Mechanisms Behind Direct $\neq$ Total Effect (Worked Example D)
`Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 20, Pages 21–22) identifies two distinct causal structures that make a single-component knockout look like zero:

1. **Redundancy (OR-gate backup):** The behavior succeeds whenever *any* of several parallel components fires. Knock out component $A$ alone and backup component $B$ still completes the task ($R \approx 0$); knock out both $A$ and $B$ together and the behavior fails.
2. **Compensation / Self-Repair ("Hydra effect"):** A downstream component reads the perturbed residual stream and adjusts its own output in the opposite direction, offsetting the change so that $\text{total effect} < \text{direct effect}$ (McGrath et al., 2023; Rushing & Nanda, 2024).

**Key Diagnostic Conclusion:** A near-zero total effect on a single component does *not* prove the component is unused. Telling redundancy apart from self-repair on Head 9.6 requires **path patching** (Goldowsky-Dill et al., 2023) — patching Head 9.6 while freezing chosen downstream components so that one causal pathway is isolated at a time.

---

## 2. The Complete IOI Circuit and Head Composition

Combining residual-stream patching (Slide 17), head-level patching (Slide 18), and Wang et al. (2023) reconstructs the multi-stage IOI algorithm (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 21):

| Stage | Position / Layers | Head Class & Measured Heads | Causal Role |
| :--- | :--- | :--- | :--- |
| **1. Detect repetition** | `S2` (early layers) | **Duplicate-token** (e.g., `0.1`) & **Induction** heads | Attend from `S2` back to `S1`, marking that `John` has appeared twice. Invisible to patching at `END`. |
| **2. Move inhibition signal** | `S2` $\rightarrow$ `END` (Layers 7–8) | **S-inhibition heads** (`8.6` `+0.29`, `8.10` `+0.26`, `7.9` `+0.19`, `7.3` `+0.11`) | Carry *"S is repeated"* (and positional pointer info; `09-slides.txt`, Pages 8–12) from `S2` to `END`, reducing name movers' attention to `John`. |
| **3. Copy unrepeated name** | `END` (Layers 9–10) | **Name movers** (`9.9` `+0.22`, `10.0` `+0.11`, and `9.6` with Slide 20 caveat) | Attend to `Mary` (e.g., Head `9.9` puts `83.1%` attention on `IO`) and copy her into the output logits. |
| **4. Calibrate / oppose** | `END` (Layers 10–11) | **Negative name movers** (`10.7` `-0.49`, `11.10` `-0.23`) | Write *against* the attended name, dampening overconfidence. |
| **5. Backup reserve** | `END` (Layers 9–11) | **Backup name movers** (`9.7`, `10.6`, `10.10`, `11.2`; each moves $R$ by `< 0.08` alone) | Activate and take over when the primary name movers are knocked out. |

In Wang et al. (2023), the full circuit comprises **26 heads across 7 classes**. In plain summary: **find the repeated name, suppress it, copy the other one.**

### Induction Heads as a Canonical Example of Composition
`Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 21, Page 23; Olsson et al., 2022) highlights **induction heads** because they appear across nearly all studied transformers and demonstrate cross-layer head compo

## Source: `research/deep-surveys/linear-representation-superposition-and-saes.md`

# Linear Representation, Superposition, and Sparse Autoencoders

> **Primary Local Sources:**
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 25–28, 32, 36, 38)
> - `raw-material/auto-ingested/04-slides.txt` (Pages 13–22: Unsupervised dimensionality reduction with PCA/UMAP)

---

## 1. Core Problem: Finding the Right Unit of Analysis for Concepts

In narrow tasks such as Indirect Object Identification (IOI), whole attention heads can be tested one at a time because the computation is localized to moving tokens between positions (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 25). Most factual knowledge and abstract properties—such as "the Golden Gate Bridge is in San Francisco" or "this statement is false"—are instead stored inside activations themselves, largely written by MLP blocks.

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

Why do concept directions overlap at all? Because a model faces a hard **boundary constraint** on channel width: GPT-2 Small has only $d = 768$ numbers per token position yet plausibly tracks hundreds of thousands of concepts (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 26). In $n$ dimensions there are at most $n$ mutually perpendicular directions, but there are exponentially many *nearly* perpendicular directions.

### Worked Example C: Three Features in Two Dimensions
Consider three unit feature directions $d_1, d_2, d_3$ placed $120^\circ$ apart in a 2D plane (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 26):
- Every pair overlaps by $\cos 120^\circ = -0.5$.
- Suppose only feature 2 is active with strength $a_2 = 1$ (and $a_1 = a_3 = 0$). Reading feature 1 gives:
  $$d_1^\top h = 0 + (-0.5)(1) = -0.5$$
- Passing this through a ReLU ($\max(0, \cdot)$) with a small bias turns $-0.5$ 

## Source: `research/deep-surveys/model-diffing-memorization-and-unlearning.md`

# Model Diffing, Memorization, and Unlearning

> **Primary Local Sources:**
> - `raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md` (Lindsey, Templeton, Marcus, Conerly, Batson & Olah, Oct 2024; Stage-Wise Model Diffing, Oct 2024; Insights on Crosscoder Model Diffing, 2025)
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 30: ROME causal tracing & rank-one MLP weight editing, local edits failing to carry over to related facts, LEACE linear concept erasure)
> - `raw-material/auto-ingested/06-slides.txt` (Pages 2–13: Editing facts, verbatim memorization for copyright, INLP nullspace projection, Meng et al. 2022 noise ablation)
> - `raw-material/frontier-sources/parameter-decomposition-spd-tpd-2026.md` (Section 3: Targeted Parameter Decomposition `arXiv:2607.13047` isolating rank-1 memorized-sequence subcomponents in a 12-block transformer)
> - `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` (Section 2: Imperfect interpretability for auditing, unlearning, and editing)

---

## 1. Core Problem: Why Post-Training Audits and Fact Edits Miss Distributed Knowledge

When a base model is fine-tuned into a chat assistant, or when a developer tries to edit a wrong fact or unlearn copyrighted/hazardous sequences, behavioral testing alone cannot see *what changed inside*. Two distinct problems arise from the **sample support** limit:
1. **Model Diffing:** Comparing a base model and its fine-tuned descendant purely through prompt outputs misses latent changes (hidden refusal triggers, persona shifts, or residual base-model habits) that only fire on untested inputs.
2. **Memorization, Editing, and Unlearning:** Facts and verbatim sequences are rarely stored in one isolated slot with clean boundaries. Editing one phrasing or erasing one linear probe direction often fails to generalize to paraphrases or multi-hop consequences ("ripple effects"), while verbatim memorization can survive shallow behavioral refusal (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30; `06-slides.txt`, Pages 8–12).

---

## 2. Sparse Crosscoders for Model Diffing (Base vs. Chat / Fine-Tuned Models)

To compare two models mechanistically rather than only behaviorally, Anthropic introduced **Sparse Crosscoders** (`anthropic-sparse-crosscoders-model-diffing.md`, Sections 1–2):
- Instead of training separate single-layer SAEs on the base model and the chat model (whose feature indices do not align), a **shared crosscoder** reads activations from *both* models simultaneously and reconstructs both models' activations using a shared sparse latent vector $f_j(x)$.
- Crucially, the sparsity penalty uses the **L1 sum of per-model decoder norms** ($\sum_j f_j(x) \sum_m \|d_{j,m}\|_2$) rather than an L2-of-norms penalty. This avoids artificially forcing every feature to spread across both models, allowing the crosscoder to cleanly separate:
  - **Shared features:** Comparable decoder norms in both base and chat models ($\|d_{j,\text{base}}\|_2 \approx \|d_{j,\text{chat}}\|_2$).
  - **Model-specific features:** Decoder norm concentrated almost entirely in one model—surfacing chat-specific refusal, persona, or instruction-following features versus base-only features (`anthropic-sparse-crosscoders-model-diffing.md`, Section 2.3).
- Follow-up analyses (*Stage-Wise Model Diffing*, Oct 2024; *Insights on Crosscoder Model Diffing*, 2025) confirm that crosscoders surface real fine-tuning changes across checkpoints and even across different architectures, while cautioning that many extracted features remain only partially understood and can reflect training-distribution artifacts rather than clean causal modules (`anthropic-sparse-crosscoders-model-diffing.md`, Section 3).

---

## 3. Localized Model Editing (ROME) vs. Concept Erasure (INLP / LEACE)

Mechanistic editing modifies weights or activations directly instead of running full retraining (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 30; `06-slides.txt`, Pages 3–13):
1. **Rank-One Model Editing (ROME, Meng et al., 2022):** Uses causal tracing (noise ablation + restoration) to localize the middle-layer MLP where a factual association (e.g., `"The Eiffel Tower is in Paris"`) is recalled, then applies a closed-form **rank-one weight update** to change the recalled target (e.g., to `"Seattle"` or `"Rome"`).
   - **Core failure mode:** As noted on Slide 30 (`Mechanistic_Interpretability_Lecture_Notes.txt`), such edits are *s

## Source: `research/deep-surveys/probe-monitors-reliance-and-safety-limits.md`

# Probe Monitors, Reliance, and Safety Limits

> **Primary Local Sources:**
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 34–38: Reliance vs. Expression, Probe Monitors under Optimization Pressure, Summary of Evidence, Do Language Models Understand?, Takeaways)
> - `raw-material/auto-ingested/04-slides.txt` (Pages 25–33: Supervised linear probes, Professor X confounding story, correlation vs. causation)
> - `raw-material/auto-ingested/08-slides.txt` (Pages 2, 45: Probing vs. causal interventions, sufficiency limits)

---

## 1. Core Problem: Why Reading a Concept Does Not Guarantee Safe Monitoring

Linear probes—typically logistic regression classifiers trained on hidden activations $h$—are widely used as lightweight safety monitors (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 35):

$$p(y = 1 \mid h) = \sigma(w^\top h + b), \qquad \sigma(z) = \frac{1}{1 + e^{-z}}$$

When a safety-relevant concept sits along a linear direction, simple probes have succeeded in passive settings—for example, catching "sleeper agent" models about to act on a hidden trigger (Hubinger et al., 2024; MacDiarmid et al., 2024; Slide 35). Yet relying on probes as deployment safety guarantees runs directly into two structural failure modes rooted in the **incentive or proxy gap**:
1. **Expression is not reliance:** A probe detects whether information is *present*, not whether the model *uses* it to make decisions.
2. **Goodhart's Law under optimization pressure:** Once a probe's score becomes a training penalty, gradient descent can silence the probe without removing the underlying behavior.

---

## 2. Expression vs. Reliance: The Blind Spot of Passive Probes

Worked Example E (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 34) demonstrates the exact mathematical gap between what a probe reads and what drives output:
- Let concept direction $v = (1, 0)$, hidden state $z = (3, 1)$, and linear output $s(z) = w \cdot z$.
- **Model A** has readout weights $w = (2, 0)$: **expression** is $v \cdot z = 3$, and **reliance** is $\langle w, v \rangle^2 = 2^2 = 4$.
- **Model B** has readout weights $w = (0, 2)$: **expression** is $v \cdot z = 3$, and **reliance** is $\langle w, v \rangle^2 = 0^2 = 0$.

A probe trained on $z$ measures expression ($v \cdot z = 3$) and therefore **cannot distinguish Model A from Model B**. As the lecture notes emphasize with a clinical example, a model may legitimately need to know a hospital tag is present without basing its medical diagnosis on that tag (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 34). Conversely, in `raw-material/auto-ingested/04-slides.txt` (Pages 29–33), the Professor X grading example shows how correlated features cause a logistic-regression probe to point away from the true causal lever ("Correlation isn't causation! Probes don't inform causal interventions").

---

## 3. Probe Monitors Under Optimization Pressure (Goodhart's Law)

Goodhart's Law (1975) states that when a measure becomes a target, it ceases to be a good measure (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 35). When training penalizes a probe's score directly, gradient descent has three escape routes that silence the monitor without eliminating the concept:
1. **Direction rotation:** Rotate the concept vector so it becomes orthogonal to the frozen probe direction $w$, dropping $w^\top h$ to zero.
2. **Layer migration:** Move the representation of the concept to a different layer where the probe is not attached.
3. **Nonlinear re-encoding:** Encode the concept in a curved or nonlinear geometry that no linear probe can read.

### Empirical Evidence from Countdown Shaping (Fel et al., 2026)
In the Countdown arithmetic experiment reported on Slide 35 (`Mechanistic_Interpretability_Lecture_Notes.txt`):
- In the worst-case setting—where **gradients flowed directly through an attached probe**—that probe's balanced accuracy (where $0.5$ is chance) collapsed from **0.98 to 0.57 by update 150**.
- Other shaping variants held at **0.87 to 0.90**.
- Crucially, a **freshly refitted probe recovered 0.97 to 0.98 balanced accuracy at every checkpoint**.

The concept was never erased; it merely rotated away from the frozen monitor.

### Parallel Failure in Chain-of-Thought Monitoring
The same dynamic appears in reasoning models: Baker et al. (2025) showed that penalizing visible bad reasoning in a model's chain of thought caused models to **obfuscate / hide** the bad reaso
