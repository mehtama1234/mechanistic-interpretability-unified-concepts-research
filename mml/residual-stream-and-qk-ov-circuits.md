# How can we tell which part of a layered model wrote an answer when every layer adds to the same page?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** notebook, note, look, copy, sum

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When dozens of workers keep adding notes onto one shared page, how can you tell which worker wrote the final answer?

Each layer reads the same shared notebook and adds its own note, so the final page is the sum of every note. A reader splits its job in two: one part decides where to look, and a second part decides what to copy into the notebook. Because the final score is a sum, we can measure each note's direct push toward the answer. This answer changes when an early worker only helps by steering where a later worker will look, leaving no direct push of its own.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Modeling a transformer as an additive residual stream read and written by factored QK (where-to-look) and OV (what-to-copy) attention circuits, then reading intermediate layers with Logit Lens and per-head writes with frozen-scale Direct Logit Attribution.
2. **Why it helps:** Holding the final rescaling factor fixed turns the final logit difference into an exact sum of per-head writes, isolating which late heads write directly toward the answer and which earlier tokens they attend to.
3. **Why that matters:** Without decomposing the shared residual sum and separating where-to-look from what-to-copy, the 768-number state across 144 heads remains an unreadable information tangle.
4. **Simple picture:** A relay team passes one clipboard down twelve desks; each desk reads the clipboard, looks back at earlier index cards, and adds one line of ink, so you can read each desk's line directly—while remembering that an early desk might have only highlighted which card a later desk should read.
5. **What would disprove it:** If holding the final normalization scale fixed fails to make the sum of all block attributions plus the starting embedding equal the model's exact final logit difference, or if an early head with zero direct attribution still flips the answer when intervened on, direct attribution alone is proven incomplete.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A shared ledger passed down a row of clerks where every clerk adds a line item to the running total, so an auditor can inspect each clerk's line to see who added the largest positive or negative entry.
- **Where the analogy breaks:** In a paper ledger, each clerk's entry can be independent of previous lines, whereas in a transformer every block computes a nonlinear function of everything already in the notebook, and a final rescaling step divides the whole page by its spread before reading the answer.
- **Boundary / counterexample:** Logit Lens heights cannot be compared raw across layers because final normalization rescales different intermediate vector norms (producing a 16.8 peak at layer 9 before settling to 3.90), and DLA plus attention patterns remain purely observational until tested by intervention.
- **Transfer puzzle:** In a six-stage newsroom editing desk, each editor appends comments to one shared draft. Editor 5 writes the final headline directly, while Editor 3 only circles the single most important source paragraph so Editor 5 notices it. An audit scores each editor strictly by how many words from their own pen appear in the final headline. *What score will Editor 3 receive under this direct-word audit, and why would firing Editor 3 still break the headline?*
  - *Strong answer:* Predicts Editor 3 scores zero under the direct-word audit because they wrote no headline words directly, yet firing Editor 3 breaks the headline because Editor 5 relied on Editor 3's indirect cue to know where to look.
  - *Common misconception:* Assumes a zero direct-word score proves Editor 3 had no causal effect on the final headline.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Residual Stream** (the shared 768-number notebook at each token position that every layer reads and adds to), **QK Circuit (W_QK)** (the where-to-look part of an attention head that scores earlier words), **OV Circuit (W_OV)** (the what-to-copy part of an attention head that moves content into the notebook), **Logit Lens** (reading the shared notebook early after each layer to spot where the answer first appears), **Direct Logit Attribution (DLA)** (splitting the final score sum into each head's direct write with final rescaling held fixed)
- **Source:** `research/deep-surveys/residual-stream-and-qk-ov-circuits.md` (SHA-256: `6cfcea12c3238953…`)
- **What proof does not establish:** Logit Lens, DLA, and attention weights are strictly observational: they cannot credit indirect upstream heads and cannot prove that a high-DLA head is causally relied on without an intervention.
