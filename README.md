# Opening a Language Model Without Fooling Ourselves

*A plain-language, first-principles mechanistic interpretability course and research studio.*

> **Evidence Boundary & Review Gate:** Every survey, plain-language brief, research map entry, and local Python check in this repository is pinned to verified local files with SHA-256 hashes. All files remain in `review_status: "draft_awaiting_meaning_review"` (`claims_allowed: false`) until a human reviewer completes Meaning Review (`Accept / Revise / Reject`).
>
> **Labeling Rule:** Numbers from local CPU Python simulations are tagged `[Lab Check]`. Numbers reported in published papers or lecture slides are tagged `[Published Paper]`.

---

## Every Next-Word Prediction Comes From One Running List of Numbers That Layers Only Add To

You do not need prior machine-learning or advanced mathematics background to read this repository. A modern language model predicts the next word in a sentence by repeating a small set of literal arithmetic operations:

- **Word lookup turns text into lists of numbers.** The model splits text into short word pieces (tokens) and looks up a fixed-length list of numbers (a vector) for each piece. In GPT-2 Small, each list holds 768 numbers.
- **Layers add to one running sum instead of overwriting it.** Each layer reads the current list of numbers for every word position and adds new numbers back into it. That running sum is called the **residual stream**.
- **Attention moves numbers across words; per-word blocks process each position alone.** Attention heads compare words across positions to decide where to look and what numbers to copy over. Feed-forward blocks (MLPs) process one word position at a time, checking stored patterns and adding matching numbers into the running sum. Between blocks, a re-scaling step (layer normalization) divides each list by its spread so values stay balanced.
- **A final vocabulary table scores every possible next word.** After the last layer, the model multiplies the final word's number list against a vocabulary table to produce one raw score (**logit**) per word, then converts those raw scores into percentages summing to 100%.

**The surprising truth at the heart of this course:** A language model can give the right answer for a completely broken reason. Reading its internal numbers only proves correlation until you edit them and watch the answer change.

---

## What You Will Find in This Studio

This curriculum combines university lecture notes and open-research courses with recent mechanistic interpretability papers around one goal: separating real internal rules from fragile shortcuts and passive illusions.

- **Signal Desk Studio ([`site/index.html`](site/index.html))** — Plain-language overview, curriculum roadmap, core mechanisms with local verification notes, and an interactive **Research Map** (`#sota-map`) with search and filtering.
- **Active Learning Workbench ([`site/learn.html`](site/learn.html))** — Plain-language study studio with causal explanations, transfer puzzles, and grading rubrics.
- **Deep Surveys ([`research/deep-surveys/`](research/deep-surveys/)) & Plain-Language Briefs ([`mml/`](mml/))** — Each topic traces a concrete failure mode down to its underlying mathematical limit (`information`, `waiting_or_movement`, `feedback_or_delay`, `sample_support`, `boundary_constraint`, or `incentive_or_proxy_gap`).
- **Deterministic CPU Verification Labs ([`labs/`](labs/))** — Zero-GPU Python scripts that reproduce each core mechanism locally and save outputs to [`data/exports/lab-verification-results.json`](data/exports/lab-verification-results.json).
- **Research Taxonomy ([`data/sota-taxonomy.json`](data/sota-taxonomy.json), [`analysis/sota/sota-taxonomy.md`](analysis/sota/sota-taxonomy.md))** — Organizes core mechanisms by research problem, solution approaches, governing limit, and open gap.
- **Three-Lens Frontier Survey ([`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md))** — Separates academic theory, industrial lab recipes, production deployment limits, and the gap between them.
- **Worked Problem Sets & Code Guide ([`analysis/problem-sets/worked-problem-sets-and-code-labs.md`](analysis/problem-sets/worked-problem-sets-and-code-labs.md))** — Worked math problems and Python blueprints for `TransformerLens`, `SAELens`, `nnsight`, and `circuit-tracer`.
- **Audio & Study Kit ([`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md))** — Clean writeups, source documents, and audio prompts across the curriculum.

---

## Primary Lecture Notes and Frontier Papers Pinned by Hash

