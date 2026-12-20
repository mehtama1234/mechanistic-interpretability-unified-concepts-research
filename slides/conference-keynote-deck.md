# Opening the Black Box of Transformers — 18-Slide Conference Keynote Deck

> **Epistemic Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · Zero-GPU deterministic verification (`data/exports/lab-verification-results.json`) + 60 SHA-256 pinned paper anchors (`data/sota-taxonomy.json`).
> **Companion Web Deck:** [site/deck.html](../site/deck.html) · [Course Portal](../site/index.html) · [Whitepaper](../site/whitepaper.html) · [Active Learning](../site/learn.html)

---

## Slide 01 — Opening the Black Box of Transformers (Dark Hero)

**Type:** Dark Title Slide (`#3a2e26` espresso)
**Subtitle:** A First-Principles Map from Black-Box Outputs to Weight-Space Reality

- **12 Core Modules** spanning shortcut audits to weight-space decomposition
- **48 SOTA Subtopics** mapped to 6 fundamental physical and information limits
- **12 Zero-GPU Python Labs** reproducing every key mechanism deterministically
- **60 SHA-256 Pinned Papers** grounding every empirical claim in local sources

**Speaker Notes:**
Welcome. Today we trace the full arc of mechanistic interpretability—not as a grab-bag of heuristics, but as a disciplined science of causal verification. Every number in this deck comes either from a pinned primary paper or from our 12 deterministic Zero-GPU verification labs. We will move from a simple question—why right answers come from wrong reasons—all the way to 2026 weight-space decomposition and formal benchmarks.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 02 — The End-to-End Map: From Behavior to Weight-Space Reality

**Visual:** `![End-to-End 2.5D Big Picture Map](../site/assets/mech_interp_big_picture_25d.png)`

**5-Stage Architectural Spine:**
1. **Evidence & Shared Notebook (M1–M2):** Separate real rules from shortcuts; read the additive residual stream.
2. **Causal Circuits (M3–M4):** Patch activations and paths; catch self-repair and test circuit completeness.
3. **Sparse Features & Graphs (M5–M6):** Unpack superposed concepts with Sparse Autoencoders (SAEs) and Transcoders.
4. **Control & Safety Limits (M7–M8):** Steer and shape reliance while guarding against probe rotation.
5. **Dynamics, Decoding & Weights (M9–M12):** Track grokking, diff models, decode manifolds, and split weights.

**Speaker Notes:**
Think of mechanistic interpretability as five connected bridges. We start at the outside—observing behavior and reading the transformer's shared residual stream. Next, we intervene causally to isolate circuits and catch backup heads. Because dense layers pack many ideas into few dimensions, stage three unpacks superposition into sparse features and multi-step graphs. Stage four tests whether we can safely steer or monitor those features under training pressure. Finally, stage five examines how circuits form over time, how to decode non-linear geometry, and how to decompose weights directly.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 03 — Module 1: Why Right Answers Come From Wrong Reasons

**Visual:** 5-Rung Evidence Ladder (`Behavior` → `Input Attribution` → `Probing` → `Features` → `Causal Mechanism`) + Shortcut Failure Chart

- Shortcut model hits **94.8%** in-distribution accuracy but collapses to **15.8%** at a new hospital
- Passive linear probe reads lung features at **100%** accuracy yet misses the shortcut completely
- Causal edit flips predictions **0.0%** on lung changes versus **100%** on hospital-tag edits
- Logit Difference (LD = correct − foil) stays linear; probabilities saturate (**0.3808** vs **0.0058** shift)

**Speaker Notes:**
High test accuracy proves a model got the right answer, not that it used the right rule. In Lab 01, a shortcut model scores 94.8% on its home hospital by reading a corner tag, then crashes to 15.8% at a new hospital. Worse, a passive probe finds lung features at 100% accuracy inside that same shortcut model! Only a causal edit—changing the lung versus changing the tag—exposes which cue actually drove the prediction. And to measure causal shifts cleanly, we use Logit Difference instead of raw probabilities, which flatten out near 0 and 1.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 04 — Module 2: The Shared Notebook: Residual Stream & QK/OV Circuits

