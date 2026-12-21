# Themes and 3-Lens Survey: Mechanistic Interpretability (2025–2026)

> **Review Gate:** This survey stays in `review_status: "draft_awaiting_meaning_review"` (`claims_allowed: false`) until a human completes Meaning Review (`Accept / Revise / Reject`).
>
> **Labeling Rule:** Numbers from our local CPU Python simulations are tagged `[Lab Check]`. Numbers reported in published papers or lecture slides are tagged `[Published Paper]`.
>
> **Evidence Scope:** This survey examines all **12 thematic pillars** of the curriculum across three lenses—**Academia**, **Industrial Lab**, and **Industry Production**—pinned to verified local files (`raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/`, `raw-material/companion-courses/`, and `raw-material/frontier-sources/`) and verified 2025–2026 arXiv papers. Every pillar states what happens, why it works, why it breaks (naming its fundamental limit), and how we test or disprove it.

---

## Pillar 1: `evidence-hierarchy-and-shortcuts`
- **Fundamental Limit:** `information`

### First-Principles Mechanism
- **What happens:** Two models can score identically on held-out test data while using completely different internal cues. In chest X-ray classifiers, one model reads lung tissue while another reads a hospital label printed on scans from sicker patients (Geirhos et al., 2020; DeGrave et al., 2021) `[Published Paper]`. Primary Lecture Notes Slides 1–6 sort evidence into five rungs from correlation to cause: output accuracy, input sensitivity, linear readouts (probes), sparse features, and causal interventions.
- **Why it works:** Measuring behavior with the raw score gap (logit difference, `LD = logit(Mary) - logit(John)`) avoids the flattening of the final percentage step (softmax). A raw score gap of `3` maps to `95.3%` two-name choice (`95.26%` in `[Lab Check]`) while staying linear in the final internal vector.
- **Why it breaks (`information`):** Output accuracy discards which internal cue caused the prediction. Behavioral tests only catch shortcuts that evaluators guess beforehand.
- **How we test or disprove it:** Edit the true cue and the shortcut cue separately. In `lab01` `[Lab Check]`, the shortcut model scores `0.9475` in-distribution but drops to `0.1575` at a new hospital. Its passive lung readout scores `1.00`, yet editing the lung flips `0.00` outputs while editing the tag flips `1.00`.

### Academia Signal
- Separates *plausibility* (explanations that look convincing to humans) from *faithfulness* (explanations that match internal arithmetic). Control tasks (Hewitt & Liang, 2019) and axiomatic input attribution (Sundararajan et al., 2017) show that high readout accuracy often reflects memorization rather than causal use `[Published Paper]`.
- Oxford AIGI (`arXiv:2611.08438`, Nov 2026) separates behavioral evidence from mechanistic evidence and warns against overstating passive readouts as causal proof.

### Industrial Lab Signal
- Labs (Anthropic, DeepMind, Goodfire, Apollo Research) build test models with planted hidden behaviors ("model organisms", such as sleeper agents or hidden-goal fine-tunes). They use them to check whether internal methods catch flaws that pass output-only red-teaming.
- Shared benchmarks such as the Mechanistic Interpretability Benchmark (MIB, Mueller et al., 2025) compare circuit and concept finding tools on the same tasks.

### Industry Production Signal
- Production deployments rely almost entirely on output-only tests, red-teaming suites, and automated judge rubrics. These run over standard APIs without needing access to internal numbers.
- When live traffic shifts to new templates, domains, or adversarial inputs, hidden shortcuts break silently despite high test scores.

### Gap Diagnosis
- Production teams rely on rung-1 output tests that miss unguessed shortcuts. Meanwhile, rung-5 causal audits remain too slow and prompt-specific for routine release checks. Teams either miss hidden shortcuts or overclaim safety from rung-3 passive readouts.

---

## Pillar 2: `residual-stream-and-qk-ov-circuits`
- **Fundamental Limit:** `information`

### First-Principles Mechanism
- **What happens:** Every attention and feed-forward (MLP) block in a transformer adds its output vector onto one running sum (the residual stream): $x^{(L)} = x^{(0)} + \sum \text{Attn}_\ell + \sum \text{MLP}_\ell$ (768 numbers, 12 layers, 144 heads, 3,072 feed-forward neurons per layer in GPT-2 Small; Slides 7–14). Attention is the only block that moves numbers across word positions. Each head factors into a Query-Key (QK) product ($W_{QK} = W_Q^\top W_K$, where to look) and an Output-Value (OV) product ($W_{OV} = W_O W_V$, what numbers to copy).
- **Why it works:** Freezing the final layer-normalization scale makes every block's direct addition sum exactly to the final raw score gap (Direct Logit Attribution, DLA; error `0.0` in `lab02` `[Lab Check]`). In Worked Example B, a Query-Key score gap of `2` puts `88.1%` weight on Mary (`88.08%` vs. `11.92%` in `[Lab Check]`). In `[Published Paper]` GPT-2 Small, head `9.9` writes ~`+3` raw score points toward Mary and head `10.7` writes ~`-2` against her.
- **Why it breaks (`information`):** Direct attribution only credits blocks that write directly to the final word scores. It gives zero credit to upstream heads that steer later heads (Head `8.6` direct credit is `0.0` in `[Lab Check]`). Projecting early layers directly to words (Logit Lens) also inflates scores when early vectors have smaller spread (Layer 9 peak `2.6883` vs. final `0.4226` in `[Lab Check]`).
- **How we test or disprove it:** Freeze the final scale factor to check additive conservation, then run causal swaps to test whether large direct writers actually drive the output.

