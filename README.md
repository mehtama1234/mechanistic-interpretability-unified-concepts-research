# Mechanistic Interpretability — Unified Multi-University Concepts & Research Studio

> **Evidence Boundary & Review Gate:** Every survey, 5-Rung Why-Ladder + 3-Layer plain-language brief, research taxonomy entry, and CPU verification lab in this repository is pinned to verified local files with SHA-256 hashes. All files remain in `review_status: "draft_awaiting_meaning_review"` (`claims_allowed: false`) until a human reviewer completes Meaning Review (`Accept / Revise / Reject`).
>
> **Labeling Rule:** Numbers from our local CPU Python simulations are tagged `[Lab Check]`. Numbers reported in published papers or lecture slides are tagged `[Published Paper]`.

---

## Start Here: How a Language Model Works in 4 Steps

You do not need any prior machine learning or advanced math background to read this repository. A modern language model predicts the next word in a sentence using four literal arithmetic steps.

1. **Turn words into lists of numbers.** The model splits text into short word pieces (tokens). It looks up a fixed-length list of numbers (a vector) for each piece. In GPT-2 Small, each list holds 768 numbers.
2. **Pass the lists through repeated layers.** Each layer reads the current list of numbers for every word position and adds new numbers back into it. That running sum is called the **residual stream**.
3. **Move information across words, then process each word.** Every layer has two kinds of math blocks:
   - **Attention heads** compare words across positions to decide where to look (Query-Key scores) and what numbers to copy over (Output-Value writes).
   - **Feed-forward blocks** (multi-layer perceptrons, or MLPs) process one word position at a time. They check stored patterns and add matching numbers into the running sum.
   - Between blocks, a rescaling step (**layer normalization**) divides each list by its spread so the numbers stay within a steady range.
4. **Score every possible next word.** After the final layer, the model multiplies the last word's list of numbers against a vocabulary table. This produces one raw score (**logit**) for every word in its dictionary. A final step (**softmax**) converts those raw scores into percentages that add up to 100%.

**What this course asks:** A language model can output the right word for the wrong internal reason. Mechanistic interpretability measures the internal numbers, swaps them between paired inputs, and tests which exact internal steps caused the output.

---

## What Is Inside This Repository

This is a **12-week, evidence-pinned mechanistic interpretability curriculum and research repository**. It combines four university and open-research courses with 2024–2026 research papers.

- **Signal Desk Studio ([`site/index.html`](site/index.html))** — Full curriculum overview, 12-week roadmap, pillar cards with verified lab metrics, and an interactive **48-Subtopic Research Taxonomy Map** (`#sota-map`) with search and filtering.
- **Active Learning Workbench ([`site/learn.html`](site/learn.html))** — Plain-language study studio with 5-Rung Why-Ladders, transfer puzzles, and grading rubrics.
- **12 Deep Surveys ([`research/deep-surveys/`](research/deep-surveys/)) & 12 Plain-Language Briefs ([`mml/`](mml/))** — Each traces one topic down to one of the 6 fundamental limits (`information`, `waiting_or_movement`, `feedback_or_delay`, `sample_support`, `boundary_constraint`, or `incentive_or_proxy_gap`).
- **12 Deterministic CPU Verification Labs ([`labs/`](labs/))** — Zero-GPU Python scripts verifying every core mathematical mechanism. Results are saved in [`data/exports/lab-verification-results.json`](data/exports/lab-verification-results.json).
- **48-Subtopic Research Taxonomy ([`data/sota-taxonomy.json`](data/sota-taxonomy.json), [`analysis/sota/sota-taxonomy.md`](analysis/sota/sota-taxonomy.md))** — Maps 12 core topics × 4 subtopics into problem, solution approaches, fundamental limit, and open gap.
- **3-Lens Frontier Survey ([`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md))** — Separates academic theory, industrial lab work, production deployment limits, and the gap between them.
- **Worked Problem Sets & Code Guide ([`analysis/problem-sets/worked-problem-sets-and-code-labs.md`](analysis/problem-sets/worked-problem-sets-and-code-labs.md))** — Worked math problems and Python blueprints for `TransformerLens`, `SAELens`, `nnsight`, and `circuit-tracer`.
- **36-File NotebookLM Podcast Kit ([`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md))** — Clean writeups, source documents, and audio prompts across all 12 topics.

