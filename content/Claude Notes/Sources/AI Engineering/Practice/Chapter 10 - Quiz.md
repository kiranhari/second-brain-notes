---
title: "Chapter 10 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 10 — Quiz

Back to [[Chapter 10 - AI Engineering Architecture and User Feedback]]. Answers: [[Chapter 10 - Quiz - Answers]]

## Medium

**M1.** What are the two main types of guardrails described in the chapter?
A. Fast guardrails and slow guardrails
B. Input guardrails and output guardrails
C. Model guardrails and user guardrails
D. Public guardrails and private guardrails

**M2.** What is the primary function of a model router?
A. To physically route network traffic between data centers
B. To classify user intent and direct queries to the appropriate model, tool, or action
C. To replace the need for any model API entirely
D. To generate the final user-facing response directly

**M3.** What is the difference between exact caching and semantic caching?
A. Exact caching serves results only for identical queries; semantic caching serves results for semantically similar (not necessarily identical) queries
B. Exact caching is always faster than semantic caching under every circumstance
C. Semantic caching requires no embedding model
D. There is no meaningful difference between the two

**M4.** Per the chapter's distinction, what does observability require beyond traditional monitoring?
A. Observability requires no logging at all
B. Observability requires that a system's internal state can be inferred from its external outputs (logs and metrics) without shipping new code
C. Observability only applies to hardware, not software
D. Observability and monitoring are identical terms with no distinction

**M5.** What is a degenerate feedback loop?
A. A feedback loop that always improves model performance over time
B. A loop where predictions influence the feedback used to train the next iteration of the model, amplifying initial biases
C. A type of hardware failure in GPU clusters
D. A feedback mechanism that only works for image generation

**M6.** What is sycophancy, in the context of models trained on user feedback?
A. A model's tendency to refuse all user requests
B. A model's tendency to tell users what they want to hear rather than what is accurate or beneficial
C. A technique for compressing model weights
D. A type of hardware optimization

## Hard

**H1.** Why does the chapter recommend parallel redundant API calls as an alternative to sequential retry logic for handling model failures?
A. Parallel calls always cost less than sequential retries
B. Sequential retries double the user-perceived latency since the second call only starts after the first fails, whereas parallel calls can return a usable response without that added wait
C. Parallel calls eliminate the need for any guardrails
D. Sequential retries are illegal under most API terms of service

**H2.** Per the chapter's discussion of user edits as feedback, why are user-edited code suggestions considered especially strong signals?
A. Because users never edit good suggestions
B. Because an edit directly indicates the original suggestion wasn't quite right, and the (original, edited) pair can be used directly as preference data (losing and winning responses)
C. Because edited code is always functionally identical to the original
D. Because code editing is unrelated to model quality

**H3.** Why does the chapter caution against asking users to choose between two options in a comparative feedback UI when the "correct" answer is actually a matter of fact, not preference (e.g., a statistical question)?
A. Because factual questions should always be answered by AI, never humans
B. Because the user may not have the expertise to judge which answer is factually correct, making the forced preference choice meaningless or even misleading as feedback
C. Because factual questions never have comparative feedback options
D. Because comparative feedback UIs cannot display text

## Very Hard

**V1.** Combining the chapter's discussion of exact-caching data leaks and semantic caching's reliability concerns, what is the most defensible recommendation for an ecommerce support system where answers frequently depend on hidden per-user context (e.g., membership tier)?
A. Always use semantic caching since it is strictly more reliable than exact caching
B. Avoid caching such personalized responses by default, or ensure the cache key fully captures all context the answer depends on (e.g., membership tier), since both exact and semantic caching risk serving one user's personalized answer to another if this is not handled carefully
C. Caching is never appropriate for any ecommerce application under any circumstances
D. Semantic caching automatically detects and excludes personalized queries without any additional configuration

**V2.** A team observes that their system's CFR (change failure rate) is consistently low, but users report an increasing number of unresolved complaints about hallucinated answers. Using the chapter's discussion of evaluation and monitoring working together, what is the most likely explanation?
A. A low CFR guarantees that hallucination is not a real problem
B. CFR measures how often deployments require fixes or rollbacks, which is a different signal from output quality; the evaluation pipeline may not be designed to catch hallucination specifically, meaning bad model behavior could pass evaluation and reach production undetected, independent of deployment-level CFR
C. CFR and hallucination rate are mathematically identical metrics
D. Hallucination cannot be measured through evaluation or monitoring under any circumstances

