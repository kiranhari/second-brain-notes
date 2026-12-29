---
title: "Chapter 2.3 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 2.3 — First-Principles Assignments
Unit note: [[Chapter 2.3 - Quicksort]] · Answers: [[Chapter 2.3 - First-Principles Assignments - Answers]]

1. **Why randomization is load-bearing, not cosmetic.** Restate why an unshuffled quicksort can degrade to quadratic time on ordinary-looking (e.g. already-sorted) input. Name the assumption the average-case analysis (Proposition K) depends on. Identify the ground truth about what "average case" actually averages over. Rebuild the argument for why shuffling first makes that averaging assumption actually true. Find a case where even shuffling wouldn't be enough to protect you (hint: think about adversaries who see your random seed).

2. **Entropy-optimality as "optimal relative to what you already know."** Restate, without the word "entropy," why an algorithm that exploits known duplicate structure can beat one that assumes nothing about the input. Name the assumption Proposition J's mergesort-optimality claim relies on that Proposition N's claim does not. Identify the ground truth about how "more information about a problem" generally changes what's achievable. Rebuild why this isn't a contradiction between the two propositions. Find a scenario where knowing your data's distribution in advance wouldn't actually help you design a better algorithm.
