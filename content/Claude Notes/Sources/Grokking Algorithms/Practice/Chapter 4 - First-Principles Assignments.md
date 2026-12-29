---
title: "Chapter 4 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 4 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 4 - First-Principles Assignments - Answers]].

### Assignment 1 — Quicksort's average case equaling its best case
1. Restate, in one jargon-free sentence, the claim "quicksort's average case is O(n log n), the same as its best case."
2. Name one assumption this claim depends on.
3. Argue what would happen to quicksort's average-case guarantee if that assumption were false.
4. Identify the ground truths (more basic facts about ranks, percentiles, or probability) that must hold for the claim to be true at all.
5. Find one realistic situation where quicksort's "average case" guarantee would not actually apply in practice.

### Assignment 2 — Why D&C doesn't automatically mean fast
1. Restate the claim "divide and conquer doesn't automatically guarantee a fast algorithm" in one plain sentence, using the chapter's own call-stack reasoning.
2. Name the assumption implicit in treating "the problem gets divided" as a guarantee of good performance.
3. What ground truth about recursion depth and per-level work explains why an unbalanced division can erase D&C's advantage entirely?
4. Rebuild the argument for why quicksort's worst case (O(n²)) and selection sort's running time (also O(n²)) end up in the *same* Big O class, despite one being D&C and the other not.
5. Find the boundary: describe a hypothetical D&C algorithm whose divisions are balanced just often enough to avoid the full O(n²) worst case, but not often enough to reach true O(n log n) — what Big O class would that land in?

### Assignment 3 — The constant factor, within vs. across Big O classes
1. Restate the claim "you can usually ignore the constant factor across different Big O classes, but not within the same class" in one sentence.
2. Name the assumption that makes "ignoring the constant" safe when comparing algorithms in *different* classes (e.g., binary search vs. simple search).
3. What ground truth about growth rates explains why that same assumption breaks down when comparing two algorithms in the *same* class (e.g., quicksort vs. merge sort)?
4. Rebuild, from those ground truths, an argument for why a sufficiently large gap in Big O class (e.g., O(log n) vs. O(n)) can always eventually overcome *any* constant-factor disadvantage, no matter how large.
5. Find a boundary case: realistic input sizes small enough that a same-class constant-factor difference matters more than a different-class Big O gap would at very large n.

### Assignment 4 — The all-duplicates exception
1. Restate the claim "an array of all-identical values defeats quicksort's randomized-pivot fix" in one plain sentence.
2. Name the assumption about pivot choice that randomization is supposed to satisfy, and explain precisely why an all-identical array violates it.
3. What ground truth about the book's specific partition rule (`less` defined using `<=`) explains why this exception exists at all — would a different partition rule avoid it?
4. Rebuild, from first principles, why this specific failure mode is about the *values* in the array, not about *which* position was chosen as pivot.
5. Find the boundary: under what input conditions (not just "all identical") would this same kind of unbalanced-partition problem start to reappear, even with some but not total duplication?
