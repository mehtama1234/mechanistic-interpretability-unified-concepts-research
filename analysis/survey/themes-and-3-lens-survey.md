# Themes and 3-Lens Survey: Mechanistic Interpretability (2025–2026)

> **Standard & Epistemic Scope:** This survey triangulates all **8 canonical thematic pillars** of the unified mechanistic interpretability curriculum across three distinct lenses—**Academia**, **Industrial Lab**, and **Industry Production**—grounded in our SHA-256 pinned local sources (`raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`, `raw-material/auto-ingested/`, `raw-material/companion-courses/`, and `raw-material/frontier-sources/`). Each pillar explicitly separates what theory establishes, what frontier labs are shipping, where production deployments break, and which of the **6 fundamental limits** governs the bottleneck.

---

## Pillar 1: `evidence-hierarchy-and-shortcuts`
- **Fundamental Limit:** `information`

### Course / First-Principles Anchor
- **Primary Lecture Notes (Slides 1–6, pp. 1–6):** A correct output does not reveal the internal computation that produced it. Two chest X-ray models can achieve identical held-out accuracy while one reads lung pathology and the other reads a hospital tag printed on sicker patients' scans (Geirhos et al., 2020; DeGrave et al., 2021). Behavioral evaluation can only catch shortcuts that evaluators guess in advance. Slide 4 organizes evidence into a 5-rung ladder from correlational to causal: **Behavior -> Input Attribution -> Probing -> Features -> Causal Mechanism**. Slide 6 introduces Logit Difference (`LD = logit(Mary) - logit(John)`, where `LD = 3` gives `95.3%` two-name probability) to avoid softmax saturation and preserve linearity.
- **CS 221M (`03-slides.txt`, `04-slides.txt`):** Contrasts black-box behavioral/input attribution with internal "reading" via probes.

### Academia Signal
- Formalizes the epistemic gap between *plausibility* (human-appealing explanations) and *faithfulness* (accurate descriptions of internal computation). Control tasks (Hewitt & Liang, 2019) and axiomatic attribution (Sundararajan et al., 2017) show that high probe accuracy or salient input gradients frequently reflect probe memorization or surface correlation rather than causal use.
- Oxford AIGI (`arXiv:2611.08438`, Nov 2026) proposes a unified evaluation framework explicitly separating behavioural evidence from mechanistic evidence and warning against **epistemic false confidence** when lower-rung observations are overstated as causal mechanisms.

### Industrial Lab Signal
- Frontier labs (Anthropic, DeepMind, Goodfire, Apollo Research) increasingly use **model organisms** (e.g., deliberately planted sleeper agents or hidden-goal fine-tunes) to test whether mechanistic methods can uncover failure modes that pass standard behavioral red-teaming.
- Open benchmarks like MIB (Mueller et al., 2025) standardize comparisons across attribution and circuit-finding methods.

### Industry Production Signal
- Production LLM deployments still rely overwhelmingly on black-box evals, red-teaming suites, and LLM-as-a-judge rubrics because they are model-agnostic, API-compatible, and require zero activation access.
- When deployed models encounter distribution shifts (new prompt templates, domains, or adversarial wrappers), uninspected shortcuts break silently despite strong benchmark scores.

### Gap Diagnosis
- **Tension:** Industry relies on rung-1 (behavioral) evaluations that cannot detect unguessed shortcuts, while academic/lab mechanistic audits remain too expensive and prompt-specific to replace broad behavioral suites. Until rung-5 causal checks become cheap enough for routine regression testing, teams risk either missing shortcuts (behavioral-only) or over-claiming safety from rung-3 observational probes.

---

## Pillar 2: `residual-stream-and-qk-ov-circuits`
- **Fundamental Limit:** `information`

