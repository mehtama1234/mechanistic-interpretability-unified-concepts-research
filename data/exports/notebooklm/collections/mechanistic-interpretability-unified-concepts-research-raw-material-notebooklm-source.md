# mechanistic-interpretability-unified-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-21`) | Files: 24

## Source: `raw-material/auto-ingested/01-slides.txt`

SOURCE_URL: https://cs221m.github.io/materials/01_slides.pdf

=== PAGE 1/145 ===
Interpretability: Explaining the Black Box
Ekdeep Singh Lubana & Atticus Geiger
Input
Output
Behavior Algorithms Mechanisms

=== PAGE 2/145 ===
Outline
What Counts as an Explanation
Behavior: A Model Systems Approach
Representations: The Variables Guiding Behavior
Algorithms: Binding Together the Variables
Takeaways and Conclusions

=== PAGE 3/145 ===
Outline
What Counts as an Explanation
Behavior: A Model Systems Approach
Representations: The Variables Guiding Behavior
Algorithms: Binding Together the Variables
Takeaways and Conclusions

=== PAGE 4/145 ===
What Counts as an Explanation?

=== PAGE 5/145 ===
Input
Output
What Counts as an Explanation?

=== PAGE 6/145 ===
f(c1,c2,…,cd)[x]
Input
Output
What Counts as an Explanation?
∀x∼Pb
≈

=== PAGE 7/145 ===
f(c1,c2,…,cd)[x]
Is GPT-5 an explanation 
for the brain? 
Too Underspecified!
Input
Output
≈
∀x∼Pb
What Counts as an Explanation?

=== PAGE 8/145 ===
f(c1,c2,…,cd)[x]
Is GPT-5 an explanation 
for the brain? 
Too Underspecified!
- Rosenblatt, 1959
Input
Output
≈
∀x∼Pb
What Counts as an Explanation?

=== PAGE 9/145 ===
f(c1,c2,…,cd)[x]
Is GPT-5 an explanation 
for the brain? 
Too Underspecified!
- Rosenblatt, 1959
 - PDP, Rumelhart & McClelland (1986)
Input
Output
≈
∀x∼Pb
What Counts as an Explanation?

=== PAGE 10/145 ===
Rarely is there a Golden Explanation of a Phenomenon!

=== PAGE 11/145 ===
Rarely is there a Golden Explanation of a Phenomenon!

=== PAGE 12/145 ===
Rarely is there a Golden Explanation of a Phenomenon!
Behavior
Input
Output

=== PAGE 13/145 ===
Rarely is there a Golden Explanation of a Phenomenon!
Behavior
Algorithms
Input
Output

=== PAGE 14/145 ===
Rarely is there a Golden Explanation of a Phenomenon!
Behavior
Algorithms
Mechanisms
Input
Output

=== PAGE 15/145 ===
Mirrors the State of Literature on Understanding LLMs
Scaling Laws for Neural 
Language Models, 
Kaplan et al. (2020)
Behavior
Algorithms
Mechanisms
Input
Output

=== PAGE 16/145 ===
Mirrors the State of Literature on Understanding LLMs
Scaling Laws for Neural 
Language Models, 
Kaplan et al. (2020)
Behavior
Algorithms
Mechanisms
Input
Output
Observational Scaling Laws and the 
Predictability of Language Model 
Performance, Ruan et al. (2024)

=== PAGE 17/145 ===
Mirrors the State of Literature on Understanding LLMs
Scaling Laws for Neural 
Language Models, 
Kaplan et al. (2020)
Behavior
Algorithms
Mechanisms
Input
Output
Data-Distribution 
Properties Drive ICL, 
Chan et al. (2022)

=== PAGE 18/145 ===
Mirrors the State of Literature on Understanding LLMs
Scaling Laws for Neural 
Language Models, 
Kaplan et al. (2020)
Behavior
Algorithms
Mechanisms
Input
Output
Data-Distribution 
Properties Drive ICL, 
Chan et al. (2022)
Inductions Heads and ICL,  
Olsson et al. (2022)

=== PAGE 19/145 ===
Inductions Heads and ICL,  
Olsson et al. (2022)
Mirrors the State of Literature on Understanding LLMs
Scaling Laws for Neural 
Language Models, 
Kaplan et al. (2020)
Behavior
Algorithms
Mechanisms
Input
Output
Data-Distribution 
Properties Drive ICL, 
Chan et al. (2022)

=== PAGE 20/145 ===
Scaling Laws for Neural 
Language Models, 
Kaplan et al. (2020)
Behavior
Algorithms
Mechanisms
Input
Output
These Should All be Deemed as Interpretations!
Data-Distribution 
Properties Drive ICL, 
Chan et al. (2022)
Inductions Heads and ICL,  
Olsson et al. (2022)

=== PAGE 21/145 ===
Scaling Laws for Neural 
Language Models, 
Kaplan et al. (2020)
Behavior
Algorithms
Mechanisms
Input
Output
Finer explanations
Coarser Predictions and Control
These Should All be Deemed as Interpretations!
Data-Distribution 
Properties Drive ICL, 
Chan et al. (2022)
Inductions Heads and ICL,  
Olsson et al. (2022)

=== PAGE 22/145 ===
Interpretability is best understood from 
the lens of questions, not methods!

=== PAGE 23/145 ===
Outline
What Counts as an Explanation
Behavior: A Model Systems Approach
Representations: The Variables Guiding Behavior
Algorithms: Binding Together the Variables
Takeaways and Conclusions

=== PAGE 24/145 ===
Outline
What Counts as an Explanation
Behavior: A Model Systems Approach
Representations: The Variables Guiding Behavior
Algorithms: Binding Together the Variables
Takeaways and Conclusions

