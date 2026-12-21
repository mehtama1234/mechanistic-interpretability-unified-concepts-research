# mechanistic-interpretability-unified-concepts-research — How can we tell which part of a layered model wrote an answer when every layer adds to the same page?

# The Residual Stream, QK/OV Attention Circuits, Logit Lens, and Direct Logit Attribution

> **Evidence Status:** Grounded strictly in verified local course materials:
> - `raw-material/uploaded/Mechanistic_Interpretability_Lecture_Notes.txt` (Slides 7–14)
> - `raw-material/auto-ingested/02-slides.txt` (Stanford CS 221M Lecture 2: Review of Language Models)
> - `raw-material/auto-ingested/04-slides.txt` (Stanford CS 221M Lecture 4: Probes and Logit Lens)

---

## 1. The Additive Residual Stream

GPT-2 Small is a stack of **12 layers**, each containing an **attention block** and an **MLP block** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slides 7–8; Elhage et al., 2021; Vaswani et al., 2017). Rather than overwriting the previous representation, each layer updates a **running list of numbers** (the residual stream) by adding its output vector directly to the current sum:
- Each block reads the current vector of numbers accumulated so far.
- It computes an update vector and **adds** that vector element-by-element into the running sum.
- Nothing is overwritten directly; the final vector is the literal sum of the initial embedding and every block's output.

In GPT-2 Small, at every token position there is one **residual-stream vector** of **768 numbers** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 8). The embedding writes the initial token vector plus a learned position vector $x^{(0)}$. Each block reads the stream, computes an output, and adds it back:
$$x^{(L)} = x^{(0)} + \sum_{\ell=0}^{L-1} \text{Attn}_\ell + \sum_{\ell=0}^{L-1} \text{MLP}_\ell$$
After layer 11, a final layer normalization ($\text{LN}_f$) rescales the vector and the unembedding matrix $W_U$ maps it to **50,257** vocabulary logits.

### Two Essential Cautions
1. **Additive is not linear:** Although the final vector $x^{(L)}$ is a literal sum of block outputs, each block's output depends *nonlinearly* on everything written by earlier layers. The sum decomposes the final vector, not the upstream causal chain that produced each term (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 8, Page 9).
2. **Layer Normalization couples all coordinates:** Before each block and before unembedding, LayerNorm subtracts the vector's mean, divides by its standard deviation, and applies learned scale and shift (Ba, Kiros, & Hinton, 2016). Because the final standard deviation depends on the entire vector, linear attribution to individual blocks must **hold that prompt-specific scale fixed**.

Meanwhile, **MLP blocks** operate independently at each token position, expanding 768 dimensions to **3,072** hidden neurons, applying a nonlinearity, and projecting back to 768. Following Geva et al. (2021), MLPs act as key–value memories where much factual knowledge resides, whereas IOI is carried primarily by attention (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 8, Page 9).

---

## 2. Attention Heads as Two Independent Circuits: QK and OV

Attention is the **only** component in a transformer that moves information between token positions (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 9). GPT-2 Small has **12 parallel attention heads per layer** (**144 heads** total, indexed `layer.head` from zero, e.g., `9.9` = layer 9, head 9), each with internal head width $d_k = 64$.

Each head factors into two distinct linear-bilinear circuits (Elhage et al., 2021):
1. **The QK circuit ($W_{QK} = W_Q^\top W_K$) — Where to look:** From the current position, scores every earlier token position.
2. **The OV circuit ($W_{OV} = W_O W_V$) — What to copy:** Determines what information to extract from the attended positions and write back into the residual stream.

In matrix form, with $X$ holding the normalized residual-stream vectors across positions and causal mask $M$ setting future positions to $-\infty$:
$$\text{head}(X) = \text{softmax}\!\left(\frac{X W_{QK} X^\top}{\sqrt{d_k}} + M\right) X W_{OV}^\top$$
*(Note: Newer architectures often replace learned additive position embeddings with rotary position embeddings / RoPE, Su et al., 2021, making QK scores depend on relative position, while preserving the QK/OV split.)*

### Sharpness of Softmax Attention (Worked Example B)
In `Mechanistic_Interpretability_Lecture_Notes.txt` (Slide 10), suppose a head at `END` assigns a QK score of **4.0** to `Mary` and **2.0** to `John` (ignoring other tokens):
$$\text{weight}(\text{Mary}) = \frac{e^4}{e^4 + e^2} = \frac{1}{1 + e^{-2}} = 0.881, \qquad \text{weight}(\text{John}) = 0.119$$
A modest score gap of 2 already sends **88.1%** of the attention weight to Mary, writing $0.881\,v_{\text{Mary}} + 0.119\,v_{\text{John}}$ into the residual stream.

