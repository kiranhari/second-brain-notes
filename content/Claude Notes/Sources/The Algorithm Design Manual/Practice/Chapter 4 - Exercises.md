---
title: "Chapter 4 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 4 — Exercises
Unit note: [[Chapter 4 - Sorting and Searching]]

1. **Trace heap construction.** Using the book's incremental-insertion method (`pq_insert` + `bubble_up`, Section 4.3.2), show the array state of a min-heap after inserting `5, 3, 8, 1, 9, 2` one at a time, in that order. At each insertion, note whether `bubble_up` performed any swaps.

2. **Prove the partition invariant.** Explain, in your own words, why quicksort's `partition` routine guarantees that the pivot element ends up in its final sorted-array position after a single call — and why this guarantee is the entire reason quicksort's two recursive calls can be made *independently*, without ever needing to re-examine elements across the pivot boundary.

3. **Construct an adversarial instance.** Using only the book's fixed "pivot = last element" `partition` rule, construct a 6-element array that forces the worst-case `Θ(n²)` recursion tree shape (Figure 4.6(r)) — i.e., one where every partition call produces a subproblem of size exactly one less than the previous. Verify by hand-tracing two levels of recursion.

4. **Apply the sorting-reduces-to problems list.** Pick one of these three tasks: (a) finding whether any two elements in an array sum to a target value `x`, (b) finding the mode of a multiset, (c) finding the closest pair of points on a number line. State which Section 4.1 technique applies, the resulting time complexity, and why sorting is required (or not) to hit that bound.

5. **Derive a recurrence.** A hypothetical divide-and-conquer algorithm splits a problem of size `n` into 3 subproblems of size `n/3` each, then spends `O(n)` time combining results. Write its recurrence in the `T(n) = aT(n/b) + f(n)` form, identify `a`, `b`, and `f(n)`, and state which master-theorem case applies and why.

6. **Explain the external-sorting shift.** In 3-4 sentences, explain why the War Story in Section 4.8 concludes that comparison-count-optimized in-memory sorting algorithms (heapsort vs. quicksort) are nearly irrelevant to real large-scale external sorting, and name the one data structure that still plays a central role in practical external multiway mergesort.
