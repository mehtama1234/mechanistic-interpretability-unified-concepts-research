# Mechanistic Interpretability — Unified Multi-University Concepts & Research Studio

> **Epistemic Boundary & Review Gate:** Every survey, 5-Rung Why-Ladder + 3-Layer MML brief, SOTA taxonomy entry, and Zero-GPU verification lab in this repository is pinned to verified local files with SHA-256 hashes and remains in `review_status: "draft_awaiting_meaning_review"` (`claims_allowed: false`) until a human completes Meaning Review (`Accept / Revise / Reject`).

A **10-week, evidence-pinned mechanistic interpretability curriculum and research atlas** built on the **Signal-Desk OS** Plain-Language & First-Principles Standard. It fuses four university and open-research curricula with 2024–2026 frontier circuit-tracing and safety research, backed by:

- **Signal Desk Studio (`site/index.html`)** — Editorial curriculum overview, 10-week roadmap, 8 pillar cards with verified lab metrics, and an interactive **32-Subtopic SOTA Taxonomy Map** (`#sota-map`) with live search and pillar/limit filtering.
- **Active Learning Workbench (`site/learn.html`)** — Self-contained 3-Layer MML practice studio with 5-Rung Why-Ladders, analogy limits, transfer puzzles, and rubric anchors.
- **8 Deep Surveys (`research/deep-surveys/`)** & **8 Validated MML Briefs (`mml/*.json`, `mml/*.md`)** — Each climbing all 5 Why-Ladder rungs down to one of the 6 fundamental limits.
- **8 Deterministic Zero-GPU Verification Labs (`labs/lab01`–`lab08`)** — CPU-only Python simulations verifying every core quantitative claim (`data/exports/lab-verification-results.json`).
- **32-Subtopic SOTA Taxonomy (`data/sota-taxonomy.json`, `analysis/sota/sota-taxonomy.md`)** & **3-Lens Survey (`analysis/survey/themes-and-3-lens-survey.md`)** — Separating Academia, Industrial Lab, and Industry signals plus Gap Diagnosis.
- **24-File NotebookLM Podcast Kit (`data/exports/notebooklm/INDEX.md`)** — 8 clean writeups, 8 NotebookLM sources, and 8 podcast prompts ready for audio synthesis.

---

## 1. Source Provenance (SHA-256 Pinned)

All claims and quantitative anchors trace directly to verified local files cataloged in [`data/papers-ledger.json`](data/papers-ledger.json) (**13 local ingested files + 50 canonical cited papers**), [`raw-material/companion-courses/index.json`](raw-material/companion-courses/index.json), and [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json).

### Primary Lecture Notes & Stanford CS 221M (Spring 2026)

| Source | Local Path | Scope | Size / Pages | SHA-256 (prefix) |
|---|---|---|---|---|
| **Primary Lecture Notes (PDF)** — *Opening the Black Box of Transformers* (Slides 1–39) | `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.pdf` | `complete_source_read` | 203,166 B / 43 pp. | `6b914839f84671a4...` |
| **Primary Lecture Notes (Extracted Text)** | `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` | `complete_source_read` | 59,591 B / 43 pp. | `4e947840d5963dc0...` |
| **CS 221M Syllabus** | `raw-material/auto-ingested/syllabus.txt` | `complete_source_read` | 4,059 B / 2 pp. | `827f78c5cb5c9f47...` |
| **CS 221M Final Project Spec** | `raw-material/auto-ingested/final-project.txt` | `complete_source_read` | 4,092 B / 2 pp. | `68b5c4e698d23a1a...` |
| **CS 221M Deck 02** — Review of Language Models | `raw-material/auto-ingested/02-slides.txt` | `selected_sections_read` | 6,832 B / 41 pp. | `93d03e75e1565cd9...` |
| **CS 221M Deck 03** — Behavioral Evaluation & Shortcuts | `raw-material/auto-ingested/03-slides.txt` | `selected_sections_read` | 11,689 B / 45 pp. | `4eb5804de42ae821...` |
| **CS 221M Deck 04** — Probes & Linear Representations | `raw-material/auto-ingested/04-slides.txt` | `selected_sections_read` | 8,471 B / 38 pp. | `aed3c99591375c03...` |
| **CS 221M Deck 05** — Emerging Causal Paradigm (Geiger) | `raw-material/auto-ingested/05-slides.txt` | `selected_sections_read` | 6,646 B / 36 pp. | `b04db55be3db35bd...` |
| **CS 221M Deck 06** — Surgical Interventions (LEACE, ROME, Steering) | `raw-material/auto-ingested/06-slides.txt` | `selected_sections_read` | 9,143 B / 36 pp. | `ed92483ee158b89c...` |
| **CS 221M Deck 08** — Causal Mediation Analysis | `raw-material/auto-ingested/08-slides.txt` | `selected_sections_read` | 7,052 B / 45 pp. | `c7238a9b835ad74f...` |
| **CS 221M Deck 09** — Designing Counterfactuals & DAS | `raw-material/auto-ingested/09-slides.txt` | `selected_sections_read` | 12,017 B / 50 pp. | `ed9c7dfee06cebb2...` |

