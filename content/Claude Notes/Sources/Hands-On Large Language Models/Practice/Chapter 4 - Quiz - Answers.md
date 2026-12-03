---
title: "Chapter 4 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 4 - Quiz - Answers

Answer key and explanations for [[Chapter 4 - Quiz]].

## Medium

**M1. Correct: A.** Precision measures, of the items flagged as a class, how many actually are that class. B describes recall. C describes accuracy. D describes the F1 score.

**M2. Correct: C.** The embedding model stays frozen throughout. Only the classifier trains. A, B, and D describe things that either train or stay fixed for other reasons, not the embedding model's own frozen state.

**M3. Correct: B.** Zero-shot classification needs only a description of each label, with no labeled training examples at all. A, C, and D state requirements the chapter does not set for this method.

**M4. Correct: A.** Cosine similarity measures how close a document's embedding sits to a label's embedding, by the angle between the two vectors. B, C, and D describe unrelated measurements.

## Hard

**H1. Correct: B.** Domain mismatch, tweets versus movie reviews, costs some of the task-specific model's accuracy when it transfers to a new domain. A, C, and D state false or unsupported claims.

**H2. Correct: B.** A simple baseline shows whether an LLM approach's extra complexity and cost is actually earning its keep. A, C, and D state claims the chapter does not make.

**H3. Correct: B.** Preference data, built from human rankings of multiple outputs, teaches the model to tell a good output apart from a genuinely better one, something a single fixed instruction-output pair cannot capture. A, C, and D state unsupported claims.

## Very Hard

**V1. Correct: B.** The chapter note's first-principles breakdown flags that zero-shot classification's real-world reliability depends heavily on how carefully someone writes the label descriptions, a human design choice hiding inside an otherwise automatic-looking method. A, C, and D name factors the chapter does not tie to reliability.

**V2. Correct: B.** Without visibility into GPT-3.5's training data, nobody can confirm the test set itself, or something very similar, was not part of that training data, which would undercut the comparison's meaning. A, C, and D state false claims.

**V3. Correct: B.** The Community perspective section shows the specific top-ranked models on MTEB have changed completely by 2026 (for example Qwen3-Embedding-8B), even though the book's underlying advice, to check the MTEB leaderboard when picking an embedding model, remains sound. A, C, and D state claims the section does not support.