**Visual:** 2.5D Isometric Residual-Stream Conveyor (`x^(0)` → Attention QK/OV + MLP → `x^(L)` → Unembed)

- Every layer reads from and writes additively into one shared residual-stream workspace
- Attention splits cleanly into **QK** (where to look) and **OV** (what to copy)
- A 2-point QK gap routes **0.8808** (`88.1%`) attention to Mary vs **0.1192** to John
- Frozen LayerNorm Direct Logit Attribution (DLA) sums to final logits with **0.0** error
- Uncalibrated Logit Lens inflates Layer 9 (**2.688** vs **0.423**) because intermediate norm is **0.474×**

**Speaker Notes:**
Picture the transformer's residual stream as a shared notebook passing down a line of specialists. Each attention head factors into two independent matrices: the Query-Key (QK) circuit decides which past word to read, and the Output-Value (OV) circuit decides what information to write back. Freezing the final LayerNorm scale makes Direct Logit Attribution add up with zero error. However, DLA only credits direct writes to the output—giving zero credit to indirect helper heads like Head 8.6—and raw Logit Lens distorts intermediate layers whose vector norms are still small.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 05 — Module 3: Testing Cause, Not Story: Activation Patching & Causal Abstraction

**Visual:** Clean / Corrupted / Patched Interchange Diagram + CS 221M Carry Swap (`17 + 25 → 32`)

- Counterfactual activation patching swaps internal states between paired prompts while staying on-distribution
- Exact patching on Indirect Object Identification (IOI) recovers **R = 0.2226** for Head **9.9**
- Position matters: S2→END transfer hits **R = 1.0**, while patching Head 0.1 at END gives **0.0**
- First-order Attribution Patching (AtP) underestimates sharp softmax transitions (**0.8534** error)
- Swapping carry=0 into `17 + 25` yields **32**; aligned subspace hits **1.0** vs **0.333** misaligned

**Speaker Notes:**
Zeroing out a neuron pushes a network off its natural manifold. Counterfactual activation patching avoids that trap by transplanting activations from a paired prompt. On IOI, patching confirms Head 9.9's exact causal role (R = 0.2226) and traces information moving from the repeated name (S2) to the final token (END). Linear gradient approximations like Attribution Patching are fast, but can fail badly across sharp softmax jumps. Formal Causal Abstraction generalizes this to symbolic variables—like swapping a single carry bit in `17 + 25` to produce `32`.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 06 — Module 4: When Backup Heads Hide the Culprit: IOI Self-Repair & Faithfulness

**Visual:** Bar Chart — Head `9.6` Direct Swing (`+2.40`) vs Total Patch (`-0.03`) vs Path Patch (`+0.305`)

- Head **9.6** writes **+2.40** direct logits, yet total patching yields **R = -0.03** via self-repair
- Downstream backup heads and LayerNorm actively compensate when an upstream head is knocked out
- Path patching freezes downstream compensators, exposing Head 9.6's true effect (**R = +0.305**)
- Omitting backup Head B still passes Faithfulness (**1.0**) but fails Completeness (**3.40** gap)
- Removing the repetition cue cuts IOI margin by **65.6%**, falsifying overclaimed general rules

**Speaker Notes:**
Leave-one-out ablation has a dangerous blind spot called self-repair. In Lab 04, Head 9.6 pushes the right answer by +2.40 logits, yet knocking it out produces a slightly negative total effect (-0.03) because downstream heads compensate. Path patching freezes those compensators to reveal the true +0.305 effect. That is why a valid circuit needs three tests: Faithfulness (the circuit alone works), Completeness (knocking out pieces hurts the circuit and full model equally, catching omitted backups), and Minimality (no dead parts).

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 07 — Module 5: Packing More Ideas Than Dimensions: 120° Superposition & SAEs

**Visual:** 3-Vectors-in-2D (`120°`) Superposition Geometry + ReLU Cross-Talk Filtering

