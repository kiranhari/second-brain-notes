---
title: "Chapter 2.1 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 2.1 — First-Principles Assignments
Unit note: [[Chapter 2.1 - Elementary Sorts]] · Answers: [[Chapter 2.1 - First-Principles Assignments - Answers]]

1. **Selection sort's input-insensitivity.** Restate why selection sort's running time doesn't improve on nearly-sorted input. Name one assumption about how the algorithm searches for the minimum that this depends on. Identify the ground truth (about what information one pass's scan does or doesn't produce) underlying it. Rebuild the explanation in your own words. Find a modification to selection sort that *would* let it exploit partial order (hint: how would you need to change what each pass "remembers"?).

2. **Insertion sort's inversion-bound.** Restate, without saying "inversion," why insertion sort can be fast on nearly-sorted data. Name the assumption about what an exchange does that the whole argument rests on. Identify the basic counting-argument ground truth this is an instance of. Rebuild the proof sketch in your own words. Find the boundary case where this stops helping (hint: think about an array with few inversions by this specific definition but that still "looks" disordered to a human).

3. **Why shellsort breaks the quadratic barrier.** Restate, without the word "shellsort," the general strategy of "fix large-scale disorder cheaply first, then fine-tune." Name an assumption about the increment sequence that this strategy depends on. Identify the ground truth about exchange cost vs. distance-moved that makes this strategy pay off. Rebuild, in your own words, why doing several "coarse" passes before the final fine pass reduces total work rather than just adding more work. Find a boundary case (an input or increment sequence) where this strategy would fail to help.
