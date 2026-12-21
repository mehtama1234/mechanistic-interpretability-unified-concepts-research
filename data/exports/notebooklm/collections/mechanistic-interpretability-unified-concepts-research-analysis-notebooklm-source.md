# mechanistic-interpretability-unified-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-21`) | Files: 4

## Source: `analysis/problem-sets/worked-problem-sets-and-code-labs.md`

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
   $$R = \frac{\text{LD}_{\text{patche

## Source: `analysis/sota/sota-taxonomy.md`

# Mechanistic Interpretability — 48-Subtopic Research Taxonomy

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | `inspection_scope: "complete_source_read"`
> **Source JSON:** `data/sota-taxonomy.json` | **SHA-256 Ledger:** `data/papers-ledger.json`
> **Labeling Rule:** Numbers from local CPU simulations are tagged `[Lab Check]`. Numbers from published papers or lecture slides are tagged `[Published Paper]`.

## Overview (12 Canonical Topics × 4 Subtopics = 48 Subtopics)

| # | Topic ID | Topic | Fundamental Limit | Subtopics |
|---|---|---|---|---|
| 01 | `evidence-hierarchy-and-shortcuts` | Evidence Ladder & Shortcut Learning | `information` | 01.1 Shortcut Learning; 01.2 Five-Rung Evidence Ladder; 01.3 Raw Score Gap vs. Percentages; 01.4 Testing Claims of Understanding |
| 02 | `residual-stream-and-qk-ov-circuits` | Additive Vector Stream & Attention Circuits | `waiting_or_movement` | 02.1 Residual Stream & Scale Freezing; 02.2 Query-Key & Output-Value Splitting; 02.3 Head Composition & Induction Heads; 02.4 Layer Readouts & Direct Attribution |
| 03 | `activation-patching-and-causal-abstraction` | Activation Swapping & Causal Alignment | `information` | 03.1 Paired-Input Activation Swapping; 03.2 Fast Gradient Swap Estimates; 03.3 Path Freezing & Mediation Analysis; 03.4 Causal Alignment & Subspace Search |
| 04 | `ioi-circuit-self-repair-and-faithfulness` | Name-Copying Circuit, Self-Repair & Circuit Tests | `feedback_or_delay` | 04.1 Multi-Class Name-Copying Circuit; 04.2 Direct vs. Total Effect & Self-Repair; 04.3 Faithfulness, Completeness & Minimality; 04.4 Automated Circuit Discovery & Benchmarks |
| 05 | `linear-representation-superposition-and-saes` | Linear Directions, Packed Concepts & Sparse Autoencoders | `boundary_constraint` | 05.1 Linear Directions & Circular Exceptions; 05.2 Concept Packing & Phase Transitions; 05.3 Sparse Autoencoder Variants; 05.4 Routed Expert Neurons vs. Dictionaries |
| 06 | `transcoders-crosscoders-and-attribution-graphs` | Layer-to-Layer Sparse Maps & Attribution Graphs | `boundary_constraint` | 06.1 Feed-Forward Transcoders; 06.2 Sparse Feature Circuits & Graphs; 06.3 Multi-Hop Recall & Forward Planning; 06.4 Cross-Layer & Cross-Model Crosscoders |
| 07 | `steering-concept-erasure-and-mechanistic-shaping` | Steering, Linear Erasure & Internal Shaping | `incentive_or_proxy_gap` | 07.1 Vector Steering & Direction Removal; 07.2 Sparse Feature Value Pinning; 07.3 Rank-One Fact Editing & Linear Erasure; 07.4 Training-Time Internal Shaping |
| 08 | `probe-monitors-reliance-and-safety-limits` | Internal Readout Monitors & Safety Limits | `incentive_or_proxy_gap` | 08.1 Linear Readouts & Backdoor Monitoring; 08.2 Presence vs. Output Reliance; 08.3 Goodharting & Direction Rotation; 08.4 Reasoning Hiding & Scaling Limits |
| 09 | `induction-heads-grokking-and-learning-dynamics` | Induction Heads, Delayed Generalization & Training Dynamics | `feedback_or_delay` | 09.1 Induction Head Phase Changes; 09.2 Modular Addition Frequency Circuit; 09.3 Singular Learning Theory & Complexity Drop; 09.4 Asynchronous Pretraining Transitions |
| 10 | `model-diffing-memorization-and-unlearning` | Model Diffing, Memorization & Unlearning | `sample_support` | 10.1 Cross-Model Sparse Diffing; 10.2 Localized Fact Editing & Ripple Failures; 10.3 Counterfactual Memorization & Overwriting; 10.4 Machine Unlearning vs. Output Masking |
| 11 | `hidden-state-decoding-and-feature-geometry` | Hidden-State Decoding & Feature Shapes | `information` | 11.1 Prompt-Based State Decoding (Patchscopes); 11.2 Natural-Language State Explainers; 11.3 Circular & Multi-Dimensional Shapes; 11.4 Browser-Based Hidden-State Decoding |
| 12 | `weight-space-interpretability-and-eval-benchmarks` | Weight-Space Splitting & Evaluation Benchmarks | `incentive_or_proxy_gap` | 12.1 Stochastic Parameter Decomposition (SPD); 12.2 Targeted Parameter Decomposition (tPD); 12.3 Causal Benchmark Tracks (MIB); 12.4 Dictionary Suites & Variance Analysis |

---

## 01. Evidence Ladder & Shortcut Learning (`evidence-hierarchy-and-shortcuts`)

- **Fundamental Limit:** `information`
- **Core Question:** Why can two models reach the same test accuracy using different internal rules, and what separates correlation from causal proof?

### 01.1 Right Answer, Wrong Reason (Shortcut Learning)
- **What Happens & Problem:** High test accuracy cannot separate true task logic from spurious cues. A chest X-ray mode

## Source: `analysis/survey/themes-and-3-lens-survey.md`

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
- **What happens:** Every attention and feed-forward (MLP) block in a transformer adds its output vector onto one running sum (the residual stream): $x^{(L)} = x^{(0)} + \sum \text{Attn}_\ell + \sum \text{MLP}_\ell$ (768 numbers, 12 layers, 144 heads, 3,072 feed-forward neurons per layer in GPT-2 Small; Slides 7–14). Attenti

## Source: `analysis/syllabus/unified-course-lecture-structure.md`

# Unified 12-Week Multi-University Course & Lecture Structure: Mechanistic Interpretability

> **Review Gate:** This syllabus stays in `review_status: "draft_awaiting_meaning_review"` (`claims_allowed: false`) until a human completes Meaning Review (`Accept / Revise / Reject`).
>
> **Labeling Rule:** Numbers from our local CPU Python simulations are tagged `[Lab Check]`. Numbers reported in published papers or lecture slides are tagged `[Published Paper]`.
>
> **Provenance & Evidence Pinning:** Every slide range, reading, and number below traces to verified local files:
> - **Primary Lecture Notes (43 pages, 39 slides):** `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (`sha256: 4e947840d5963dc0faec529a04f1ebd7d44691370fd1461853341194bbffb66b`)
> - **Stanford CS 221M (Spring 2026):** `raw-material/auto-ingested/syllabus.txt` (`sha256: 827f78c5...`), `02-slides.txt`–`09-slides.txt`, `final-project.txt`, and `raw-material/companion-courses/stanford-cs221m-spring-2026.md`
> - **ARENA Chapter 1:** `raw-material/companion-courses/arena-chapter1-mech-interp.md`
> - **Learn Mechanistic Interpretability:** `raw-material/companion-courses/learn-mech-interp-textbook.md`
> - **External Frontier Anchors:** Oxford AIGI (`arXiv:2611.08438`), Anthropic Circuit Tracing / Biology (March & May 2025), Sharkey et al. (`arXiv:2501.16496`), Anthropic Sparse Crosscoders (Oct 2024), plus verified 2025–2026 papers (`arXiv:2508.15841`, `arXiv:2603.29262`, `arXiv:2401.06102`, `arXiv:2412.08686v2`, `arXiv:2512.15674v2`, `arXiv:2611.28487`, `arXiv:2506.20790`, `arXiv:2607.13047`, `arXiv:2504.13151`, `arXiv:2510.00845v4`).

---

## Start Here: How a Language Model Works in 4 Steps

This course assumes zero prior machine learning or advanced math background. A transformer language model predicts the next word using four literal arithmetic steps.

1. **Turn text into lists of numbers.** The model splits text into short word pieces (tokens). It maps each piece to a fixed-length list of numbers (a vector). In GPT-2 Small, each list has 768 numbers.
2. **Add updates across layers.** Each layer reads the list of numbers for every word position and adds new numbers onto it. This running sum is called the **residual stream**.
3. **Copy across words, then process each word.** Every layer has two math blocks:
   - **Attention heads** compare pairs of words to choose where to look (Query-Key scores) and what numbers to copy over (Output-Value writes).
   - **Feed-forward blocks** (multi-layer perceptrons, or MLPs) process one word position at a time. They match stored patterns and add numbers into the running sum.
   - A rescaling step (**layer normalization**) divides each list by its spread so values stay within a stable range.
4. **Score the next word.** After the final layer, the model multiplies the last word's list against a vocabulary table. That gives one raw score (**logit**) per dictionary word. A final step (**softmax**) turns raw scores into percentages summing to 100%.

**Course Goal:** Learn how to read internal numbers, swap them between paired inputs, and test which exact arithmetic steps caused a model's output.

---

## 1. Curriculum Design: Why Five Sources Combine Into 12 Weeks

Each source contributes one required layer of evidence:

1. **Primary 43-Page Lecture Notes (Slides 1–39):** Follows one concrete task—picking the non-repeated name in a sentence ("When Mary and John went to the store, John gave a book to [Mary]") in GPT-2 Small across 160 paired prompts. It moves from passive readouts to causal swaps, then covers linear directions, sparse autoencoders, steering, routed expert neurons (Nov 2026), training-time shaping (Nov 2026), and monitor evasion.
2. **Stanford CS 221M (Spring 2026):** Adds formal causal intervention rules (Icard, Geiger, Zur, Huang). It separates passive readouts from causal swaps, covers paired-input design, teaches subspace alignment search, and analyzes training-data memorization.
3. **ARENA Chapter 1:** Adds hands-on Python exercises using `TransformerLens`, `SAELens`, and `nnsight` for copying heads, name-copying circuits, modular addition, OthelloGPT, and task vectors.
4. **Learn Mechanistic Interpretability (87 articles, 17 blocks):** Adds reference chapters on calibrated layer readouts, linear concept erasure, prompt-based state decoding, model comparison, weight splitting, refusal directions, and backdoor detection.
5. **Oxford AIGI (`arXiv:2611.08438`) & 2025–2026 Papers:** Ad