Every claim and published figure traces to verified local files cataloged in [`data/papers-ledger.json`](data/papers-ledger.json), [`raw-material/companion-courses/index.json`](raw-material/companion-courses/index.json), and [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json).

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

### Companion Courses & Frontier Sources

| Category | Source | Local Path | SHA-256 (prefix) |
|---|---|---|---|
| **Companion Course** | **ARENA Chapter 1** (`TransformerLens`, `SAELens`, `nnsight`, name-copying, delayed generalization, OthelloGPT) | `raw-material/companion-courses/arena-chapter1-mech-interp.md` | `edeccd788693a846...` |
| **Companion Course** | **Learn Mechanistic Interpretability** | `raw-material/companion-courses/learn-mech-interp-textbook.md` | `07b56ba9a611d2d2...` |
| **Companion Course** | **Stanford CS 221M (Spring 2026)** Curriculum Synthesis | `raw-material/companion-courses/stanford-cs221m-spring-2026.md` | `65e3fffde3af87e4...` |
| **Frontier Source** | **Anthropic Circuit Tracing & Biology of an LLM** (2025) | `raw-material/frontier-sources/anthropic-circuit-tracing-biology-2025.md` | `1f58dd0d590af125...` |
| **Frontier Source** | **Anthropic Sparse Crosscoders & Model Diffing** (2024) | `raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md` | `59fd2b1c9e1108c6...` |
| **Frontier Source** | **Oxford AIGI — Understanding AI from the Inside** (`arXiv:2611.08438`) | `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md` | `e2e98d5464352acb...` |
| **Frontier Source** | **Sharkey et al. — Open Problems in Mechanistic Interpretability** (`arXiv:2501.16496`) | `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` | `2e241c5188477501...` |

---

## How the Curriculum Builds From Surface Shortcuts to Weight-Level Verification

Read the full week-by-week syllabus in [`analysis/syllabus/unified-course-lecture-structure.md`](analysis/syllabus/unified-course-lecture-structure.md).

| Stage | Core Question & Topic | Primary Slides (Pages) | Pillar Mapping | Zero-GPU Verification Lab | Fundamental Limit |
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
| **Week 10** | Synthesis, Research Approaches & Testing Claims of Understanding | Slides 37–39 (pp. 42–43) + AIGI | Cross-Pillar Synthesis | Full Lab Suite + Paper Replication | All Limits |
| **Week 11** | **Frontier I:** Delayed Generalization, Training Dynamics & Model Diffing | Frontier + CS 221M Wk 8 | `induction-heads-grokking-and-learning-dynamics`, `model-diffing-memorization-and-unlearning` | `lab09` & `lab10` + Worked Problems | `feedback_or_delay`, `sample_support` |
| **Week 12** | **Frontier II:** Hidden-State Decoding, Weight Splitting & Evaluation Benchmarks | Frontier (2025–2026) | `hidden-state-decoding-and-feature-geometry`, `weight-space-interpretability-and-eval-benchmarks` | `lab11` & `lab12` + Worked Problems | `information`, `incentive_or_proxy_gap` |

---

## Core Mechanisms, Governing Limits, and Local Verification Checks

Each verification script runs deterministically on CPU via `python3 labs/run_all_labs.py` and writes reproducible outputs to [`data/exports/lab-verification-results.json`](data/exports/lab-verification-results.json).