### Academia Signal
- Elhage et al. (2021) formalized residual-stream addition and QK/OV factorization. Geva et al. (2021) analyzed feed-forward layers as per-word key-value lookups. Later work (Slide 8) stresses that an additive final sum does not mean the upstream computation was linear, and layer normalization couples all blocks through one shared denominator.
- Tuned Lens and Jacobian Lens (LearnMI Block 3) add per-layer linear translators to fix early-layer distortion.

### Industrial Lab Signal
- Current frontier models replace absolute position vectors with Rotary Position Embeddings (RoPE, Su et al., 2021), Grouped-Query Attention (GQA), Root-Mean-Square Normalization (RMSNorm), and Mixture-of-Experts (MoE) routing. QK/OV splitting still holds per head, but cross-layer routing makes raw direct attribution harder to read.

### Industry Production Signal
- Production serving engines (vLLM, TensorRT-LLM, fused FlashAttention kernels) never save full attention tables or per-head additions in memory. They drop intermediate tensors to maximize speed and save GPU memory bandwidth.
- Capturing per-head additions requires hooks (`TransformerLens`, `nnsight`) that add heavy latency and memory cost, limiting them to offline research runs.

### Gap Diagnosis
- An exact additive final sum creates the false impression that direct attribution explains *how* the answer was computed. In reality, direct attribution only shows *who wrote last*, while production serving kernels discard the intermediate tensors needed to inspect earlier steps.

---

## Pillar 3: `activation-patching-and-causal-abstraction`
- **Fundamental Limit:** `feedback_or_delay`

### First-Principles Mechanism
- **What happens:** Activation patching swaps internal number lists between a clean prompt and a minimal twin prompt (a counterfactual differing by one token, `S2`; Slides 15–19). We track the Recovered Fraction $R = (\text{LD}_{\text{patched}} - \text{LD}_{\text{cf}}) / (\text{LD}_{\text{clean}} - \text{LD}_{\text{cf}})$ across the `7.86`-point raw score gap `[Published Paper]`. Attribution Patching (AtP) approximates all swaps in one forward pass and one backward gradient pass: $\Delta M \approx (a_{\text{clean}} - a_{\text{cf}})^\top \partial M / \partial a$. Distributed Alignment Search (DAS) learns tilted linear subspaces where swaps match a high-level symbolic rule (CS 221M Decks 05–09).
- **Why it works:** Swapping activations from a real twin prompt keeps vectors inside the model's normal data range, unlike zeroing them out. In `[Published Paper]` GPT-2 Small (180 layer-by-position sites), name information sits at `S2` through Layer 7 and moves to the final token (`END`) in Layers 8–9 (`R = 0.93`). Bootstrapped head swaps isolate inhibition heads (`8.6: +0.29`, `8.10: +0.26`, `7.9: +0.19`, `7.3: +0.11`), name-copying heads (`9.9: +0.22`, `10.0: +0.11`), and negative copying heads (`10.7: -0.49`, `11.10: -0.23`).
- **Why it breaks (`feedback_or_delay`):** Causal effects travel through delayed, position-specific downstream routes and sharp percentage gates. Swapping head `0.1` at `END` yields `R = 0.00` because it operates earlier at `S2`. Straight-line gradient estimates fail across sharp softmax gates (error `0.8534` in `lab03` `[Lab Check]`).
- **How we test or disprove it:** Verify shortlisted gradient estimates with exact forward-pass swaps, and measure swap accuracy (Interchange Intervention Accuracy, IIA) on aligned vs. misaligned subspaces (`1.00` vs. `0.3333` in `lab03` `[Lab Check]`).

### Academia Signal
- Proves that causal findings depend on counterfactual design and mediator choice (Vig et al., 2020; Mueller et al., 2025). Zero ablation pushes vectors off-distribution, while paired-prompt swaps stay on-distribution.
- DAS and Boundless DAS (Geiger et al., 2023; Wu et al., 2023) show that causal variables often live in tilted linear subspaces rather than single neurons or whole heads.