- Models track far more concepts than residual dimensions by packing sparse features at obtuse angles
- Three vectors at **120°** in 2D create **-0.5** cross-talk, which ReLU clips to **0.0** error
- Collision appears immediately when two features fire together (**0.333** mean readout error)
- Sparse Autoencoders (SAEs) recover **1.0** support yet leave "dark matter" residual (**0.51%–2.16%**)
- Routed Mixture-of-Experts (MoE) neurons are naturally sparse: zeroing **92%** adds only **2.9%** loss

**Speaker Notes:**
Why does a single neuron fire on cat faces and car fronts? Because a transformer has far more concepts than dimensions. When concepts rarely appear at the same time, the model can pack three directions at 120 degrees inside a 2D plane. The negative -0.5 overlap gets wiped to zero by the ReLU threshold when one feature fires—though two active features collide immediately. Sparse Autoencoders unpack this superposition into cleaner features, achieving 1.0 support recovery in Lab 05, but always leave an unexplained "dark matter" residual.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 08 — Module 6: Tracing Multi-Step Thoughts: Transcoders, Crosscoders & Attribution Graphs

**Visual:** Two-Hop Attribution Graph (`Dallas → Texas → Austin`) + Faithfulness Under Dark Matter (`0.948` vs `0.532`)

- Single-layer SAEs read static snapshots; they cannot trace computation across nonlinear MLP blocks
- Transcoders map MLP inputs directly to outputs through sparse linear feature-to-feature weights
- Two-hop graph traces `Dallas → Texas` (**+1.10**) → `Austin` (**2.52** predicted vs **2.508** actual drop)
- Graph faithfulness stays high (**0.948**) when dark-matter error nodes remain small
- When unmodeled residual bypass grows, graph faithfulness collapses to **0.532** (**0.489** causal drop)

**Speaker Notes:**
If an SAE is an X-ray of a single slice, a Transcoder is a wiring diagram across the nonlinear MLP block. By freezing attention patterns and LayerNorm scales on a prompt, Anthropic's attribution graphs compute exact linear edges between sparse features—such as `Dallas` activating an internal `Texas` feature that drives `Austin`. In Lab 06, the graph matches causal ablation almost perfectly (0.948 faithfulness) when replacement error is small, but loses nearly half its explanatory power (0.532) whenever unmodeled "dark matter" bypasses the sparse dictionary.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 09 — Module 7: Steering, Clamping & Mechanistic Shaping

**Visual:** Collateral Drift Chart (`0.30` Mild Steering vs `2.85` 10× Clamping) + LEACE Linear (`50%`) vs Nonlinear (`100%`) Leakage

- Adding a steering direction shifts behavior at inference time without retraining model weights
- Strong **10×** feature clamping causes **2.85** collateral drift—**9.5×** worse than mild steering (**0.30**)
- Linear Concept Erasure (LEACE) drops linear probes to chance (**50%**) while nonlinear readout stays **100%**
- Mechanistic shaping trains on internal penalties (`L_task + λ L_mech`) instead of outputs alone
- Reliance shaping cuts output dependence (**4.0 → 0.0**) while preserving concept expression (**3.0**)

**Speaker Notes:**
Can we move from reading circuits to controlling them? Inference-time steering and feature clamping (like Golden Gate Claude) work, but Lab 07 shows a steep trade-off: 10x clamping creates 9.5x more off-target drift than mild steering. Linear concept erasure (LEACE) provably blinds every linear classifier (50% accuracy), yet a nonlinear MLP readout still extracts the concept at 100%. Training-time mechanistic shaping offers a cleaner lever: penalizing reliance removes a shortcut's effect on the output (4.0 down to 0.0) without blinding the model to the concept itself.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 10 — Module 8: The Safety Trap: Reliance vs Expression & Probe Nullspace Rotation

**Visual:** 2D Vector Rotation Diagram (`92.44°` Rotation Into Frozen Probe Nullspace) + Accuracy Recovery