### Course / First-Principles Anchor
- **Primary Lecture Notes (Slides 7–14, pp. 7–15):** Models the transformer residual stream as a shared additive notebook ($x^{(L)} = x^{(0)} + \sum \text{Attn}_\ell + \sum \text{MLP}_\ell$; 768 dimensions, 12 layers, 144 heads in GPT-2 Small). Attention is the sole cross-position information channel, factoring cleanly into a **QK circuit** ($W_{QK} = W_Q^\top W_K$, where to look; Worked Example B shows a score gap of 2 yields `88.1%` attention weight) and an **OV circuit** ($W_{OV} = W_O W_V$, what to copy). MLPs act as per-position key-value memories (3,072 neurons). Logit Lens and Direct Logit Attribution (DLA) reveal that in IOI, the answer emerges after Layer 9 attention, with head `9.9` writing ~`+3` logits toward Mary and head `10.7` writing ~`-2` logits against her—yet Slide 14 warns this remains strictly **observational**.
- **ARENA Ch. 1 & LearnMI:** Provide `TransformerLens` implementations of QK/OV decomposition, Tuned Lens, and Jacobian Lens to mitigate raw Logit Lens distribution mismatch across early layers.

### Academia Signal
- Elhage et al. (2021) established the mathematical framework for transformer circuits (residual stream + QK/OV composition), and Geva et al. (2021) formalized MLPs as key-value memories. Follow-up academic work highlights two structural cautions emphasized in Slide 8: **additive decomposition of the final vector is not linear decomposition of the computation**, and **LayerNorm** couples all components through a shared denominator that must be held fixed during attribution.

### Industrial Lab Signal
- Modern frontier architectures replace learned absolute positional embeddings with RoPE (Su et al., 2021), adopt Grouped-Query Attention (GQA), RMSNorm, and Mixture-of-Experts (MoE) routing. While the QK/OV factorization still holds per head, cross-layer residual composition and dynamic expert routing substantially complicate naive Logit Lens and per-head DLA.

### Industry Production Signal
- Production inference stacks (vLLM, TensorRT-LLM, fused FlashAttention kernels) intentionally avoid materializing full attention weight matrices or per-head residual writes to maximize throughput and minimize HBM bandwidth. Extracting clean QK/OV attributions or per-head DLA requires instrumentation hooks (`TransformerLens` / `nnsight`) that impose steep latency and memory overhead, restricting them to offline research clusters.

### Gap Diagnosis
- **Tension:** The additive residual stream gives an exact linear readout at the final layer, creating a tempting illusion that DLA reveals *how* the model computed the answer. In reality, DLA only shows *who wrote last*—missing upstream Q/K/V composition and nonlinear dependencies—while production serving kernels strip away the very intermediate tensors needed for inspection.

---

## Pillar 3: `activation-patching-and-causal-abstraction`
- **Fundamental Limit:** `feedback_or_delay`

### Course / First-Principles Anchor
- **Primary Lecture Notes (Slides 15–19, pp. 15–20):** Activation patching swaps activations between a clean and counterfactual prompt pair differing by one token (`S2`), quantified by Recovered Fraction $R = (\text{LD}_{\text{patched}} - \text{LD}_{\text{cf}}) / (\text{LD}_{\text{clean}} - \text{LD}_{\text{cf}})$ across the `7.86`-logit gap. Denoising vs. noising localize the 180-site residual stream sweep cleanly: distinguishing information sits at `S2` through Layer 7, then moves to `END` in Layers 8–9 (`R = 0.93` entering Layer 9 at `END`). Head-level patching isolates S-inhibition (`8.6: +0.29`, `8.10: +0.26`, `7.9: +0.19`, `7.3: +0.11`), Name Movers (`9.9: +0.22`, `10.0: +0.11`), and Negative Name Movers (`10.7: -0.49`, `11.10: -0.23`), while demonstrating that head `0.1` yields `R = 0.00` at `END` solely because it operates at `S2`. First-order Taylor **Attribution Patching** ($\Delta M \approx (a_{\text{clean}} - a_{\text{cf}})^\top \partial M / \partial a$) shortlists candidates in 1 forward + 1 backward pass but degrades near sharp softmax nonlinearities.
- **CS 221M (`05-slides.txt`, `06-slides.txt`, `08-slides.txt`, `09-slides.txt`):** Formalizes interchange interventions via Structural Causal Models (SCMs), Causal Mediation Analysis (Vig et al., 2020; Mueller et al., 2025), counterfactual design, and Distributed Alignment Search (DAS / Boundless DAS; Geiger et al., 2023; Wu et al., 2023).