---

## 1. Source Provenance (SHA-256 Pinned)

Every claim and number traces to verified local files cataloged in [`data/papers-ledger.json`](data/papers-ledger.json) (**13 local ingested files + 60 cited papers**), [`raw-material/companion-courses/index.json`](raw-material/companion-courses/index.json), and [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json).

### Primary Lecture Notes & Stanford CS 221M (Spring 2026)

| Source | Local Path | Scope | Size / Pages | SHA-256 (prefix) |
|---|---|---|---|---|
| **Primary Lecture Notes (PDF)** — Slides 1–39 | `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.pdf` | `complete_source_read` | 203,166 B / 43 pp. | `6b914839f84671a4...` |
| **Primary Lecture Notes (Extracted Text)** | `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` | `complete_source_read` | 59,591 B / 43 pp. | `4e947840d5963dc0...` |
| **CS 221M Syllabus** | `raw-material/auto-ingested/syllabus.txt` | `complete_source_read` | 4,059 B / 2 pp. | `827f78c5cb5c9f47...` |
| **CS 221M Final Project Spec** | `raw-material/auto-ingested/final-project.txt` | `complete_source_read` | 4,092 B / 2 pp. | `68b5c4e698d23a1a...` |
| **CS 221M Deck 02** — Review of Language Models | `raw-material/auto-ingested/02-slides.txt` | `selected_sections_read` | 6,832 B / 41 pp. | `93d03e75e1565cd9...` |
| **CS 221M Deck 03** — Behavioral Evaluation & Shortcuts | `raw-material/auto-ingested/03-slides.txt` | `selected_sections_read` | 11,689 B / 45 pp. | `4eb5804de42ae821...` |
| **CS 221M Deck 04** — Probes & Linear Representations | `raw-material/auto-ingested/04-slides.txt` | `selected_sections_read` | 8,471 B / 38 pp. | `aed3c99591375c03...` |
| **CS 221M Deck 05** — Causal Intervention Framework (Geiger) | `raw-material/auto-ingested/05-slides.txt` | `selected_sections_read` | 6,646 B / 36 pp. | `b04db55be3db35bd...` |
| **CS 221M Deck 06** — Targeted Interventions (Linear Erasure, Fact Editing, Steering) | `raw-material/auto-ingested/06-slides.txt` | `selected_sections_read` | 9,143 B / 36 pp. | `ed92483ee158b89c...` |
| **CS 221M Deck 08** — Causal Mediation Analysis | `raw-material/auto-ingested/08-slides.txt` | `selected_sections_read` | 7,052 B / 45 pp. | `c7238a9b835ad74f...` |
| **CS 221M Deck 09** — Designing Paired Inputs & Subspace Alignment | `raw-material/auto-ingested/09-slides.txt` | `selected_sections_read` | 12,017 B / 50 pp. | `ed9c7dfee06cebb2...` |

### Companion Courses (3) & Frontier Sources (4)

