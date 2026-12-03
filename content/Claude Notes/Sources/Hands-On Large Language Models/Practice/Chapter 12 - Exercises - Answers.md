---
title: "Chapter 12 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 12 - Exercises - Answers

Worked answers for [[Chapter 12 - Exercises]].

## 1. A base model listing questions instead of answering
Supervised fine-tuning (SFT) is missing. A base model only learned next-token prediction on unlabeled text during pretraining, so it treats a question as a prompt to continue, not as an instruction to follow. Without SFT on instruction-response pairs, the model has no learned behavior that distinguishes "answer this" from "continue this text in a plausible way," so it falls back on its pretraining habit of generating more text in the same style, in this case more questions.

## 2. Why LoRA needs 20 parameters where full fine-tuning needs 100
A full 10x10 weight matrix has 100 independent values to store and train. LoRA instead approximates that matrix as the product of two smaller matrices, for example a 10x1 matrix and a 1x10 matrix, which multiply back together to reconstruct an approximate 10x10 result. Each small matrix has 10 values, so the pair needs only 20 values total, a fifth of the original count, while still capturing most of the update's useful structure, since real fine-tuning updates tend to be low-rank in practice.

## 3. Fine-tuning a 70B model on a single 24GB consumer GPU
Combine quantization and LoRA, the QLoRA approach from this chapter. First, quantize the base model's weights to 4-bit precision using blockwise, distribution-aware quantization, which sharply cuts the memory needed just to load the model. Second, apply LoRA on top of the quantized model, training only a small set of low-rank adapter matrices instead of the full 70 billion parameters. Together, these two techniques bring a model that otherwise needs far more than 24GB down to a VRAM footprint small enough for a single consumer GPU, following the same pattern the chapter's TinyLlama example uses at a smaller scale.

## 4. Goodhart's Law and benchmark optimization
Goodhart's Law states that a measure stops being a good measure once it becomes the target you optimize directly. A team that optimizes purely for one benchmark score risks training a model that learns to exploit quirks specific to that benchmark, for example memorizing common question patterns or producing answers in a format the benchmark's scoring method rewards, rather than genuinely improving the broader capability the benchmark was meant to measure. The chapter's own illustration: a model rewarded only for grammatical correctness learns to always output one safe, correct sentence, scoring well on that narrow metric while losing most of its actual usefulness.

## 5. Why DPO needs fewer models than PPO
PPO needs a separately trained reward model, since it uses reinforcement learning, which requires a numeric reward signal from somewhere, plus the LLM being fine-tuned itself, two models total, trained in two separate stages. DPO skips the reward model entirely. It directly compares the trainable model's own token-level log probabilities for the accepted and rejected generations against a frozen copy of that same model (the reference model), and optimizes the trainable model to favor accepted generations relative to that frozen reference. Since the "judging" happens through this direct comparison rather than through a separately trained scoring model, DPO only ever needs the reference copy and the trainable model, no third, separately trained reward model.