### Academia Signal
- Establishes that causal claims depend heavily on **counterfactual design** and **choice of mediator**: zero ablation pushes activations off-distribution, whereas resample/counterfactual patching stays on-manifold. DAS proves that causally meaningful variables often live in rotated linear subspaces rather than axis-aligned neurons or whole heads.

### Industrial Lab Signal
- Labs use scalable approximations (Attribution Patching, AtP* by Kramár et al., 2024) to screen millions of sites before running exact activation patching on shortlisted nodes. Tools like `nnsight` (NDIF) enable remote activation interventions on 70B+ parameter open-weight models.

### Industry Production Signal
- Full activation patching scales linearly with the number of candidate sites $\times$ prompt pairs, making exhaustive causal localization impractical for live production debugging or multi-turn agentic traces. Practitioners rarely have minimal single-token counterfactual pairs for real-world customer failures.

### Gap Diagnosis
- **Tension:** Exact causal patching gives gold-standard evidence on curated minimal pairs, but linear approximations (AtP) fail precisely at sharp attention gates where routing happens, and real production bugs rarely come packaged with clean single-token counterfactual twins.

---

## Pillar 4: `ioi-circuit-self-repair-and-faithfulness`
- **Fundamental Limit:** `boundary_constraint`

### Course / First-Principles Anchor
- **Primary Lecture Notes (Slides 20–24, pp. 20–26):** Exposes the **Head 9.6 anomaly**: despite writing `+1.18` logits directly toward the correct name, patching it yields `R = -0.03` (`[-0.04, -0.02]`). Worked Example D separates **redundancy (OR-gate backups)** from **compensation / self-repair ("Hydra effect"; McGrath et al., 2023; Rushing & Nanda, 2024)**, showing why **path patching** (holding downstream routes fixed) is required to distinguish them. Slide 21 documents two-layer **Induction Head** composition (`A B ... A -> B`). Slide 22 runs a disproof test (*both names repeated*): accuracy drops from `100%` to `86%` and mean logit difference shrinks by two-thirds (`3.72 -> 1.28`), confirming a bounded heuristic rather than general role-tracking. Slide 23 codifies Wang et al.'s three circuit criteria: **Faithfulness, Completeness, and Minimality**, plus out-of-template generalization.

### Academia Signal
- Demonstrates that neural networks are not brittle, minimal Boolean circuits: backup heads, LayerNorm rescaling, and self-repairing downstream MLPs/heads actively dampen single-component ablations. Academic benchmarks (MIB, Mueller et al., 2025; ACDC, Conmy et al., 2023) show that many published circuits satisfy faithfulness on one template yet fail completeness or collapse on slightly rephrased prompts.

### Industrial Lab Signal
- Recognizes that hand-crafted circuits like IOI (26 heads in GPT-2 Small) do not scale manually to frontier models; labs have pivoted toward automated circuit discovery and feature-level attribution graphs while retaining disproof/distribution-shift tests as the true litmus test of a mechanism.

### Industry Production Signal
- The Hydra / self-repair phenomenon is a major practical hazard for production **model patching, pruning, and safety unlearning**: ablating a single "harmful" head or component often triggers downstream backup components to restore the undesired behavior, giving engineers false confidence after naive ablation tests.

### Gap Diagnosis
- **Tension:** Single-site ablations systematically underestimate component importance under redundancy/self-repair, while full subset-completeness checks are combinatorially intractable. Moreover, passing faithfulness on a narrow template says nothing about cross-template or cross-model generalization.

---

