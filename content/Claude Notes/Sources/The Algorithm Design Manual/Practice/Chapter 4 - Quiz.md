---
title: "Chapter 4 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 4 — Quiz
Unit note: [[Chapter 4 - Sorting and Searching]] · Answers: [[Chapter 4 - Quiz - Answers]]

## Medium

**M1.** Why does the book say "heapsort is nothing but an implementation of selection sort using the right data structure"?
A. Heapsort and selection sort produce different final orderings
B. Both repeatedly find-and-remove the minimum remaining element; heapsort just does it in `O(log n)` via a heap instead of `O(n)` via linear scan
C. Heapsort doesn't actually use a heap internally
D. Selection sort is faster than heapsort in all cases

**M2.** In the book's array-based heap representation, what are the positions of the left child, right child, and parent of the node at index `k`?
A. Left child `k+1`, right child `k+2`, parent `k-1`
B. Left child `2k`, right child `2k+1`, parent `⌊k/2⌋`
C. Left child `k/2`, right child `k/2+1`, parent `2k`
D. There is no fixed formula — it depends on the tree's shape

## Hard

**H1.** Why does the book say that for any deterministic pivot-selection rule in quicksort, there exists a worst-case input instance that forces `Θ(n²)` behavior?
A. It doesn't — some deterministic rules are provably safe on all inputs
B. Because a deterministic rule turns the pivot choice into a fixed function of the input, so an adversary (or just unlucky structure, like an already-sorted array) can always construct an input that makes that exact rule pick the worst possible pivot every time
C. Because quicksort is always `Θ(n²)` regardless of pivot rule
D. Because deterministic rules only fail on arrays smaller than 10 elements

**H2.** What specifically does randomizing the pivot (or pre-shuffling the input) change about quicksort's guarantee, according to Section 4.6.2?
A. It removes the possibility of `Θ(n²)` worst-case behavior entirely
B. It changes the claim from "fast with high probability, if you hand me randomly-ordered data" to "fast with high probability, on any input" — there is no longer a well-defined adversarial worst-case *input*, only worst-case *luck*
C. It makes quicksort stable
D. It only matters for arrays containing duplicate keys

## Very Hard

**V1.** The chapter shows that `Ω(n log n)` is a hard lower bound for comparison-based sorting, via a decision-tree argument with `n!` leaves. Which of the following best explains why this lower bound also applies to problems like element uniqueness and mode-finding, as the chapter claims?
A. It doesn't actually extend to those problems — they have no known lower bound
B. Because those problems can each be reduced *from* sorting (if you could solve them faster than `Θ(n log n)`, you could use that to sort faster than `Θ(n log n)`, which is impossible) — the same reduction logic that let sorting *solve* them cheaply also transmits sorting's lower bound onto them
C. Because element uniqueness and mode-finding are NP-complete
D. Because they both require exactly `n!` comparisons in the worst case

**V2.** The master theorem's three cases correspond to three different parts of a divide-and-conquer recursion tree "winning the race" to dominate total cost (leaves, every level equally, or the root). Given `T(n) = 7T(n/2) + O(n²)` (Strassen's matrix multiplication recurrence), which case applies and why?
A. Case 1 (leaves dominate) — because `n^(log_2 7) ≈ n^2.81` grows faster than the `O(n²)` combining cost, so the sheer number of leaf subproblems outweighs the combining work at the root
B. Case 2 (every level equal) — because `7` subproblems of size `n/2` is a "balanced" split
C. Case 3 (root dominates) — because `O(n²)` is explicitly stated in the recurrence
D. None of the three cases apply to this recurrence
