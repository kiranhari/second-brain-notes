---
title: "Chapter 7 — Exercises"
tags: [book-notes, ai-engineering, practice]
---

# Chapter 7 — Exercises

Back to [[Chapter 7 - Finetuning]].

1. A model answers a factual question with stale information (its training cutoff predates a relevant event). Using the chapter's RAG-vs-finetuning framework, explain why finetuning is a poor fix here, citing the Ovadia et al. finding.
2. Calculate the approximate total memory needed for full finetuning a 7B-parameter model with the Adam optimizer, in 16-bit precision, including weights, gradients, and optimizer states (ignore activation memory). Show your work using the chapter's formulas.
3. Explain why the chapter argues that a company finetuning ten customer-specific models should strongly prefer keeping LoRA adapters separate (multi-LoRA serving) over merging each into a full model, using the chapter's own worked numeric example.
4. A team finetunes a model sequentially on Task A, then Task B, and finds Task A performance has degraded significantly. Name this phenomenon and explain one alternative multi-task finetuning approach that avoids it.
5. Explain why the chapter argues that larger, better pre-trained models tend to be easier (not harder) to finetune with very few trainable parameters, using the intrinsic dimension concept.
6. A team wants to reduce their 70B model's memory footprint for inference. Using the chapter's quantization discussion, explain the tradeoff between going from 16-bit to 8-bit versus 8-bit to 4-bit precision.
