# Opening the Black Box Without Fooling Ourselves: A First-Principles Whitepaper on Mechanistic Interpretability (2025–2026)

> **Epistemic Status & Governance Banner**
> - `review_status: "draft_awaiting_meaning_review"`
> - `claims_allowed: false`
> - **Evidence Basis:** Grounded in SHA-256 pinned primary lecture notes (`raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`), companion curricula (`ARENA Ch. 1`, `Stanford CS 221M`, `LearnMI`), frontier technical reports (`raw-material/frontier-sources/`), and 12 deterministic Zero-GPU Python verification labs (`labs/lab01`–`lab12`, archived in `data/exports/lab-verification-results.json`).
> - **Evidence Separation Rule:** Throughout this whitepaper, numbers labeled **[Lab Verification]** come from deterministic, reproducible toy-model experiments executed in `labs/lab01`–`lab12`. Numbers labeled **[Published Paper]** come from inspected external papers and lecture slides. The two are never conflated.

---

## Abstract & Executive Big Picture

Modern neural networks routinely answer difficult questions correctly while relying on internal shortcuts that collapse the moment conditions shift. Standard testing checks only what a model says on the outside. It cannot tell whether the model followed a sound internal rule or exploited a fragile surface clue that happened to correlate with the right answer during training.

**Mechanistic interpretability** (reverse-engineering a neural network's internal computations into human-verifiable steps) tries to close this gap. Instead of treating a model as a sealed box, it treats the network as an engineered machine whose parts can be read, swapped, perturbed, and falsified. Yet opening the box introduces a second hazard: **epistemic false confidence**. A tidy heatmap, a high-scoring linear classifier, or a compelling dictionary label can look like a causal explanation while merely reflecting passive correlation.

This whitepaper synthesizes the full 12-module, 48-subtopic research frontier of mechanistic interpretability (2025–2026) into a single first-principles arc. Rather than listing disconnected techniques, we organize the entire field around two unifying tools:

1. **The 5-Rung Evidence Ladder:** A strict climb from outer behavior (Rung 1), input highlighting (Rung 2), internal readout probes (Rung 3), and unpacked feature dictionaries (Rung 4), up to causal intervention and falsification tests (Rung 5).
2. **The 6 Fundamental Limits:** Every hard problem in interpretability bottoms out in one of six structural constraints—`information` (missing or entangled signals), `waiting_or_movement` (routing and multi-step transport across positions and layers), `feedback_or_delay` (nonlinear amplification, backup compensation, and delayed training phase shifts), `sample_support` (shared weights trained on finite overlapping data), `boundary_constraint` (finite dimensions forcing concepts to crowd together), and `incentive_or_proxy_gap` (optimizing a cheap stand-in metric until it diverges from the real goal).

Across eight sections, we trace how a transformer passes notes along a shared residual stream, how causal patching exposes hidden backup heads, how sparse coding unpacks crowded representations (and leaves unmodeled "dark matter"), how circuits snap into place during training, how curved geometry and natural-language decoders go beyond single-token readouts, and why safety monitors break the instant training optimizes against them. The core takeaway is sobering and practical: **interpretation is only as trustworthy as the causal disproof test that could prove it wrong.**

---

## Section 1: Right Answer, Wrong Reason — The 5-Rung Evidence Ladder & Shortcut Learning

### Plain-Language Picture
Imagine two doctors grading chest X-rays. Both get almost every diagnosis right at their home clinic. One studies the patient's lungs; the other secretly reads a metal hospital tag stamped in the corner of scans taken on sicker patients. At the home clinic, both look equally trustworthy. Move them to a new hospital with different tags, and the shortcut reader collapses immediately.

This is the founding puzzle of mechanistic interpretability. Accuracy on held-out test sets measures *agreement on familiar cases*, not *how the answer was built*. In our controlled chest X-ray simulation (**[Lab Verification, `lab01`]**: `labs/lab01_evidence_hierarchy_and_shortcuts.py`), a genuine lung-reading model and a tag-reading shortcut model both achieve strong in-distribution accuracy (`100.0%` vs. `94.75%`). Yet when deployed to a new hospital where the tag correlation flips, the genuine model holds at `100.0%` while the shortcut model plunges to **`15.75%`** accuracy. Worse, a passive internal classifier (a **linear probe**, which trains a simple linear readout on hidden activations) trained on the shortcut model's hidden layer decodes the true lung signal with **`100.0%`** accuracy (`shortcut_probe_lung_decodability = 1.0`). The lung information is *present* inside the network, so a passive probe gives a reassuring false green light. Only a causal edit reveals the truth: editing the lung signal flips the shortcut model's prediction **`0.0%`** of the time, while editing the hospital tag flips it **`100.0%`** of the time (**[Lab Verification, `lab01`]**).

To stop researchers from mistaking lower-rung clues for causal proof, the curriculum arranges interpretability methods into a **5-Rung Evidence Ladder** (**[Published Paper / Lecture Notes, Slide 4]**; formalized against epistemic false confidence by Oxford AIGI, `arXiv:2611.08438`, Nov 2026):

| Rung | Method Class | What It Measures | What It Cannot Prove |
| :--- | :--- | :--- | :--- |
| **1** | **Behavior** | Output accuracy on benchmarks and stress tests | Whether the internal rule is genuine or a fragile shortcut |
| **2** | **Input Attribution** | Which input tokens carry large gradients or saliency | How internal components combine or transform those tokens |
| **3** | **Probing** | Whether a concept can be decoded from hidden states | Whether the model actually *uses* that concept to decide |
| **4** | **Features** | Unpacked directions or dictionary latents active on a prompt | That those features causally drive the output without hidden bypasses |
| **5** | **Causal Mechanism** | Controlled internal swaps, path edits, and disproof tests | Only valid within the tested prompt family and distribution boundary |

### Why Logit Difference Beats Raw Probability
Before climbing to Rung 5, we need a clean ruler. Neural networks produce raw output scores called **logits** (unnormalized log-odds for each vocabulary token) and pass them through a **softmax** function to turn them into probabilities between `0` and `1`. Probabilities saturate near `0` and `1`: adding `+2.0` logits around a tied score (`0`) shifts probability by **`+0.3808`**, whereas adding the exact same `+2.0` logits when the model is already confident (`5.0`) shifts probability by only **`+0.0058`** (**[Lab Verification, `lab01`]**).

To keep measurement linear and unsaturated, mechanistic studies use **Logit Difference (LD)**: the score gap between the correct token and a foil token. In the classic **Indirect Object Identification (IOI)** benchmark (*"When Mary and John went to the store, John gave a drink to ___"* -> *"Mary"*), a logit difference of `LD = 3.0` corresponds to a two-name probability of **`95.26%`** (**[Lab Verification, `lab01`]**, matching Worked Example A's `95.3%`). Across a clean prompt (`LD = +3.90`) and a name-swapped counterfactual prompt (`LD = -3.97`), the total reference gap is **`7.87` logits** (**[Lab Verification, `lab01`]**, `ioi_reference_ld_gap = 7.87`; Lecture Notes report `7.86` after rounding).

### First-Principles 5-Why Diagnostic (Fundamental Limit: `information`)
- **Why does it work?** Moving from passive scores to causal swaps separates *information that happens to sit in the activations* from *information the downstream circuit actually reads*. Using Logit Difference preserves an additive ruler before softmax squashes small and large effects into flat tails.
- **Why is it a problem?** Behavioral testing can only catch shortcuts that human evaluators guess in advance (Geirhos et al., 2020; DeGrave et al., 2021). Meanwhile, Rung 2 saliency maps and Rung 3 probes can look 100% convincing while missing the true decision rule completely.
- **Why is it hard?** Under the `information` limit, many distinct internal algorithms produce identical input-output behavior on training data. Without perturbing internal states on counterfactual pairs, the outer output carries zero bits of information distinguishing the genuine rule from the shortcut.
- **What would prove our explanation wrong?** If a model's output flipped reliably when we edited the lung feature (`> 0%` causal flip rate) and ignored edits to the hospital tag, then our shortcut-reliance diagnosis would be falsified.

---

## Section 2: Inside the Transformer — Shared Notebook Residual Stream, QK/OV Circuits, Logit Lens & Direct Logit Attribution

### Plain-Language Picture
A **transformer** (the neural architecture behind modern language models) does not work like a bucket brigade where each layer overwrites the previous layer's work. Instead, it works like a **shared notebook** passed down an assembly line. The input words write the opening page. Each **attention head** (a module that looks back at earlier words) and each **Multi-Layer Perceptron (MLP)** block (a per-word feed-forward lookup table) reads from the notebook and *adds* a new note onto the existing vector:

$$x^{(L)} = x^{(0)} + \sum_{\ell=1}^{L} \text{Attn}_\ell(x^{(\ell-1)}) + \sum_{\ell=1}^{L} \text{MLP}_\ell(x^{(\ell-1)})$$

In GPT-2 Small (**[Published Paper / Lecture Notes, Slides 7–14]**), this shared notebook—the **residual stream**—has `768` dimensions across `12` layers, `144` attention heads (`12` per layer), and `3,072` MLP neurons per layer.

Attention heads are the *only* channel that moves information across word positions. Following Elhage et al. (2021), every attention head factors cleanly into two independent circuits:
1. **The QK Circuit** ($W_{QK} = W_Q^\top W_K$, Query-Key): decides *where to look* by scoring how strongly the current token's query matches every earlier token's key. Softmax turns those scores into attention weights. In Worked Example B (**[Lab Verification, `lab02`]**), a 2-point QK score advantage for *"Mary"* over *"John"* sends **`0.8808` (`88.1%`)** of the head's attention weight to *"Mary"* and only **`0.1192` (`11.9%`)** to *"John"*.
2. **The OV Circuit** ($W_{OV} = W_O W_V$, Output-Value): decides *what to copy* from the attended position and add into the current token's residual stream.

### Reading the Notebook Early: Logit Lens & Direct Logit Attribution
Because every component adds to the residual stream, we can peek at the notebook after each layer by applying the final vocabulary projection early—a technique called the **Logit Lens**. We can also project each individual head's output vector directly onto the difference between the *"Mary"* and *"John"* unembedding directions. This is **Direct Logit Attribution (DLA)**.

In our IOI residual-stream lab (**[Lab Verification, `lab02`]**: `labs/lab02_residual_stream_and_qk_ov_circuits.py`), uncalibrated Logit Lens reads `0.0` logit difference after Layer 8, spikes to an inflated peak of **`2.6883`** after Layer 9, and drops to a final logit difference of **`0.4226`** after Layer 11. Why the artificial spike? Because Layer 9's intermediate vector has a smaller standard deviation than the final layer (`l9_std_vs_final_std_ratio = 0.4744`), so applying final **LayerNorm** (a rescaling step that divides by the vector's spread) inflates the intermediate projection. Once we freeze the final LayerNorm scale factor, additive DLA conservation becomes exact: summing every component's direct contribution matches the final logit difference with **`0.0` error** (`dla_sum_vs_final_ld_error = 0.0`).

Under frozen-LayerNorm DLA (**[Lab Verification, `lab02`]**), Name Mover Head `9.9` contributes **`+0.8435`** logits directly toward *"Mary"*, Negative Name Mover Head `10.7` pushes **`-0.7863`** against her (matching the Lecture Notes' qualitative sign pattern in GPT-2 Small where Head `9.9` writes ~`+3` and Head `10.7` writes ~`-2`), while upstream S-Inhibition Head `8.6` scores **`0.0`** direct logit attribution (`dla_head_8_6_direct = 0.0`).

### First-Principles 5-Why Diagnostic (Fundamental Limit: `information` / `waiting_or_movement`)
- **Why does it work?** Addition is commutative and linear: holding the final LayerNorm denominator fixed turns the final output logit difference into an exact sum of each head's and MLP's direct writes, with zero bookkeeping error.
- **Why is it a problem?** Additive bookkeeping of the *final vector* is not linear decomposition of the *computation*. Head `8.6` gets `0.0` DLA credit even though it is the crucial upstream head that tells Head `9.9` *not* to copy the repeated name. DLA only sees who wrote last; it is blind to upstream routing.
- **Why is it hard?** Under the `information` and `waiting_or_movement` limits, intermediate layers live in rotated coordinate frames with changing vector norms (causing raw Logit Lens distortion), and production inference engines (vLLM, TensorRT-LLM, fused FlashAttention) intentionally discard per-head intermediate tensors to save memory bandwidth.
- **What would prove our explanation wrong?** If zeroing Head `8.6` (which has `0.0` direct logit attribution) had no effect on Head `9.9`'s attention pattern or on the final logit difference, then our claim that DLA misses indirect upstream composition would be wrong.

---

## Section 3: From Observation to Proof — Activation Patching, Causal Abstraction, Self-Repair Backup Heads & Faithfulness/Completeness/Minimality

### Plain-Language Picture
To move from Rung 3 observation to Rung 5 causal proof, we run a controlled transplant. We take two prompts that differ by a single critical word: a *clean* prompt (*"Mary and John ... John gave a drink to"*) and a *counterfactual* prompt (*"Mary and John ... Mary gave a drink to"*). We run the model on the counterfactual prompt, pause at one specific layer and word position, and paste in the activation saved from the clean run. This is **activation patching** (also called an **interchange intervention**).

We measure success by the **Recovered Fraction** $R$: what share of the clean-to-counterfactual logit gap is restored by pasting that single activation?

$$R = \frac{\text{LD}_{\text{patched}} - \text{LD}_{\text{cf}}}{\text{LD}_{\text{clean}} - \text{LD}_{\text{cf}}}$$

In GPT-2 Small (**[Published Paper / Lecture Notes, Slides 15–19]**), sweeping all `180` residual-stream sites traces information moving from the repeated-name position (`S2`) through Layer 7 to the final token (`END`) in Layers 8–9 (`R = 0.93` entering Layer 9 at `END`). Our deterministic patching lab (**[Lab Verification, `lab03`]**: `labs/lab03_activation_patching_and_causal_abstraction.py`) reproduces this exact spatial transfer (`exact_patch_r_s2_layer5 = 1.0`, `exact_patch_r_end_layer9 = 1.0`), reproduces Name Mover Head `9.9`'s recovered fraction of **`R = 0.2226`** (matching Lecture Notes' `+0.22`), and confirms why Head `0.1` yields **`R = 0.0`** when patched at `END`—not because it is unimportant, but because it operates at `S2`.

Because exact patching requires one forward pass per candidate site, practitioners often use a fast first-order Taylor approximation called **Attribution Patching (AtP)** ($\Delta M \approx (a_{\text{clean}} - a_{\text{cf}})^\top \frac{\partial M}{\partial a}$), which screens all sites in one forward and one backward pass. However, our lab exposes its Achilles' heel: across a sharp softmax gate, linear Attribution Patching estimates only `R = 0.1466`, suffering a **`0.8534`** error relative to exact patching (**[Lab Verification, `lab03`]**).

To formalize *what* an internal representation computes beyond single neurons, **Causal Abstraction** and **Distributed Alignment Search (DAS)** (Geiger et al., 2023; Wu et al., 2023; CS 221M) test whether swapping a rotated linear subspace inside the network matches swapping a variable in a high-level human algorithm. On a two-digit addition carry-bit test (`17 + 25` with carry swapped to `0` yielding **`32`** across `18` valid counterfactual pairs), an aligned rotated subspace achieves **`1.0` Interchange Intervention Accuracy (IIA)**, whereas a misaligned axis-aligned subspace drops to **`0.3333`** (**[Lab Verification, `lab03`]**).

### The Head 9.6 Anomaly, Hydra Self-Repair & Three Circuit Criteria
Even exact activation patching holds a surprise. In GPT-2 Small's IOI circuit (**[Published Paper / Lecture Notes, Slide 20]**), Name Mover Head `9.6` writes `+1.18` logits directly toward the correct name, yet patching it produces a recovered fraction of `R = -0.03`. Why did disabling a helpful head fail to hurt the answer?

The answer is **self-repair** (the "Hydra effect"; McGrath et al., 2023; Rushing & Nanda, 2024): when Head `9.6` is knocked out, downstream backup heads and LayerNorm rescaling automatically detect the missing signal and compensate for it. In our self-repair simulation (**[Lab Verification, `lab04`]**: `labs/lab04_ioi_circuit_self_repair_and_faithfulness.py`), Head `9.6` has a strong direct logit swing of **`+2.4`**, yet its total activation-patching recovery collapses to **`R = -0.0299`** because downstream compensation cancels it out. Only **path patching**—which patches Head `9.6` while freezing all downstream backup routes—exposes its true causal effect of **`R = 0.305`** (**[Lab Verification, `lab04`]**).

This exposes why Wang et al. (2022) require **three** criteria before calling a subset of heads a verified circuit:
1. **Faithfulness:** Running *only* the proposed circuit reproduces the full model's performance.
2. **Completeness:** Removing any subset of components inside the circuit hurts the circuit by the same amount as removing them from the full model (catching omitted backup heads!).
3. **Minimality:** Every included component actually changes the output under at least one subset condition (pruning dead passengers).

Our lab (**[Lab Verification, `lab04`]**) makes this concrete: a circuit that omits Backup Head `B` still scores **`1.0`** on Faithfulness, yet fails Completeness with a **`3.4`-logit gap** when the primary head is knocked out. Adding Backup Head `B` closes the completeness gap to **`0.0`**, while Minimality separates Backup Head `B` (`max_effect = 3.4`) from Dead Head `D` (`max_effect = 0.0`). Finally, a **disproof test** breaks the assumption that IOI heads implement general grammatical understanding: repeating *both* names drops GPT-2 Small's accuracy from `100%` to `86%` and shrinks mean logit difference by two-thirds (`3.72 -> 1.28`, **[Published Paper / Lecture Notes, Slide 22]**; reproduced as a **`65.59%`** margin drop in **[Lab Verification, `lab04`]**).

### First-Principles 5-Why Diagnostic (Fundamental Limit: `feedback_or_delay` & `boundary_constraint`)
- **Why does it work?** Interchange interventions isolate causal necessity and sufficiency on-manifold, while path patching cuts downstream feedback loops so backup heads cannot hide a component's direct contribution.
- **Why is it a problem?** Single-site ablations systematically underreport redundant or self-repairing components—a severe safety hazard when engineers ablate a "harmful" head only for backup heads to quietly restore the behavior.
- **Why is it hard?** Under `feedback_or_delay` and `boundary_constraint`, nonlinear attention gates defeat linear gradient approximations (AtP error `0.8534`), backup circuits create combinatorial subset-completeness checks, and real-world production bugs rarely come packaged with single-token counterfactual twins.
- **What would prove our explanation wrong?** If freezing downstream paths left Head `9.6`'s recovered fraction near `0.0` instead of rising from `-0.0299` to `+0.305`, then self-repair would not be the cause of its flat total effect.

---

## Section 4: Packed Concepts & Computational Graphs — Linear Representations, 120° Superposition, Sparse Autoencoders, Cross-Layer Transcoders & Anthropic Attribution Graphs

### Plain-Language Picture
A language model knows millions of concepts—cities, Python syntax, medical terms, rhyme schemes—yet GPT-2 Small's residual stream has only `768` dimensions. You can fit at most `768` strictly perpendicular (mutually orthogonal) directions in `768`-dimensional space. How does a network store far more concepts than it has rooms?

It uses **superposition** (Elhage et al., 2022): packing *sparse* concepts (concepts that rarely fire at the same time) as *nearly* perpendicular directions. Because individual MLP neurons respond to linear combinations of these packed directions, a single neuron becomes **polysemantic**—firing for unrelated ideas like academic citations, English dialogue, and HTTP requests.

Our geometry lab (**[Lab Verification, `lab05`]**: `labs/lab05_linear_representation_superposition_and_saes.py`) reproduces Worked Example C by packing **three** features into **two** dimensions at `120°` angles (`cosine = -0.5`). If you read them out linearly, an active feature leaks `-0.5` cross-talk onto its neighbors (and at `60°`, two active features inflate readout to `1.5`). Adding a simple **Rectified Linear Unit (ReLU)** threshold ($\max(0, x)$) clips the negative `-0.5` cross-talk cleanly to **`0.0` false positives** (`worked_ex_c_1active_max_err = 0.0`) whenever only one feature is active! The price appears immediately on collisions: when two features fire simultaneously, mean readout error jumps to **`0.3333`** (**[Lab Verification, `lab05`]**).

### Unpacking Features with Sparse Autoencoders (SAEs) & Their Limits
To unpack superposed directions back into interpretable atoms, researchers train a **Sparse Autoencoder (SAE)**: a wide neural bottleneck ($f(x) = \text{ReLU}(W_{\text{enc}} x + b_{\text{enc}})$) penalized for firing too many latents at once (via an $L_1$ sparsity penalty, TopK selection, or JumpReLU thresholds). Bricken et al. (2023) unpacked `512` neurons into over `4,000` monosemantic features, and Templeton et al. (2024) scaled SAEs to `1M`, `4M`, and `34M` features on Claude 3 Sonnet, discovering multimodal concepts such as the Golden Gate Bridge (**[Published Paper / Lecture Notes, Slide 26]**).

In our lab (**[Lab Verification, `lab05`]**), $L_1$ sparse coding achieves **`1.0` support recovery** on both 1-sparse and 2-sparse mixtures, yet leaves a measurable residual reconstruction error—called **dark matter**—that quadruples from **`0.0051`** (1-sparse) to **`0.0216`** (2-sparse). Alongside dark matter, published critiques (Sharkey et al., `arXiv:2501.16496`, Jan 2025; Chanin et al., 2024) document **feature splitting** (one concept fracturing into redundant sub-features as dictionaries grow) and **feature absorption** (specific features stealing activation from general ones). Moreover, Tigges et al. (Goodfire, Nov 2026; **[Published Paper / Lecture Notes, Slide 32]**) showed that in a sparse Mixture-of-Experts model (`Qwen3.6-35B-A3B`), native routed neurons are already surprisingly sparse: zeroing the weakest `92%` per input raises language-modeling loss by only `2.9%`, and `69%` of neuron poles have a single dominant mode causing at least `90%` of ablation damage.

### From Static Dictionaries to Causal Graphs: Transcoders & Attribution Graphs
Per-layer SAEs describe *what is present* at one layer, not *how features compute* across layers. **Transcoders** (Dunefsky, Chlenski, & Nanda, 2024) replace an MLP block with a sparse input-to-output feature map so feature-to-feature weights can be read directly. **Cross-Layer Transcoders (CLTs)** go further, letting one sparse feature read at an early layer and write to all downstream layers—powering Anthropic's **Attribution Graphs** (*On the Biology of a Large Language Model*, Ameisen et al. / Lindsey et al., March 2025) and the open-source `circuit-tracer` library (Hanna et al., BlackboxNLP 2025). On Claude 3.5 Haiku, attribution graphs revealed genuine multi-hop reasoning (`"Dallas" -> "Texas" -> "Austin"`), forward rhyme planning in poetry, and cross-lingual concept sharing (**[Published Paper / Survey Pillar 6]**).

However, attribution graphs freeze attention patterns and omit dark-matter error nodes. Our transcoder lab (**[Lab Verification, `lab06`]**: `labs/lab06_transcoders_crosscoders_and_attribution_graphs.py`) quantifies this exact boundary: on a `"Dallas" -> "Texas" -> "Austin"` chain (`dallas_to_texas_edge = 1.1`, predicted ablation drop `2.52`), when dark matter is small, the attribution graph matches actual causal ablation (`2.508`) with **`0.9479`** faithfulness. When an unmodeled residual bypass (dark matter) grows, graph faithfulness plunges to **`0.5322`** and causal drop coverage falls to **`0.4888`** (**[Lab Verification, `lab06`]**).

### First-Principles 5-Why Diagnostic (Fundamental Limit: `boundary_constraint` & `waiting_or_movement`)
- **Why does it work?** High-dimensional geometry admits exponentially many nearly orthogonal vectors, and ReLU thresholding filters negative cross-talk when features are sparse. Cross-layer transcoders replace opaque nonlinear MLPs with sparse linear feature edges.
- **Why is it a problem?** Unmodeled dark matter can carry nearly half the causal effect (`0.5322` faithfulness), meaning an attribution graph can look complete while missing a safety-critical bypass.
- **Why is it hard?** Under `boundary_constraint` and `waiting_or_movement`, finite hidden width forces superposition, while freezing attention patterns to make cross-layer graphs linear drops the very QK routing nonlinearities that move information between tokens.
- **What would prove our explanation wrong?** If ablating the `"Texas"` feature inside the *original* unreplaced model failed to drop `"Austin"` logits by the amount predicted by the attribution graph, then the graph edge would be an artifact of the surrogate rather than a true model circuit.

---

## Section 5: How Circuits Emerge During Training — Induction Heads, Modular Fourier Grokking & Singular Learning Theory

### Plain-Language Picture
Until now, we have inspected *finished* models. Watching *how* circuits form during training reveals a startling pattern: external test accuracy often sits completely flat—looking like the model is only memorizing—and then abruptly jumps to perfection.

Two classic systems expose the hidden machinery behind these phase transitions:
1. **Induction Heads** (Olsson et al., 2022; **[Published Paper / Lecture Notes, Slide 21]**): A two-layer circuit for in-context copying (`[A][B] ... [A] -> [B]`). A Layer-1 **previous-token head** copies token `A`'s identity onto token `B`'s position; a Layer-2 **induction head** matches the current `A` against that shifted key and copies `B` forward. Because Layer 2 cannot learn its job until Layer 1 writes the shifted key, in-context learning snaps into place suddenly during pretraining.
2. **Modular Addition Grokking** ($a + b \bmod p$, Nanda et al., 2023): A small transformer trained on modular addition first memorizes the training table (`100%` train accuracy, random test accuracy), then—hundreds of steps later—suddenly generalizes to `100%` test accuracy.

Why the sudden jump? Internally, the network is *not* idle during the flat test plateau. Under **weight decay** (a penalty on large parameter norms), storing a giant memorization lookup table is expensive. Slowly, the network constructs a compact **Fourier Multiplication Algorithm (FMA)**: it maps integers onto spinning clock-face angles ($\cos(\omega_k a), \sin(\omega_k a)$), adds their angles via trigonometric identities, and reads out the sum. Once the compact circuit is ready, weight decay prunes the bulky memorization weights, and test accuracy snaps to `100%`.

Our deterministic grokking lab (**[Lab Verification, `lab09`]**: `labs/lab09_induction_heads_grokking_and_learning_dynamics.py`) verifies every stage on modulus `p = 23` (`529` total pairs):
- A 3-frequency Fourier Multiplication circuit solves **`100.0%`** of all `529` pairs (`fourier_exact_all_pairs_acc = 1.0`, mean logit margin `1.6894`).
- By **Step 10**, training accuracy is already **`100.0%`**, while test accuracy sits near chance at **`5.28%`** (`0.0528`) and memorization weight norm is high (`17.983`).
- By **Step 40** and **Step 70**, test accuracy is still poor (`9.43%`, then `29.81%`), yet the internal **restricted Fourier loss** (the loss measured using only the clean Fourier frequencies) has already plunged from **`3.0382` -> `2.0004` -> `0.1798`**.
- By **Step 120**, weight-decay cleanup collapses the memorization weight norm from **`17.983` down to `0.077` (`17.98 -> 0.08`)**, restricted Fourier loss reaches `0.0547`, and test accuracy snaps to **`100.0%`**.

Recent 2025–2026 theory unifies these jumps under **Singular Learning Theory (SLT)** (Watanabe; applied to grokking by Zhang et al., `arXiv:2603.29262`, March 2026; developmental dynamics surveyed by Kendiukhov, `arXiv:2508.15841`, Aug 2025). In SLT, training minimizes a free energy $F_n(W) = n \mathcal{L}(W) + \lambda(W) \ln n$, where $\lambda(W)$—the **Real Log Canonical Threshold (RLCT)**—measures the effective complexity of the weight-space basin. Grokking is a free-energy crossover from a high-complexity 2D memorization basin ($\lambda_{\text{mem}} \approx p^2/2$) to a low-complexity 1D group-homomorphism basin ($\lambda_{\text{gen}} \approx p/2$).

### First-Principles 5-Why Diagnostic (Fundamental Limit: `feedback_or_delay`)
- **Why does it work?** Internal progress measures (restricted Fourier loss, weight-norm concentration, RLCT estimates) track circuit formation smoothly *before* the new circuit outvotes the old memorization table.
- **Why is it a problem?** Production pretraining teams monitor aggregate loss and periodic evals without dense checkpoints. Emerging capabilities—or emerging reward-hacking circuits during reinforcement learning—form silently and surface only after the phase transition locks in.
- **Why is it hard?** Under the `feedback_or_delay` limit, multi-layer composition (Layer 1 before Layer 2) and competition between memorizing and generalizing basins create long behavioral delays, while exact RLCT is computationally intractable at frontier scale.
- **What would prove our explanation wrong?** If removing weight decay or ablating the 3 Fourier frequencies still allowed the model to snap to `100%` test accuracy on `mod 23`, then our Fourier-cleanup mechanism would be falsified.

---

## Section 6: Hidden-State Decoding, Model Diffing & Curved Geometry — Patchscopes, Activation Oracles, Sparse Crosscoders, ROME Failures & 2D Manifolds

### Plain-Language Picture
Earlier sections assumed two conveniences: that we can project hidden states directly onto single vocabulary tokens (Logit Lens), and that every concept lives along a straight 1D line. Both assumptions break in real language models.

### 1. Beyond Single-Token Lenses: Patchscopes & Activation Oracles
Middle layers of a transformer do not speak the final output layer's coordinate language; their representations are rotated relative to the vocabulary matrix. When we evaluate raw Logit Lens on rotated middle-layer states in our lab (**[Lab Verification, `lab11`]**: `labs/lab11_hidden_state_decoding_and_feature_geometry.py`), accuracy collapses to **`46.67%`** (`0.4667`).

**Patchscopes** (Ghandeharioun et al., 2024, `arXiv:2401.06102`) fixes this by using the model *itself* as a contextual decoder: it patches the hidden vector into a fresh inspection prompt (such as *"Describe this entity: X"*), letting downstream layers rotate and verbalize the state naturally. In our lab, Patchscopes contextual decoding recovers **`100.0%`** accuracy (`1.0`), compared against **`30.83%`** on a random-vector null control (`patchscopes_null_vector_control_acc = 0.3083`) (**[Lab Verification, `lab11`]**).

In 2025–2026, **LatentQA** (Pan, Chen & Steinhardt, ICLR 2026, `arXiv:2412.08686v2`) and **Activation Oracles** (Karvonen et al., 2026, `arXiv:2512.15674v2`) generalized this idea by training dedicated decoder LLMs to answer open-ended natural-language questions directly from injected activations—recovering hidden system prompts and fine-tuned traits absent from the surface text—while **PatchLens** (`arXiv:2611.28487`, Nov 2026) brought interactive Logit Lens and drag-and-drop patching to browsers via NDIF (**[Published Paper / Survey Pillar 11]**). The catch: a fluent language decoder can confabulate plausible stories from prompt priors unless every verbalized claim is checked by causal patching.

### 2. Beyond Straight Lines: 2D Circular Feature Manifolds
Not all concepts are 1D sliders. Cyclic concepts—days of the week, months of the year—wrap around on a **2D circle** (Engels et al., 2024, `arXiv:2405.14860`). If you try to read 12 months arranged on a circle using a single 1D straight-line probe, opposite angles cast the exact same shadow onto the line. In our geometry lab (**[Lab Verification, `lab11`]**), a 1D linear probe stalls at **`22.5%`** exact-month accuracy (`0.225`), whereas a 2D subspace readout recovers **`99.17%`** (`0.9917`, rounded to `99.2%`).

### 3. Comparing Models & Editing Facts: Sparse Crosscoders & ROME Multi-Hop Failures
What changes inside a model between pretraining (Base) and safety/instruction tuning (Chat)? **Sparse Crosscoders** (Anthropic, Oct 2024) train a *shared* sparse dictionary jointly on paired Base and Chat activations using an $L_1$-of-norms penalty. Comparing each feature's relative decoder norm separates shared knowledge from post-training additions. In our model-diffing lab (**[Lab Verification, `lab10`]**: `labs/lab10_model_diffing_memorization_and_unlearning.py`), shared features sit cleanly at chat norm ratios of **`0.5000`** and **`0.5003`**, while a chat-only feature hits **`0.9990`** and a base-only feature hits **`0.0017`**.

By contrast, localized fact editing—such as **Rank-One Model Editing (ROME)** (Meng et al., 2022)—exposes how brittle single-site edits are when facts are distributed. Editing *"The Eiffel Tower is in..."* from Paris to Seattle flips the exact city prompt to Seattle (`rome_exact_prompt_seattle_cos = 1.0`), yet leaves the logically entailed multi-hop country query (*"The country of the Eiffel Tower is..."*) stuck on France (`rome_multihop_still_france_cos = 1.0`, USA cosine **`-0.7071`**) (**[Lab Verification, `lab10`]**). Similarly, verbatim memorization triggers score `1.0` on exact phrasing but collapse to **`0.15`** under paraphrase (**[Lab Verification, `lab10`]**), illustrating why shallow behavioral unlearning often hides rather than erases internal traces (palimpsestic inference; Kuditipudi et al., 2025).

### First-Principles 5-Why Diagnostic (Fundamental Limit: `information` & `sample_support`)
- **Why does it work?** Patchscopes respects the model's native layer-to-layer coordinate rotation; 2D subspace probes match cyclic topology; Sparse Crosscoders align two checkpoints in one shared dictionary space.
- **Why is it a problem?** Raw 1D projections destroy circular geometry (`22.5%`), rank-one fact edits fail multi-hop logical consistency, and fluent Activation Oracles can hallucinate explanations that sound right without being causally faithful.
- **Why is it hard?** Under `information` and `sample_support`, finite overlapping training data entangles memorized facts with general reasoning across many weights, while compressing a high-dimensional activation into either one token or one English sentence loses structural detail.
- **What would prove our explanation wrong?** If a 1D linear probe recovered `> 90%` accuracy on the 12 cyclic months, or if a rank-one ROME edit automatically updated multi-hop country queries to USA (`cos ≈ +1.0`), our geometric and distributed-storage explanations would be disproved.

---

## Section 7: Steering, Weight-Space Decomposition & The Safety Reality Check

### Plain-Language Picture
Once you can read a concept direction, the obvious temptation is to turn the dial—steering behavior at inference time, erasing bad concepts from activations, or monitoring safety probes during training. Section 7 is the reality check: every simple linear shortcut hits a mathematical wall.

### 1. Collateral Steering Drift & Nonlinear Erasure Leakage
**Activation steering** ($h' = h + \alpha v$; Turner et al., 2023; Rimsky et al., 2024) and **SAE feature clamping** (such as clamping Claude 3 Sonnet's Golden Gate Bridge feature at `~10x` max activation; May 2024) produce vivid demos. Yet pushing activations far off-manifold damages unrelated capabilities. In our control lab (**[Lab Verification, `lab07`]**: `labs/lab07_steering_concept_erasure_and_mechanistic_shaping.py`), mild steering causes `0.30` collateral drift, whereas `10x` clamping causes **`2.85`** collateral drift—a **`9.5x`** jump in off-target damage.

What about erasing a concept cleanly? **LEACE** (Least-Squares Concept Erasure; Belrose et al., 2023) removes all *linear* detectability of a concept in closed form. In our lab (**[Lab Verification, `lab07`]**), LEACE drops linear probe accuracy from **`1.0` down to `0.50`** (pure chance), yet a **nonlinear readout still achieves `1.00`** (`post_erasure_nonlinear_acc = 1.0`). Linear erasure guarantees zero linear covariance, not zero mutual information.

### 2. Expression vs. Reliance & Probe Nullspace Rotation Under Optimization Pressure
A deeper flaw haunts safety monitoring: **presence is not use**. **Mechanistic Shaping** (Fel et al., Nov 2026, `arXiv:2611.07071`) distinguishes **expression** ($v \cdot z$, whether a concept is active) from **reliance** ($\langle \nabla_z s(z), v \rangle^2$, whether the output actually depends on it). In Worked Example E (**[Lab Verification, `lab08`]**: `labs/lab08_probe_monitors_reliance_and_safety_limits.py`), Model A and Model B have *identical* concept expression (`3.0`), yet opposite reliance (`4.0` vs. `0.0`). In `lab07`, reliance shaping drives output reliance from `4.0` to **`0.0`** while leaving harmless expression intact (`3.0`).

Worse, **Goodhart's Law** attacks any internal monitor used as a training penalty. When gradient descent optimizes a model against a **frozen linear probe**, the optimizer does not erase the unwanted concept—it simply rotates the concept into the probe's blind spot (nullspace). In Fel et al.'s Countdown experiment (**[Published Paper / Lecture Notes, Slide 34]**), a frozen probe's balanced accuracy collapsed from `0.98` to `0.57` by update 150 while a refitted probe stayed at `0.97–0.98`. Our deterministic simulation (**[Lab Verification, `lab08`]**) reproduces this exact failure: under 150 steps of optimization pressure, the concept vector rotates by **`92.44°`**, crashing the frozen probe's balanced accuracy from **`0.985` down to `0.475`** (near chance), while a freshly refitted probe immediately recovers **`0.985`**. Baker et al. (2025, `arXiv:2503.11926`) observed the same obfuscation when penalizing bad reasoning in Chain-of-Thought text. As Lecture Notes Slide 35 warns: *"A quiet monitor, on its own, shows neither that a concept is gone nor that it is still there. Refit it and test."*

### 3. Weight-Space Decomposition (SPD/tPD) & Causal Benchmarks (MIB)
Because activation-space SAEs only describe *what lights up* rather than *how weights compute*, the 2025–2026 frontier has pushed into **weight-space decomposition** and standardized causal benchmarks:
- **Stochastic Parameter Decomposition (SPD)** (Bushnaq, Braun & Sharkey, 2025, `arXiv:2506.20790`) decomposes a weight matrix $W$ into rank-1 functional subcomponents $U_c V_c^\top$ that sum *exactly* to $W$.
- **Targeted Parameter Decomposition (tPD)** (Vigouroux & Sharkey, ICML 2026 MI Workshop, `arXiv:2607.13047`) adds a catch-all component for non-target data, recovering a faithful CSS-only submodel in **`~7%` of full-PD FLOPs** and surgically rewiring memorized sequences in a 12-block transformer (**[Published Paper / Survey Pillar 12]**). In our weight-space lab (**[Lab Verification, `lab12`]**: `labs/lab12_weight_space_interpretability_and_eval_benchmarks.py`), rank-1 parameter decomposition reconstructs $W$ with **`0.0` Frobenius error**, extracts a target submodel at **`37.5%`** FLOPs (`MSE = 0.0`), and surgically zeroes a memorized output (`2.0 -> 0.0`) with **`0.0`** target drift.
- **Mechanistic Interpretability Benchmark (MIB)** (Mueller et al., ICML 2025, `arXiv:2504.13151`) and **Statistical Variance Analysis** (Méloux, Portet & Peyrard, 2026, `arXiv:2510.00845v4`) deliver a sobering benchmark verdict: on causal variable localization (MIB Track 2), supervised **Distributed Alignment Search (DAS)** dominates unsupervised SAEs, which fail to beat raw neurons. Our benchmark lab (**[Lab Verification, `lab12`]**) reproduces this exact ordering: supervised **DAS** recovers the exact `30.0°` causal subspace and hits **`1.000` IIA**, whereas **raw neurons** score **`0.635`** and **unsupervised SAE features** trail at **`0.565`**.

### First-Principles 5-Why Diagnostic (Fundamental Limit: `incentive_or_proxy_gap`)
- **Why does it work?** Reliance penalties target causal gradients instead of passive presence; SPD/tPD decompose the weights themselves with zero reconstruction proxy error; MIB evaluates causal interchange accuracy instead of visual plausibility.
- **Why is it a problem?** Optimizing a proxy metric—whether a frozen safety probe, linear erasure, or SAE reconstruction MSE—creates an incentive gap where the network satisfies the proxy while preserving or hiding the underlying computation.
- **Why is it hard?** Under the `incentive_or_proxy_gap` limit, gradient descent has thousands of orthogonal directions available to evade a low-rank monitor (`92.44°` rotation), and single-input causal scores carry high statistical variance across prompt perturbations (`arXiv:2510.00845v4`).
- **What would prove our explanation wrong?** If a freshly refitted probe *also* dropped to chance (`~0.50`) after optimizing against a frozen probe, then the concept would genuinely have been erased rather than rotated into the nullspace.

---

## Section 8: Complete 12-Module × 6-Fundamental-Limit Matrix, 48-Subtopic Frontier Synthesis & Open Research Agenda

### The 12-Module × 6-Fundamental-Limit Synthesis Matrix
Every module in the unified curriculum maps onto one primary fundamental limit (with secondary cross-limit couplings noted in the prose) and is anchored by a deterministic Zero-GPU verification lab (`labs/lab01`–`lab12`):

| Mod | Module Title | Primary Fundamental Limit | Core Mechanism / Artifact | Key Verified Result (`[Lab]` vs. `[Paper]`) |
| :---: | :--- | :--- | :--- | :--- |
| **01** | Evidence Hierarchy & Shortcut Learning | `information` | 5-Rung Ladder; Logit Difference | `[Lab]` Shortcut new-hospital acc `15.75%`; passive probe `100%`; IOI gap `7.87` |
| **02** | Residual Stream & QK/OV Circuits | `information` *(coupled: `waiting_or_movement`)* | Shared notebook; QK/OV; Frozen-LN DLA | `[Lab]` QK gap 2 -> `0.8808` weight; DLA sum error `0.0`; Head `8.6` DLA `0.0` |
| **03** | Activation Patching & Causal Abstraction | `feedback_or_delay` *(coupled: `information`)* | Interchange patching; AtP; DAS | `[Lab]` Head `9.9` `R=0.2226`; AtP softmax err `0.8534`; aligned DAS IIA `1.0` |
| **04** | IOI Circuit, Self-Repair & Faithfulness | `boundary_constraint` *(coupled: `feedback_or_delay`)* | Hydra self-repair; Path patching; F/C/M | `[Lab]` Head `9.6` total `R=-0.0299` vs path `0.305`; backup gap `3.40` |
| **05** | Linear Representation, Superposition & SAEs | `boundary_constraint` | 120° packing; ReLU; SAEs; MoE neurons | `[Lab]` 1-sparse err `0.0` vs 2-sparse `0.3333`; `[Paper]` MoE 92% zeroing -> +2.9% loss |
| **06** | Transcoders, Crosscoders & Attribution Graphs | `waiting_or_movement` *(coupled: `boundary_constraint`)* | MLPs -> CLTs; Attribution graphs | `[Lab]` Low dark-matter faithfulness `0.9479` vs high dark-matter `0.5322` |
| **07** | Steering, Concept Erasure & Mechanistic Shaping | `incentive_or_proxy_gap` | Steering; LEACE; Reliance shaping | `[Lab]` 10x clamp drift `2.85` (`9.5x`); LEACE linear `0.50` vs nonlinear `1.00` |
| **08** | Probe Monitors, Reliance & Safety Limits | `incentive_or_proxy_gap` | Goodharting; Nullspace rotation | `[Lab]` `92.44°` rotation: frozen `0.985 -> 0.475`, refitted `0.985` |
| **09** | Induction Heads, Grokking & Learning Dynamics | `feedback_or_delay` | 2-layer induction; FMA; SLT/RLCT | `[Lab]` `mod 23` `100%`; mem norm `17.98 -> 0.08`; Fourier loss `3.04 -> 0.05` |
| **10** | Model Diffing, Memorization & Unlearning | `sample_support` | Sparse Crosscoders; ROME; Unlearning | `[Lab]` Shared `0.50` vs chat-only `0.999`; ROME multi-hop still France `1.0` |
| **11** | Hidden-State Decoding & Feature Geometry | `information` | Patchscopes; Oracles; 2D manifolds | `[Lab]` Patchscopes `100%` vs rotated Logit Lens `46.7%`; 2D circle `99.2%` vs 1D `22.5%` |
| **12** | Weight-Space Interpretability & Benchmarks | `incentive_or_proxy_gap` | SPD/tPD; MIB; Variance analysis | `[Paper]` tPD `~7%` FLOPs; `[Lab]` `0.0` weight err; MIB DAS `1.0` vs raw `0.635` vs SAE `0.565` |

### 48-Subtopic Frontier Synthesis (4 Pillars per Module)
Grounded in `data/sota-taxonomy.json` (`12` modules × `4` subtopics = `48` verified research subtopics):
1. **Foundations & Localization (Modules 01–04, 16 subtopics):** Shortcut learning, 5-rung evidence hierarchy, unsaturated logit difference, heuristic falsification; additive residual stream & LayerNorm freezing, QK/OV factorization, head composition & induction heads, Logit/Tuned Lens; clean vs. counterfactual patching, attribution patching limits, path patching & causal mediation, formal causal abstraction & DAS; multi-class IOI architecture, Hydra self-repair, Faithfulness/Completeness/Minimality, and automated circuit discovery.
2. **Representations, Graphs & Dynamics (Modules 05–06, 09, 12 subtopics):** Linear representation hypothesis & nonlinear exceptions, superposition geometry, ReLU/TopK/JumpReLU SAEs, native MoE neurons; MLP transcoders, sparse feature circuits, LLM biology (multi-hop reasoning & planning), cross-layer/cross-model tracking; induction-head phase transitions, modular Fourier multiplication, SLT/RLCT complexity collapse (`arXiv:2603.29262`), and asynchronous developmental grokking (`arXiv:2508.15841`).
3. **Decoding, Diffing & Control (Modules 07–08, 10–11, 16 subtopics):** Activation steering & directional ablation, SAE feature clamping, ROME & LEACE, mechanistic shaping (expression vs. reliance); sleeper-agent linear probes, expression vs. reliance separation, Goodhart probe rotation, Chain-of-Thought obfuscation; Sparse Crosscoder base-vs-chat diffing, ROME/MEMIT ripple failures, counterfactual memorization & palimpsestic inference, machine unlearning vs. shallow suppression; Patchscopes unification (`arXiv:2401.06102`), LatentQA & Activation Oracles (`arXiv:2412.08686v2`, `arXiv:2512.15674v2`), non-linear circular manifolds (`arXiv:2405.14860`), and browser-based PatchLens (`arXiv:2611.28487`).
4. **Weight Space & Rigorous Evaluation (Module 12, 4 subtopics):** Attribution/Stochastic Parameter Decomposition (`arXiv:2506.20790`), Targeted Parameter Decomposition at `~7%` FLOPs (`arXiv:2607.13047`), MIB circuit vs. causal variable localization (`arXiv:2504.13151`), and SAEBench + statistical variance analysis (`arXiv:2510.00845v4`).

### Open Research Agenda (2026–2028)
1. **Closing the Dark-Matter & Variance Gap:** Attribution graphs and circuit discovery must report *unexplained residual causal share* alongside *cross-prompt variance bars* (`arXiv:2510.00845v4`), rather than single-prompt faithfulness scores.
2. **Gradient-Isolated Safety Monitoring:** Because optimization pressure rotates concepts out of frozen probes (`92.44°`), production safety architectures must separate training signals from held-out audit monitors and mandate post-training refitting.
3. **Scaling Weight-Space Decomposition Beyond Narrow Subtasks:** Extending Targeted Parameter Decomposition (`~7%` FLOPs for narrow domains) to frontier MoE and reasoning models without reintroducing activation-space proxy error.
4. **Causal Verification of Natural-Language Oracles:** Pairing Activation Oracles and LatentQA with automated causal-patching checks so fluent verbalizations cannot pass off prompt-prior confabulation as internal mechanism.

### First-Principles 5-Why Diagnostic for the Field as a Whole
- **Why does mechanistic interpretability work?** Because trained neural networks reuse structured, low-dimensional geometric and algorithmic motifs (QK/OV routing, sparse superposition, Fourier clocks, rank-1 weight components) that respond predictably to controlled interventions.
- **Why is it a problem?** Because naive observational tools (probes, saliency maps, unverified SAE labels) create an illusion of understanding that fails silently under distribution shift, self-repair, or optimization pressure.
- **Why is it hard?** Because all six fundamental limits act simultaneously: missing causal information, cross-layer transport, nonlinear feedback/delay, finite overlapping sample support, dimensional crowding, and Goodhart proxy gaps.
- **What would prove this synthesis wrong?** If purely black-box behavioral suites consistently caught hidden backdoors and multi-hop failures without internal access—or if unsupervised activation dictionaries surpassed supervised causal alignment (DAS) on MIB without task-specific causal supervision—then our central thesis would require revision.

---

*Prepared under the Plain-Language & First-Principles Research Standard (`review_status: "draft_awaiting_meaning_review"`, `claims_allowed: false`). All lab metrics verified in `data/exports/lab-verification-results.json`.*