### Companion Courses (3) & Frontier Sources (4)

| Category | Source | Local Path | SHA-256 (prefix) |
|---|---|---|---|
| **Companion Course** | **ARENA Chapter 1** (`TransformerLens`, `SAELens`, `nnsight`, IOI, Grokking, OthelloGPT) | `raw-material/companion-courses/arena-chapter1-mech-interp.md` | `edeccd788693a846...` |
| **Companion Course** | **Learn Mechanistic Interpretability** (87 articles, 17 blocks) | `raw-material/companion-courses/learn-mech-interp-textbook.md` | `07b56ba9a611d2d2...` |
| **Companion Course** | **Stanford CS 221M (Spring 2026)** Curriculum Synthesis | `raw-material/companion-courses/stanford-cs221m-spring-2026.md` | `65e3fffde3af87e4...` |
| **Frontier Source** | **Anthropic Circuit Tracing & Biology of an LLM** (2025) | `raw-material/frontier-sources/anthropic-circuit-tracing-biology-2025.md` | `1f58dd0d590af125...` |
| **Frontier Source** | **Anthropic Sparse Crosscoders & Model Diffing** (2024) | `raw-material/frontier-sources/anthropic-sparse-crosscoders-model-diffing.md` | `59fd2b1c9e1108c6...` |
| **Frontier Source** | **Oxford AIGI — Understanding AI from the Inside** (`arXiv:2611.08438`) | `raw-material/frontier-sources/oxford-aigi-understanding-ai-from-inside-2026.md` | `e2e98d5464352acb...` |
| **Frontier Source** | **Sharkey et al. — Open Problems in Mechanistic Interpretability** (`arXiv:2501.16496`) | `raw-material/frontier-sources/sharkey-open-problems-mech-interp-2025.md` | `2e241c5188477501...` |

---

## 2. Unified 10-Week Lecture & Lab Structure

Full syllabus and weekly reading/exercise breakdown: [`analysis/syllabus/unified-course-lecture-structure.md`](analysis/syllabus/unified-course-lecture-structure.md).