| Core Insight & Study Links | Fundamental Limit | CPU Lab | What the Local Check Demonstrates (`[Lab Check]`) |
|---|---|---|---|
| **A model can give the right answer for a broken reason** ([Survey](research/deep-surveys/evidence-hierarchy-and-shortcuts.md) · [Brief](mml/evidence-hierarchy-and-shortcuts.md)) | `information` | [`lab01`](labs/lab01_evidence_hierarchy_and_shortcuts.py) | A shortcut classifier scores high at its home hospital, collapses at a new hospital, and fools a passive lung readout; only direct causal edits expose the tag shortcut. |
| **Direct score accounting misses upstream parts that set up the answer** ([Survey](research/deep-surveys/residual-stream-and-qk-ov-circuits.md) · [Brief](mml/residual-stream-and-qk-ov-circuits.md)) | `information` | [`lab02`](labs/lab02_residual_stream_and_qk_ov_circuits.py) | Freezing the final re-scaling factor makes direct score sums exact, yet assigns zero direct credit to an upstream attention head that controls where later heads look. |
| **Reading internal numbers proves correlation until an edit changes the answer** ([Survey](research/deep-surveys/activation-patching-and-causal-abstraction.md) · [Brief](mml/activation-patching-and-causal-abstraction.md)) | `feedback_or_delay` | [`lab03`](labs/lab03_activation_patching_and_causal_abstraction.py) | Paired inner swaps isolate which layer and word position carry the answer, while fast linear slope approximations miss sharp probability transitions. |
| **Deleting an active part looks harmless when backup circuits compensate** ([Survey](research/deep-surveys/ioi-circuit-self-repair-and-faithfulness.md) · [Brief](mml/ioi-circuit-self-repair-and-faithfulness.md)) | `boundary_constraint` | [`lab04`](labs/lab04_ioi_circuit_self_repair_and_faithfulness.py) | Downstream backup heads cancel a single-head removal until later paths are frozen, and completeness checks catch missing backups that faithfulness misses. |
| **A single neuron rarely holds one idea — models pack concepts into overlapping directions** ([Survey](research/deep-surveys/linear-representation-superposition-and-saes.md) · [Brief](mml/linear-representation-superposition-and-saes.md)) | `boundary_constraint` | [`lab05`](labs/lab05_linear_representation_superposition_and_saes.py) | Wide-angle packing works cleanly when one signal fires alone, collides when two fire together, and leaves measurable reconstruction error in sparse dictionaries. |
| **A clean feature diagram can hide half the computation inside leftover error** ([Survey](research/deep-surveys/transcoders-crosscoders-and-attribution-graphs.md) · [Brief](mml/transcoders-crosscoders-and-attribution-graphs.md)) | `waiting_or_movement` | [`lab06`](labs/lab06_transcoders_crosscoders_and_attribution_graphs.py) | Layer-to-layer sparse maps trace multi-step chains cleanly when leftover error is small, but lose causal faithfulness as unmodeled residual bypasses grow. |
| **Linear erasure hides a concept from linear readouts while curved readouts still see it** ([Survey](research/deep-surveys/steering-concept-erasure-and-mechanistic-shaping.md) · [Brief](mml/steering-concept-erasure-and-mechanistic-shaping.md)) | `incentive_or_proxy_gap` | [`lab07`](labs/lab07_steering_concept_erasure_and_mechanistic_shaping.py) | Heavy clamping causes severe off-target drift, linear erasure leaves nonlinear readouts intact, and reliance shaping cuts output dependence without erasing harmless expression. |
| **Penalizing a frozen monitor rotates the hidden signal out of view instead of erasing it** ([Survey](research/deep-surveys/probe-monitors-reliance-and-safety-limits.md) · [Brief](mml/probe-monitors-reliance-and-safety-limits.md)) | `incentive_or_proxy_gap` | [`lab08`](labs/lab08_probe_monitors_reliance_and_safety_limits.py) | Under training pressure, gradient descent turns the concept direction away from a frozen linear detector until it reads silent, while a freshly refitted detector catches it immediately. |
| **Generalizing circuits form quietly behind flat test accuracy** ([Survey](research/deep-surveys/induction-heads-grokking-and-learning-dynamics.md) · [Brief](mml/induction-heads-grokking-and-learning-dynamics.md)) | `feedback_or_delay` | [`lab09`](labs/lab09_induction_heads_grokking_and_learning_dynamics.py) | Internal circle-circuit loss falls steadily while outer test accuracy appears stalled, until weight decay shrinks memorization weights and the compact rule takes over. |
| **Editing one fact in one layer leaves entailed consequences stuck on the old world** ([Survey](research/deep-surveys/model-diffing-memorization-and-unlearning.md) · [Brief](mml/model-diffing-memorization-and-unlearning.md)) | `sample_support` | [`lab10`](labs/lab10_model_diffing_memorization_and_unlearning.py) | Shared cross-model dictionaries isolate post-training additions cleanly, while single-layer fact edits flip an exact prompt without updating multi-step entailed questions. |
| **Middle layers speak in rotated coordinates — and cyclic ideas live on circles, not lines** ([Survey](research/deep-surveys/hidden-state-decoding-and-feature-geometry.md) · [Brief](mml/hidden-state-decoding-and-feature-geometry.md)) | `information` | [`lab11`](labs/lab11_hidden_state_decoding_and_feature_geometry.py) | Model-assisted context decoding recovers rotated middle-layer states that break direct word readouts, and 2D planes separate cyclic months that collapse on a 1D line. |
| **Inspecting stored weights directly avoids the blind spots of activation dictionaries** ([Survey](research/deep-surveys/weight-space-interpretability-and-eval-benchmarks.md) · [Brief](mml/weight-space-interpretability-and-eval-benchmarks.md)) | `incentive_or_proxy_gap` | [`lab12`](labs/lab12_weight_space_interpretability_and_eval_benchmarks.py) | Direct rank-one weight splitting decomposes stored operations exactly with zero target drift, while unsupervised activation dictionaries trail supervised rotated swaps on held-out causal tests. |