- Equal concept expression (**3.0**) hides opposite causal reality: Model A relies (**4.0**), Model B ignores (**0.0**)
- Putting a frozen probe inside the training loss triggers Goodhart's law via representation rotation
- Over 150 steps, a **92.44°** rotation collapses frozen probe accuracy from **98.5%** to **47.5%**
- A freshly refitted probe immediately recovers **98.5%**—proving the hidden concept never left
- Rule: A quiet frozen monitor or clean Chain-of-Thought never guarantees a behavior is gone

**Speaker Notes:**
This is the sharpest safety lesson in the entire curriculum. First, expressing a concept is not the same as relying on it. Second, if you put a frozen linear monitor inside your training loss, gradient descent takes the path of least resistance: it rotates the concept 92.44 degrees into the probe's blind spot. In Lab 08, the frozen probe drops from 98.5% to 47.5%—looking completely safe—while a freshly refitted probe immediately reads 98.5%. Always separate monitoring from optimization pressure, and always refit monitors before trusting a quiet readout.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 11 — Module 9: How Circuits Form: Induction Heads, Fourier Grokking & SLT

**Visual:** Grokking Phase-Change Curve (`test_acc: 5.3% → 100%`, `restricted_loss: 3.04 → 0.05`, `mem_norm: 17.98 → 0.08`)

- Capabilities emerge via sharp phase transitions—like two-layer induction heads and delayed grokking
- A 3-frequency Fourier circuit solves **100%** of all **529** modular-addition pairs (`mod 23`, margin **1.689**)
- Train accuracy hits **100%** by step 10 while test accuracy stalls at **5.3%** through step 40 (**9.4%**)
- Hidden progress measures expose steady circuit growth: restricted Fourier loss drops **3.04 → 0.18**
- Weight decay cleans up memorization norm (**17.98 → 0.08**), snapping test accuracy to **100%**
- Singular Learning Theory (SLT) explains grokking as RLCT complexity collapse (`p²/2 → p/2`)

**Speaker Notes:**
If you only watch test accuracy during grokking, nothing appears to happen for thousands of steps—and then accuracy jumps vertically to 100%. Mechanistic progress measures reveal what is hidden underneath. In Lab 09, train accuracy hits 100% by step 10 while test accuracy sits at 5.3%. Yet the internal Fourier circuit's restricted loss is already falling steadily from 3.04 to 0.18. Once weight decay erases the bulky memorization weights (norm 17.98 down to 0.08), the compact generalizing circuit takes over. Singular Learning Theory formalizes this as an effective dimensionality collapse.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 12 — Module 10: Model Diffing, Memorization & Why Fact Edits Ripple

**Visual:** Crosscoder Base/Chat/Shared Norm Ratio Chart (`0.50` / `0.999` / `0.002`) + ROME Multi-Hop Mismatch

- Sparse Crosscoders jointly encode base and chat models to separate shared vs post-trained features
- Decoder norm ratios cleanly split shared (**0.50**), chat-only (**0.999**), and base-only (**0.002**) latents
- Rank-One Model Editing (ROME) flips the exact prompt to Seattle (**cos = 1.0**)
- Multi-hop inference fails to update: the country query stays stuck on France (**cos = 1.0**, USA **-0.71**)
- Verbatim memorization drops from **1.00** to **0.15** under paraphrase; shallow unlearning masks rather than erases

**Speaker Notes:**
Post-training changes models, but behavioral tests cannot tell whether alignment built new circuits or merely added a shallow refusal wrapper. Sparse Crosscoders diff base and chat checkpoints directly, separating shared features (0.50 ratio) from chat-only (0.999) and base-only (0.002) latents. Similarly, localized fact edits like ROME work on the exact edited prompt (cosine 1.0 to Seattle) while leaving multi-hop facts stuck on France (cosine 1.0). Because knowledge is distributed and superposed, shallow unlearning and single-site edits frequently leave stale copies intact.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 13 — Module 11: Letting the Model Speak: Patchscopes, Oracles & Circular Manifolds

**Visual:** 12-Month Circular Manifold (`2D: 99.2%` vs `1D: 22.5%`) + Patchscopes (`100%`) vs Rotated Logit Lens (`46.7%`)

