---
title: "Chapter 11 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 11 - First-Principles Assignments

These assignments ask you to derive and defend the chapter's central claim yourself, the same way the chapter note's First-principles breakdown does. Model answers: [[Chapter 11 - First-Principles Assignments - Answers]].

## Assignment 1: Restate the claim
State, in one sentence and in your own words, why letting a pretrained model's own weights update during fine-tuning generally beats keeping those weights frozen.

## Assignment 2: Challenge an assumption
Name one assumption behind the claim that unfreezing more layers raises the accuracy ceiling. Argue what breaks if that assumption turns out false.

## Assignment 3: Name the ground truths
List the more basic facts that must hold, independent of BERT specifically, for layer freezing's accuracy-versus-compute trade-off to behave the way this chapter's results show.

## Assignment 4: Rebuild the argument
Using only the ground truths from Assignment 3, explain in plain language why freezing the first 10 of 12 blocks nearly matches full fine-tuning, while freezing all 12 blocks does not, without using the words "layer," "encoder," or "fine-tune."

## Assignment 5: Find the boundary
Name one realistic situation where unfreezing more layers stops improving accuracy, or starts to hurt it. State what property of that situation causes the breakdown.