### Head Composition
Because every head reads from and writes to the same residual stream, earlier heads compose with later heads: what an earlier head writes into the stream can become part of the query, key, or value of a head in a later layer (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 9, Pages 10–11). This composition is how multi-step algorithms such as IOI and induction heads are constructed.

---

## 3. Reading the Residual Stream: Logit Lens

The **Logit Lens** (nostalgebraist, 2020; `Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 11; `04-slides.txt`, Pages 6–12) asks: *at which layer does the answer appear at the final position?* After any intermediate block $\ell$, it applies the final layer normalization $\text{LN}_f$ and unembedding direction $u = W_U[\text{Mary}] - W_U[\text{John}]$:
$$\text{LD}(\ell) = u^\top \text{LN}_f\!\left(x^{(\ell)}\right)$$

Measured across the **160 IOI prompts** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 11):
- **Layers 0 through 7:** Curve stays flat near `0` — the answer is not yet present at `END`.
- **After Layer 7 attention:** Rises modestly to about `1.5`.
- **After Layer 9 attention:** Jumps sharply, peaking at **`16.8`**.
- **Final output (after Layer 11):** Settles to **`3.90`**.

**Critical Measurement Caution:** The intermediate peak of `16.8` does *not* prove the model is "more confident" at layer 9 than at the final output. Intermediate residual vectors have different overall norms, and $\text{LN}_f$ rescales each layer independently, making raw heights incomparable across layers (though part of the drop from L9 to L11 is real due to negative name movers). The safe reading of Logit Lens is *where* the answer emerges, not its calibrated strength. **Tuned Lens** (Belrose et al., 2023) addresses this by learning a small affine translator per layer; CS 221M (`04-slides.txt`, Page 12) also notes extensions including Backward Lens (Katz et al., 2024), Future Lens (Pal et al., 2023), and Diffusion Lens (Toker et al., 2024).

---

## 4. Direct Logit Attribution (DLA) and Attention Inspection

Because the final residual stream is a sum of component outputs $c$, freezing the prompt-specific final LayerNorm scale map $s$ decomposes the final logit difference into one direct term per component (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 12):
$$\text{LD} = u^\top s\!\left(x^{(0)} + \sum_c c\right) = \sum_c \tilde{u}^\top c + \text{const}$$
Each term $\tilde{u}^\top c$ is component $c$'s **Direct Logit Attribution (DLA)**.

Measured over the **160 clean IOI prompts** (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 12, Page 14):

| Head | Mean DLA (logits) | Role (Wang et al., 2023) |
| :--- | :---: | :--- |
| **9.9** | **`+3.06`** | Name mover |
| **10.7** | **`-2.15`** | Negative name mover |
| **9.6** | **`+1.18`** | Name mover |
| **11.10** | **`-0.87`** | Negative name mover |
| **10.0** | **`+0.69`** | Name mover |

Inspecting **Head 9.9's attention pattern** from `END` across the 160 clean prompts (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slide 13) shows Worked Example B occurring in the real model:
- **Mary (IO):** **`83.1%`** (median `85%`, minimum across all 160 prompts `50%`)
- **John, first mention (S1):** `5.2%`
- **John, repeated (S2):** `2.1%`
- **Everything else:** `9.7%`

---

## 5. Why Observational Decomposition Alone Stops Short of Causality

Both DLA and attention patterns carry built-in evidence limits (`Mechanistic_Interpretability_Lecture_Notes.txt`, Slides 12–14):
1. **DLA is blind to indirect paths:** By definition, DLA only credits the direct residual-stream write from a component to the unembedding. Earlier heads that matter by steering *where* later heads attend (such as S-inhibition heads or duplicate-token heads) receive zero DLA credit.
2. **Attention patterns are correlational:** Where a head looks does not prove the model relies on what it writes there — another redundant or compensating pathway could carry or cancel the decision (as later revealed for Head 9.6).

Thus, at Slide 14, Logit Lens + DLA + Head 9.9 attention provide strong **observational evidence** and a crisp hypothesis ("name movers in layers 9–10 copy the unrepeated name"), but **zero causal evidence**. Moving up the ladder requires activation patching.

---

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