- Raw Logit Lens breaks on rotated middle layers (**46.7%** accuracy) and outputs single tokens only
- Patchscopes patches hidden states into an inspection prompt, recovering **100%** (null control **30.8%**)
- Activation Oracles and LatentQA answer open-ended questions about hidden personas, yet risk confabulation
- Not every concept is a 1D line: months and days form irreducible **2D circular manifolds**
- A 1D linear probe stalls at **22.5%** on circular months; a 2D subspace readout hits **99.2%**

**Speaker Notes:**
Instead of forcing every hidden state through the final vocabulary matrix, Patchscopes transplants a middle-layer vector into a natural-language inspection prompt and lets the model decode itself—lifting rotated mid-layer accuracy from 46.7% to 100% in Lab 11. At the same time, feature geometry is richer than 1D lines. Periodic concepts like months of the year live on 2D circles. Projecting a circle onto a single line collapses opposite months onto the same shadow (22.5% accuracy), whereas a 2D subspace recovers 99.2%.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 14 — Module 12: Weight-Space Decomposition (SPD/tPD) & The MIB Reality Check

**Visual:** MIB Track 2 Bar Chart (`DAS 1.000` vs `Raw Neurons 0.635` vs `SAE 0.565`) + tPD Weight Decomposition Summary

- SAEs decompose activations (what is stored), not weights (the computational mechanisms transforming them)
- Stochastic Parameter Decomposition (SPD) splits weight matrices into exact rank-1 subcomponents (**0.0** error)
- Targeted Parameter Decomposition (tPD) isolates target submodels at **~7%** full-PD FLOPs (Vigouroux & Sharkey 2026)
- Surgical weight ablation zeroes memorized output (**2.0 → 0.0**) with **0.0** drift on target tasks
- On MIB Track 2, supervised DAS hits **1.000**, while unsupervised SAEs (**0.565**) trail raw neurons (**0.635**)

**Speaker Notes:**
Module 12 brings us to the 2025–2026 frontier and a sobering benchmark reality check. On the Mechanistic Interpretability Benchmark (MIB) Track 2, supervised Distributed Alignment Search (DAS) recovers the true causal subspace at 1.000 IIA, while unsupervised SAE features (0.565) fail to beat raw neurons (0.635). Meanwhile, weight-space interpretability (APD, SPD, and targeted tPD) bypasses activation-space ambiguity by decomposing weight matrices directly into sparse rank-1 mechanisms—reaching ~7% of full-PD compute on targeted submodels and enabling zero-drift surgical ablation in Lab 12.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 15 — The Four 2025–2026 Frontier Islands

**Visual:** `![Four 2025–2026 SOTA Frontier Islands](../site/assets/mech_interp_sota_frontier_25d.png)`

- **Island 1 — Developmental Dynamics:** Induction phase shifts, Fourier grokking, SLT RLCT collapse, checkpoint forecasting.
- **Island 2 — Model Diffing & Unlearning:** Base-vs-chat crosscoders, ROME ripple limits, palimpsestic memorization, relearning audits.
- **Island 3 — Hidden-State Decoding & Geometry:** Patchscopes, Activation Oracles, circular manifolds, browser-based PatchLens.
- **Island 4 — Weight Space & Rigorous Eval:** APD/SPD/tPD parameter decomposition, MIB Track 1/2, SAEBench, statistical variance bounds.

**Speaker Notes:**
Across our 48-subtopic taxonomy, the 2025–2026 frontier clusters into four active islands. First, developmental interpretability tracks how circuits crystallize during training rather than waiting for the final checkpoint. Second, model diffing and white-box unlearning audit what post-training actually changed. Third, verbalizer decoding and non-linear geometry move beyond single-token lenses and 1D lines. Fourth, weight-space decomposition and variance-aware benchmarks hold the entire field to strict empirical standards.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 16 — The 6 Fundamental Limits Governing All 48 SOTA Subtopics

**Visual:** Structured 6-Limit Grid Mapping Every Failure Mode to Its Root Limit

