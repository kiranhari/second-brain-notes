---
title: "Chapter 10 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 10 - Exercises

Applied questions. Answers live in a separate file: [[Chapter 10 - Exercises - Answers]].

1. A team wants the fastest possible way to compare 1 million support tickets against each other for near-duplicate detection. Explain why a cross-encoder is a poor fit here, and which architecture fits better.

2. You train an embedding model with MNR loss using only easy negatives, randomly sampled unrelated sentences. Trace through what likely happens to the model's accuracy, and explain why, using the idea of gradient signal.

3. A company has 500 labeled examples of customer complaints by category, far too few to train an embedding model from scratch. Design a plan using two techniques from this chapter to make the most of that small dataset.

4. Explain why the chapter ties the encoder's weights to the decoder's weights in TSDAE. State what likely happens to training if the two sets of weights are left independent.

5. A team wants to adapt a general-purpose embedding model to legal contract text, where almost no labeled pairs exist, but a large pile of unlabeled contracts does exist. Walk through the two-stage domain adaptation plan this chapter describes.