## Pillar 5: `linear-representation-superposition-and-saes`
- **Fundamental Limit:** `boundary_constraint`

### Course / First-Principles Anchor
- **Primary Lecture Notes (Slides 25–28, pp. 26–33):** Because models store far more concepts than they have dimensions (e.g., 768 residual dimensions in GPT-2 Small), they pack sparse features as nearly orthogonal directions (**superposition**; Elhage et al., 2022), making individual MLP neurons **polysemantic**. Worked Example C places 3 features at $120^\circ$ in 2D ($\cos 120^\circ = -0.5$), showing ReLU filters interference when features are sparse but fails on collisions. **Sparse Autoencoders (SAEs)** recover overcomplete dictionaries ($f(x) = \text{ReLU}(W_{\text{enc}} x + b_{\text{enc}})$, L1 sparsity + unit decoder norms; Bricken et al., 2023: 512 neurons -> >4,000 features; Templeton et al., 2024: Claude 3 Sonnet 1M/4M/34M dictionaries including the multilingual/multimodal Golden Gate Bridge feature). Slide 27 explicitly names SAE pathologies: **reconstruction "dark matter"**, **feature splitting**, **feature absorption** (Chanin et al., 2024), and **nonlinear/circular features** (Engels et al., 2024: days of the week).
- **Primary Lecture Notes (Slide 32, pp. 36–37):** Reports Tigges et al. (Nov 10, 2026, Goodfire) showing that in an MoE model (`Qwen3.6-35B-A3B`), routed neurons themselves are surprisingly causally sparse (zeroing weakest 92% per input raises LM loss only 2.9%), concisely describable (69% of poles have one mode causing $\ge 90\%$ of ablation damage; mean ~2.8 modes), and predictable (95% judge discrimination; 73% ablation-damage recovery).

### Academia Signal
- Sharpens the theoretical boundaries of the Linear Representation Hypothesis (Park et al., 2024) and demonstrates non-1D/circular feature manifolds (Engels et al., 2024). Sharkey et al. (`arXiv:2501.16496`, Jan 2025) identify dictionary-learning identifiability, dark matter, and feature absorption as core unsolved methodological problems.

### Industrial Lab Signal
- Heavy investment in SAE scaling (TopK SAEs by Gao et al., 2024; JumpReLU SAEs by Rajamanoharan et al., 2024; Gemma Scope; Neuronpedia dashboards) alongside Goodfire's Nov 2026 reassessment showing that sparse MoE routing may naturally reduce polysemanticity and make native neurons viable units in certain architectures.

### Industry Production Signal
- Training and serving 34M-feature SAEs on frontier models is compute- and memory-intensive, and automated LLM-generated feature labels frequently over-generalize or miss subtle trigger conditions. Furthermore, if safety-critical computation lives in SAE "dark matter" (unreconstructed residual), SAE-based dashboards miss it entirely.

### Gap Diagnosis
- **Tension:** The field has not yet settled the fundamental unit of analysis (neurons vs. SAE latents vs. multidimensional subspaces vs. weight-space components). Labs can extract millions of visually plausible features, but without causal validation and dark-matter accounting, feature dictionaries risk becoming descriptive catalogs rather than faithful causal decompositions.

---

## Pillar 6: `transcoders-crosscoders-and-attribution-graphs`
- **Fundamental Limit:** `waiting_or_movement`

### Course / First-Principles Anchor
- **Primary Lecture Notes (Slide 27, pp. 31–32):** Introduces **transcoders** (Dunefsky, Chlenski, & Nanda, 2024) that imitate MLP blocks through a sparse feature bottleneck so feature-to-feature weights can be read directly, and **cross-layer attribution graphs** (Ameisen et al., 2025; Lindsey et al., 2025) showing multi-hop `"Dallas" -> "Texas" -> "Austin"` reasoning and forward poetry rhyme planning in Claude 3.5 Haiku.
- **Frontier Briefs (`anthropic-sparse-crosscoders-model-diffing.md`, `anthropic-circuit-tracing-biology-2025.md`):** Sparse Crosscoders (Oct 2024) use an L1-of-norms sparsity penalty to resolve cross-layer superposition, reveal cross-layer **feature drift**, simplify identity-relay chains, and perform **base-vs-chat model diffing**. Cross-Layer Transcoders (CLTs) power March 2025 attribution graphs and the May 2025 open-source **`circuit-tracer`** library (Hanna et al., BlackboxNLP 2025) on Gemma-2-2B and Llama-3.2-1B.

