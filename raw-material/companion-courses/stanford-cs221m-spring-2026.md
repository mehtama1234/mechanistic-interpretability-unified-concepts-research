# Companion Course Summary: Stanford CS 221M — Mechanistic Interpretability (Spring 2026)

- **Source URL:** https://cs221m.stanford.edu / https://cs221m.github.io/
- **Instructors:** Thomas Icard (Stanford), Atticus Geiger (Goodfire), Amir Zur (Stanford), Jing Huang (Stanford)
- **Local Grounding Files (SHA-256 Pinned):**
  - `raw-material/auto-ingested/syllabus.txt` (`sha256: 827f78c5cb5c9f47cb383885aaec2619e7cb92dea28e4d33403b4f0adf501d04`)
  - `raw-material/auto-ingested/final-project.txt` (`sha256: 68b5c4e698d23a1a4d3425aedd69bdb5bdadeac1e5deb5c4a3e5eddb8de461b0`)
  - `raw-material/auto-ingested/02-slides.txt` (`sha256: 93d03e75e1565cd9f36ad9b8e041deb3db326f516f6dcee5067edff5dae8c117`) — Week 1, Lecture 2: Review of language models (41 pages)
  - `raw-material/auto-ingested/03-slides.txt` (`sha256: 4eb5804de42ae821f3c5f3bef2849d71f16cb87c756c8779e76379ec3d6c19a4`) — Week 2, Lecture 3: Behavioral analysis and input attribution (45 pages)
  - `raw-material/auto-ingested/04-slides.txt` (`sha256: aed3c99591375c032f0eae0d199dea47f45e6964a63ea4b0156620c19cbbe79c`) — Week 2, Lecture 4: Probes for decoding activations (38 pages)
  - `raw-material/auto-ingested/05-slides.txt` (`sha256: b04db55be3db35bd9f4e29071ce331362de8d668bc9fa91067686905106f523d`) — Week 3: The Emerging Causal Paradigm in Mechanistic Interpretability (Atticus Geiger, 36 pages)
  - `raw-material/auto-ingested/06-slides.txt` (`sha256: ed92483ee158b89c78765eaab8a113b0778416af681329df57afe890e2ed22ec`) — Week 3, Lecture 5: Interventions — surgically editing the internals of neural networks (36 pages)
  - `raw-material/auto-ingested/08-slides.txt` (`sha256: c7238a9b835ad74f722e8998a5e92e3b028210e25058e1533bd9da748655fac0`) — Week 4, Lecture 8: Causal Mediation Analysis (45 pages)
  - `raw-material/auto-ingested/09-slides.txt` (`sha256: ed9c7dfee06cebb22cbafb0941bd8c36800fb848deff8dc3653d9ed47ccab51c`) — Week 5, Lecture 9: Designing counterfactuals for causal abstraction (50 pages)

## 1. Course Overview & Pedagogical Design
As documented in `raw-material/auto-ingested/syllabus.txt`, Stanford CS 221M provides a broad and deep introduction to mechanistic interpretability, focusing on how modern neural networks process information and why they produce the outputs they do, with particular emphasis on **causal methods** and **large language models**.

- **Structure (10-Week Quarter, Mon/Wed 2:30–3:50pm, McMurtry Art Building, Oshman):**
  - **Weeks 1–5:** Notebook-guided lectures covering foundations, behavioral/input attribution, probing, causal interventions, causal abstraction theory, causal mediation analysis, counterfactual design, and automated causal interpretability (DAS / Boundless DAS).
  - **Weeks 6–10:** Guest lectures from leading interpretability researchers across academia and industry, mid-project check-in, and final project presentations.
- **Grading (`syllabus.txt` & `03-slides.txt`):** 25% participation, 75% final project (no standalone homework assignments).
- **Final Project (`final-project.txt`):** Students (in groups of 2–3, paired with a PhD or industry mentor) replicate and explain a key figure/experiment from a published interpretability paper as either an interleaved Jupyter notebook or a GitHub repo + one-page report, graded for completion and pedagogical readability.

## 2. Verified 10-Week Schedule & Readings
| Week | Dates (Spring 2026) | Topics & Guest Speakers | Grounded Slides / Readings |
|---|---|---|---|
| **Week 1** | Mon Mar 30 / Wed Apr 1 | Introduction; Review of language models | `02-slides.txt` (interactive notebook) |
| **Week 2** | Mon Apr 6 / Wed Apr 8 | Behavioral analysis & input attribution; Probes for decoding activations | `03-slides.txt`, `04-slides.txt` ("reading" activations) |
| **Week 3** | Mon Apr 13 / Wed Apr 15 | The Emerging Causal Paradigm in MI (Atticus Geiger); Interventions (surgically editing internals) | `05-slides.txt`, `06-slides.txt` |
| **Week 4** | Mon Apr 20 / Wed Apr 22 | Theory of causal abstraction; Causal mediation analysis | `08-slides.txt`; Rubenstein et al. 2017, Beckers et al. 2019, Geiger et al. 2021/2025; Vig et al. 2020, Wang et al. 2023 (IOI), Mueller et al. 2025 (*Quest for the Right Mediator*) |
| **Week 5** | Mon Apr 27 / Wed Apr 29 | Designing counterfactuals; Automated causal interpretability | `09-slides.txt`; Prakash et al. 2025 (lookback mechanism), Gur-Arieh et al. 2025 (entity binding); Davies et al. 2023, Cao et al. 2020/2022, Geiger et al. 2023 (DAS), Wu et al. 2023 (Boundless DAS) |
| **Week 6** | Mon May 4 / Wed May 6 | Guest lectures: Chris Potts; Jack Merullo | Guest lecture series |
| **Week 7** | Mon May 11 / Wed May 13 | Guest lecture: David Bau; Mid-project check-in | `final-project.txt` |
| **Week 8** | Mon May 18 / Wed May 20 | Guest lectures: Neel Nanda; Jing Huang | Huang et al. 2024 (demystifying memorization), Zhang et al. 2021 (counterfactual memorization), Carlini et al. 2021/2023, Kuditipudi et al. 2025 (palimpsestic inference) |
| **Week 9** | Mon May 25 / Wed May 27 | Memorial Day (no lecture); Guest lecture: Jack Lindsey | Guest lecture series |
| **Week 10** | Mon Jun 1 / Wed Jun 3 | Guest lecture: Naomi Saphra; Final project presentations | `final-project.txt` |

## 3. Core Technical Contributions to the Unified Curriculum
1. **Formal Causal Paradigm (`05-slides.txt`, `06-slides.txt`, `08-slides.txt`, `09-slides.txt`):** Distinguishes narrow/broad cultural definitions of MI from technical causal abstraction, grounding activation patching and interchange interventions in structural causal models (SCMs) rather than informal intuition.
2. **Reading vs. Editing Distinction (`04-slides.txt` → `06-slides.txt`):** Explicitly contrasts observational decoding ("reading" activations with linear probes) against surgical causal interventions (ablation, interchange intervention, mediation analysis).
3. **Counterfactual Design & Distributed Alignment Search (`09-slides.txt`):** Shows why counterfactual prompt construction determines what causal variables can be isolated, and how DAS / Boundless DAS automates finding distributed linear subspaces that align with high-level causal algorithms.
