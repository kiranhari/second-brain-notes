---
title: "Chapter 3 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 3 - Exercises

Applied questions. Answers live in [[Chapter 3 - Exercises - Answers]].

1. Trace through 4 generation steps for the prompt "The weather today is." State what happens to the input at each step, in terms of autoregressive generation.

2. A team disables the keys-and-values cache to save GPU memory. Explain what recomputation this forces on every new token, and why generation gets much slower.

3. Given the sentence "Maria told Sarah that she passed the exam," explain what job the attention mechanism needs to do to resolve "she," and name the two steps attention uses to do it.

4. A model uses grouped-query attention with 4 groups instead of one query, key, and value matrix per head. Explain what this trades off against full multi-head attention and against multi-query attention.

5. A training pipeline packs 5 short documents into one 2,048-token context window to avoid wasted space. Explain why absolute positional embeddings cause a problem here, and how RoPE avoids it.

6. Compare greedy decoding and sampling-based decoding on the same probability distribution, where "Paris" scores 70% and "Lyon" scores 20%. Trace through what each method outputs, and why they can differ.