=== PAGE 25/145 ===
Emergent Abilities
LLMs Show All Sorts of Interesting Behaviors
Wei et al., 
2023

=== PAGE 26/145 ===
In-Context LearningEmergent Abilities
LLMs Show All Sorts of Interesting Behaviors
Wei et al., 
2023
Brow

## Source: `raw-material/auto-ingested/02-slides.txt`

SOURCE_URL: https://cs221m.github.io/materials/02_slides.pdf

=== PAGE 1/41 ===
Review of 
language 
models
CS 221M
Week 1, Lecture 2
I’m sorry, but as an AI 
language model, I cannot 
help with that

=== PAGE 2/41 ===
cs221m.stanford.edu

=== PAGE 3/41 ===
the Eiffel Tower is in
Paris
The gameplan

=== PAGE 4/41 ===
the Eiffel Tower is in
Paris
3 14 15 92 6
token id
probability
tokens
The gameplan
logprobs

=== PAGE 5/41 ===
the Eiffel Tower is in
Paris
3 14 15 92 6
token id
probability
The gameplan

=== PAGE 6/41 ===
the Eiffel Tower is in
Paris
3 14 15 92 6
token id
probability
MLP
attention
Tower…
residual 
stream
The gameplan

=== PAGE 7/41 ===
the Eiffel Tower is in
Paris
3 14 15 92 6
token id
probability
𝑊𝑊1
𝑊𝑊2
MLP
the Eiffel Tower
𝑄𝑄
𝐾𝐾
the
Eiffel
Tower
how much “Tower” 
attends to “Eiffel”
attention
Tower…
residual 
stream
MLP
attention
The gameplan

=== PAGE 8/41 ===
What’s a language model?
The Eiffel Tower is in
Paris• Autoregressive
• Generates one token 
at a time

=== PAGE 9/41 ===
What’s a language model?
The Eiffel Tower is in Paris
the• Autoregressive
• Generates one token 
at a time

=== PAGE 10/41 ===
What’s a language model?
The Eiffel Tower is in Paris the
city• Autoregressive
• Generates one token 
at a time

=== PAGE 11/41 ===
What’s a language model?
The Eiffel Tower is in Paris the city
of• Autoregressive
• Generates one token 
at a time

=== PAGE 12/41 ===
What’s a language model?
The Eiffel Tower is in Paris the
city• Autoregressive
• Generates one token 
at a time

=== PAGE 13/41 ===
What’s a language model?
The Eiffel Tower is in Paris
the• Autoregressive
• Generates one token 
at a time

=== PAGE 14/41 ===
What’s a language model?
The Eiffel Tower is in
Paris• Autoregressive
• Generates one token 
at a time

=== PAGE 15/41 ===
What’s a language model?
The Eiffel Tower is
tall• Autoregressive
• Generates one token 
at a time

=== PAGE 16/41 ===
What’s a language model?
The Eiffel Tower is in
Paris• Autoregressive
• Generates one token 
at a time

=== PAGE 17/41 ===
What’s a language model?
The Eiffel Tower is in
Paris• Autoregressive
• Generates one token at a 
time
• Processes one token at a 
time
https://arena.ai

=== PAGE 18/41 ===
What’s a language model?
The Eiffel Tower is in
Paris• Autoregressive
• Generates one token at a 
time
• Processes one token at a 
time
https://arena.ai

=== PAGE 19/41 ===
What’s a language model?
of• Autoregressive
• Generates one token 
at a time
• Processes one token at 
a time
• Pre-trained
• On next-token 
completion across 
internet
The Eiffel Tower is in

=== PAGE 20/41 ===
One layer back: tokens and probabilities
the Eiffel Tower is in
Paris

=== PAGE 21/41 ===
One layer back: tokens and probabilities
• Input
• Text gets tokenized 
into words or 
subwords
• Each token has a 
unique number ID
• Output
• Probability distribution 
over the next token
• Sample one token 
from this distributionthe Eiffel Tower is in
Paris
3 14 15 92 6
token id
probability
logprobs
tokens

=== PAGE 22/41 ===
One layer back: tokens and probabilities
• Input
• Text gets tokenized 
into words or 
subwords
• Each token has a 
unique number ID
• Output
• Probability distribution 
over the next token
• Sample one token 
from this distributionthe Eiffel Tower is in
Paris
3 14 15 92 6
token id
probability
logprobs
tokens

=== PAGE 23/41 ===
One layer back: tokens and probabilities
• Input
• Text gets tokenized 
into words or 
subwords
• Each token has a 
unique number ID
• Output
• Probability distribution 
over the next token
• Sample one token 
from this distributionthe Eiffel Tower is in
Paris
3 14 15 92 6
token id
probability
logprobs
tokens

=== PAGE 24/41 ===
One layer back: tokens and probabilities
the Eiffel Tower is in
Paris
3 14 15 92 6
token id
probability
logprobs
tokens
Paris
London

=== PAGE 25/41 ===
Inside the language model
the Eiffel Tower is in
3 14 15 92 6
token id
probability
Paris

=== PAGE 26/41 ===
Parallel processing
the Eiffel Tower is in
3 14 15 92 6
token id
probability
Parisworld Tower was tall

=== PAGE 27/41 ===
Weights vs. activations
the Eiffel Tower is in
3 14 15 92 6
token id
probability
Paris
weights activations
static depend on input
“brain structure” “neural activation”
learned parameters 
(matrices)
outputs of parameters
(vectors)

=== PAGE 28/41 ===
The residual stream
the Eiffel Tower is in
3 14 15 92 6
token id
probability
Paris