| Category | Source | Local Path | SHA-256 (prefix) |
|---|---|---|---|
| **Companion Course** | **ARENA Chapter 1** (`TransformerLens`, `SAELens`, `nnsight`, name-copying, delayed generalization, OthelloGPT) | `raw-material/companion-courses/arena-chapter1-mech-interp.md` | `edeccd788693a846...` |
| **Companion Course** | **Learn Mechanistic Interpretability** (87 articles, 17 blocks) | `raw-material/companion-courses/learn-mech-interp-textbook.md` | `07b56ba9a611d2d2...` |
| **Companion Course** | **Stanford CS 221M (Spring 2026)** Curriculum Synthesis | `raw-material/companion-courses/stanford-cs221m-spring-2026.md` | `65e3fffde3af87e4...` |
| **Frontier Source** | **Anthropic Circuit Tracing & Biology of an LLM** (2025) | `raw-material/frontier-sources/anthropic-circuit-tracing-biology-2025.md` | `1f58dd0d590af125...` |
| **Frontier Source** | **Anthropic Sparse Crosscoders & Model Diffing** (2024) | `raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md` | `59fd2b1c9e1108c6...` |
| **Frontier Source** | **Oxford AIGI — Understanding AI from the Inside** (`arXiv:2611.08438`) | `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md` | `e2e98d5464352acb...` |
| **Frontier Source** | **Sharkey et al. — Open Problems in Mechanistic Interpretability** (`arXiv:2501.16496`) | `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` | `2e241c5188477501...` |

---

## 2. Unified 12-Week Lecture & Lab Structure

Read the full week-by-week syllabus in [`analysis/syllabus/unified-course-lecture-structure.md`](analysis/syllabus/unified-course-lecture-structure.md).

| Week | Module Title | Primary Slides (Pages) | Pillar Mapping | Zero-GPU Verification Lab | Fundamental Limit |
|---|---|---|---|---|---|
| **Week 1** | Shortcuts, Evidence Ladder & Name-Copying Benchmark | Slides 1–6 (pp. 1–6) | `evidence-hierarchy-and-shortcuts` | `lab01_evidence_hierarchy_and_shortcuts.py` | `information` |
| **Week 2** | Additive Vector Stream, Attention Circuits & Readout Lenses | Slides 7–14 (pp. 7–15) | `residual-stream-and-qk-ov-circuits` | `lab02_residual_stream_and_qk_ov_circuits.py` | `information` |
| **Week 3** | Activation Swapping, Gradient Estimates & Causal Alignment | Slides 15–19 (pp. 15–20) | `activation-patching-and-causal-abstraction` | `lab03_activation_patching_and_causal_abstraction.py` | `feedback_or_delay` |
| **Week 4** | Name-Copying Circuit, Downstream Self-Repair & Circuit Tests | Slides 20–24 (pp. 20–26) | `ioi-circuit-self-repair-and-faithfulness` | `lab04_ioi_circuit_self_repair_and_faithfulness.py` | `boundary_constraint` |
| **Week 5** | Linear Directions, Packed Concepts & Sparse Autoencoders | Slides 25–28 (pp. 26–33) | `linear-representation-superposition-and-saes` | `lab05_linear_representation_superposition_and_saes.py` | `boundary_constraint` |
| **Week 6** | Layer-to-Layer Sparse Maps, Cross-Model Diffs & Attribution Graphs | Slide 27 (pp. 31–32) + Frontier | `transcoders-crosscoders-and-attribution-graphs` | `lab06_transcoders_crosscoders_and_attribution_graphs.py` | `waiting_or_movement` |
| **Week 7** | Vector Steering, Direction Removal, Value Pinning & Linear Erasure | Slides 29–30 (pp. 33–35) | `steering-concept-erasure-and-mechanistic-shaping` | `lab07_steering_concept_erasure_and_mechanistic_shaping.py` | `incentive_or_proxy_gap` |
| **Week 8** | Routed Expert Neurons & Training-Time Internal Shaping | Slides 31–34 (pp. 35–40) | `steering-concept-erasure-and-mechanistic-shaping` | `lab07` + Reliance-vs-Expression Check | `incentive_or_proxy_gap` |
| **Week 9** | Internal Readout Monitors Under Training Pressure & Safety Limits | Slides 34–36 (pp. 39–42) | `probe-monitors-reliance-and-safety-limits` | `lab08_probe_monitors_reliance_and_safety_limits.py` | `incentive_or_proxy_gap` |
| **Week 10** | Synthesis, Six Research Approaches & Testing Claims of Understanding | Slides 37–39 (pp. 42–43) + AIGI | Cross-Pillar Synthesis | Full 12-Lab Suite + Paper Replication | All 6 Limits |
| **Week 11** | **Frontier I:** Delayed Generalization, Training Dynamics & Model Diffing | Wave 3 Frontier + CS 221M Wk 8 | `induction-heads-grokking-and-learning-dynamics`, `model-diffing-memorization-and-unlearning` | `lab09` & `lab10` + Worked Problems 9–10 | `feedback_or_delay`, `sample_support` |
| **Week 12** | **Frontier II:** Hidden-State Decoding, Weight Splitting & Evaluation Benchmarks | Wave 3 Frontier (2025–2026) | `hidden-state-decoding-and-feature-geometry`, `weight-space-interpretability-and-eval-benchmarks` | `lab11` & `lab12` + Worked Problems 11–12 | `information`, `incentive_or_proxy_gap` |

