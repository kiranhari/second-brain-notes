---
title: "Chapter 3 — Exercises"
tags: [book-notes, ai-engineering, practice]
---

# Chapter 3 — Exercises

Back to [[Chapter 3 - Evaluation Methodology]].

1. A benchmark becomes "saturated" when models hit perfect scores on it. Explain, using the chapter's GLUE/SuperGLUE and MMLU/MMLU-Pro examples, why saturation is a bigger practical problem for foundation models than it was for pre-foundation-model ML, and what it implies about trusting any single benchmark long-term.
2. Explain why pass@k mechanically increases as k increases, and why this means a reported pass@10 score of 80% cannot be directly compared to a different model's reported pass@1 score of 75%.
3. A team wants to evaluate a French-to-English translation model using exact match against a reference set of three accepted translations. Explain two distinct ways this approach can produce a misleadingly low score for a genuinely good model output, using concepts from the chapter.
4. Design a two-criterion AI-judge evaluation prompt (not full code, just the structure) for a customer support chatbot, being careful to avoid the scoring-system pitfalls the chapter identifies (e.g., continuous scores, wide ranges).
5. A team notices their AI judge's "helpfulness" score for their application rose from 80% to 88% over one month. Using the chapter's criteria-ambiguity and judge-versioning discussion, list three non-application explanations for this change that should be ruled out before celebrating.
6. Explain why the chapter argues that some questions (e.g., factual ones) should never be evaluated via crowdsourced preference voting, even though preference voting works well for many other open-ended tasks.