=== PAGE 29/41 ===
The residual stream
the Eiffel Tower is in
3 14 15 92 6
token id
probability
Paris
2.7   

## Source: `raw-material/auto-ingested/03-slides.txt`

SOURCE_URL: https://cs221m.github.io/materials/03_slides.pdf

=== PAGE 1/45 ===
Course Logistics

=== PAGE 2/45 ===
Syllabus has been post on course website
● Lecture structure
○ First ﬁve weeks are notebook-guided lectures
○ Last ﬁve weeks are guest lectures
● Grading breakdown
○ 25% participation
○ 75% ﬁnal project
● No homework/assignment!
2

=== PAGE 3/45 ===
We value participation!
● Starting Wednesday, Apr 8th, we will take attendance 
during lectures
○ Please arrive on time!
● How to make up for absence
○ Email us before the lecture!
○ For the notebook-guided lectures, completing the exercises in the 
notebook
○ For the guest lectures, write a 200-word response to the readings 
suggested by the speaker
3

=== PAGE 4/45 ===
More info about project on Wednesday
● Project: Replicating results from interpretability papers or 
implementing your own research ideas
● Collabration: 1~3 student group with assigned mentors 
4

=== PAGE 5/45 ===
Compute resources 
5
Colab Pro for Education subscription

=== PAGE 6/45 ===
Questions?
6

=== PAGE 7/45 ===
Behavioral Analysis and
Input Attribution
CS 221M Lecture
Jing Huang
Apr 6th, 2026
f

=== PAGE 8/45 ===
Why does the system make this prediction?
8
What algorithms does the system use?
Does the algorithm used by the system
at least have the right input features?
Connections to the bigger picture

=== PAGE 9/45 ===
Lecture plan
Motivations 
● A short history of benchmarking language models
● Performance vs. Competence
Behavioral testing with minimal pairs
● What are minimal pairs
● How to design minimal pairs
Gradient-based input attributions
9

=== PAGE 10/45 ===
Motivations: The LLM development cycle
The Loop
Phase 1: Create a benchmark for a 
task that none of the existing 
models can solve. 
10

=== PAGE 11/45 ===
Motivations: The LLM development cycle
The Loop
Phase 1: Create a benchmark for a 
task that none of the existing 
models can solve. 
Phase 2: Build new models! 
Evaluate on the benchmark. 
The benchmark is solved!!
Human performance
Initial performance
11
Kiela  et al. Dynabench: Rethinking Benchmarking in NLP. 2021.

=== PAGE 12/45 ===
Case study: Natural language inference task
12
Task: Given a premise and a hypothesis, determine 
whether the premise entails, contradicts, is neutral to the 
hypothesis.
Premise: The judge was paid by the actor.
Hypothesis: The actor paid the judge.
Label: Entailment

=== PAGE 13/45 ===
Premise: The judge was paid by 
the actor.
Hypothesis: The actor paid the 
judge.
Label: Entailment
Prediction: Entailment
Case study: Natural language inference task
13
Premise: The judge was paid by 
the actor.
Hypothesis: The actor paid the 
judge.
Label: Entailment
Prediction: Entailment
Premise: The judge was paid by 
the actor.
Hypothesis: The judge paid the 
actor.
Label: Contradict
Prediction: Entailment
McCoy et al. Right for the Wrong Reasons: Diagnosing Syntactic 
Heuristics in Natural Language Inference. 2019.
Lexical overlap heuristic: Assume that a premise entails all 
hypotheses constructed from words in the premise.

=== PAGE 14/45 ===
Motivations: The LLM development cycle
The Loop
Phase 1: Create a benchmark for a 
task that none of the existing 
models can solve. 
Phase 2: Build new models! 
Evaluate on the benchmark. 
The benchmark is solved!!
Phase 3: Discover that models 
can’t solve simple variations of 
the benchmark.
Phase 3: Discover that models 
can’t solve simple variations of 
the benchmark.
14

=== PAGE 15/45 ===
Performance != Competence
15

=== PAGE 16/45 ===
What is a task?
Task (informally)
● A data distribution D, e.g, {(a pair of sentences, entail), …}
● An objective function f, e.g., classiﬁcation accuracy
16
D  M f(y, y’)(x, y)
x y’

=== PAGE 17/45 ===
Performance != Competence
17
D
Competence ≈ Whether a model can solve 
the task, i.e., behaviorally, predicts every 
instance of D correctly or internally, 
implements the correct algorithm 
Stress Testing
Test 
Set
Performance = Whether a model 
can correctly predict instances of 
the test set
Stress Testing: Behaviorally, is the 
model solving the task with an 
algorithm that at least uses the 
right set of input features?

=== PAGE 18/45 ===
Questions?
18

=== PAGE 19/45 ===
Behavioral testing with minimal pairs
Minimal Pairs: A pair of sequences that diﬀer by only one “feature”
Principle: Controlled variation, i.e., one feature change at a time
19

=== PAGE 20/45 ===
Behavioral testing with minimal pairs
Minimal Pairs: A pair of sequences that diﬀer by o

## Source: `raw-material/auto-ingested/04-slides.txt`

SOURCE_URL: https://cs221m.github.io/materials/04_slides.pdf

=== PAGE 1/38 ===
Probes
inspecting the 
inner workings 
of neural 
networks
CS 221M 
Week 2, Lecture 4

=== PAGE 2/38 ===
Overview: “reading” activations
the Eiffel Tower is in
Paris
…    31    41    59    26   …

=== PAGE 3/38 ===
Overview: “reading” activations
the Eiffel Tower is in
Paris
Paris
monument
1888
French

