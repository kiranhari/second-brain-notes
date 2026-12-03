---
title: "Chapter 1 — Exercises"
tags: [book-notes, ai-engineering, practice]
---

# Chapter 1 — Exercises

Back to [[Chapter 1 - Introduction to Building AI Applications with Foundation Models]].

1. Explain, in your own words, why self-supervision was the key enabler of the jump from "language model" to "large language model" — and why the same mechanism also works for multimodal models like CLIP.
2. Trace through what would happen if GPT-4's tokenizer used whole words instead of sub-word tokens. What would change about its vocabulary size, its ability to handle made-up words, and its handling of non-English languages?
3. A startup is building a tool that drafts product descriptions for an e-commerce site using GPT-4 directly, with no custom data or finetuning. Using the chapter's "AI product defensibility" framework, what happens to this startup's product if OpenAI ships a native "generate product description" feature inside ChatGPT for Business? What options does the chapter suggest for defending against this?
4. Design a usefulness threshold (quality, latency, cost) for a customer support chatbot that currently has a median human response time of 20 minutes. Justify each number you pick using the chapter's own guidance.
5. Using the chapter's Crawl-Walk-Run framework, sketch a 3-stage rollout plan for an AI feature that drafts internal performance reviews, specifying what changes about human involvement at each stage.
6. The chapter describes the Gemini/MMLU CoT@32 vs. ChatGPT 5-shot evaluation discrepancy. Explain why this specific example shows that evaluation is a harder problem for foundation models than for traditional closed-ended ML models, not just a harder problem in general.
