---
title: "Chapter 2 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 2 - Exercises

Applied questions. Answers live in [[Chapter 2 - Exercises - Answers]].

1. A tokenizer trained on English news text meets the word "ChatGPT" for the first time. Explain how a subword tokenizer handles this, step by step.

2. A team builds a code-completion model but reuses a general-text BPE tokenizer instead of a code-focused one. Trace through what goes wrong with 4-space indentation, and explain the downstream effect on the model.

3. Two tokenizers use the same BPE method and the same vocabulary size. One trains on Wikipedia, the other on Python source code. Explain why their vocabularies end up different.

4. A static word2vec embedding gives "bank" one fixed vector. A contextualized embedding model gives "bank" a different vector in each sentence. Explain the mechanism that makes the second approach possible.

5. Design a skip-gram and negative-sampling training setup for embedding grocery items, using real shopping carts as your training data instead of sentences or playlists. State what a "positive example" and a "negative example" look like in this setup.

6. A context length of 1,024 tokens holds more text under subword tokenization than under character tokenization. Explain why, and estimate roughly how much more.