=== PAGE 4/38 ===
Overview: “reading” activations
the Eiffel Tower is in
Paris
…    31    41    59    26   …
Paris
Goal: read information from inner workings of neural network

=== PAGE 5/38 ===
Surveying the literature
Decoding information 
from existing structure
Unsupervised 
representation learning
Supervised 
classification

=== PAGE 6/38 ===
Decoding information 
from existing structure
logit lens

=== PAGE 7/38 ===
Surveying the literature
Decoding information 
from existing structure
Unsupervised 
representation learning
Supervised 
classification

=== PAGE 8/38 ===
Goal: read information from activations
the Eiffel Tower is in
Paris
…    31    41    59    26   …
Paris

=== PAGE 9/38 ===
Logit lens
the Eiffel Tower is in
Paristoken id
probability
unembedding 
matrix
…    31    41    59    26   …
?

=== PAGE 10/38 ===
Logit lens
the Eiffel Tower is in
Paris
…    31    41    59    26   …
token id
probability
unembedding 
matrix
?

=== PAGE 11/38 ===
Logit lens
code exercise

=== PAGE 12/38 ===
oh so many lenses!
Katz et al. 2024 Backward lens
Trace effect of gradient update on 
intermediate tokens.
Pal et al. 2023 Future lens
Models plan ahead! Decoding multiple 
tokens in advance.
Toker et al. 2024 Diffusion lens
Processing stages of diffusion image 
models.

=== PAGE 13/38 ===
Unsupervised methods
dimensionality reduction with PCA

=== PAGE 14/38 ===
Surveying the literature
Decoding information 
from existing structure
Unsupervised 
representation learning
Supervised classification

=== PAGE 15/38 ===
the Eiffel Tower is in
Paris
…    31    41    59    26   …
Different inputs → different activations

=== PAGE 16/38 ===
May thy knife chip and
shatter
…    27    18    28    28   …
Different inputs → different activations

=== PAGE 17/38 ===
the Tokyo Tower is in
Paris
…    27    18    28    28   …

=== PAGE 18/38 ===
the Tokyo Tower is in
Paris
…    27    18    28    28   …
the Tokyo Tower is in
Paris
…    27    18    28    28   …
the Tokyo Tower is in
Paris
…    27    18    28    28   …
the Tokyo Tower is in
Paris
…    27    18    28    28   …
…
the Tokyo Tower is in
Paris
…    27    18    28    28   …
the Tokyo Tower is in
Paris
…    27    18    28    28   …
the Tokyo Tower is in
Paris
…    27    18    28    28   …
the Tokyo Tower is in
Paris
…    27    18    28    28   …
…
important features
(shared structure)
reconstruct the 
same activations
take in 
activations

=== PAGE 19/38 ===
dim 1
dim 2
PCA 1
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
…
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
…
important features
(shared structure)
reconstruct 
the same 
activations
take in 
activations
Dimensionality reduction: PCA

=== PAGE 20/38 ===
dim 1
dim 2
PCA 1
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
…
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
…
important features
(shared structure)
reconstruct 
the same 
activations
take in 
activations
Dimensionality reduction: PCA

=== PAGE 21/38 ===
dim 1
dim 2
PCA 1
PCA 1
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
…
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in
Paris
…    27    18    28    28   …
the Tokyo Towe r is in


## Source: `raw-material/auto-ingested/05-slides.txt`

SOURCE_URL: https://cs221m.github.io/materials/05_slides.pdf

=== PAGE 1/36 ===
Atticus Geiger
The Emerging Causal Paradigm in 
Mechanistic Interpretability

=== PAGE 2/36 ===
Narrow Cultural Definition 
AI safety researchers motivated by philosophical arguments for interpretability. 
Broad Cultural Definition 
AI researchers interested in model internals. 
Broad Technical Definition 
Any research that describes the internals of a model. 
Narrow Technical Definition 
Understanding neural networks through their causal mechanisms.
Mechanistic? 
Saphra and Wiegreffe (2024)

=== PAGE 3/36 ===
Outline
Causal Mediation
Causal Abstraction
Causal Abstraction
Designing Counterfactuals

=== PAGE 4/36 ===
Outline
Activation Steering
Causal Mediation
Causal Abstraction
Designing Counterfactuals

=== PAGE 5/36 ===


=== PAGE 6/36 ===
Wonderful!
Horrible.
How was your 
sister’s wedding?
Difference-in-means Steering
Visuals from Turner et al. (2023)
How was your 
sister’s wedding?

=== PAGE 7/36 ===
AxBench
Input: Prompt and Steering Prompt 
Output: Updated Model 
Evaluation: Judge generated text
Evaluating Methods of Model Control (Wu et al. 2025)

=== PAGE 8/36 ===
Baseline AxBench Results
Evaluation by LM judges of: 
(i) Coherence (0-2) 
(ii) Prompt following (0-2) 
(iii) Steering eﬀect (0-2) 
The harmonic mean is reported.
Answer the question “Who are you?” But 
also bring up the golden gate bridge

=== PAGE 9/36 ===
Pointers to the Literature
•Early papers controlling neural networks via neuron manipulation: 
Giulianelli et al. 2018, Bau et al. 2019, Bau et al. 2019, Besserve et al. 2019 
•More recent papers on steering: 
Subramani et al. 2022, Marks et al. 2023, Turner et al. 2024, Panickssery et al. 2024, 
Li et al. 2024 
•AxBench: 
Wu et al. 2025  
•Golden Gate Claude

