---
title: "Chapter 2 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 2 — Quiz

Back to [[Chapter 2 - Understanding Foundation Models]]. Answers: [[Chapter 2 - Quiz - Answers]]

## Medium

**M1.** What is Common Crawl, as described in the chapter?
A. A curated, high-quality dataset of academic text
B. A sporadic, low-quality web crawl that forms the basis of many foundation models' training data
C. A benchmark for evaluating multilingual models
D. A reinforcement learning algorithm

**M2.** What does the attention mechanism allow a transformer to do that a vanilla seq2seq decoder cannot?
A. Process output tokens in parallel
B. Weigh the importance of every input token when generating each output token, not just a single final hidden state
C. Avoid using a vocabulary
D. Eliminate the need for an embedding layer

**M3.** What is the difference between pre-training and post-training per this chapter?
A. Pre-training optimizes for conversation; post-training optimizes for text completion
B. Pre-training makes a model capable but not safe or easy to use; post-training aligns it with human preference
C. Post-training always uses more compute than pre-training
D. Pre-training requires labeled comparison data; post-training does not

**M4.** What does a higher sampling temperature do to a model's output distribution?
A. Makes the model deterministic
B. Reduces the probabilities of common tokens and increases the probabilities of rarer tokens
C. Increases the vocabulary size
D. Forces the model to always pick the highest-logit token

**M5.** What is a reward model, in the context of RLHF?
A. A model that generates the final user-facing response
B. A model trained to score (prompt, response) pairs by quality or human preference
C. A model that only performs translation
D. The same thing as the SFT model

**M6.** Per the chapter, what are the two leading hypotheses for why language models hallucinate?
A. Insufficient GPU memory and slow inference
B. Self-delusion (treating generated text as given fact) and mismatched internal knowledge (SFT training on knowledge the model lacks)
C. Low temperature settings and top-k sampling
D. Excessive constrained sampling and post-processing

## Hard

**H1.** A model trained with the Chinchilla scaling law's compute-optimal ratio for a 3B-parameter target would need approximately how many training tokens?
A. 3 billion
B. 20 billion
C. 60 billion
D. 300 billion

**H2.** Why does the chapter argue that top-p (nucleus) sampling can be more contextually appropriate than top-k sampling, despite not necessarily reducing computation?
A. Top-p always samples a fixed number of tokens regardless of context
B. Top-p dynamically adjusts the number of candidate tokens considered based on the actual probability distribution for that specific context, rather than using a fixed count
C. Top-p eliminates the need for a softmax computation entirely
D. Top-p is identical to greedy sampling in practice

**H3.** Per the chapter, why is it misleading to compare two models purely by their total parameter count when one is a sparse mixture-of-experts model?
A. Sparse models never have more parameters than dense models
B. A sparse model with a large percentage of zero-value or inactive parameters can require significantly less compute than its total parameter count suggests, since only a subset of experts activates per token
C. MoE models cannot be evaluated on standard benchmarks
D. Total parameter count is always a perfect predictor of model quality regardless of architecture

**H4.** A team finetunes a model on demonstration data written by labelers who relied on specialized domain knowledge the base model never saw during pre-training. Per the "mismatched internal knowledge" hallucination hypothesis, what is the likely consequence?
A. The model will refuse to answer any questions in that domain
B. The model may learn to generate confident-sounding answers that mimic the labelers' knowledge without actually having that knowledge, increasing hallucination risk
C. The model will automatically acquire the labelers' domain knowledge through finetuning
D. This has no effect on hallucination since SFT only affects conversational tone

**H5.** Why does the chapter argue that fixing temperature, top-p, top-k, and the random seed does not guarantee perfectly consistent outputs?
A. Because fixing these variables has no effect on consistency at all
B. Because the underlying hardware can introduce additional variation in how floating-point computations are executed
C. Because top-p sampling cannot be fixed to a specific value
D. Because seeds only apply to image generation models, not language models

## Very Hard

**V1.** OpenAI found that sampling more outputs improved performance up to ~400 samples, then performance declined, with the hypothesized cause being increased odds of finding adversarial outputs that fool the verifier. A separate Stanford study found log-linear improvement from 1 to 10,000 samples. What is the most precise characterization of these two findings together?
A. They are fully contradictory, and one study must be entirely wrong
B. They may reflect differences in task type, verifier robustness, or selection method, and the chapter does not resolve which conditions favor which pattern — both are presented as genuine, unreconciled findings
C. They prove that test time compute scaling is always beneficial without limit
D. They show that verifiers should never be used in test time compute strategies

**V2.** A model's reward model is trained purely on pairwise comparison data (prompt, winning_response, losing_response) without ever seeing an explanation of *why* one response won. Combining this with the chapter's InstructGPT hallucination findings, what does this best explain?
A. Why reward models can never be trained successfully
B. Why optimizing against the reward model can improve aggregate human-preference scores while simultaneously making an individual undesirable property, like hallucination, worse — since the aggregate signal doesn't decompose into which specific quality drove each labeler's preference
C. Why reward models must always be larger than the models they score
D. Why comparison data is more expensive to collect than direct scoring data

**V3.** Given the chapter's two scaling bottlenecks (training data exhaustion and electricity), and its note that cost-per-performance-level is falling while cost-per-marginal-improvement stays high, what is the most defensible combined prediction the chapter's own evidence supports?
A. Model performance will plateau immediately once public data is exhausted, with no further progress possible
B. Continued progress will likely depend increasingly on proprietary data and energy availability rather than on simply scaling public-data training further, while marginal quality gains will keep getting more expensive to achieve regardless
C. Electricity constraints make further AI progress impossible within this decade
D. Data exhaustion is not a real concern because synthetic data fully replaces human-generated data with no downsides

**V4.** The chapter presents both the self-delusion hypothesis and the mismatched-internal-knowledge hypothesis as "complementary" rather than competing. Which scenario would most clearly require invoking both mechanisms simultaneously to fully explain the observed hallucination?
A. A model trained purely via self-supervised pre-training (no SFT at all) that snowballs an early wrong claim into a longer fabricated narrative
B. A model that, after SFT on labeler responses requiring specialized legal knowledge it lacks, generates an initial fabricated case citation (mismatched knowledge), then builds an increasingly elaborate and internally-consistent but false legal argument on top of that citation across subsequent sentences (self-delusion)
C. A model that refuses to answer a question entirely due to safety training
D. A model that gives a correct, fully-grounded answer with no fabrication at any point
