---
title: "Chapter 2 — Exercises"
tags: [book-notes, ai-engineering, practice]
---

# Chapter 2 — Exercises

Back to [[Chapter 2 - Understanding Foundation Models]].

1. A team wants to build a customer support model for a low-resource language (e.g., Swahili). Using the chapter's data on Common Crawl representation and the "translate to English and back" approach, explain two distinct reasons this naive approach would likely underperform, and what you'd do instead.
2. Explain why the transformer's attention mechanism solves both of seq2seq's core problems (the "book summary" bottleneck and the sequential-processing bottleneck) rather than just one of them.
3. A 46.7B-parameter Mixtral-style MoE model with 12.9B active parameters per token is compared to a 13B dense model with no MoE. Using the chapter's reasoning, explain which one you'd expect to be faster/cheaper at inference and why, and what you still can't conclude about which one performs better.
4. Walk through, step by step, why lowering the sampling temperature toward 0 makes a model's outputs more consistent but explain precisely why it doesn't guarantee 100% consistency even at temperature exactly 0 behavior (argmax).
5. Using both hallucination hypotheses (self-delusion and mismatched internal knowledge) from the chapter, design two different mitigations — one targeting each hypothesis — for a legal-research assistant that must never fabricate case citations.
6. A model's RLHF-trained version scores higher on human preference overall but higher on a hallucination-rate metric too (i.e., it hallucinates more). Explain how both of these can be true at once, using the chapter's own InstructGPT example.