### Industrial Lab Signal
- Labs use fast gradient screens (Attribution Patching and AtP*, Kramár et al., 2024) to filter millions of sites before running exact swaps on top candidates.
- Remote execution frameworks like `nnsight` (NDIF) enable activation swaps on open-weight models with 70 billion or more parameters.

### Industry Production Signal
- Exact activation patching scales linearly with candidate sites times prompt pairs. Exhaustive sweeps are too slow for live production debugging or multi-turn agent logs.
- Real user failures rarely come with clean single-token twin prompts.

### Gap Diagnosis
- Exact causal swaps give reliable evidence on curated twin pairs, but fast linear approximations fail right at sharp attention gates where routing occurs, and live production errors lack minimal twin prompts.

---

## Pillar 4: `ioi-circuit-self-repair-and-faithfulness`
- **Fundamental Limit:** `boundary_constraint`

### First-Principles Mechanism
- **What happens:** In `[Published Paper]` GPT-2 Small (Slides 20–24), head `9.6` adds `+1.18` raw score points directly toward the right name, yet swapping it out changes the final output by only `R = -0.03` (95% CI `[-0.04, -0.02]`). Worked Example D separates two causes: backup heads acting as an OR-gate, and downstream layers shifting to offset upstream removals (self-repair; McGrath et al., 2023; Rushing & Nanda, 2024). Slide 23 sets three formal circuit tests: **Faithfulness** (circuit alone matches the full model), **Completeness** (removing subsets breaks both equally), and **Minimality** (every kept part is needed in some subset).
- **Why it works:** Path patching freezes downstream compensating paths while swapping one sender head. This isolates the true direct effect from downstream cancellation.
- **Why it breaks (`boundary_constraint`):** Fixed residual width and shared layer normalization allow downstream blocks to absorb single-head removals. Passing Faithfulness on one template still misses backup heads and does not prove general name tracking.
- **How we test or disprove it:** In `lab04` `[Lab Check]`, Head `9.6`'s `+2.40` direct swing drops to `R = -0.0299` under total swap, then recovers to `R = +0.305` when downstream paths are frozen. Omitting a backup head still passes Faithfulness (`1.0`) but fails Completeness by `3.40` score points. Repeating both names in `[Published Paper]` Slide 22 drops accuracy `100% -> 86%` and cuts mean score gap `3.72 -> 1.28` (`65.59%` drop in `[Lab Check]`).

### Academia Signal
- Shows that neural networks do not behave like minimal logic gates: backup heads, layer-normalization rescaling, and downstream feed-forward blocks actively dampen single-component removals.
- Automated discovery and benchmarks (ACDC, Conmy et al., 2023; MIB, Mueller et al., 2025) show many published circuits pass Faithfulness on one template yet fail Completeness or break on rephrased prompts.

### Industrial Lab Signal
- Hand-tracing 26-head circuits in GPT-2 Small does not extend manually to frontier models. Labs have shifted toward automated circuit search and sparse feature attribution graphs, while keeping distribution-shift disproof tests as the decisive check.

### Industry Production Signal
- Self-repair creates a serious hazard for production pruning and safety removal: deleting one harmful component often triggers downstream backups to restore the unwanted output, causing false confidence after single-site ablation checks.

### Gap Diagnosis
- Single-site ablations undercount component importance under backup and self-repair, while checking all subsets for Completeness grows exponentially. Passing Faithfulness on one narrow template never proves cross-template generalization.

---

## Pillar 5: `linear-representation-superposition-and-saes`
- **Fundamental Limit:** `boundary_constraint`

### First-Principles Mechanism
- **What happens:** Factual and conceptual knowledge sits mostly in dense feed-forward (MLP) vectors rather than single attention heads (Slides 25–28). Individual neurons fire for unrelated concepts (polysemanticity), such as citations, dialogue, web requests, and Korean text `[Published Paper]`. GPT-2 Small has only 768 residual numbers per word yet tracks hundreds of thousands of concepts. It therefore stores sparse concepts along tilted, non-perpendicular directions (**superposition**; Elhage et al., 2022). Sparse Autoencoders (SAEs) train an overcomplete dictionary ($f(x) = \text{ReLU}(W_{\text{enc}} x + b_{\text{enc}})$) with a sparsity penalty. They split crowded vectors into mostly-zero feature scores (512 neurons to >4,000 features; Claude 3 Sonnet up to 34M features `[Published Paper]`).
- **Why it works:** When concepts rarely fire together, zero-clamping (ReLU) removes negative cross-talk between tilted directions. In Worked Example C, three directions at 120 degrees in 2D have `-0.5` cross-talk, giving `0.0` false-positive error when one feature is active (`lab05` `[Lab Check]`).
- **Why it breaks (`boundary_constraint`):** Packing more features than vector slots causes collision distortion when multiple features fire together (`0.3333` mean error in `[Lab Check]`). Sparse autoencoders also leave leftover reconstruction error (`0.0216` ratio in `[Lab Check]`). They split one concept into several atoms, absorb child features into parent features (Chanin et al., 2024), and miss 2D circular concepts like days of the week (Engels et al., 2024) `[Published Paper]`.
- **How we test or disprove it:** Measure leftover reconstruction error and test 1-active vs. 2-active collisions. Compare dictionaries against routed neurons in Mixture-of-Experts models (Slide 32: Tigges et al., Nov 2026 on `Qwen3.6-35B-A3B`). There, zeroing the weakest 92% of routed activations raises loss by only `2.9%` `[Published Paper]`.

