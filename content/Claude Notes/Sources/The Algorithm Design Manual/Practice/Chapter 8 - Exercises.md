---
title: "Chapter 8 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 8 — Exercises
Unit note: [[Chapter 8 - Dynamic Programming]]

1. **Trace the Fibonacci recursion tree.** By hand, draw (or list, indented) the full recursive call tree for `fib_r(6)` as defined in Section 8.1.1. Count how many times `fib_r(2)` and `fib_r(1)` are each called. Then explain in one sentence why `fib_c`'s cache eliminates almost all of this repeated work.

2. **Fill an edit-distance table by hand.** Build the `D[i,j]` dynamic programming table (Section 8.2.2) for converting `P = "cat"` into `T = "cart"`, using the standard cost-1 match/substitute/insert/delete rules. State the final edit distance and trace the parent pointers to list the edit sequence (M/S/I/D per step).

3. **Find a weakness in a DP recurrence.** Section 8.7.1 shows that the naive recurrence `LP[i,j] = max(x,j)∈E (LP[i,x] + c(x,j))` for longest simple path is incorrect. Construct a small graph (4-5 vertices) where this recurrence would actually produce a path that revisits a vertex, and explain exactly which step lets the revisit slip through.

4. **Apply the 3-step recipe to a new problem.** Define the **maximum sum contiguous subsequence** problem: given an array of `n` real numbers (positive and negative), find the contiguous run with the largest sum. Using Section 8.3's three-step recipe (formulate a recurrence, bound the distinct subproblems, fix an evaluation order), write a recurrence `M[i]` = the max-sum subsequence ending exactly at index `i`, state its time complexity, and give the basis case.

5. **Diagnose memoization vs. tabulation.** You have a recursive solution to a problem where, for a typical real input, only about 5% of the theoretically possible subproblem states actually get visited, but inputs can be deep enough to risk hitting a language's recursion-depth limit. Based on the chapter's `fib_c` vs. `fib_dp` distinction (and the community research in the main note), would memoization or tabulation serve this situation better, and why? Which risk would you need to mitigate either way?

6. **Minimum weight triangulation, small case.** For a convex quadrilateral with vertices `v1, v2, v3, v4` (in order), there are exactly two possible triangulations: `{diagonal v1-v3}` or `{diagonal v2-v4}`. Using Section 8.6.1's recurrence `T[i,j] = min(T[i,k]+T[k,j]+d(i,k)+d(k,j))`, write out both candidate total costs symbolically (in terms of the four side lengths and two diagonal lengths) and state which triangulation Section 8.6.1's algorithm would pick if diagonal `v1-v3` is shorter than `v2-v4`.