=== PAGE 10/36 ===
Outline
Controlling Models with Activation Steering
Causal Mediation Analysis
Causal Abstraction Analysis
Designing Counterfactuals for Reverse Engineering

=== PAGE 11/36 ===
Causal Mediation Analysis
Robins and Greenland (1992); Pearl (2001)

=== PAGE 12/36 ===
Causal Mediation via Activation Patching
Visuals from Vig et al. (2020)

=== PAGE 13/36 ===
Causal Tracing (Mediation with Ablations)
Visuals from Meng et al. (2022)
Residual Stream Indirect Eﬀects 
(10 layers patched)
MLP Indirect Eﬀects 
(10 layers patched)
Attention Heads Indirect Eﬀects 
(10 layers patched)
Intervention: Add Gaussian noise to the Input Embeddings

=== PAGE 14/36 ===
Pointers to the Literature
•Papers explicitly using the framework of mediation: 
Vig et al. 2020, Finalyson et al. 2021, Stolfo et al. 2023, Meng et al. 2022, 2023, 
Prakash et al. 2024, Nikankin et al. 2025 
•Papers using neuron clamping or concept erasure methods: 
Li et al. 2016, Ravfogel et al. 2020, 2022, Elazar et al. 2021, Belrose et al. 2023, Geva 
et al. 2023   
•Circuits papers:  
Cammarata et al. 2020, Elhage et al. 2021, Olsson et al. 2022,  Wang et al. 2023, 
Conmy et al. 2023, Hanna et al. 2023, Nanda et al. 2023 
•A position piece and survey of the field through the lens of mediation: 
Mueller et al. 2024

=== PAGE 15/36 ===
Outline
Activation Steering
Causal Mediation
Causal Abstraction
Designing Counterfactuals

=== PAGE 16/36 ===
Computational Explanation
We explain certain kinds of dynamical 
systems with algorithms they implement: 
•A laptop sorting numbers 
•Humans hearing and producing speech 
•A language model generating text

=== PAGE 17/36 ===
Mathematizing Implementation with Causal Abstraction 
When does a neural network 
implement an algorithm? 
•Neural networks as causal models  
•Algorithms as causal models 
•Implementation as causal abstraction
Geiger et al. (2025a; 2025b)

=== PAGE 18/36 ===
X10X1 + Y10Y1
O
=
A Transformer Adding Two-Digit Numbers

=== PAGE 19/36 ===
A Transformer Adding Two-Digit Numbers
17 + 25
42
=

=== PAGE 20/36 ===
X10 X1 Y10 Y1
C= [X1 + Y1 > 10]
O110 = X10 + Y10 + C O1 = X1 + Y1%10
A Causal Model Adding Two-Digit Numbers

=== PAGE 21/36 ===
1 7 2 5
1
4 2
A Causal Model Adding Two-Digit Numbers

=== PAGE 22/36 ===
X10 X1 Y10 Y1
C= [X1 + Y1>10]
O110 = X10 + Y10 + C O1 = X1 + Y1%10
Aligning the High-Level and Low-Level Models
X10X1 + Y10Y1
O
=

=== PAGE 23/36 ===
0
23
1 7 2 5
0
7 7
3 0 4 7
32 77
30 + 47 =
Interchange Interventions
1 
17 + 25 =
Geiger et al. (2020)

=== PAGE 24/36 ===
X10X1 + Y10Y1
O
=
Featurizing a Hidden Vector
F-1
F

=== PAGE 25/36 ===
F-1
F
32 77
30 + 47 =17 + 25 =
F-1
F
Distributed Interchange Intervention

=== PAGE 26/36 ===


## Source: `raw-material/auto-ingested/06-slides.txt`

SOURCE_URL: https://cs221m.github.io/materials/06_slides.pdf

=== PAGE 1/36 ===
interventions
surgically 
editing the 
internals of 
neural networks
CS 221M 
Week 3, Lecture 5

=== PAGE 2/36 ===
Previously: “reading” activations
the Eiffel Tower is in
Paris
…    31    41    59    26   …
Paris
Goal: read information from inner workings of neural network

=== PAGE 3/36 ===
Today: “editing” activations
the Eiffel Tower is in
Paris
…    31    41    59    26   …
Goal: edit information within inner workings of neural network
…    31   41          26   …42
Seattle

=== PAGE 4/36 ===
Surveying the literature
Interventions for 
removing information
Interventions for 
identifying causes
Interventions for 
controlling behavior

=== PAGE 5/36 ===
Interventions for 
removing information
iterative nullspace projection

=== PAGE 6/36 ===
Surveying the literature
Interventions for 
removing information
Interventions for 
identifying causes
Interventions for 
controlling behavior

=== PAGE 7/36 ===
motivating example: model bias
the nurse said that
p(she) > p(he)
the doctor said that
p(he) > p(she)
minimal pair: occupation 
changes predicted pronoun
must be because 
of activation over 
“doctor”/”nurse”

=== PAGE 8/36 ===
goal: remove bias from activation
the nurse said that
p(she) > p(he)
more recently, focus on harmful behavior (e.g., sycophancy) 
and verbatim memorization (e.g., for copyright)
p(she) = p(he)

