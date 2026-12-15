# Frontier Source Brief: Understanding AI from the Inside — The State of Mechanistic Interpretability for AI Safety (Oxford AIGI, 2026)

- **Title:** *Understanding AI from the Inside: The State of Mechanistic Interpretability for AI Safety*
- **Authors:** Fazl Barez, Tung-Yu Wu, Hunar Batra, Gabriele Dominici, Florent Draye, Yanai Elazar, Damiano Fornasiere, Antía García, Abir Harrasse, Riley Harris, Sara Hooker, Michael Lan, Belinda Z. Li, Aaron Maiwald, Narmeen Fatimah Oozeer, Naomi Saphra, Or David Shafran, Adi Simhi, Robert Trager, Shriyash Kaustubh Upadhyay, Ziyu Yao, Yu Zhao, Shay B. Cohen, Mor Geva, Yoshua Bengio, Stella Biderman, Hassan Sajjad
- **Date:** November 5, 2026 (v1); November 9, 2026 (v2)
- **Identifiers & Primary URLs:**
  - arXiv: `arXiv:2611.08438` (https://arxiv.org/abs/2611.08438, HTML: https://arxiv.org/html/2611.08438v1)
  - Oxford AIGI Report PDF: https://aigi.ox.ac.uk/wp-content/uploads/2026/11/Understanding-AI-from-the-Inside.pdf
  - Companion Project Page & Worked Code Notebooks: https://tsglab.github.io/mechinterp-safety/
- **Cross-Reference in Primary Lecture Notes:** Cited on Slide 4 (hierarchy of evidence) and Slide 39 (further reading) of `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`.

## 1. Central Question & Survey Scope
The Oxford AIGI / multi-institution survey asks a single organizing question: **"Does understanding how models work actually make them safer?"** Rather than treating mechanistic interpretability as a monolithic toolkit, it situates MI against black-box behavioral evaluations and surveys:
- **Foundations:** Behavioural vs. mechanistic understanding, neuron polysemanticity, features as representational units, transformer computation, and circuits.
- **Method Families:** Feature extraction and analysis (SAEs, transcoders, crosscoders), circuit discovery and causal verification, natural-language explanation of intermediate representations, **learning dynamics** (longitudinal analysis, phase transitions/grokking, saddle-to-saddle dynamics, Singular Learning Theory, internal progress measures), and training-data attribution.
- **Worked Code Notebooks:** Accompanied by a public repository of reproducible notebooks demonstrating key surveyed methods.

## 2. Six Research Orientations (Section 12)
A core contribution of `arXiv:2611.08438` is characterizing **six distinct research orientations** by their goals, assumptions, costs, and trade-offs (framed as a decision framework rather than a linear ranking):
1. **Pragmatic Interpretability:** Proxy-task-oriented safety interventions targeting near-term deployment problems.
2. **Ambitious Interpretability:** Pursuing fuller causal/mechanistic understanding (and *interpretability-by-design* as a synthesis).
3. **Developmental Interpretability:** Characterizing how representations and circuits form over training (e.g., grokking plateaus and induction-head phase transitions).
4. **Interpretability Across Time:** Longitudinal study of training trajectories and internal precursors to forecast emerging capabilities or safety-relevant behaviors, plus training-time interventions (pretraining data filtering / Deep Ignorance, architectural gradient routing, fine-tuning monitors).
5. **Introspective Interpretability:** Investigating whether models can accurately self-report on their own internals—explicitly flagging four failure modes (**confabulation, miscalibration, elicitation sensitivity, strategic misreporting**) and requiring validation via causal intervention consistency, cross-method consistency, paraphrase/sampling consistency, and calibration evaluation.
6. **Automated Interpretability:** Scaling discovery via multi-stage automation (Feature Extraction -> Explanation Generation -> Explanation Verification -> Deception Detection), while flagging four governance risks (**error propagation, reduced human-specific oversight, automation bias, spurious feedback loops**).

## 3. Safety Applications & Explicit Risk Taxonomy (Section 13)
- **Safety Interventions Surveyed:** Concept erasure and knowledge editing (including **PISCES** multi-stage feature disentanglement, MLP vector selection, and concept removal), **steering vectors** (contrastive pairs -> injection at inference), **mechanistic monitoring**, and automated interpretability agents.
- **Epistemic Risks:** False confidence arising from partial, correlational, or unverified mechanistic explanations.
- **Operational Risks:** Failure under deployment due to **distribution shift vulnerability** and **silent failure modes** (where internal monitors or edits degrade without triggering obvious behavioral alarms).

## 4. Verification Boundary
All claims above are verified against the arXiv abstract, HTML table of contents/excerpts of `arXiv:2611.08438` (Nov 2026), and citations in `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt`.