---

## 3. Twelve Thematic Pillars & Zero-GPU Lab Verification Table

All 12 labs run deterministically on CPU via `python3 labs/run_all_labs.py`. They write exact outputs to [`data/exports/lab-verification-results.json`](data/exports/lab-verification-results.json). Every metric in the right column below is a `[Lab Check]`.

| # | Pillar, Deep Survey & Plain-Language Brief | Fundamental Limit | CPU Lab | Verified `[Lab Check]` Key Metrics |
|---|---|---|---|---|
| **01** | **Evidence Ladder & Shortcut Learning** ([Survey](research/deep-surveys/evidence-hierarchy-and-shortcuts.md) · [Brief](mml/evidence-hierarchy-and-shortcuts.md)) | `information` | [`lab01`](labs/lab01_evidence_hierarchy_and_shortcuts.py) | Shortcut in-distribution accuracy `0.9475` vs. new-hospital `0.1575`; passive lung readout `1.00`; causal lung edit flips `0.00` vs. tag edit `1.00`; raw score gap `3` gives `95.26%` |
| **02** | **Additive Vector Stream & Attention Circuits** ([Survey](research/deep-surveys/residual-stream-and-qk-ov-circuits.md) · [Brief](mml/residual-stream-and-qk-ov-circuits.md)) | `information` | [`lab02`](labs/lab02_residual_stream_and_qk_ov_circuits.py) | Worked Ex. B attention weight `88.08%` Mary vs. `11.92%` John; uncalibrated Layer 9 readout peak `2.6883` vs. final `0.4226`; frozen-scale direct attribution error `0.0`; Head 8.6 direct credit `0.0` |
| **03** | **Activation Swapping & Causal Alignment** ([Survey](research/deep-surveys/activation-patching-and-causal-abstraction.md) · [Brief](mml/activation-patching-and-causal-abstraction.md)) | `feedback_or_delay` | [`lab03`](labs/lab03_activation_patching_and_causal_abstraction.py) | Head 9.9 exact swap recovery `R = 0.2226`; wrong-position Head 0.1 at end token `R = 0.0`; gradient-estimate error near sharp percentage gate `0.8534`; aligned subspace swap accuracy `1.00` vs. misaligned `0.3333` |
| **04** | **Name-Copying Circuit, Self-Repair & Circuit Tests** ([Survey](research/deep-surveys/ioi-circuit-self-repair-and-faithfulness.md) · [Brief](mml/ioi-circuit-self-repair-and-faithfulness.md)) | `boundary_constraint` | [`lab04`](labs/lab04_ioi_circuit_self_repair_and_faithfulness.py) | Head 9.6 direct score swing `+2.40` vs. total swap `R = -0.0299` vs. path-frozen swap `R = +0.305`; incomplete circuit faithfulness `1.0` with completeness gap `3.40`; distribution shift cuts margin by `65.59%` |
| **05** | **Linear Directions, Packed Concepts & Sparse Autoencoders** ([Survey](research/deep-surveys/linear-representation-superposition-and-saes.md) · [Brief](mml/linear-representation-superposition-and-saes.md)) | `boundary_constraint` | [`lab05`](labs/lab05_linear_representation_superposition_and_saes.py) | Three 120-degree directions in 2D have cross-talk `-0.5`, giving zero-clamp false positive `0.0` (1 active) and collision error `0.3333` (2 active); sparse autoencoder 2-active leftover error ratio `0.0216` |
| **06** | **Layer-to-Layer Sparse Maps & Attribution Graphs** ([Survey](research/deep-surveys/transcoders-crosscoders-and-attribution-graphs.md) · [Brief](mml/transcoders-crosscoders-and-attribution-graphs.md)) | `waiting_or_movement` | [`lab06`](labs/lab06_transcoders_crosscoders_and_attribution_graphs.py) | Dallas-to-Texas edge `1.10`; Texas-to-Austin predicted drop `2.52` vs. low-error actual drop `2.508` (faithfulness `0.9479`); high leftover error drops faithfulness to `0.5322` |
| **07** | **Steering, Linear Erasure & Internal Shaping** ([Survey](research/deep-surveys/steering-concept-erasure-and-mechanistic-shaping.md) · [Brief](mml/steering-concept-erasure-and-mechanistic-shaping.md)) | `incentive_or_proxy_gap` | [`lab07`](labs/lab07_steering_concept_erasure_and_mechanistic_shaping.py) | 10x value-pinning drift `2.85` vs. mild steering `0.30`; after linear erasure, linear readout accuracy drops to `0.50` while nonlinear readout stays `1.00`; reliance shaping cuts output reliance to `0.0` while keeping presence at `3.0` |
| **08** | **Internal Readout Monitors & Safety Limits** ([Survey](research/deep-surveys/probe-monitors-reliance-and-safety-limits.md) · [Brief](mml/probe-monitors-reliance-and-safety-limits.md)) | `incentive_or_proxy_gap` | [`lab08`](labs/lab08_probe_monitors_reliance_and_safety_limits.py) | Worked Ex. E presence `3.0` (both models) vs. reliance `4.0` (Model A) and `0.0` (Model B); 92.44-degree rotation drops frozen monitor accuracy `0.985 -> 0.475`, while a refitted monitor recovers `0.985` |
| **09** | **Induction Heads, Delayed Generalization & Training Dynamics** ([Survey](research/deep-surveys/induction-heads-grokking-and-learning-dynamics.md) · [Brief](mml/induction-heads-grokking-and-learning-dynamics.md)) | `feedback_or_delay` | [`lab09`](labs/lab09_induction_heads_grokking_and_learning_dynamics.py) | Exact 3-frequency mod-23 addition circuit hits `100%` on all 529 pairs (mean margin `1.6894`); weight decay drives test accuracy `0.0528 -> 1.0` while memorization weight norm drops `17.983 -> 0.077` |
| **10** | **Model Diffing, Memorization & Unlearning** ([Survey](research/deep-surveys/model-diffing-memorization-and-unlearning.md) · [Brief](mml/model-diffing-memorization-and-unlearning.md)) | `sample_support` | [`lab10`](labs/lab10_model_diffing_memorization_and_unlearning.py) | Shared cross-model sparse map separates shared (`0.50`, `0.5003`), chat-only (`0.999`), and base-only (`0.0017`) features; rank-one fact edit flips exact prompt (`1.0`) while multi-hop prompt stays stale (`1.0`); paraphrase cuts memorization score `1.0 -> 0.15` |
| **11** | **Hidden-State Decoding & Non-Linear Feature Shapes** ([Survey](research/deep-surveys/hidden-state-decoding-and-feature-geometry.md) · [Brief](mml/hidden-state-decoding-and-feature-geometry.md)) | `information` | [`lab11`](labs/lab11_hidden_state_decoding_and_feature_geometry.py) | On rotated middle-layer states, direct vocabulary readout drops to `46.7%` while contextual prompt decoding recovers `100%` (null control `30.8%`); on 12 cyclic months, a 1D line readout gets `22.5%` vs. `99.2%` for a 2D plane |
| **12** | **Weight-Space Splitting & Evaluation Benchmarks** ([Survey](research/deep-surveys/weight-space-interpretability-and-eval-benchmarks.md) · [Brief](mml/weight-space-interpretability-and-eval-benchmarks.md)) | `incentive_or_proxy_gap` | [`lab12`](labs/lab12_weight_space_interpretability_and_eval_benchmarks.py) | Rank-1 weight splitting achieves `0.0` weight error, `37.5%` target compute cost, and exact memorization removal (`2.0 -> 0.0`, `0.0` drift); supervised subspace alignment hits `1.0` swap accuracy vs. raw neurons `0.635` and sparse autoencoders `0.565` |