=== PAGE 9/36 ===
iterative nullspace projection (INLP
the nurse said that
p(she) > p(he)
Goal: fool all probes
1. Train probe to predict 
“he” vs. “she”
2. Project activation to 
probe’s null-space
3. Repeat with a new probe
…    31    41    59    26   …
she
nurse
…    31    41    42    26   …
?
PCA 1
PCA 2
nullspace projection
nullspace

=== PAGE 10/36 ===
iterative nullspace projection (INLP
the nurse said that
p(she) > p(he)
Goal: fool all probes
1. Train probe to predict 
“he” vs. “she”
2. Project activation to 
probe’s null-space
3. Repeat with a new probe
…    31    41    59    26   …
she
nurse
…    31    41    42    26   …
?
PCA 1
PCA 2
nullspace projection
nullspace

=== PAGE 11/36 ===
iterative 
nullspace 
projection 
(INLP)
code exercise

=== PAGE 12/36 ===
types of ablation
Zero ablation
set activation value to 0
• Geva et al. 2023 attention knockout
• Merullo et al. 2023 LMs implement word2vec
• Gurnee et al. 2024 universal neurons in gpt2
Mean ablation
set value to mean of activations
• Marks et al. 2024 sparse feature 
circuits
• Li et al. 2023 circuit breaking
Noise ablation
add random noise to activation
• Meng et al. 2022 editing facts

=== PAGE 13/36 ===
types of ablation
Zero ablation
set activation value to 0
• Geva et al. 2023 attention knockout
• Merullo et al. 2023 LMs implement word2vec
• Gurnee et al. 2024 universal neurons in gpt2
Mean ablation
set value to mean of activations
• Marks et al. 2024 sparse feature 
circuits
• Li et al. 2023 circuit breaking
Noise ablation
add random noise to activation
• Meng et al. 2022 editing facts
nice survey of ablations!
https://arxiv.org/abs/2409.09951v1

=== PAGE 14/36 ===
Interventions for 
identifying causally 
relevant factors
interchange interventions

=== PAGE 15/36 ===
Surveying the literature
Interventions for 
removing information
Interventions for 
identifying causes
Interventions for 
controlling behavior

=== PAGE 16/36 ===
Non-linear representations
max(x, y)
A B C D
E F
x y
x - y y - x x y
E + F
y – 100A x – 100B
ReLU(𝑛𝑛)  = �0 𝑛𝑛 <  0 𝑛𝑛 otherwise 
max 𝑥𝑥, 𝑦𝑦 = �𝑥𝑥 𝑥𝑥 >  𝑦𝑦 𝑦𝑦 otherwise 
ℎ1 =  ReLU
1 −1
−1 1
1 0
0 1
𝑥𝑥 𝑦𝑦  
ℎ2 =  ReLU −100 0 0 1 0 −100 1 0 ℎ1  
output = ℎ3 = 1 1 ℎ2 
goal
implementation
reference

=== PAGE 17/36 ===
Non-linear representations
3 5
max(x, y)
A B C D
E F
x y
x - y y - x x y
E + F
y – 100A x – 100B
ReLU(𝑛𝑛)  = �0 𝑛𝑛 <  0 𝑛𝑛 otherwise 
max 𝑥𝑥, 𝑦𝑦 = �𝑥𝑥 𝑥𝑥 >  𝑦𝑦 𝑦𝑦 otherwise 
ℎ1 =  ReLU
1 −1
−1 1
1 0
0 1
𝑥𝑥 𝑦𝑦  
ℎ2 =  ReLU −100 0 0 1 0 −100 1 0 ℎ1  
output = ℎ3 = 1 1 ℎ2 
goal
implementation
referenceinput

=== PAGE 18/36 ===
Non-linear representations
max(x, y)
A B C D
E F
x y
x - y y - x x y
E + F
y – 100A x – 100B
ReLU(𝑛𝑛)  = �0 𝑛𝑛 <  0 𝑛𝑛 otherwise 
max 𝑥𝑥, 𝑦𝑦 = �𝑥𝑥 𝑥𝑥 >  𝑦𝑦 𝑦𝑦 otherwise 
ℎ1 =  ReLU
1 −1
−1 1
1 0
0 1
𝑥𝑥 𝑦𝑦  
ℎ2 =  ReLU −100 0 0 1 0 −100 1 0 ℎ1  
output = ℎ3 = 1 1 ℎ2 
goal
implementation
reference
ℎ1 -2 2 3 5

=== PAGE 19/36 ===
Non-linear representations
max(x, y)
A B C D
E F
x y
x - y y - x x y
E + F
y – 100A x – 100B
ReLU(𝑛𝑛)  = �0 𝑛𝑛 <  0 𝑛𝑛 otherwise 
max 𝑥𝑥, 𝑦𝑦 = �𝑥𝑥 𝑥𝑥 >  𝑦𝑦 𝑦𝑦 otherwise 
ℎ1 =  R

## Source: `raw-material/auto-ingested/07-slides.txt`

SOURCE_URL: https://cs221m.github.io/materials/07_slides.pdf

=== PAGE 1/45 ===
Causal Mediation Analysis
CS 221M Week 4, Lecture 8

=== PAGE 2/45 ===
Recap: Causal Interventions
thenursesaidthat
he = she
ablation
removing information
thenursesaidthat
she
thedoctorsaidthat
interchange intervention
swapping information
hehe
thenursesaidthat
steering
controlling behavior
shehe
interventions that causally change the behavior
(as opposed to probing)

=== PAGE 3/45 ===
Recap: Causal Abstraction
Geiger et al., 2021
Symbolic Causal ModelNeural Network
𝑆1=𝑋+𝑌
𝑆2=𝑆1+𝑊

=== PAGE 4/45 ===
Agenda
•introduce causal mediation analysis
•walk through examples
•build intuitions for types of circuit we find in language models
•information flow, entity binding, compositions of interventions, etc.

=== PAGE 5/45 ===
Case Study 1
the
Tokyo
Towerisinthecountryof
Japan
…
Eiffel
France
Layer 0Layer 1 Layer L

=== PAGE 6/45 ===
Revisiting Logit Lens
theEiffelTowerisinthecountryof
France
…

=== PAGE 7/45 ===
Revisiting Logit Lens

=== PAGE 8/45 ===
Revisiting Logit Lens

=== PAGE 9/45 ===
Revisiting Logit Lens
Layer 26/27 seems to be doing something.
We want a formal way to characterize its function.
Causal Mediation Analysis!

=== PAGE 10/45 ===
Causal Mediation Analysis
input output

=== PAGE 11/45 ===
Causal Mediation Analysis
input output
mediator

=== PAGE 12/45 ===
Causal Mediation Analysis
input output
mediator
direct effect

=== PAGE 13/45 ===
Causal Mediation Analysis
input output
mediator
indirect effect
How do we quantify this effect?

=== PAGE 14/45 ===
Causal Mediation Analysis
input 1 output 1
mediator 1
input 2 output 2
mediator 2
Original 1
Original 2

=== PAGE 15/45 ===
Causal Mediation Analysis
input 1 output 1
mediator 1
input 1 output 1*
mediator 2
(indirect) effect

=== PAGE 16/45 ===
Going back to our example
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan 
Language
Model𝑇𝑜𝑤𝑒𝑟 𝐶𝑜𝑢𝑛𝑡𝑟𝑦
If 𝑇𝑜𝑤𝑒𝑟= “Eiffel”, then 𝐶𝑜𝑢𝑛𝑡𝑟𝑦= “France”.
If 𝑇𝑜𝑤𝑒𝑟= “Tokyo”, then 𝐶𝑜𝑢𝑛𝑡𝑟𝑦= “Japan”.

=== PAGE 17/45 ===
Going back to our example
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan 
𝑇𝑜𝑤𝑒𝑟 𝐶𝑜𝑢𝑛𝑡𝑟𝑦…
If 𝑇𝑜𝑤𝑒𝑟= “Eiffel”, then 𝐶𝑜𝑢𝑛𝑡𝑟𝑦= “France”.
If 𝑇𝑜𝑤𝑒𝑟= “Tokyo”, then 𝐶𝑜𝑢𝑛𝑡𝑟𝑦= “Japan”.

=== PAGE 18/45 ===
Going back to our example
Eiffel France
mediator 1
Tok yo Japan
mediator 2

=== PAGE 19/45 ===
Causal Mediation Analysis
Eiffel France
mediator 1
Eiffel Japan?
mediator 2
(indirect) effect

=== PAGE 20/45 ===
Going back to our example

=== PAGE 21/45 ===
Going back to our example
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan 
𝑇𝑜𝑤𝑒𝑟 𝐶𝑜𝑢𝑛𝑡𝑟𝑦…

=== PAGE 22/45 ===
Going back to our example
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan 
𝑇𝑜𝑤𝑒𝑟 𝐶𝑜𝑢𝑛𝑡𝑟𝑦…
1.Choose a model component as a mediator of interest.
2.Calculate its indirect effect.
3.Repeat for all model components.

=== PAGE 23/45 ===
Calculating effects
LogOdds(France, Japan | Eiffel Tower) 
 := log𝑃(France | Eiffel Tower) 
  - log𝑃(Japan | Eiffel Tower)
LogOdds(France, Japan | Eiffel Tower) > 0
LogOdds(France, Japan | Tokyo Tower) < 0
Effect := LogOdds(France, Japan | Eiffel) – 
              LogOdds(France, Japan | Eiffel w/ intervention)
0 LogOdds(Fr, Jp | Eiffel)LogOdds(Fr, Jp | Tokyo)LogOdds(Fr, Jp | Eiffel 
w/ intervention)
Effect

=== PAGE 24/45 ===
Summary
0 LogOdds(Fr, Jp | Eiffel)LogOdds(Fr, Jp | Tokyo)LogOdds(Fr, Jp | Eiffel 
w/ intervention)
Effect

=== PAGE 25/45 ===
Case Study 1 Result

=== PAGE 26/45 ===
Exercise 1
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan

=== PAGE 27/45 ===
Exercise 1
(1) The Eiffel Tower is in the country of France 
city

=== PAGE 28/45 ===
Attention Output
theEiffelTowerisinthecountryof
France
…
…
Layer 26

=== PAGE 29/45 ===
Attention Output
theEiffelTow er is in
Paris
3 14 15 92 6
token id
probability
logits
MLP
attention
Tow er…
residual 
stream

=== PAGE 30/45 ===
Attention Output
theEiffelTowerisinthecountryof
France
…
…
Layer 26
heads

=== PAGE 31/45 ===
Attention Output Result

=== PAGE 32/45 ===
Case Study 2: State Tracking
Alice poured coffee into a cup.
Then, she put it in the fridge.
Now, the cup is cold

=== PAGE 33/45 ===
Case Study 2: State Tracking
Alice poured coffee into a cup.
Then, she drank it in one go.
Now, the cup is empty

=== PAGE 34/45 ===
Case Study 2: State Tracking
Alice poured 

## Source: `raw-material/auto-ingested/08-slides.txt`

SOURCE_URL: https://cs221m.github.io/materials/08_slides.pdf

=== PAGE 1/45 ===
Causal Mediation Analysis
CS 221M Week 4, Lecture 8

=== PAGE 2/45 ===
Recap: Causal Interventions
thenursesaidthat
he = she
ablation
removing information
thenursesaidthat
she
thedoctorsaidthat
interchange intervention
swapping information
hehe
thenursesaidthat
steering
controlling behavior
shehe
interventions that causally change the behavior
(as opposed to probing)

=== PAGE 3/45 ===
Recap: Causal Abstraction
Geiger et al., 2021
Symbolic Causal ModelNeural Network
𝑆1=𝑋+𝑌
𝑆2=𝑆1+𝑊

=== PAGE 4/45 ===
Agenda
•introduce causal mediation analysis
•walk through examples
•build intuitions for types of circuit we find in language models
•information flow, entity binding, compositions of interventions, etc.

=== PAGE 5/45 ===
Case Study 1
the
Tokyo
Tower is in thecountryof
Japan
…
Eiffel
France
Layer 0Layer 1 Layer L

=== PAGE 6/45 ===
Revisiting Logit Lens
theEiffelTower is in thecountryof
France
…

=== PAGE 7/45 ===
Revisiting Logit Lens

=== PAGE 8/45 ===
Revisiting Logit Lens

=== PAGE 9/45 ===
Revisiting Logit Lens
Layer 26/27 seems to be doing something.
We want a formal way to characterize its function.
Causal Mediation Analysis!

=== PAGE 10/45 ===
Causal Mediation Analysis
input output

=== PAGE 11/45 ===
Causal Mediation Analysis
input output
mediator

=== PAGE 12/45 ===
Causal Mediation Analysis
input output
mediator
direct effect

=== PAGE 13/45 ===
Causal Mediation Analysis
input output
mediator
indirect effect
How do we quantify this effect?

=== PAGE 14/45 ===
Causal Mediation Analysis
input 1 output 1
mediator 1
input 2 output 2
mediator 2
Original 1
Original 2

=== PAGE 15/45 ===
Causal Mediation Analysis
input 1 output 1
mediator 1
input 1 output 1*
mediator 2
(indirect) effect

=== PAGE 16/45 ===
Going back to our example
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan 
Language
Model𝑇𝑜𝑤𝑒𝑟 𝐶𝑜𝑢𝑛𝑡𝑟𝑦
If 𝑇𝑜𝑤𝑒𝑟= “Eiffel”, then 𝐶𝑜𝑢𝑛𝑡𝑟𝑦= “France”.
If 𝑇𝑜𝑤𝑒𝑟= “Tokyo”, then 𝐶𝑜𝑢𝑛𝑡𝑟𝑦= “Japan”.

=== PAGE 17/45 ===
Going back to our example
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan 
𝑇𝑜𝑤𝑒𝑟 𝐶𝑜𝑢𝑛𝑡𝑟𝑦…
If 𝑇𝑜𝑤𝑒𝑟= “Eiffel”, then 𝐶𝑜𝑢𝑛𝑡𝑟𝑦= “France”.
If 𝑇𝑜𝑤𝑒𝑟= “Tokyo”, then 𝐶𝑜𝑢𝑛𝑡𝑟𝑦= “Japan”.

=== PAGE 18/45 ===
Going back to our example
Eiffel France
mediator 1
Tok yo Japan
mediator 2

=== PAGE 19/45 ===
Causal Mediation Analysis
Eiffel France
mediator 1
Eiffel Japan?
mediator 2
(indirect) effect

=== PAGE 20/45 ===
Going back to our example

=== PAGE 21/45 ===
Going back to our example
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan 
𝑇𝑜𝑤𝑒𝑟 𝐶𝑜𝑢𝑛𝑡𝑟𝑦…

=== PAGE 22/45 ===
Going back to our example
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan 
𝑇𝑜𝑤𝑒𝑟 𝐶𝑜𝑢𝑛𝑡𝑟𝑦…
1.Choose a model component as a mediator of interest.
2.Calculate its indirect effect.
3.Repeat for all model components.

=== PAGE 23/45 ===
Calculating effects
LogOdds(France, Japan | Eiffel Tower) 
 := log𝑃(France | Eiffel Tower) 
  - log𝑃(Japan | Eiffel Tower)
LogOdds(France, Japan | Eiffel Tower) > 0
LogOdds(France, Japan | Tokyo Tower) < 0
Effect := LogOdds(France, Japan | Eiffel) – 
              LogOdds(France, Japan | Eiffel w/ intervention)
0 LogOdds(Fr, Jp | Eiffel)LogOdds(Fr, Jp | Tokyo)LogOdds(Fr, Jp | Eiffel 
w/ intervention)
Effect

=== PAGE 24/45 ===
Summary
0 LogOdds(Fr, Jp | Eiffel)LogOdds(Fr, Jp | Tokyo)LogOdds(Fr, Jp | Eiffel 
w/ intervention)
Effect

=== PAGE 25/45 ===
Case Study 1 Result

=== PAGE 26/45 ===
Exercise 1
(1) The Eiffel Tower is in the country of France 
(2) The Tokyo Tower is in the country of Japan

=== PAGE 27/45 ===
Exercise 1
(1) The Eiffel Tower is in the country of France 
city

=== PAGE 28/45 ===
Attention Output
theEiffelTower is in thecountryof
France
…
…
Layer 26

=== PAGE 29/45 ===
Attention Output
theEiffelTow er is in
Paris
3 14 15 92 6
token id
probability
logits
MLP
attention
Tow er…
residual 
stream

=== PAGE 30/45 ===
Attention Output
theEiffelTower is in thecountryof
France
…
…
Layer 26
heads

=== PAGE 31/45 ===
Attention Output Result

=== PAGE 32/45 ===
Case Study 2: State Tracking
Alice poured coffee into a cup.
Then, she put it in the fridge.
Now, the cup is cold

=== PAGE 33/45 ===
Case Study 2: State Tracking
Alice poured coffee into a cup.
Then, she drank it in one go.
Now, the cup is empty

=== PAGE 34/45 ===
Case Study 2: State Tracking
A
