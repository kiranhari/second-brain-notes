---
title: "Chapter 2.2 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 2.2 — Exercises
Unit note: [[Chapter 2.2 - Mergesort]]

1. Trace the abstract in-place `merge()` method merging `A E Q S U Y` with `E I N O S T`.
2. Give the sequence of subarray sizes merged by top-down vs. bottom-up mergesort for N=11. Where do they first differ?
3. Prove (or argue informally) that mergesort's compare count C(N) is monotonically increasing: C(N+1) > C(N) for all N > 0.
4. If mergesort is modified to skip `merge()` whenever `a[mid] <= a[mid+1]`, explain why sorting an already-sorted array becomes linear time even though all the recursive calls still happen.
5. Explain, using Proposition I's proof technique, why no compare-based algorithm could ever sort 10 items in fewer than 22 compares in the worst case (lg(10!) ≈ 21.8).
6. Why is a version of bottom-up mergesort specifically "the method of choice" for sorting a linked list, when top-down mergesort (or quicksort) would need random access that a list doesn't efficiently support?
