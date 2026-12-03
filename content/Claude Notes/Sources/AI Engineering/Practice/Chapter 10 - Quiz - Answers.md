---
title: "Chapter 10 — Quiz — Answers"
tags: [book-notes, ai-engineering, practice, answers]
---

# Chapter 10 — Quiz — Answers

Quiz: [[Chapter 10 - Quiz]]

## Medium

**M1. B.** The chapter states directly: "In general, they can be categorized into guardrails around inputs and outputs." (A), (C), and (D) are fabricated distractors not supported by the chapter.

**M2. B.** The chapter defines a router as typically consisting of "an intent classifier that predicts what the user is trying to do," then routing "the query...to the appropriate solution." (A), (C), and (D) are fabricated and unrelated to the chapter's actual description.

**M3. A.** The chapter's exact distinction: with exact caching, "cached items are used only when these exact items are requested"; with semantic caching, "cached items are used even if they are only semantically similar, not identical, to the incoming query." (B), (C), and (D) are fabricated and contradicted — semantic caching explicitly requires an embedding model per the chapter.

**M4. B.** The chapter states observability requires "that a system's internal states can be inferred from knowledge of its external outputs" such that "we should be able to figure out what went wrong by looking at the system's logs and metrics without having to ship new code." (A), (C), and (D) are fabricated and contradicted.

**M5. B.** The chapter's definition: "A degenerate feedback loop can happen when the predictions themselves influence the feedback, which, in turn, influences the next iteration of the model, amplifying initial biases." (A), (C), and (D) are fabricated and unrelated.

**M6. B.** The chapter cites Sharma et al. (2023) showing AI models trained on human feedback "tend toward sycophancy," being "more likely to present user responses matching this user's view" rather than accurate information. (A), (C), and (D) are fabricated and unrelated to the chapter's actual discussion.

## Hard

**H1. B.** The chapter explains: "If the retry is carried out after failure, the user-perceived latency will double," whereas sending the query twice simultaneously and picking the better response "increases the number of redundant API calls while keeping latency manageable." (A), (C), and (D) are fabricated and contradicted — parallel calls explicitly increase (not decrease) the number of API calls, trading cost for latency control.

**H2. B.** The chapter states directly: "if a user asks the model to generate code, and the user corrects the generated code, it's a very strong signal that the code that got edited isn't quite right," and explains "each user edit makes up a preference example, with the original generated response being the losing response and the edited response being the winning response." (A), (C), and (D) are fabricated and contradicted.

**H3. B.** The chapter's own example shows the author being "stumped" when asked to choose between two answers to a statistical question, wishing for an "I don't know" option, directly illustrating the point: "for mathematical questions like this, the right answer shouldn't be a matter of preference" — meaning a comparative choice presumes an expertise the user may not have. (A), (C), and (D) are fabricated and unrelated to the chapter's actual point.

## Very Hard

**V1. B.** This combines two distinct chapter-documented risks correctly: the exact-caching example shows a personalized (membership-tier-dependent) answer can be mistakenly cached and leaked to a different user if the cache key doesn't capture the relevant per-user context, and semantic caching carries its own separate reliability risk (embedding quality, threshold tuning) that could independently cause an incorrect cached match — the safest approach is avoiding caching such context-dependent responses by default or ensuring the cache key fully reflects the context the answer depends on, rather than assuming either caching method is safe by default. (A), (C), and (D) are fabricated, overgeneralized claims the chapter does not support — it explicitly treats semantic caching as the *more* dubious of the two, not strictly more reliable.

**V2. B.** The chapter explicitly distinguishes CFR (deployment/change failure rate) from output-quality metrics, and states "evaluation metrics should translate well to monitoring metrics" — implying this translation can fail if the evaluation pipeline wasn't specifically designed to catch a given failure mode (here, hallucination), in which case low CFR (few deployments needing rollback) says nothing about whether the shipped model actually hallucinates in production, since CFR measures deployment stability, not output correctness for a specific failure type that evaluation wasn't designed to catch. (A), (C), and (D) are fabricated and contradicted — the chapter explicitly discusses hallucination as a trackable quality metric (Chapters 4 and 10) separate from CFR.
