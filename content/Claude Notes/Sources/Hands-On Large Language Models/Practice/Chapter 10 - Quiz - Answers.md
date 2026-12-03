---
title: "Chapter 10 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 10 - Quiz - Answers

Answer key and explanations for [[Chapter 10 - Quiz]].

## Medium

**M1. Correct: B.** Contrastive learning pulls similar pairs together and pushes dissimilar pairs apart in vector space. A, C, and D describe unrelated tasks this chapter does not cover.

**M2. Correct: B.** A cross-encoder needs a full model pass per pair, so comparing all pairs in a large collection becomes computationally impossible. A and D are false claims. C misstates the chapter's domain, which is text, not images.

**M3. Correct: C.** The chapter uses STSB with pearson_cosine as its main running score throughout the loss-function and fine-tuning comparisons. MMLU, HumanEval, and HellaSwag belong to Chapter 12's generative-model evaluation discussion instead.

**M4. Correct: C.** MNR loss on a pretrained model reached 0.85, the highest score in the chapter. Softmax loss (0.59) and cosine similarity loss (0.72) scored lower, as shown by the chapter's own numbers.

**M5. Correct: B.** TSDAE needs no labels. It reconstructs a damaged sentence from its own embedding, which requires only raw, unlabeled text. A, C, and D describe requirements of other methods in this chapter.

## Hard

**H1. Correct: B.** Augmented SBERT fits exactly this situation: a small gold set trains a cross-encoder, which then labels the larger unlabeled pool to create a silver set. A wastes the unlabeled data. C ignores the labeled data that is already available. D is an evaluation step, not a training technique.

**H2. Correct: B.** MNR loss frames training as picking the correct match among several candidates, a harder, more informative task than scoring a single pair's similarity. A, C, and D state claims the chapter does not make.

**H3. Correct: B.** The chapter cites the TSDAE paper's finding that mean pooling loses position information. This makes `[CLS]`-token pooling more effective for this specific method. A, C, and D are not the chapter's stated reason.

**H4. Correct: B.** Hard negatives are closely related to the anchor but still wrong, so they force the model to learn a finer distinction it was not previously challenged to make. Easy negatives already sit far away in the model's current space, so they give little additional training signal. A, C, and D misstate what a hard negative changes.

## Very Hard

**V1. Correct: B.** Each loss function in the sequence, softmax, then cosine similarity, then MNR, demands a harder and more informative task from the model, and starting from a pretrained model on top of MNR loss adds prior semantic knowledge gained from a much larger earlier training run. A, C, and D contradict the chapter's own controlled comparison, which held the base model and setup fixed across the first three results.

**V2. Correct: B.** TSDAE compresses an entire sentence into one fixed-size embedding and reconstructs the sentence from that embedding alone, the same compression limit the Chapter 1 note flags for RNN context vectors. A long or dense sentence leaves less room in that fixed-size embedding to capture every detail. A, C, and D misstate or narrow this limit incorrectly.

**V3. Correct: B.** The Community perspective section states that the MTEB leaderboard split into three specialized boards by 2026, and that open-weight models closed much of the performance gap with closed APIs since the chapter's 2024-era snapshot. A stale, single-snapshot comparison does not account for this. A, C, and D contradict facts stated directly in the Community perspective section.
