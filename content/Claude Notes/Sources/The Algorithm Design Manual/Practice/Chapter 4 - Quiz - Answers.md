---
title: "Chapter 4 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 4 — Quiz — Answers
Questions: [[Chapter 4 - Quiz]]

## Medium

**M1. Answer: B.** Both algorithms repeat "find the minimum of the unsorted remainder, remove it, append it to the sorted output." Selection sort finds the minimum by a linear `O(n)` scan each time, giving `O(n²)` overall; heapsort stores the unsorted remainder in a heap, where find/remove-minimum is `O(log n)`, giving `O(n log n)` overall. The *algorithmic idea* (selection sort) is unchanged — only the data structure backing "find minimum" is upgraded.

**M2. Answer: B.** The book's `pq_young_child`/`pq_parent` functions give left child `2k`, right child `2k+1`, and parent `⌊k/2⌋`, for a 1-indexed array. This is the entire trick behind storing a binary tree with no pointers at all — position alone encodes the tree structure, as long as the tree stays "packed" (no holes except possibly at the very end of the last level).

## Hard

**H1. Answer: B.** Because quicksort's running time is governed entirely by how balanced each partition is, and a deterministic rule makes "which partition you get" a pure function of "which input you were handed" — so for *any* such rule, someone (or just an unlucky natural data pattern, like data that arrives pre-sorted) can construct an input engineered to make that exact rule pick the worst possible pivot at every recursive step. The book's own implementation (always pivot on the last element) fails exactly this way on already-sorted input, which this chapter's note verifies directly: `quicksort_pivot_demo.py` drives fixed-pivot quicksort to ~1.12 million comparisons on a sorted array of 1,500 elements (matching the predicted `n²/2`).

**H2. Answer: B.** Randomization doesn't eliminate the mathematical possibility of `Θ(n²)` behavior — it's still possible if every random pivot happens to be extreme, which is the book's own caveat ("the odds against this are vanishingly small"). What changes is *whose* input determines the outcome: with a deterministic rule, a fixed adversarial input guarantees the bad case every time; with randomization, no input — adversarial or otherwise — can force the bad case, because the pivot choice no longer depends on the input at all, only on independent coin flips. This is the exact shift from "`Θ(n log n)` if you hand me nice data" to "`Θ(n log n)` on *any* data, with high probability."

## Very Hard

**V1. Answer: B.** The chapter's lower-bound argument works by *reduction*: because element uniqueness, mode-finding, and convex hulls can each be solved by first sorting and then doing linear-time post-processing (Section 4.1's own reductions), a hypothetical algorithm that solved any of them faster than `Θ(n log n)` could be used to sort faster than `Θ(n log n)` too (by solving the easier problem and extracting the sorted order as a byproduct, or by a closely related argument) — which contradicts the proven `Ω(n log n)` comparison-sorting lower bound. The same direction of reduction that let sorting *solve* these problems cheaply (Section 4.1) also transmits sorting's own hardness lower bound onto them (Section 4.7.1) — reductions run in both directions depending on which fact you're trying to establish.

**V2. Answer: A.** For `T(n) = 7T(n/2) + O(n²)`: `a=7, b=2`, so `n^(log_b a) = n^(log_2 7) ≈ n^2.807`. Since the combining cost `f(n) = O(n²)` grows strictly slower than `n^2.807` (i.e., `f(n) = O(n^(log_b a − ε))` for `ε ≈ 0.807 > 0`), Case 1 applies: the sheer number of leaf subproblems (`a^(log_b n) = n^(log_b a)`) dominates the total cost, giving `T(n) = Θ(n^(log_2 7)) ≈ Θ(n^2.81)` — exactly the improvement Strassen's algorithm achieves over naive `O(n³)` matrix multiplication, and exactly why the book calls this result "impossible to predict without solving the recurrence."
