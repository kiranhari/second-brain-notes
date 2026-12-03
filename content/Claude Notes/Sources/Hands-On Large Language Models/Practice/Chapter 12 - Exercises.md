---
title: "Chapter 12 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 12 - Exercises

Applied questions. Answers live in a separate file: [[Chapter 12 - Exercises - Answers]].

1. A base model, given the question "What is the capital of France?", responds with a list of other geography questions instead of an answer. Explain which training stage is missing, and why.

2. Explain, using the chapter's 10x10 matrix example, why LoRA needs only 20 trainable parameters where full fine-tuning needs 100.

3. A team wants to fine-tune a 70-billion-parameter model on a single consumer GPU with 24GB of VRAM. Design a plan using two techniques from this chapter.

4. A team optimizes their chatbot purely to maximize its score on one public benchmark. Using Goodhart's Law, explain a realistic way this backfires.

5. Explain why DPO needs only two models (a frozen reference model and the trainable model), while PPO needs a separately trained reward model plus the LLM being tuned.