### Academia Signal
- Defines the boundaries of the Linear Representation Hypothesis (Park et al., 2024) and documents non-1D circular shapes (Engels et al., 2024).
- Sharkey et al. (`arXiv:2501.16496`, Jan 2025) flag dictionary non-uniqueness, leftover reconstruction error, and feature absorption as open core problems.

### Industrial Lab Signal
- Labs build improved dictionary variants (TopK SAEs, Gao et al., 2024; JumpReLU SAEs, Rajamanoharan et al., 2024; Gemma Scope; Neuronpedia).
- Goodfire's Nov 2026 study on `Qwen3.6-35B-A3B` shows sparse Mixture-of-Experts routing reduces neuron mixing `[Published Paper]`. In that study, `69%` of neuron poles have one mode explaining at least `90%` of ablation damage (average ~`2.8` modes). An LLM judge separates firing passages at `95%`, and text-based simulation recovers `73%` of ablation damage.

### Industry Production Signal
- Training and running 34-million-feature dictionaries adds heavy compute and memory overhead. Automated text labels for features often over-generalize or miss edge triggers.
- If safety-relevant arithmetic lives inside leftover reconstruction error, dictionary dashboards will not see it at all.

### Gap Diagnosis
- Researchers still do not agree on the right basic unit (raw neurons, sparse autoencoder features, multi-dimensional subspaces, or weight pieces). Millions of readable feature labels do not equal a faithful causal breakdown without leftover-error accounting and swap tests.

---

## Pillar 6: `transcoders-crosscoders-and-attribution-graphs`
- **Fundamental Limit:** `waiting_or_movement`

### First-Principles Mechanism
- **What happens:** Standard sparse autoencoders reconstruct one layer slice at a time, leaving the feed-forward step between layers opaque. **Transcoders** (Dunefsky, Chlenski & Nanda, 2024; Slide 27) map a feed-forward block's input vector directly to its output vector through a sparse bottleneck. **Cross-Layer Transcoders (CLTs)** (Ameisen et al., 2025) read from one layer and write to all later feed-forward outputs. Freezing attention weights and normalization scales on one prompt produces a linear **attribution graph**, tracing `"Dallas" -> "Texas" -> "Austin"` and rhyme planning in Claude 3.5 Haiku `[Published Paper]`. **Sparse Crosscoders** (Anthropic, Oct 2024) share one dictionary across layers or across base and chat models.
- **Why it works:** Direct input-to-output sparse maps remove redundant layer-by-layer identity relays and expose linear feature-to-feature edge weights.
- **Why it breaks (`waiting_or_movement`):** Features move and drift across layers. Replacement graphs freeze attention-routing gates and carry unmodeled error nodes. When leftover error grows, the replacement graph diverges from the real model.
- **How we test or disprove it:** Pin intermediate nodes inside the *original* model and compare predicted vs. actual output drops. In `lab06` `[Lab Check]`, the Dallas-to-Texas edge is `1.10`. The predicted Texas-to-Austin drop (`2.52`) matches low-error ablation (`2.508`, faithfulness `0.9479`), but faithfulness falls to `0.5322` when leftover error is high.

### Academia Signal
- Shows that independent per-layer dictionaries duplicate persistent features across layers, hiding real circuit depth.
- Open tools like `circuit-tracer` (Hanna et al., BlackboxNLP 2025) run cross-layer attribution graphs on Gemma-2-2B and Llama-3.2-1B while documenting attention-routing omissions and error-node leakage.

### Industrial Lab Signal
- Anthropic's *On the Biology of a Large Language Model* (March 2025) traced Claude 3.5 Haiku across 10 case studies `[Published Paper]`. These include multi-hop facts, rhyme planning, cross-lingual concepts, arithmetic, medical diagnosis, refusal, jailbreaks, Chain-of-Thought faithfulness, and hidden-goal audits.

### Industry Production Signal
- Attribution graphs remain offline, single-prompt analysis tools. Generating, pruning, and verifying one prompt's graph takes substantial compute and analyst review. They fit post-mortem audits and checkpoint comparisons, not real-time inference filtering.

### Gap Diagnosis
- Linear replacement models make multi-layer feature paths readable, but freezing attention patterns and dropping error nodes creates a faithfulness gap. Every graph edge must still be verified by direct intervention inside the unmodified model.

