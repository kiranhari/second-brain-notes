---
title: "Chapter 4 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 4 — Quiz

Back to [[Chapter 4 - Evaluate AI Systems]]. Answers: [[Chapter 4 - Quiz - Answers]]

## Medium

**M1.** What does "evaluation-driven development" mean, per the chapter?
A. Writing evaluation criteria after the application is fully built
B. Defining evaluation criteria before building the application
C. Only evaluating applications that have already failed in production
D. Using only human evaluators, never automated ones

**M2.** What is the difference between local and global factual consistency?
A. Local checks against an explicitly provided context; global checks against open/world knowledge
B. Local is for images; global is for text
C. Local always uses AI judges; global never does
D. There is no meaningful difference

**M3.** What is an "open weight" model, as distinguished from an "open model" in the chapter?
A. A model whose weights are public but whose training data is not disclosed
B. A model that can only be used for noncommercial purposes
C. A model with no license at all
D. A model that has never been evaluated on any benchmark

**M4.** What is data contamination, in the context of model evaluation?
A. A model generating toxic content
B. A model being evaluated on data that was (even unintentionally) part of its training data
C. A benchmark using the wrong programming language
D. A model's weights being corrupted during training

**M5.** What is Simpson's paradox, as illustrated in the chapter?
A. A model that performs randomly on every task
B. A phenomenon where one model wins every subgroup of data but loses in the aggregate
C. A benchmark that becomes saturated immediately after release
D. A paradox where higher cost always means higher quality

**M6.** What is the purpose of bootstrapping an evaluation set, per the chapter?
A. To train a new model from the evaluation set
B. To test whether the evaluation set is large enough to produce stable, reliable results
C. To reduce the number of benchmarks needed
D. To automatically generate new evaluation criteria

## Hard

**H1.** Per the chapter, why can a model have strong domain-specific capability but poor instruction-following capability at the same time?
A. This is impossible; the two capabilities are always identical
B. A model can correctly understand a task's substance (e.g., sentiment analysis) while still failing to output in the exact requested format (e.g., outputting "HAPPY" instead of "POSITIVE")
C. Instruction-following capability only applies to multiple-choice benchmarks
D. Domain-specific capability cannot be measured separately from instruction-following

**H2.** Why does the chapter argue that public leaderboards like Hugging Face's and Stanford's HELM can produce very different rankings for the same models?
A. Because one leaderboard only evaluates image models
B. Because they use different, often minimally-overlapping sets of benchmarks and different aggregation methods (e.g., averaging vs. mean win rate)
C. Because leaderboards are updated only once per decade
D. Because all leaderboards use exactly the same benchmarks but display them differently

**H3.** A team is deciding between a commercial API and a self-hosted open model for an application needing full access to token-level logprobs for classification confidence scoring. Per the chapter, which factor most directly favors self-hosting here?
A. Data privacy concerns always favor self-hosting regardless of the use case
B. Commercial providers often restrict or withhold logprobs access (fearing model-replication risk), while self-hosted open models give unrestricted access to logprobs
C. Self-hosting is always cheaper regardless of scale
D. Logprobs are only available through commercial APIs, never through self-hosted models

**H4.** Why does the chapter recommend checking benchmark correlation (e.g., Table 4-5's data) before selecting which benchmarks to include in a custom leaderboard?
A. Because perfectly correlated benchmarks are redundant and highly-correlated benchmarks risk amplifying shared biases, rather than adding independent signal
B. Because correlated benchmarks always indicate data contamination
C. Because uncorrelated benchmarks should always be removed from a leaderboard
D. Because benchmark correlation determines a model's final parameter count

**H5.** Per the chapter's cost structure discussion, why might a company's build-vs-buy decision change as its usage scales up, even without the models themselves changing?
A. API cost per token typically stays roughly flat with scale, while self-hosted cost per token can fall sharply once a fixed compute cluster is amortized across much more usage
B. Commercial APIs become free once a company exceeds a certain usage threshold
C. Self-hosted models become more expensive per token as usage increases
D. Scale has no effect on the economics of either approach

## Very Hard

**V1.** A model shows unusually low perplexity specifically on a benchmark published shortly before its training cutoff, but performs only average on a verifiably newer, unpublished-at-training-time benchmark testing the same skill. What does this pattern most strongly suggest?
A. The model is equally capable on both benchmarks and the difference is meaningless
B. Likely data contamination on the older benchmark — its low perplexity reflects memorization rather than genuine capability, since performance doesn't generalize to the verifiably clean benchmark
C. The newer benchmark must be poorly designed
D. The model's architecture is fundamentally flawed

**V2.** Using the chapter's discussion of both benchmark aggregation (averaging vs. mean win rate) and the "OpenAI's models getting worse" sidebar, what is the most defensible conclusion about ranking foundation models with a single overall score?
A. A single overall score is always accurate and sufficient for any application
B. A single overall score necessarily compresses away real, task-dependent variation — the same model update or aggregate ranking can reflect improvement for some use cases and regression for others, so the "best overall" model is not reliably the "best for you" model
C. Overall scores should never be computed under any circumstances
D. Mean win rate and averaging always produce identical rankings

**V3.** A team has a 1,000-example evaluation set and finds that a new prompt scores only 1% higher than the old prompt. Per the chapter's sample-size guidance (Table 4-7), what should the team conclude about their ability to confidently declare the new prompt better?
A. 1,000 examples is more than sufficient to confidently detect a 1% difference
B. Per OpenAI's rough guidance, detecting a 1% difference with 95% confidence requires roughly 10,000 examples, so 1,000 examples is likely insufficient to be confident the new prompt is genuinely better rather than noise
C. Sample size is irrelevant to detecting score differences
D. A 1% difference can never be meaningfully evaluated regardless of sample size
