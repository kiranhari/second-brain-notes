---
title: "Chapter 3 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 3 — Quiz

Back to [[Chapter 3 - Evaluation Methodology]]. Answers: [[Chapter 3 - Quiz - Answers]]

## Medium

**M1.** What does a lower perplexity value indicate about a language model's predictions on a given text?
A. The model has more uncertainty about what comes next
B. The model has less uncertainty about what comes next
C. The text is longer than average
D. The model has been quantized

**M2.** What is the key difference between exact evaluation and AI-as-a-judge evaluation, per the chapter?
A. Exact evaluation always requires a human; AI-as-a-judge never does
B. Exact evaluation produces unambiguous judgments; AI-as-a-judge judgments depend on the judge model and prompt
C. Exact evaluation is only used for images; AI-as-a-judge is only used for text
D. There is no meaningful difference between the two

**M3.** What is pass@k, in the context of code generation evaluation?
A. The percentage of test cases a single code sample passes
B. The fraction of problems solved by at least one of k generated candidate solutions
C. The number of times a model must be retrained to pass a benchmark
D. A measure of a model's inference latency

**M4.** What does an embedding aim to capture?
A. The exact byte representation of the original data
B. The meaning of the original data, in a lower-dimensional numerical form
C. The training data used to create a model
D. The model's architecture

**M5.** What is "self-bias" in AI judges?
A. A judge favoring responses from a different model over its own
B. A judge favoring its own generated responses over responses from other models
C. A judge requiring human review before scoring
D. A bug that causes judges to always return the same score

**M6.** What is the difference between pointwise and comparative evaluation for ranking models?
A. Pointwise evaluates each model independently and ranks by score; comparative ranks from head-to-head match outcomes
B. Pointwise is only for images; comparative is only for text
C. Comparative evaluation never produces a ranking
D. Pointwise evaluation requires no reference data; comparative always does

## Hard

**H1.** Per the chapter, why can a model's perplexity typically increase after post-training (SFT and RLHF), even though the model becomes more useful?
A. Post-training always reduces model size, which inherently increases perplexity
B. Post-training optimizes for task completion rather than next-token prediction accuracy, and "collapses entropy" away from pure language modeling
C. Post-training removes the model's ability to compute probabilities at all
D. Perplexity cannot be computed for post-trained models under any circumstances

**H2.** A team scores their RAG system's outputs using BLEU against a reference set. Per the chapter, why might a model generating a correct, well-formed answer still receive a low BLEU score?
A. BLEU can only be computed for code, not text
B. The reference set may not be comprehensive enough to include a correct answer that is phrased differently from the included references
C. BLEU scores are always higher than semantic similarity scores
D. BLEU requires access to the model's logprobs, which the team doesn't have

**H3.** Why does the chapter argue that criteria like "faithfulness" are not comparable across tools like MLflow, Ragas, and LlamaIndex, even though all three claim to measure the same thing?
A. Because faithfulness is not a real evaluation criterion
B. Because each tool uses a different underlying prompt and scoring scale (e.g., 1-5 vs. 0/1 vs. YES/NO) for the same named criterion
C. Because only one of the three tools actually works
D. Because faithfulness can only be measured by human evaluators

**H4.** Per the chapter, why is verbosity bias in AI judges a particularly concerning finding?
A. It means AI judges always prefer shorter responses, making applications overly terse
B. Studies found judges can prefer longer-but-factually-incorrect responses over shorter-but-correct ones, meaning the bias can directly reward wrong answers
C. It only affects judges evaluating poetry, not other content types
D. It has no practical impact since verbosity bias disappears entirely in GPT-4 and later models

**H5.** Why does the chapter recommend caution when using a public leaderboard like LMSYS Chatbot Arena to select a model for a RAG application specifically?
A. Chatbot Arena only evaluates image generation models
B. The leaderboard's crowdsourced prompts generally don't include sophisticated context construction like document retrieval, so its ranking doesn't reflect RAG-specific performance
C. Chatbot Arena does not allow ties, making its rankings statistically invalid
D. Public leaderboards cannot be used for any commercial application

## Very Hard

**V1.** A model achieves a lower perplexity on a benchmark dataset than expected given its general capability level. Per the chapter's discussion of perplexity's practical uses, what is one specific, concerning explanation for this that a team should investigate?
A. The model has been quantized, which always lowers perplexity
B. The benchmark data may have been included in the model's training data (contamination), making the benchmark result less trustworthy
C. The model's vocabulary is unusually small
D. The dataset is unusually long in context length

**V2.** Model B beats Model A in 51% of head-to-head comparisons on a public leaderboard. A team is deciding whether to switch from A (currently resolving 70% of support tickets, at cost X) to B (at cost 2X). Using the chapter's "comparative-to-absolute gap" and cost-consideration discussion, what is the most defensible conclusion?
A. Switch to B immediately, since any win rate above 50% guarantees proportionally better real-world performance
B. The 51% win rate alone cannot predict how much (if any) real-world ticket-resolution improvement B would deliver, nor whether that improvement would justify 2x the cost — additional absolute performance and cost-benefit evaluation is needed
C. Do not switch, since a 51% win rate is statistically meaningless by definition
D. Switch only if Model B has a larger parameter count than Model A