### Academia Signal
- Shows that per-layer SAEs fragment persistent features into redundant layer-by-layer copies, obscuring true circuit depth. Academic extensions (e.g., `circuit-tracer`, BlackboxNLP 2025) democratize CLT attribution graphs and probe-prompting automation, while stressing that replacement models still omit attention QK nonlinearities and carry non-zero reconstruction error nodes.

### Industrial Lab Signal
- Anthropic's *On the Biology of a Large Language Model* (March 2025) marks a major shift from toy models to tracing production-class behavior (Claude 3.5 Haiku) across 10 case studies: multi-hop reasoning, poetry planning, cross-lingual conceptual universality, arithmetic, medical diagnosis, hallucination/entity-familiarity circuits, refusal/jailbreaks, CoT faithfulness, and hidden-goal auditing.

### Industry Production Signal
- Attribution graphs remain **prompt-specific, offline forensic tools**: generating, pruning, and causally verifying a single prompt's graph requires substantial compute and human/agent analyst effort. They are valuable for post-mortem safety auditing and model diffing between checkpoints, not real-time inference guarding.

### Gap Diagnosis
- **Tension:** Replacement models make cross-layer feature interactions linearly legible, but the very linearizations that make graphs readable (freezing attention patterns and dropping error nodes) create a **faithfulness gap** between the replacement graph and the true model—making downstream causal perturbation in the *original* model mandatory.

---

## Pillar 7: `steering-concept-erasure-and-mechanistic-shaping`
- **Fundamental Limit:** `incentive_or_proxy_gap`

