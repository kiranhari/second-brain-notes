---
title: "Lecture 8 — First-Principles Assignments"
tags: [book-notes, practice, mit-6824, lecture8, first-principles]
---

# Lecture 8 — First-Principles Assignments

These mirror the first-principles breakdown in [[Lecture 8 - Zookeeper]], but now it's your turn to do the derivation. Model answers are in [[Lecture 8 - First-Principles Assignments - Answers]] — attempt each assignment fully before checking.

For each assignment: (1) restate the claim in one sentence with no jargon, (2) name one assumption it depends on and argue what happens if it's false, (3) identify the ground truths that must hold for the claim to be true, (4) rebuild the argument in your own words without the source's terminology, (5) find one realistic boundary where the claim breaks down or backfires.

## Assignment 1 — "ZooKeeper's reads can be served off any replica without breaking anything important."

Work through the five steps above for this claim. Pay particular attention to step 2: what exactly is "anything important" standing in for, and is the claim actually "reads can be stale with zero cost," or something narrower?

## Assignment 2 — "Adding more servers to a naively-designed leader-based replicated system makes it slower, not faster."

Work through the five steps above. In step 3, be precise about what "naively-designed" is doing in the claim — is this a fact about replication in general, or about one specific architectural choice?

## Assignment 3 — "FIFO client order is enough to make the `ready`-file configuration pattern correct."

Work through the five steps. This one has a known boundary already discussed in the lecture (the watch mechanism) — your job is to derive, from first principles, WHY FIFO client order alone falls short, before checking whether your reasoning matches the note's explanation.

## Assignment 4 — "A watch guarantees a client never acts on stale information."

Work through the five steps. Be careful here: does the watch mechanism actually guarantee freshness, or does it guarantee something subtly weaker/different that happens to be sufficient for the specific `ready`-file use case?

## Practice
- Note: [[Lecture 8 - Zookeeper]]
- Exercises: [[Lecture 8 - Exercises]]
- Quiz: [[Lecture 8 - Quiz]]
