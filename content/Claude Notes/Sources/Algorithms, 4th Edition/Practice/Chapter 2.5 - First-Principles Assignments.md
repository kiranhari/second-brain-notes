---
title: "Chapter 2.5 — First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 2.5 — First-Principles Assignments

1. **Rebuild the "sort as a reduction" argument from scratch.** Pick a problem not mentioned in the book (e.g., "find the mode of a huge list of strings" or "find the longest run of consecutive equal values") and explain, step by step, why sorting first turns it from an apparently quadratic brute-force problem into a linearithmic one — identify exactly which property of sorted data (adjacency of equal/related values) is doing the work.

2. **Derive why `select()` is linear but quicksort is not, using only the recursion structure (no appeal to Proposition U's formula).** Write out the recurrence for quicksort's balanced case and for `select()`'s balanced case, solve both via the recursion-tree method (sum of work at each level), and show explicitly where the two recurrences diverge.

3. **Challenge Property T's scope.** Property T calls quicksort "the fastest general-purpose sort," but the chapter's own table shows mergesort and heapsort share quicksort's `N log N` asymptotic running time. Explain, strictly from first principles (not just citing "cache behavior" as a black box), why two algorithms with the same asymptotic order of growth can have meaningfully different real-world speed, and connect this to the general lesson that an asymptotic bound is a classification, not a precise prediction.