### Course / First-Principles Anchor
- **Primary Lecture Notes (Slides 29–30, 33–34, pp. 33–35, 37–40):** Moves from passive observation to active control:
  1. **Activation Steering** ($h' = h + \alpha v$; Turner et al., 2023; Rimsky et al., 2024) and **Directional Ablation** ($h' = h - (\hat{r}^\top h)\hat{r}$; Arditi et al., 2024 showing refusal is largely mediated by a single direction).
  2. **Feature Clamping** ($h' = h + (c - f_i(h)) d_i$; Golden Gate Claude at ~10x max activation, May 2024).
  3. **Weight Editing & Linear Erasure:** ROME (Meng et al., 2022) localizes factual MLP writes but fails multi-hop generalization; **LEACE** (Belrose et al., 2023) removes all *linear* detectability in closed form while leaving nonlinear readouts intact.
  4. **Mechanistic Shaping** (Fel et al., Nov 2026, `arXiv:2611.07071`; $\mathcal{L} = \mathcal{L}_{\text{task}} + \lambda \mathcal{L}_{\text{mech}}$) and RLFR (Goodfire, Feb 2026): distinguishes **expression** ($v \cdot z$) from **reliance** ($\langle \nabla_z s(z), v \rangle^2$). In GRPO Countdown, ordinary training gamed the reward within ~10 updates, while expression shaping kept 96–98% of solutions honest. Worked Example E proves two models can have identical expression (`3`) while having opposite reliance (`4` vs. `0`).

### Academia Signal
- Establishes rigorous mathematical limits on linear erasure (LEACE guarantees zero linear covariance, not zero mutual information) and demonstrates that localized weight edits (ROME/MEMIT) cause ripple inconsistencies and degradation under sequential edits. Formalizes the distinction between **concept presence (expression)** and **causal output dependence (reliance)**.

### Industrial Lab Signal
- Interpretability is transitioning from a diagnostic microscope into an active **training signal** (Goodfire's RLFR, Feb 2026; Fel et al.'s Mechanistic Shaping, Nov 2026; Oxford AIGI's PISCES concept erasure and gradient routing). Labs are exploring inference-time steering for rapid behavior prototyping and training-time shaping to prevent reward hacking.

### Industry Production Signal
- Production teams find inference-time steering vectors brittle: strong steering coefficients degrade general coherence/capabilities (as Golden Gate Claude vividly illustrated), and single-direction refusal ablation is easily exploited as an open-weight jailbreak ("abliteration"). Weight-space fact editing rarely beats RAG in production because of side effects and maintenance overhead.

### Gap Diagnosis
- **Tension:** Linear interventions (steering, directional ablation, LEACE) are cheap and compelling in demos, but they act on a single linear proxy direction. Under deployment diversity or adversarial prompts, either collateral capabilities suffer or un-erased nonlinear pathways bypass the intervention—making reliance-targeted training-time shaping promising, yet vulnerable to the optimization-pressure dynamics of Pillar 8.

---

## Pillar 8: `probe-monitors-reliance-and-safety-limits`
- **Fundamental Limit:** `incentive_or_proxy_gap`

### Course / First-Principles Anchor
- **Primary Lecture Notes (Slides 34–38, pp. 39–43):** Linear probes ($p(y=1|h) = \sigma(w^\top h + b)$) can act as cheap internal monitors—e.g., catching planted "sleeper agent" backdoors (Hubinger et al., 2024; MacDiarmid et al., 2024). However, **Goodhart's Law** strikes when training optimizes against a probe: gradient descent can rotate the concept direction, shift it to another layer, or re-encode it nonlinearly. In Fel et al.'s Countdown experiment, when gradients flowed through an attached probe, its balanced accuracy collapsed from **`0.98` to `0.57`** by update 150—yet a freshly refitted probe recovered **`0.97–0.98`** at every checkpoint. Baker et al. (2025, `arXiv:2503.11926`) observed the same obfuscation failure when penalizing visible bad reasoning in Chain-of-Thought. Slide 35 concludes: *"A quiet monitor, on its own, shows neither that a concept is gone nor that it is still there. Refit it and test."*
- **LearnMI & Oxford AIGI (`arXiv:2611.08438`):** Highlight the gap between **trained backdoors** (high linear salience, lookup structure) and **natural strategic deception** (diffuse, superposed, gradual), plus **operational silent failure modes** and **introspective confabulation / strategic misreporting**.

### Academia Signal
- Proves that optimizing against fixed internal monitors induces **representation obfuscation** rather than genuine elimination of undesirable reasoning. Emphasizes that **introspective self-reports** (models explaining their own internals) are vulnerable to confabulation, miscalibration, elicitation sensitivity, and strategic misreporting unless verified by causal intervention consistency (Oxford AIGI, Section 12.5).

### Industrial Lab Signal
- Labs increasingly deploy linear probes as lightweight defense-in-depth monitors (e.g., for bio/cyber misuse, sleeper-agent triggers, or alignment faking), while actively researching **gradient-isolated monitoring**, periodic probe refitting, and automated interpretability governance (guarding against error propagation and automation bias; Oxford AIGI Section 12.6).

### Industry Production Signal
- Production safety stacks face a severe operational dilemma: frozen probes drift silently across fine-tuning updates and distribution shifts (producing false negatives without raising alarms), while incorporating probe scores directly into RLHF/GRPO reward functions actively teaches the model to evade the monitor.

### Gap Diagnosis
- **Tension:** The core paradox of mechanistic safety is that **the moment an interpretability diagnostic becomes a training target, optimization pressure breaks its validity**. Bridging this gap requires strict separation between training signals and held-out audit monitors, mandatory post-training refitting, and combining mechanistic monitors with behavioral and architectural defenses rather than treating any single internal probe as a safety guarantee.
