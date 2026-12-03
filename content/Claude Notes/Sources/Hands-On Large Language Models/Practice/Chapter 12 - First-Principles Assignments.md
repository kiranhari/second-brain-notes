---
title: "Chapter 12 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 12 - First-Principles Assignments

These assignments ask you to derive and defend the chapter's central claim yourself, the same way the chapter note's First-principles breakdown does. Model answers: [[Chapter 12 - First-Principles Assignments - Answers]].

## Assignment 1: Restate the claim
State, in one sentence and in your own words, why LoRA and quantization reach close to full fine-tuning's benefit at a fraction of its compute and storage cost.

## Assignment 2: Challenge an assumption
Name one assumption behind LoRA's low-rank approach. Argue what breaks if that assumption turns out false for a specific fine-tuning task.

## Assignment 3: Name the ground truths
List the more basic facts that must hold, independent of LoRA or quantization specifically, for a parameter-efficient method to approximate full fine-tuning's benefit.

## Assignment 4: Rebuild the argument
Using only the ground truths from Assignment 3, explain in plain language why DPO can replace PPO's reward model with a direct comparison against a frozen reference model, without using the words "reward," "reinforcement," or "policy."

## Assignment 5: Find the boundary
Name one realistic fine-tuning task where LoRA's low-rank assumption likely breaks down, or where parameter-efficient methods stop closing the gap with full fine-tuning. State what property of that task causes the breakdown.