---

## 4. Interactive Views, Whitepaper, Slide Deck & Visuals

- **Interactive 48-Subtopic Taxonomy Map:** Open [`site/index.html`](site/index.html) (`#sota-map`) to search and filter all 48 subtopics. Data file: [`data/sota-taxonomy.json`](data/sota-taxonomy.json). Markdown version: [`analysis/sota/sota-taxonomy.md`](analysis/sota/sota-taxonomy.md).
- **3-Lens Frontier Survey:** Read [`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md) for academic, lab, and production comparisons across all 12 pillars.
- **Active Learning Workbench:** Open [`site/learn.html`](site/learn.html) to practice all 12 plain-language briefs and transfer puzzles.
- **36-File NotebookLM Podcast Kit:** Browse [`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md) for 12 pillars × 3 files (`*-clean-writeup.md`, `*-notebooklm-source.md`, `*-podcast-prompt.txt`).
- **Conference Whitepaper:**
  - Markdown: [`whitepaper/mechanistic-interpretability-big-picture-whitepaper.md`](whitepaper/mechanistic-interpretability-big-picture-whitepaper.md)
  - Printable HTML: [`site/whitepaper.html`](site/whitepaper.html)
- **18-Slide Conference Keynote Deck:**
  - Presenter Script: [`slides/conference-keynote-deck.md`](slides/conference-keynote-deck.md)
  - Interactive Slide Deck: [`site/deck.html`](site/deck.html)
