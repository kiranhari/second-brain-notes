---
title: "Chapter 10 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 10 - First-Principles Assignments

These assignments ask you to derive and defend the chapter's central claim yourself, the same way the chapter note's First-principles breakdown does. Model answers: [[Chapter 10 - First-Principles Assignments - Answers]].

## Assignment 1: Restate the claim
State, in one sentence and in your own words, why harder negative examples and ranking-style losses produce better embeddings than naive labeled-pair training.

## Assignment 2: Challenge an assumption
Name one assumption behind the claim that hard negatives always help. Argue what breaks if that assumption turns out false.

## Assignment 3: Name the ground truths
List the more basic facts that must hold, independent of any specific loss function or architecture, for harder training examples to actually improve a model.

## Assignment 4: Rebuild the argument
Using only the ground truths from Assignment 3, explain in plain language why a ranking task (MNR loss) produces a finer-grained embedding space than a binary task (cosine similarity loss), without using the words "negative," "contrastive," or "loss function."

## Assignment 5: Find the boundary
Name one realistic situation where adding harder negatives, or a harder ranking task, stops improving an embedding model, or starts to hurt it instead. State what property of that situation causes the breakdown.