---

## Pillar 7: `steering-concept-erasure-and-mechanistic-shaping`
- **Fundamental Limit:** `incentive_or_proxy_gap`

### First-Principles Mechanism
- **What happens:** We move from passive reading to active editing (Slides 29–30, 33–34). **Activation steering** adds a scaled vector ($h' = h + \alpha v$; Turner et al., 2023; Rimsky et al., 2024). **Directional ablation** subtracts one unit direction ($h' = h - (\hat{r}^\top h)\hat{r}$; Arditi et al., 2024, disabling refusal in open chat models `[Published Paper]`). **Feature clamping** pins one sparse feature to a constant ($h' = h + (c - f_i(h)) d_i$, such as Golden Gate Claude at ~10x normal max `[Published Paper]`). **Rank-One Model Editing (ROME)** updates one feed-forward weight matrix (Meng et al., 2022). **Linear Concept Erasure (LEACE)** removes all linear detectability in closed form (Belrose et al., 2023). **Mechanistic Shaping** (Fel et al., Nov 2026, `arXiv:2611.07071`) adds an internal penalty to training ($\mathcal{L} = \mathcal{L}_{\text{task}} + \lambda \mathcal{L}_{\text{mech}}$). It separates **expression** ($v \cdot z$) from **reliance** ($\langle \nabla_z s(z), v \rangle^2$).
- **Why it works:** When a behavior aligns with a linear direction, shifting that direction alters outputs immediately. Penalizing reliance during training blocks shortcut use without deleting the concept itself. In Countdown GRPO reinforcement learning, ordinary training gamed rewards within ~10 updates, while expression shaping kept `96–98%` of solutions honest `[Published Paper]`.
- **Why it breaks (`incentive_or_proxy_gap`):** Editing a single linear proxy direction causes side effects on unrelated tasks when pushed hard, fails multi-hop consequences (ROME), and leaves nonlinear encodings intact (LEACE).
- **How we test or disprove it:** In `lab07` `[Lab Check]`, 10x clamping causes `2.85` collateral drift vs. `0.30` for mild steering. After linear erasure, linear readout accuracy drops to `0.50` (chance) while nonlinear readout stays at `1.00`. Reliance shaping cuts reliance from `4.0` to `0.0` while keeping expression at `3.0`.

### Academia Signal
- Proves linear erasure guarantees zero linear covariance, not zero mutual information. Shows localized rank-one fact edits (ROME/MEMIT) fail multi-hop updates and degrade fluency under repeated edits.
- Formalizes the mathematical split between concept presence (expression) and causal output dependence (reliance).

### Industrial Lab Signal
- Labs are turning internal readouts into training signals (Goodfire's RLFR, Feb 2026; Fel et al.'s Mechanistic Shaping, Nov 2026; Oxford AIGI's PISCES erasure and gradient routing). Teams use inference-time steering for fast prototyping and training-time shaping to stop reward gaming.

### Industry Production Signal
- Production engineers find inference-time steering unstable: high multipliers harm fluency and general accuracy, and single-direction refusal removal is widely used to bypass safety filters on open-weight models.
- Retrieval-augmented generation (RAG) beats weight-space fact editing in production because RAG avoids side effects and is easy to update.

### Gap Diagnosis
- Linear edits are cheap and striking in demos, but they act on one linear proxy. Under diverse real inputs or adversarial prompts, either unrelated skills degrade or nonlinear backup paths bypass the edit.

---

## Pillar 8: `probe-monitors-reliance-and-safety-limits`
- **Fundamental Limit:** `incentive_or_proxy_gap`

### First-Principles Mechanism
- **What happens:** Linear readout monitors ($p(y=1|h) = \sigma(w^\top h + b)$) can detect planted backdoor triggers ("sleeper agents") before harmful outputs appear (Hubinger et al., 2024; MacDiarmid et al., 2024; Slides 34–38) `[Published Paper]`. Under **Goodhart's Law**, optimizing training against a fixed monitor breaks it. Gradient descent rotates the concept direction, moves it to another layer, or encodes it nonlinearly without removing the behavior.
- **Why it works:** When completely separated from training gradients, linear monitors cheaply flag salient internal states.
- **Why it breaks (`incentive_or_proxy_gap`):** Any fixed readout has directions it multiplies by zero (its nullspace). Training pressure pushes the concept into that nullspace. In `[Published Paper]` Fel et al. (2026), an attached monitor's balanced accuracy dropped from `0.98` to `0.57` by update 150. Freshly refitted monitors recovered `0.97–0.98` at every checkpoint. Baker et al. (2025, `arXiv:2503.11926`) observed the same hiding effect when penalizing visible Chain-of-Thought text.
- **How we test or disprove it:** Refit a fresh monitor after training and run causal interventions. In `lab08` `[Lab Check]`, Worked Example E confirms equal presence (`3.0`) hides opposite reliance (`4.0` vs. `0.0`). Under 150 steps of pressure, a `92.44`-degree rotation collapses the frozen monitor `0.985 -> 0.475`, while a refitted monitor recovers `0.985`.

### Academia Signal
- Shows that optimizing against fixed monitors induces internal obfuscation rather than eliminating bad reasoning.
- Warns (Oxford AIGI Section 12.5) that asking models to explain their own internals fails due to confabulation, prompt sensitivity, and strategic misreporting unless verified by causal swaps.

### Industrial Lab Signal
- Labs deploy linear monitors as lightweight extra checks for misuse, backdoor triggers, or alignment faking. They research gradient-isolated monitors, scheduled refitting, and safeguards against automation bias (Oxford AIGI Section 12.6).
- LearnMI Block 15 highlights the gap between planted backdoors (high linear salience) and natural strategic deception (diffuse and superposed).

### Industry Production Signal
- Production safety teams face an operational trap. Frozen monitors drift silently across fine-tunes and data shifts, missing real threats without warning. Conversely, adding monitor scores into RLHF or GRPO rewards trains the model to evade the monitor.

### Gap Diagnosis
- The central paradox of internal safety monitoring is that **turning a diagnostic monitor into a training target breaks its accuracy**. Reliable safety requires isolating audit monitors from training gradients, refitting after every training update, and combining internal checks with behavioral and architectural defenses.

---

## Pillar 9: `induction-heads-grokking-and-learning-dynamics`
- **Fundamental Limit:** `feedback_or_delay`

### First-Principles Mechanism
- **What happens:** Two-layer **induction heads** (`A B ... A -> B`; Olsson et al., 2022; Slide 21) and **modular addition grokking** ($a + b \bmod p$; Nanda et al., 2023) show abrupt jumps in test accuracy `[Published Paper]`. In modular addition, the model memorizes first, slowly builds a sparse **Fourier Multiplication Algorithm (FMA)** using sine and cosine waves, and then weight decay removes the memorizing weights. **Singular Learning Theory (SLT)** (`arXiv:2603.29262`, Zhang et al., 2026) models this as a free-energy crossover: $F_n(W) = n\mathcal{L}(W) + \lambda(W)\ln n$. Effective complexity (Real Log Canonical Threshold, RLCT) drops from a diffuse memorization surface ($\lambda_{\text{mem}} \approx p^2/2$) to a compact rule ($\lambda_{\text{gen}} \approx p/2$).
- **Why it works:** Internal progress measures—restricted frequency loss, memorization weight norm, algorithmic complexity (BDM), and effective complexity—move smoothly during flat test-accuracy plateaus. They expose circuit formation before outputs change.
- **Why it breaks (`feedback_or_delay`):** Test accuracy is a delayed indicator. Memorizing weights mask the emerging general circuit until weight decay prunes them away.
- **How we test or disprove it:** In `lab09` `[Lab Check]`, a 3-frequency mod-23 circuit solves `100%` of all 529 pairs (mean margin `1.6894`). During simulated weight-decay grokking, train accuracy hits `1.00` by step 10 while test accuracy sits at `0.0528` (and `0.0943` at step 40). Meanwhile, restricted frequency loss drops `3.0382 -> 0.1798` by step 70. Cleanup then cuts memorization norm `17.983 -> 0.077`, and test accuracy reaches `1.00` at step 120.

### Academia Signal
- Proves that test accuracy misses gradual internal compression. Connects Watanabe's Singular Learning Theory to neural generalization, showing parameter degeneracy favors lower-complexity algorithmic solutions over memorization.
- Developmental interpretability (`arXiv:2508.15841`, Kendiukhov, 2025) tracks asynchronous skill transitions across pretraining checkpoints.

### Industrial Lab Signal
- Labs (Anthropic, Timaeus, Goodfire) study training checkpoints to detect emerging capabilities—such as in-context learning or deceptive circuits—before behavioral benchmarks jump.
- Small algebraic tasks serve as controlled testbeds to validate complexity estimators before scaling to pretraining runs.

### Industry Production Signal
- Production pretraining tracks smooth aggregate loss curves and periodic benchmark scores. Teams rarely store dense checkpoints or run internal progress measures because checkpoint storage and analysis cost petabytes and heavy GPU hours.
- Sudden capability jumps or reward-hacking strategies therefore appear as surprises after the internal switch is already complete.

### Gap Diagnosis
- Singular Learning Theory and frequency progress measures explain delayed jumps cleanly in small algebraic models. However, exact effective complexity is intractable at frontier scale and sampling-based estimates remain noisy, leaving production pretraining blind to internal circuit formation.

---

## Pillar 10: `model-diffing-memorization-and-unlearning`
- **Fundamental Limit:** `sample_support`

### First-Principles Mechanism
- **What happens:** **Sparse Crosscoders** (Anthropic, Oct 2024) train one shared dictionary on paired base and chat activations using an L1-of-norms sparsity penalty. Comparing relative decoder norms ($\|W_{\text{dec}, i}^{(\text{chat})}\|_2 / (\|W_{\text{dec}, i}^{(\text{base})}\|_2 + \|W_{\text{dec}, i}^{(\text{chat})}\|_2)$) separates shared pretrained features from post-training features (refusal, persona, sycophancy) `[Published Paper]`. This pillar also covers rank-one fact editing (**ROME/MEMIT**, Slide 30) and **counterfactual memorization** (Huang et al., 2024; CS 221M Week 8). It adds **palimpsestic inference** (Kuditipudi et al., 2025, where new updates layer over old memorized traces) and **machine unlearning** audits.
- **Why it works:** Joint cross-model dictionaries align features across checkpoints without post-hoc matching, showing what post-training added.
- **Why it breaks (`sample_support`):** Finite training data and shared weights cause memorized facts and general rules to overlap. Single-site fact edits leave stale copies in other layers, so multi-hop queries fail. Unlearning often suppresses final-layer outputs while leaving internal traces recoverable.
- **How we test or disprove it:** In `lab10` `[Lab Check]`, a sparse crosscoder cleanly separates shared (`0.50`, `0.5003`), chat-only (`0.999`), and base-only (`0.0017`) features. A rank-one edit flips the exact city prompt (`1.0`) while leaving the multi-hop country query stuck (`1.0`). Paraphrasing cuts verbatim memorization score from `1.0` to `0.15`.

### Academia Signal
- Proves behavioral unlearning (dropping benchmark scores to chance) frequently reflects shallow output suppression. Lightweight fine-tuning, relearning-speed checks, or mid-layer readouts quickly recover "unlearned" facts `[Published Paper]`.
- Shows localized rank-one edits fail multi-hop logical propagation and degrade fluency under sequential edits.

### Industrial Lab Signal
- Labs run Sparse Crosscoder diffing across SFT, DPO, and RL stages to audit newly created refusal wrappers, sycophancy directions, or persona shifts.
- Research groups combine Representation Misdirection for Unlearning (RMU), circuit breaking, and Targeted Parameter Decomposition (`arXiv:2607.13047`) to remove memorized sequences directly in weight space.

### Industry Production Signal
- Compliance teams facing copyright, privacy, and safety rules rely on output filters, RAG overrides, or shallow unlearning fine-tunes because retraining without specific examples is too expensive at frontier scale.
- For open-weight releases, shallow unlearning fails immediately against trivial LoRA fine-tuning or directional ablation.

### Gap Diagnosis
- Shared weights tie memorized facts to general skills. Behavioral unlearning and single-site fact edits appear to work on exact prompts while leaving recoverable internal traces intact. Even crosscoder diffs require causal swaps to confirm whether a "chat-only" feature is truly absent from the base model.

---

## Pillar 11: `hidden-state-decoding-and-feature-geometry`
- **Fundamental Limit:** `information`

### First-Principles Mechanism
- **What happens:** Early-layer vectors do not align directly with the final vocabulary table, and some concepts do not lie on 1D lines (Slide 25; LearnMI Blocks 9 & 11). **Patchscopes** (Ghandeharioun et al., 2024, `arXiv:2401.06102`) inserts a hidden vector into an inspection prompt so the model translates it into plain English. **LatentQA** (Pan, Chen & Steinhardt, ICLR 2026, `arXiv:2412.08686v2`) and **Activation Oracles** (Karvonen et al., 2026, `arXiv:2512.15674v2`) train decoder models to answer questions directly from hidden vectors. They recover hidden system prompts and fine-tuned goals `[Published Paper]`. **PatchLens** (`arXiv:2611.28487`, Nov 2026) provides browser-based Logit Lens and drag-and-drop patching on NDIF. Cyclic concepts like days of the week and months form 2D circles (`arXiv:2405.14860`).
- **Why it works:** Contextual prompt decoding avoids mid-layer rotation mismatch, and 2D subspaces preserve cyclic angles that a 1D line collapses.
- **Why it breaks (`information`):** Single-token readouts and 1D lines lose multi-dimensional structure. Conversely, natural-language decoder models can invent plausible guesses from prompt priors instead of reading the injected vector.
- **How we test or disprove it:** Run random-vector null controls and compare 1D vs. 2D readouts. In `lab11` `[Lab Check]`, raw Logit Lens on rotated middle layers drops to `46.7%`, while Patchscopes contextual decoding recovers `100%` (null control `30.8%`). On 12 cyclic months, a 1D linear readout stalls at `22.5%` while a 2D subspace hits `99.2%`.

### Academia Signal
- Unifies vocabulary projections and causal patching under the Patchscopes tuple `(source layer, target prompt, mapping function, target layer)` and proves 1D sparse atoms split true 2D circular shapes.
- Warns (Oxford AIGI Section 12.5) that natural-language state explainers suffer from confabulation, prompt sensitivity, and strategic misreporting unless checked with causal interventions.

### Industrial Lab Signal
- Generalist Activation Oracles trained on diverse activation-QA and context-prediction tasks match or beat specialized linear probes on 3 of 4 auditing tasks, even on unseen fine-tuned models `[Published Paper]`.
- NDIF (`nnsight`) and PatchLens open 70B+ open-weight inspection to users without local GPU clusters.

### Industry Production Signal
- Enterprise teams prefer plain-English explanations of why a model refused, hallucinated, or followed a hidden injection over inspecting millions of raw feature IDs.
- Running a second language model as an activation explainer doubles serving complexity, adds latency, and risks convincing hallucinations if treated as verified fact.

### Gap Diagnosis
- Compressing a 4,096-number vector into one token or 1D atoms loses geometric structure. Translating vectors into fluent English adds a generator that can hallucinate from priors. Every verbalized explanation must be checked with null controls and causal swaps.

---

## Pillar 12: `weight-space-interpretability-and-eval-benchmarks`
- **Fundamental Limit:** `incentive_or_proxy_gap`

### First-Principles Mechanism
- **What happens:** Sparse autoencoders split *activations* (what is represented on a prompt), not *weights* (the parameters performing the math; Sharkey et al., `arXiv:2501.16496`). **Stochastic Parameter Decomposition (SPD)** (Bushnaq, Braun & Sharkey, 2025, `arXiv:2506.20790`) splits weight matrices into rank-1 pieces ($U_c V_c^\top$) summing back to $W$. **Targeted Parameter Decomposition (tPD)** (Vigouroux & Sharkey, ICML 2026 MI Workshop, `arXiv:2607.13047`) puts non-target math into a high-rank catch-all piece. It isolates a faithful CSS-only submodel in ~`7%` of full compute and rewires memorized sequences in a 12-block transformer `[Published Paper]`. **MIB** (Mueller et al., ICML 2025, `arXiv:2504.13151`), **SAEBench** (Karvonen et al., 2025), and **Statistical Variance Analysis** (Méloux, Portet & Peyrard, 2026, `arXiv:2510.00845v4`) test causal localization and prompt-to-prompt stability.
- **Why it works:** Decomposing weights removes activation-proxy reconstruction error. Targeted splitting cuts compute cost, and multi-track benchmarks with variance bars prevent cherry-picking.
- **Why it breaks (`incentive_or_proxy_gap`):** Optimizing easy proxy scores—reconstruction mean-squared error (MSE), average active features (L0), or single-prompt faithfulness—does not guarantee causal localization or cross-prompt stability.
- **How we test or disprove it:** In `lab12` `[Lab Check]`, rank-1 weight splitting reconstructs $W$ with `0.0` error and runs the target submodel at `37.5%` compute (`0.0` error). Zeroing the memorized piece (`2.0 -> 0.0`) causes `0.0` target drift. On held-out MIB Track 2 swaps, supervised DAS recovers the 30-degree subspace and hits `1.0` swap accuracy, whereas unsupervised sparse autoencoders (`0.565`) fail to beat raw neurons (`0.635`).

### Academia Signal
- Reframes circuit finding as statistical estimation (`arXiv:2510.00845v4`). Component causal effects vary widely across prompts, and fast Edge Attribution Patching (EAP) amplifies structural instability unless paired with confidence intervals.
- Proves via MIB (`arXiv:2504.13151`) and SAEBench that supervised subspace alignment (DAS) beats unsupervised sparse autoencoders on causal variable localization `[Published Paper]`.

### Industrial Lab Signal
- Goodfire and Apollo Research develop parameter decomposition (APD -> SPD -> tPD -> Activation-Supported PD) to extract minimal weight-level algorithms and perform exact weight edits without activation-proxy error.
- Labs use MIB and SAEBench to retire weak proxy heuristics early rather than relying on visual dashboards.

### Industry Production Signal
- Production engineering teams distrust proxy leaderboards (MSE, L0, automated label scores) because they rarely predict debugging, steering, or unlearning reliability. Full-model parameter splitting remains too expensive for 100B+ models.
- Targeted decomposition (tPD at ~`7%` compute for one narrow task) offers a practical path for focused compliance or memorization-removal audits if stability is verified across prompt variations.

### Gap Diagnosis
- Optimizing easy proxies (reconstruction error, sparsity, single-prompt faithfulness) creates a proxy gap where methods improve on paper while failing causal localization (MIB) or breaking under prompt changes (`arXiv:2510.00845v4`). Closing this gap requires weight-space methods evaluated on standardized causal benchmarks with mandatory variance reporting.
