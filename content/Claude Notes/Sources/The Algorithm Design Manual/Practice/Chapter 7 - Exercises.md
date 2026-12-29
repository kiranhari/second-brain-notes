---
title: "Chapter 7 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 7 — Exercises
Unit note: [[Chapter 7 - Combinatorial Search and Heuristic Methods]]

1. **Trace the subset generator.** Using the book's own `construct_candidates` (TRUE before FALSE), write out the exact generation order of all subsets of `{1,2,3,4}` as the backtrack tree would produce them. How many subsets are there in total, and which two subsets are generated first and last?

2. **Design a pruning rule.** You're backtracking over permutations of `{1,...,n}` to find a Hamiltonian cycle minimizing total edge weight in a weighted graph `G`. Using Section 7.2's cost-bound pruning idea, describe precisely what running total you'd track and the exact condition under which you'd cut off a partial permutation `(a1,...,ak)` before it's complete.

3. **Most-constrained vs. arbitrary.** Explain, using the Sudoku Table 7.1 numbers, why "most constrained square selection" helps even when paired with the weaker "local count" candidate rule (48 and 84 steps on Easy/Medium) — i.e., why does reordering *which* square you fill next help, even without the look-ahead check?

4. **Design a cost function with partial credit.** The "Only it is Not a Radio" war story's final cost function gave 1 point per complete working assembly plus a small, decaying bonus for how close a broken assembly was to the limit `k`. Design an analogous cost function for a simplified bin-packing problem: you have `b` bins each with capacity `k`, and want to pack items to maximize the number of bins that are exactly full (capacity used == k, no more, no less).

5. **Diagnose a stalled annealing run.** Suppose you implement simulated annealing for a scheduling problem and observe that after a few thousand iterations, the cost oscillates back and forth between two nearly-identical values without ever improving further. Using the Annealing Arrays war story's own diagnostic process as a model, list two specific things you'd check or change before concluding the search has genuinely converged.

6. **Load-balance a parallel partition.** You want to parallelize a search over integers `1` to `10,000,000` across 10 processors, where (as in the "Going Nowhere Fast" war story) the per-integer cost grows with the integer's size — say, roughly proportional to `sqrt(i)`. Describe, without writing code, how you would split the range into 10 partitions so each processor gets roughly equal *total work*, not equal range size.