| Week | Module Title | Primary Slides (Pages) | Pillar Mapping | Zero-GPU Verification Lab | Fundamental Limit |
|---|---|---|---|---|---|
| **Week 1** | Shortcuts, Evidence Hierarchy & The IOI Benchmark | Slides 1–6 (pp. 1–6) | `evidence-hierarchy-and-shortcuts` | `lab01_evidence_hierarchy_and_shortcuts.py` | `information` |
| **Week 2** | Residual Stream Geometry, QK/OV Circuits & Observational Lenses | Slides 7–14 (pp. 7–15) | `residual-stream-and-qk-ov-circuits` | `lab02_residual_stream_and_qk_ov_circuits.py` | `information` |
| **Week 3** | Activation Patching, Attribution Patching & Causal Abstraction | Slides 15–19 (pp. 15–20) | `activation-patching-and-causal-abstraction` | `lab03_activation_patching_and_causal_abstraction.py` | `feedback_or_delay` |
| **Week 4** | IOI Circuit, Head 9.6 Self-Repair (Hydra), Induction & Faithfulness | Slides 20–24 (pp. 20–26) | `ioi-circuit-self-repair-and-faithfulness` | `lab04_ioi_circuit_self_repair_and_faithfulness.py` | `boundary_constraint` |
| **Week 5** | Linear Representation Hypothesis, Superposition & Sparse Autoencoders | Slides 25–28 (pp. 26–33) | `linear-representation-superposition-and-saes` | `lab05_linear_representation_superposition_and_saes.py` | `boundary_constraint` |
| **Week 6** | Transcoders, Crosscoders, Model Diffing & Attribution Graphs | Slide 27 (pp. 31–32) + Frontier | `transcoders-crosscoders-and-attribution-graphs` | `lab06_transcoders_crosscoders_and_attribution_graphs.py` | `waiting_or_movement` |
| **Week 7** | Activation Steering, Directional Ablation, Clamping & Concept Erasure (LEACE/ROME) | Slides 29–30 (pp. 33–35) | `steering-concept-erasure-and-mechanistic-shaping` | `lab07_steering_concept_erasure_and_mechanistic_shaping.py` | `incentive_or_proxy_gap` |
| **Week 8** | Units of Analysis Revisited (MoE Neurons) & Mechanistic Shaping | Slides 31–34 (pp. 35–40) | `steering-concept-erasure-and-mechanistic-shaping` | `lab07` + Reliance-vs-Expression Verification | `incentive_or_proxy_gap` |
| **Week 9** | Probe Monitors Under Optimization Pressure, Goodharting & Safety Limits | Slides 34–36 (pp. 39–42) | `probe-monitors-reliance-and-safety-limits` | `lab08_probe_monitors_reliance_and_safety_limits.py` | `incentive_or_proxy_gap` |
| **Week 10** | Learning Dynamics, Grokking, Six Research Orientations & Synthesis | Slides 37–39 (pp. 42–43) + AIGI | Cross-Pillar Capstone | Full 8-Lab Verification Suite + Paper Replication | All 6 Limits |

---

## 3. Eight Thematic Pillars & Zero-GPU Lab Verification Table

All 8 labs execute deterministically on CPU via `python3 labs/run_all_labs.py` and write verified outputs to [`data/exports/lab-verification-results.json`](data/exports/lab-verification-results.json).