1. **Information (M1, M3, M11):** Passive probes and 1D projections discard causal direction and circular geometry.
2. **Waiting or Movement (M2, M6):** Signals must travel via QK/OV routing; unmodeled bypass breaks attribution graphs.
3. **Feedback or Delay (M4, M9):** Self-repair masks ablations; grokking hides internal circuit growth behind flat accuracy.
4. **Sample Support (M10):** Rare exact triggers breed brittle memorization and unpropagated local fact edits.
5. **Boundary Constraint (M5, M6):** Finite residual dimensions force superposition, collision error, and SAE dark matter.
6. **Incentive or Proxy Gap (M7, M8, M12):** Optimizing frozen probes triggers rotation, CoT obfuscation, and benchmark gaming.

**Speaker Notes:**
Why do seemingly unrelated interpretability methods keep hitting the same walls? Because all 48 subtopics bottom out in six fundamental limits. Information limits explain why correlation cannot prove cause. Movement limits govern attention routing. Feedback and delay explain both self-repair and delayed grokking. Sample support separates memorization from generalization. Boundary constraints force superposition in finite dimensions. And incentive or proxy gaps guarantee that any frozen monitor placed inside a training loop will eventually be gamed.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 17 — Reproducible Verification Stack: Hands-On Labs & Tooling

**Visual:** 3-Column Reproducible Stack Architecture

- **12 Deterministic Zero-GPU Labs:** Self-contained Python scripts (`labs/lab01`–`lab12`) verified via `python3 labs/run_all_labs.py`
- **Core Open-Source Tooling:** `TransformerLens` (hooks/patching), `SAELens` (dictionaries), `nnsight` (NDIF remote LLMs), Anthropic `circuit-tracer`
- **Plain-Language Study Kit:** 12 validated 5-Rung Why-Ladder + 3-Layer MML packets (`mml/`), 60 SHA-256 pinned papers
- **Audio & Interactive Companions:** 36 NotebookLM podcast kit files + interactive Active Learning Workbench (`learn.html`)

**Speaker Notes:**
Every concept in this talk is reproducible on a laptop with zero GPUs. Our 12 deterministic Python labs recreate shortcut collapse, frozen-LayerNorm DLA, self-repair, 120-degree superposition, dark-matter attribution graphs, 92.44-degree probe rotation, modular-addition grokking, crosscoder diffing, circular manifolds, and rank-1 parameter decomposition. When you scale up to frontier open-weight models, the same mental models transfer directly to TransformerLens, SAELens, nnsight, and Anthropic's circuit-tracer.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`

---

## Slide 18 — Conference Takeaways & Open Problems (Dark Closing)

**Type:** Dark Closing Slide (`#3a2e26` espresso)

**5 Crisp Takeaways:**
1. Never trust passive correlation; climb to causal intervention before claiming mechanism.
2. Single-head ablations lie under self-repair; freeze downstream paths and test completeness.
3. Sparse Autoencoders unpack superposition, yet dark matter and MIB prove they are not enough.
4. Separate concept expression from output reliance, and always refit monitors under optimization pressure.
5. Weight-space decomposition (SPD/tPD) and variance-aware benchmarks define the 2026 frontier.

**Open Problems & Epistemic Boundary:**
- Automated causal validation at frontier scale, optimization-resistant monitors, and multi-dimensional dictionary learning remain open.
- **Status:** `draft_awaiting_meaning_review · claims_allowed: false` — deterministic toy verification + pinned primary papers.
- **Explore Further:** [Course Portal (`index.html`)](../site/index.html) · [Technical Whitepaper (`whitepaper.html`)](../site/whitepaper.html) · [Active Learning (`learn.html`)](../site/learn.html)

**Speaker Notes:**
To close, keep five habits in mind: demand causal evidence, watch for self-repair, measure dark matter instead of assuming clean dictionaries, refit safety monitors under training pressure, and watch the shift toward weight-space decomposition and formal benchmarks. All materials—including the full technical whitepaper, interactive course portal, active learning workbench, and all 12 Zero-GPU labs—are linked right here. Thank you.

**Footer:** `draft_awaiting_meaning_review · claims_allowed: false · Zero-GPU deterministic verification + published paper anchors`
