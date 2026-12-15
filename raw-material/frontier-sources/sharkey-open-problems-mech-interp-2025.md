# Frontier Source Brief: Open Problems in Mechanistic Interpretability (Sharkey et al., 2025)

- **Title:** *Open Problems in Mechanistic Interpretability*
- **Authors:** Lee Sharkey, Bilal Chughtai, Joshua Batson, Jack Lindsey, Jeff Wu, Lucius Bushnaq, Nicholas Goldowsky-Dill, Stefan Heimersheim, Alejandro Ortega, Joseph Bloom, Stella Biderman, Adria Garriga-Alonso, Arthur Conmy, Neel Nanda, Jessica Rumbelow, Martin Wattenberg, Nandi Schoots, Joseph Miller, Eric J. Michaud, Stephen Casper, Max Tegmark, William Saunders, David Bau, Eric Todd, Atticus Geiger, Mor Geva, Jesse Hoogland, Daniel Murfet, Tom McGrath (29 authors; synthesized by Apollo Research on behalf of Schmidt Sciences)
- **Date:** January 27, 2025
- **Identifier & Primary URL:** `arXiv:2501.16496` — https://arxiv.org/abs/2501.16496 (HTML: https://arxiv.org/html/2501.16496v1; DOI: `10.48550/arXiv.2501.16496`)
- **Cross-Reference in Primary Lecture Notes:** Cited on Slide 39 (`Mechanistic_Interpretability_Lecture_Notes.txt`, line 1120) as a canonical field survey.

## 1. Three-Pillar Structure of the Review
Sharkey et al. (2025) provide a community-wide roadmap of the bottlenecks preventing mechanistic interpretability from delivering reliable scientific understanding and AI safety assurance. The review organizes open problems into three major pillars:

1. **Methodological Open Problems (Reverse Engineering vs. Concept-Based Approaches):**
   - **Decomposition & Fundamental Units:** Determining the right computational decomposition of neural networks—addressing known pathologies of sparse dictionary learning / SAEs (reconstruction error / "dark matter", feature splitting, feature absorption, lack of ground-truth identifiability, and capturing nonlinear or multidimensional feature geometry).
   - **Weight-Space & Parameter Decomposition:** Moving beyond input-dependent activation snapshots toward understanding mechanisms directly in weight/parameter space (e.g., addressing superposition in weights and cross-layer computation).
   - **Evaluation, Faithfulness, and Causal Verification:** Establishing rigorous, standardized metrics for faithfulness vs. plausibility, scaling causal verification beyond narrow templates, and avoiding illusory explanations.
   - **Automation & Scalability:** Automating hypothesis generation, circuit discovery, and explanation verification without sacrificing rigor.

2. **Application Open Problems:**
   - **Safety Assurance & "Imperfect Interpretability":** Figuring out how *partial* or imperfect mechanistic understanding can still yield rigorous safety guarantees, monitoring, auditing, or unlearning/editing—rather than assuming complete reverse-engineering of a trillion-parameter model.
   - **Model Organisms & Benchmarks:** Designing realistic "model organisms" of misalignment (e.g., sleeper agents, deceptive alignment) to test whether interpretability tools can catch hidden failure modes in controlled settings before extrapolating to naturally emergent risks.
   - **Scientific Understanding & Developmental Dynamics:** Connecting mechanistic circuits to training dynamics, phase transitions, and broader scientific questions about intelligence.

3. **Socio-Technical Open Problems (Section 4):**
   - **Dual-Use & Capabilities Externalities:** Assessing when interpretability techniques accelerate frontier capabilities more than safety.
   - **Incentives, Governance, and Field Coordination:** Avoiding "interpretability theater" (false assurance for regulators or deployers), aligning academic and industry lab incentives, and building shared open benchmarks and tooling infrastructure.

## 2. Core Takeaway for the Unified Course
Sharkey et al. (2025) establish the **canonical problem taxonomy** for the field: finding millions of dictionary features is not the finish line. Until the field solves unit-of-analysis identifiability, scalable causal verification, and robustness under optimization pressure ("imperfect interpretability"), mechanistic claims must remain strictly scoped and empirically tested.
