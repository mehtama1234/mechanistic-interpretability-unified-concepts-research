# Why does reading one next word miss what a network is really holding inside?

> Why can forcing a middle state to guess one next word hide rich ideas and circular patterns stored inside?

## The Core Answer

Checking only the next predicted word is like looking through a tiny peephole. Rich ideas and multi-word facts get squeezed into a single word guess, and ideas arranged in a circle cast a flat shadow that merges opposite points. Letting a model translate the hidden state into full sentences reveals far more, if we test against blind guessing.

## Five Steps Down to the Root Limit (Information)
1. **What changed:** Replaced fixed single-token unembedding readouts (Logit Lens / Tuned Lens) with model-as-decoder contextual patching (Patchscopes, LatentQA, Activation Oracles, PatchLens) and multi-dimensional subspace readouts for circular manifolds.
2. **Why it helps:** Using the model itself (or a trained activation decoder) to verbalize patched hidden states expands readout bandwidth from one vocabulary token to full natural-language descriptions, while 2D subspace readouts preserve cyclic angles that 1D linear projections collapse.
3. **Why that matters:** Hidden-state inspection faces an information limit: projecting high-dimensional intermediate states through a fixed 1D linear axis or single-token vocabulary readout discards multi-token structure, coordinate-frame rotations, and 2D circular geometry.
4. **Concrete picture:** Shining a flashlight from one side onto a clock face casts a flat shadow where 2 o'clock and 10 o'clock land on the exact same spot on the wall; you need two angles—or someone looking directly at the clock—to tell the true time.
5. **What would disprove it:** Patch a random or null vector into the exact same inspection prompt and compare decoder outputs against the real activation: if the decoder still produces confident descriptions from the prompt template alone, the reading is decoder hallucination rather than genuine internal information.

## Where This Applies — and Where It Stops
- **Familiar situation:** A doctor trying to understand a patient's full medical chart by asking only 'give me one single word' gets a vague guess, whereas handing the chart to a specialist who can answer open questions recovers the full diagnosis—provided the specialist does not invent symptoms from memory.
- **Where this stops matching:** A medical chart is written in a shared human language, whereas intermediate neural states live in rotated high-dimensional coordinates that may not align with the target decoder's own layer basis without a learned translator or careful layer matching.
- **Boundary / counterexample:** Natural-language activation decoders are observational tools: fluent verbalizations can come from the inspection prompt's prior, so decoded claims remain unverified until checked against null controls and causal patching in the source model.
- **Transfer check:** A team uses a trained Activation Oracle to inspect hidden states from a customer-support bot. When patched into the prompt 'The user's hidden frustration level is: x', the oracle outputs 'High frustration about billing' on 90% of samples. *Before trusting this reading as a live monitoring signal, what two controls must the team run to rule out decoder confabulation?*
  - *Strong answer:* Demands (1) null/random-vector or mismatched-activation patching controls into the exact same inspection prompt to measure how often the oracle hallucinates 'High frustration' from the prompt prior alone, and (2) causal intervention tests in the source bot confirming that perturbing the decoded state actually changes support behavior.
  - *Common misconception:* Treats the oracle's fluent, specific sentence as direct proof that the hidden state encodes billing frustration.

## Technical Terms & Sources
- **Technical terms:** **Logit Lens / Tuned Lens** (a single-word peephole that projects middle states onto the output vocabulary, optionally after a learned linear alignment), **Patchscopes** (patching a hidden state into a target inspection prompt so the model translates it into multi-word plain language), **LatentQA / Activation Oracles / PatchLens** (trained natural-language decoders and contextual patching checks that answer open questions about hidden states), **2D Circular Feature Manifold** (a ring-shaped arrangement of cyclic concepts whose full angle is lost if squashed into a 1D linear shadow)
- **Source:** `research/deep-surveys/hidden-state-decoding-and-feature-geometry.md` (SHA-256: `1821990ed21bfef8…`)
- **Scope limits:** A fluent natural-language description produced by Patchscopes, LatentQA, or an Activation Oracle does not prove the source model causally uses that description without null-vector controls and causal mediation tests.

*Draft under human review.*
