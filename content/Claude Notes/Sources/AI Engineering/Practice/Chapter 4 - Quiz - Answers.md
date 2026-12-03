---
title: "Chapter 4 — Quiz — Answers"
tags: [book-notes, ai-engineering, practice, answers]
---

# Chapter 4 — Quiz — Answers

Quiz: [[Chapter 4 - Quiz]]

## Medium

**M1. B.** The chapter defines it directly: "In AI engineering, evaluation-driven development means defining evaluation criteria before building," by analogy to test-driven development. (A), (C), and (D) all contradict or misrepresent this definition.

**M2. A.** The chapter's exact distinction: local factual consistency is "evaluated against a context," global is "evaluated against open knowledge." (B), (C), and (D) are fabricated and unsupported.

**M3. A.** The chapter defines open weight as models "that don't come with open data" — weights public, training data not disclosed — contrasted with "open model" (fully public weights and data). (B), (C), and (D) are fabricated, unrelated distractors.

**M4. B.** The chapter defines data contamination as happening "when a model was trained on the same data it's evaluated on," whether intentionally or not. (A), (C), and (D) describe unrelated concepts.

**M5. B.** The chapter's exact example (Table 4-6) shows "a scenario where model A outperforms model B on each subgroup but underperforms model B overall" — this is Simpson's paradox as the chapter defines it. (A), (C), and (D) are fabricated and unrelated.

**M6. B.** The chapter describes bootstrapping specifically as a way to determine "if 100 is sufficient for the result to be reliable" by resampling and checking result consistency. (A), (C), and (D) misrepresent the actual described purpose.

## Hard

**H1. B.** This is the chapter's own worked example: a model correctly identifying tweet sentiment (domain capability intact) while outputting "HAPPY"/"ANGRY" instead of the requested NEGATIVE/POSITIVE/NEUTRAL labels (instruction-following capability poor) — the two capabilities are explicitly shown as separable. (A) directly contradicts this example. (C) and (D) are fabricated, unsupported restrictions.

**H2. B.** The chapter shows Hugging Face's six benchmarks and HELM's ten benchmarks share only two in common (MMLU and GSM-8K) and use different aggregation methods (simple averaging vs. mean win rate) — both factors independently produce different rankings. (A), (C), and (D) are fabricated and contradicted by the chapter's actual described update cadence and benchmark overlap.

**H3. B.** The chapter states commercial model providers "might be hesitant to expose logprobs for fear of others using logprobs to replicate their models," while self-hosted open models give you "access to logprobs and intermediate outputs" per Table 4-4's direct comparison. (A) overgeneralizes privacy concerns to a scenario specifically about logprobs access, not data privacy. (C) is an overgeneralization the chapter doesn't make (cost tradeoffs depend on scale, per the chapter's own discussion). (D) is false and contradicted directly by the chapter's own comparison table.

**H4. A.** The chapter states directly: "if two benchmarks are perfectly correlated, you don't want both of them. Strongly correlated benchmarks can exaggerate biases." (B), (C), and (D) are fabricated claims not supported by the chapter's actual discussion of correlation.

**H5. A.** The chapter states explicitly: "If you use model APIs, your cost per token usually doesn't change much as you scale. However, if you host your own models, your cost per token can get much cheaper as you scale," using the fixed-cluster example (same compute cost whether serving 1M or 1B tokens/day). (B), (C), and (D) are fabricated and contradicted by the chapter's actual cost-structure discussion.

## Very Hard

**V1. B.** This combines the chapter's two contamination-detection heuristics with its own logic: unusually low perplexity on an older benchmark that doesn't generalize to performance on a verifiably newer, clean benchmark testing the same skill is exactly the pattern the chapter describes as a contamination red flag — the capability isn't real/general, it's memorization specific to the contaminated benchmark. (A) ignores the meaningful discrepancy between the two results. (C) and (D) are unsupported, fabricated alternative explanations not grounded in the scenario's actual structure.

**V2. B.** This synthesizes two separate chapter discussions correctly: the aggregation-method arbitrariness (averaging vs. mean win rate can produce different rankings from the same underlying data) and the "OpenAI's models getting worse" sidebar's real example (the same GPT-3.5 update caused a 10% drop for Voiceflow's intent classification but an improvement for GoDaddy's support bot) — together these support the conclusion that a single overall score compresses away genuinely task-dependent variation, and "best overall" ≠ "best for you." (A), (C), and (D) all overstate or misstate the chapter's actual, more nuanced position.

**V3. B.** Table 4-7's exact figures state that detecting a 1% difference with 95% confidence requires roughly 10,000 samples, not 1,000 — so a 1,000-example evaluation set finding a 1% difference should not be trusted as reliably distinguishing genuine improvement from noise, per the chapter's own stated rule of thumb (10× more samples needed for every 3× decrease in the detectable difference). (A) directly contradicts Table 4-7's figures. (C) and (D) are fabricated overstatements not supported by the chapter, which treats sample size as directly relevant to detectable confidence, not irrelevant or impossible.
