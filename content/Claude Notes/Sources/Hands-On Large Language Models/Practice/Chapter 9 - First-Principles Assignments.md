---
title: "Chapter 9 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 9 - First-Principles Assignments

These assignments ask you to derive and defend the chapter's central claim yourself, the same way the chapter note's First-principles breakdown does. Model answers: [[Chapter 9 - First-Principles Assignments - Answers]].

## Assignment 1: Restate the claim
State, in one sentence and in your own words, the chapter's central claim about why bridging two frozen, pretrained models gives a practical path to multimodal generation. Use no jargon from the book itself.

## Assignment 2: Challenge an assumption
Name one assumption BLIP-2's frozen-bridge strategy depends on. Argue what breaks if that assumption turns out false.

## Assignment 3: Name the ground truths
List the more basic facts that must hold, independent of any one specific bridging method, for a small trainable connector between two frozen models to actually work. Think about what a Transformer encoder actually requires as input.

## Assignment 4: Rebuild the argument
Using only the ground truths from Assignment 3, rebuild the argument for why BLIP-2's approach works, in plain language, without using the words "Transformer," "Q-Former," or "frozen" even once.

## Assignment 5: Find the boundary
Name one realistic situation where keeping both the vision encoder and the LLM frozen becomes a real limitation, not just a compute-saving choice. State what property of that situation causes the limitation.