- **Architectural Diagrams:**
  - `assets/illustrations/mech_interp_big_picture_25d.jpg` (Additive Vector Stream, Direct Value Pinning, and Sparse Concept Splitting)
  - `assets/illustrations/mech_interp_probe_rotation_25d.jpg` (92.44-Degree Direction Rotation Away From a Frozen Readout)
  - `assets/illustrations/mech_interp_sota_frontier_25d.jpg` (Frequency-Based Addition, Cross-Layer Attribution Graph, Circular Feature Layout, and Rank-1 Weight Splitting)

---

## 5. Reproducible Local Verification

```bash
# Run all 12 deterministic CPU labs and regenerate data/exports/lab-verification-results.json
python3 labs/run_all_labs.py
```

---

## 6. Evidence Boundaries

1. **Draft Status Until Human Meaning Review:** All 12 plain-language briefs, deep surveys, taxonomy entries, and web views stay in `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` until a human completes Meaning Review (`Accept / Revise / Reject`).
2. **Scope of CPU Verification Labs:** The 12 Python labs in [`labs/`](labs/) are small, deterministic CPU simulations. They test exact mathematical mechanisms—such as percentage-gate flattening, scale-factor freezing, gradient-estimate error, downstream self-repair, 120-degree concept packing, leftover reconstruction error, nonlinear residual recovery, and direction rotation under training pressure. They do not replace full-scale GPU experiments on billion-parameter models.
3. **No Unpinned Claims:** Every metric, slide reference, and paper citation links back to a local SHA-256 pinned file listed in [`data/papers-ledger.json`](data/papers-ledger.json) and `raw-material/`.