| # | Pillar & Deep Survey / MML Brief | Fundamental Limit | Zero-GPU Lab | Verified Key Metrics |
|---|---|---|---|---|
| **01** | **Evidence Hierarchy & Shortcut Learning** ([Survey](research/deep-surveys/evidence-hierarchy-and-shortcuts.md) · [MML](mml/evidence-hierarchy-and-shortcuts.md)) | `information` | [`lab01`](labs/lab01_evidence_hierarchy_and_shortcuts.py) | Shortcut in-dist acc `0.9475` vs. new-hospital `0.1575`; passive lung probe `1.00`, causal lung-edit flip `0.00` vs. tag-edit flip `1.00`; LD=3 → `95.26%` |
| **02** | **Residual Stream & QK/OV Attention Circuits** ([Survey](research/deep-surveys/residual-stream-and-qk-ov-circuits.md) · [MML](mml/residual-stream-and-qk-ov-circuits.md)) | `information` | [`lab02`](labs/lab02_residual_stream_and_qk_ov_circuits.py) | Worked Ex. B QK weight `88.08%` Mary vs. `11.92%` John; Logit Lens L9 peak `2.6883` vs. final `0.4226`; frozen-LN DLA error `0.0`, Head 8.6 direct `0.0` |
| **03** | **Activation Patching & Causal Abstraction** ([Survey](research/deep-surveys/activation-patching-and-causal-abstraction.md) · [MML](mml/activation-patching-and-causal-abstraction.md)) | `feedback_or_delay` | [`lab03`](labs/lab03_activation_patching_and_causal_abstraction.py) | Head 9.9 exact patch `R = 0.2226`; wrong-position Head 0.1 at END `R = 0.0`; AtP softmax error `0.8534`; aligned subspace IIA `1.00` vs. misaligned `0.3333` |
| **04** | **IOI Circuit, Self-Repair & Faithfulness Criteria** ([Survey](research/deep-surveys/ioi-circuit-self-repair-and-faithfulness.md) · [MML](mml/ioi-circuit-self-repair-and-faithfulness.md)) | `boundary_constraint` | [`lab04`](labs/lab04_ioi_circuit_self_repair_and_faithfulness.py) | Head 9.6 direct swing `+2.40` vs. total patch `R = -0.0299` vs. path patch `R = +0.305`; incomplete circuit Faithfulness `1.0` but Completeness gap `3.40`; shift drop `65.59%` |
| **05** | **Linear Representation, Superposition & SAEs** ([Survey](research/deep-surveys/linear-representation-superposition-and-saes.md) · [MML](mml/linear-representation-superposition-and-saes.md)) | `boundary_constraint` | [`lab05`](labs/lab05_linear_representation_superposition_and_saes.py) | 120° 2D superposition cross-talk `-0.5` → ReLU false positive `0.0` (1-active), collision error `0.3333` (2-active); SAE 2-sparse dark matter ratio `0.0216` |
| **06** | **Transcoders, Crosscoders & Attribution Graphs** ([Survey](research/deep-surveys/transcoders-crosscoders-and-attribution-graphs.md) · [MML](mml/transcoders-crosscoders-and-attribution-graphs.md)) | `waiting_or_movement` | [`lab06`](labs/lab06_transcoders_crosscoders_and_attribution_graphs.py) | Dallas→Texas edge `1.10`, Texas→Austin predicted drop `2.52` vs. low-DM actual `2.508` (faithfulness `0.9479`); high-DM faithfulness falls to `0.5322` |
| **07** | **Steering, Concept Erasure & Mechanistic Shaping** ([Survey](research/deep-surveys/steering-concept-erasure-and-mechanistic-shaping.md) · [MML](mml/steering-concept-erasure-and-mechanistic-shaping.md)) | `incentive_or_proxy_gap` | [`lab07`](labs/lab07_steering_concept_erasure_and_mechanistic_shaping.py) | 10× clamp drift `2.85` vs. mild steering `0.30`; post-LEACE linear acc `0.50` vs. nonlinear acc `1.00`; reliance shaping cuts reliance to `0.0` while keeping expression `3.0` |
| **08** | **Probe Monitors, Reliance vs. Expression & Safety Limits** ([Survey](research/deep-surveys/probe-monitors-reliance-and-safety-limits.md) · [MML](mml/probe-monitors-reliance-and-safety-limits.md)) | `incentive_or_proxy_gap` | [`lab08`](labs/lab08_probe_monitors_reliance_and_safety_limits.py) | Worked Ex. E expression `3.0` (both) vs. reliance `4.0` (Model A) vs. `0.0` (Model B); concept rotation `92.44°` collapses frozen probe `0.985 → 0.475` while refitted recovers `0.985` |

---

## 4. 32-Subtopic SOTA Map, 3-Lens Survey & 24-File NotebookLM Kit

- **Interactive 32-Subtopic SOTA Map:** Open [`site/index.html`](site/index.html) (`#sota-map`) for client-side pillar/limit filtering and instant keyword search across all 32 subtopics (*Research Problem → Solution Approaches → Open Gap*). Machine-readable JSON: [`data/sota-taxonomy.json`](data/sota-taxonomy.json). Rendered Markdown: [`analysis/sota/sota-taxonomy.md`](analysis/sota/sota-taxonomy.md).
- **3-Lens Frontier Survey:** [`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md) triangulates **Academia**, **Industrial Lab**, **Industry**, and **Gap Diagnosis** across all 8 pillars.
- **Active Learning Workbench:** Open [`site/learn.html`](site/learn.html) to study all 8 MML packets with interactive 5-Rung Why-Ladders, transfer puzzles, and local progress tracking.
- **24-File NotebookLM Podcast Kit:** Browse [`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md) for all 8 pillars × 3 files (`*-clean-writeup.md`, `*-notebooklm-source.md`, `*-podcast-prompt.txt`).

---

## 5. Reproducible Local Verification

```bash
# Run all 8 deterministic Zero-GPU labs and regenerate data/exports/lab-verification-results.json
python3 labs/run_all_labs.py
```

---

## 6. Epistemic Boundaries