---

## Interactive Studio, Whitepaper, Keynote Deck, and Architectural Plates

- **Interactive Research Map:** Open [`site/index.html`](site/index.html) (`#sota-map`) to search and filter across research problems, methods, and open gaps. Data file: [`data/sota-taxonomy.json`](data/sota-taxonomy.json). Markdown version: [`analysis/sota/sota-taxonomy.md`](analysis/sota/sota-taxonomy.md).
- **Three-Lens Frontier Survey:** Read [`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md) for academic, industrial lab, and production comparisons.
- **Active Learning Workbench:** Open [`site/learn.html`](site/learn.html) to practice plain-language explanations and transfer puzzles.
- **Audio & Study Kit:** Browse [`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md) for clean writeups, source documents, and audio prompts.
- **Conference Whitepaper:**
  - Markdown: [`whitepaper/mechanistic-interpretability-big-picture-whitepaper.md`](whitepaper/mechanistic-interpretability-big-picture-whitepaper.md)
  - Printable HTML: [`site/whitepaper.html`](site/whitepaper.html)
- **Conference Keynote Deck:**
  - Presenter Script: [`slides/conference-keynote-deck.md`](slides/conference-keynote-deck.md)
  - Interactive Slide Deck: [`site/deck.html`](site/deck.html)
- **Architectural Plates:**
  - `assets/illustrations/mech_interp_big_picture_25d.jpg` (Additive Vector Stream, Activation Replacement, and Sparse Concept Separation)
  - `assets/illustrations/mech_interp_probe_rotation_25d.jpg` (Concept Direction Rotation Away From a Frozen Linear Monitor)
  - `assets/illustrations/mech_interp_sota_frontier_25d.jpg` (Modular Addition Dynamics, Cross-Layer Attribution Graphs, Circular Feature Geometry, and Direct Weight Splitting)

---

## Running the Local Verification Scripts

```bash
# Run the deterministic CPU verification suite and regenerate data/exports/lab-verification-results.json
python3 labs/run_all_labs.py
```

---

## Evidence Boundaries and Review Gate

1. **Draft Status Until Human Meaning Review:** All plain-language briefs, deep surveys, taxonomy entries, and web views stay in `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` until a human completes Meaning Review (`Accept / Revise / Reject`).
2. **Scope of CPU Verification Labs:** The Python scripts in [`labs/`](labs/) are small, deterministic CPU simulations. They test exact mathematical mechanisms—such as probability flattening, scale-factor freezing, linear-slope approximation error, downstream backup self-repair, wide-angle concept packing, leftover reconstruction error, nonlinear residual recovery, and direction rotation under training pressure. They do not replace full-scale GPU experiments on billion-parameter models.
3. **No Unpinned Claims:** Every metric, slide reference, and paper citation links back to a local SHA-256 pinned file listed in [`data/papers-ledger.json`](data/papers-ledger.json) and `raw-material/`.
