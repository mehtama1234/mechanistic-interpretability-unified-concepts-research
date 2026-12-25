---
course: mechanistic-interpretability-unified-concepts-research
fundamental_limit: information
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Mechanistic Interpretability From First Principles

> Understanding how a neural network actually computes an answer means tracing causal circuits through its layers — not just looking at which neurons happen to light up together.

## Causal Interventions Separate Real Internal Circuits From Mere Coincidence
<!-- section:core -->
*Seeing a neuron light up when a model answers a question proves correlation, not cause; only patching or ablating that pathway proves it drives the answer.*

**The Question:** How can researchers tell whether an internal pattern inside a language model is genuinely causing its answer or just coming along for the ride?

Inside a large neural network, thousands of internal numbers fire on every word. Simply noticing that one direction activates whenever a sentence mentions a city does not prove the model uses that direction to look up the country. True mechanistic work tests causal circuits directly. You swap activations between prompts, turn off specific heads, and check whether the model's final answer flips as predicted.

## Five Whys: From Black-Box Weights Down to Causal Circuit Verification
<!-- section:whys -->
*Five steps from opaque billion-weight tables down to testable circuit explanations.*

1. **Why can you not understand a neural network just by reading its raw weight numbers?**
   Individual weights interact across dozens of layers and share overlapping directions, so single numbers carry no standalone meaning.
2. **Why does finding a neuron that correlates with a topic not prove it causes the output?**
   Many internal features fire together by coincidence without feeding into the final prediction pathway.
3. **Why do activation patching and ablation tests reveal real internal circuits?**
   Swapping or zeroing a specific component and measuring how much the final answer shifts isolates the exact path carrying the causal signal.
4. **Why do overlapping features make circuit tracing hard at scale?**
   Models pack more concepts than neurons, so clean separate features only emerge after sparse decomposition — and even then, subtle backup circuits can hide.
5. **What hard limit sits at the bottom?**
   Observational correlation cannot prove internal cause: honest interpretability requires causal intervention tests and explicit checks for hidden backup pathways.

## Where Circuit Interpretability Works — and Where It Stops
<!-- section:boundary -->
*The exact boundary between clean lab circuits and complete safety guarantees.*

- **What Works Today:** Activation patching, causal ablation, sparse dictionary feature extraction, and targeted attribution graphs for auditing specific behaviors.
- **Physical Reality:** If zeroing out one attention head causes a model to stop copying repeated names while leaving all other grammar intact, that head is causally responsible for the copying step.
- **Where This Rule Stops:** Full circuit maps remain incomplete on giant frontier models, so interpretability serves as an audit and debugging microscope rather than a standalone security wall.
- **What Would Prove This Wrong:** If pure correlation without causal patching reliably predicted how editing a network changes unseen outputs, causal interventions would not be needed.

*Draft under human review.*