1. **Draft Status Until Human Meaning Review:** All 8 MML packets, deep surveys, taxonomy entries, and studio views remain `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` until a human reviewer runs Meaning Review (`Accept / Revise / Reject`).
2. **Scope of Zero-GPU Labs:** The 8 Python labs in `labs/` are deterministic, CPU-only mechanistic verification models designed to reproduce the exact mathematical mechanisms (softmax saturation, LayerNorm freezing, attribution patching error, Hydra self-repair, 120° ReLU superposition, transcoder error-node leakage, LEACE nonlinear residual, and probe rotation under Goodhart pressure)—they do not substitute for full-scale frontier-model GPU runs.
3. **No Unpinned Claims:** Every metric, slide reference, and citation is grounded in local SHA-256 pinned files listed in `data/papers-ledger.json` and `raw-material/`.


---

## Wave 3 Frontier Expansion (Weeks 11–12 · Themes 9–12 · 48 SOTA Subtopics · 12 Labs)

| # | Theme Slug | Fundamental Limit | Zero-GPU Lab Highlights |
|---|---|---|---|
| 9 | `induction-heads-grokking-and-learning-dynamics` | `feedback_or_delay` | Exact 3-frequency mod-23 Fourier circuit (`100%` all 529 pairs); weight-decay grokking (`test_acc: 0.053 -> 1.0`, `mem_weight_norm: 17.98 -> 0.08`) |
| 10 | `model-diffing-memorization-and-unlearning` | `sample_support` | Sparse crosscoder shared vs chat-only (`0.999`) vs base-only (`0.0017`) latents; ROME single-hop flip vs multi-hop ripple failure |
| 11 | `hidden-state-decoding-and-feature-geometry` | `information` | Rotated mid-layer Logit Lens (`46.7%`) vs Patchscopes (`100%`); cyclic 12-month circle 1D linear probe (`22.5%`) vs 2D subspace (`99.2%`) |
| 12 | `weight-space-interpretability-and-eval-benchmarks` | `incentive_or_proxy_gap` | Rank-1 tPD (`0.0` weight error, `37.5%` FLOPs, surgical memorization ablation with `0.0` drift); MIB Track 2 DAS (`1.0`) vs raw neurons (`0.635`) vs SAE (`0.565`) |

- **Worked Problem Sets & Hands-On Code Lab Guide (`TransformerLens`, `SAELens`, `nnsight`, `circuit-tracer`):** [`analysis/problem-sets/worked-problem-sets-and-code-labs.md`](analysis/problem-sets/worked-problem-sets-and-code-labs.md)
- **Full 48-Subtopic SOTA Taxonomy:** [`data/sota-taxonomy.json`](data/sota-taxonomy.json) · [`analysis/sota/sota-taxonomy.md`](analysis/sota/sota-taxonomy.md)
- **60-Paper SHA-256 Ledger:** [`data/papers-ledger.json`](data/papers-ledger.json)
- **36-File NotebookLM Podcast Kit:** [`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md)

---

## Conference Whitepaper, 18-Slide Keynote Deck & 2.5D Illustrations

- **Flagship Conference Whitepaper (6,776 words, plain-language 5-Whys, zero clichés):**
  - Markdown: [`whitepaper/mechanistic-interpretability-big-picture-whitepaper.md`](whitepaper/mechanistic-interpretability-big-picture-whitepaper.md)
  - Printable Editorial HTML: [`site/whitepaper.html`](site/whitepaper.html)
- **18-Slide Big-Picture Conference Keynote Deck (16:9 interactive + speaker notes + PDF print):**
  - Presenter Script: [`slides/conference-keynote-deck.md`](slides/conference-keynote-deck.md)
  - Interactive Slide Deck: [`site/deck.html`](site/deck.html)
- **Bespoke Coffee-Cream-Espresso 2.5D Architectural Plates:**
  - `assets/illustrations/mech_interp_big_picture_25d.jpg` (Transformer Shared Notebook, Causal Clamp & Sparse Prism)
  - `assets/illustrations/mech_interp_probe_rotation_25d.jpg` (92.44° Probe Nullspace Rotation)
  - `assets/illustrations/mech_interp_sota_frontier_25d.jpg` (Fourier Grokking, Attribution Bridge, Circular Manifold & Rank-1 Weight Decomposition)
