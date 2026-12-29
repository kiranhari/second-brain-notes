---
title: "Chapter 2.2 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 2.2 — First-Principles Assignments
Unit note: [[Chapter 2.2 - Mergesort]] · Answers: [[Chapter 2.2 - First-Principles Assignments - Answers]]

1. **The N log N lower bound.** Restate, without using factorials or logarithms, why sorting N items can never be guaranteed in fewer than roughly N log N comparisons. Name the assumption about what information a single compare provides. Identify the basic information-counting ground truth this rests on. Rebuild the argument in your own words. Find the boundary where this bound stops applying (hint: what kind of sorting algorithm escapes this model entirely?).

2. **Mergesort's input-independence.** Restate why mergesort's compare count doesn't meaningfully depend on the input's initial order, unlike insertion sort. Name the assumption about how the recursive split is determined. Identify the ground truth about what "divide and conquer" fixes in advance versus what it leaves to the data. Rebuild the explanation. Find a case where mergesort's performance *does* depend on input (hint: look at the "test if already sorted" optimization).

3. **Mergesort's optimality is scoped, not absolute.** Restate the claim "mergesort is optimal" as precisely as the book actually means it. Name the assumption (about the model of computation) this precision depends on. Identify the ground truth that different resources (time, space, compares) require entirely separate optimality arguments. Rebuild why "optimal for compares" and "not optimal for space" can both be true simultaneously. Find a realistic scenario where this distinction would change which sorting algorithm you'd actually choose.
