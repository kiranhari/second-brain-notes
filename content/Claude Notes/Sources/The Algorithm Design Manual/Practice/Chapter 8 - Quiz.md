---
title: "Chapter 8 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 8 — Quiz
Unit note: [[Chapter 8 - Dynamic Programming]] · Answers: [[Chapter 8 - Quiz - Answers]]

## Medium

**M1.** According to the chapter, dynamic programming combines which two things?
A. The simplicity of recursion and the speed of iteration
B. The correctness of exhaustive search and the efficiency of caching/storing results
C. The generality of greedy algorithms and the precision of backtracking
D. The speed of sorting and the correctness of binary search

**M2.** Why does caching (`fib_c`) provide no benefit for algorithms like quicksort, backtracking, or depth-first search?
A. Those algorithms don't use recursion
B. Their recursive calls always use distinct parameter values, so nothing is ever looked up twice
C. Caching only works on numeric problems, not general algorithms
D. Those algorithms are already O(1)

**M3.** What are the three operations that define standard edit distance between two strings?
A. Append, prepend, reverse
B. Substitution, insertion, deletion
C. Swap, rotate, truncate
D. Copy, merge, split

**M4.** What are the three steps of the chapter's general dynamic programming recipe (Section 8.3)?
A. Sort the input, build a heap, extract the minimum
B. Formulate a recurrence; bound the number of distinct subproblems by a polynomial; specify a safe evaluation order
C. Write pseudocode, write real code, benchmark both
D. Find a greedy rule, prove it wrong, replace it with brute force

**M5.** In the Partition Problem (Section 8.5), what does the recurrence `M[n,k]` represent?
A. The number of ways to partition n items into k groups
B. The minimum possible value of the largest partition sum, when optimally splitting the first n elements into k contiguous ranges
C. The maximum possible sum of any single partition
D. The number of dividers needed to balance the shelf exactly

## Hard

**H1.** Why does the naive recursive edit-distance algorithm (`string_compare` without a table) take exponential time despite being correct?
A. It isn't actually correct
B. It recomputes the same `(i,j)` subproblems repeatedly because the recursion branches three ways at every position without storing results
C. It only works on strings shorter than 11 characters by design
D. String comparison is inherently exponential, even with a table

**H2.** In the "Evolution of the Lobster" war story, what specific structural constraint on the matching problem is what makes dynamic programming applicable at all?
A. The requirement that matched runs are large
B. The requirement that matched intervals/runs cannot cross, which guarantees any match splits the problem into two independent, smaller subproblems
C. The requirement that both images have the same number of pixels
D. The requirement that all matches cost the same

**H3.** Why does Section 8.7.1 say the naive recurrence `LP[i,j] = max (LP[i,x] + c(x,j))` for longest simple path is actually incorrect, not just slow?
A. It isn't incorrect — it's just slow
B. It doesn't enforce simplicity: nothing in the state `(i,j)` prevents vertex `j` from having already appeared on the path to `x`, so the "longest path" it computes may actually contain a cycle
C. The recurrence has a typo in the cost function
D. It only fails on graphs with negative edge weights

**H4.** In the "What's Past is Prolog" war story, why was the constraint that trie leaves must remain in the original rule order actually *helpful* for finding an efficient algorithm, rather than an obstacle?
A. It wasn't helpful — the ordering constraint made the problem harder and ultimately required a heuristic
B. Because rules must stay ordered, any subtree of the optimal trie corresponds to a run of consecutive rules, giving only C(n,2) possible runs instead of an exponential number of possible groupings
C. The ordering constraint allowed the use of binary search instead of dynamic programming
D. It made the problem equivalent to sorting, which is trivially O(n log n)

**H5.** What does the "principle of optimality" require of a dynamic programming state, in the chapter's own terms?
A. That the state always be a single integer
B. That partial solutions can be optimally extended based on the state reached so far, not on the specific sequence of decisions that produced that state
C. That the recurrence never reference more than two previous states
D. That the problem have no base case

## Very Hard

**V1.** The chapter shows that enlarging the longest-simple-path state from `LP[i,j]` to `LP[i,j,S]` (tracking the exact set of intermediate vertices) fixes the correctness problem but still leaves an exponential (`2^n`) state space. What does this specifically demonstrate about the relationship between correctness and efficiency in dynamic programming design?
A. Fixing correctness always also fixes efficiency automatically
B. They are separate axes — a state enlargement can repair the principle-of-optimality violation (correctness) while still leaving the subproblem count exponential (inefficiency), so a real DP solution must independently clear both bars
C. Efficiency can only ever be fixed by reducing the number of operations per cell, never the number of cells
D. The `2^n` state space proves the corrected recurrence is still wrong

**V2.** The PDF-417 bar-code war story's key insight was defining state as `(character position, current mode)`. Why does this particular state satisfy the principle of optimality, when a naive "track every character and mode-switch decision made so far" state would not be necessary?
A. Because the cheapest way to encode the remaining characters depends only on where you are and which mode you're currently in — not on which earlier sequence of shifts/latches got you there, so many different *histories* reaching the same (position, mode) are equally good starting points for the future
B. Because PDF-417 only has 4 modes, so any state works
C. Because character positions are always visited in order, which alone guarantees optimality regardless of what state variables are chosen
D. Because the greedy heuristic already proved this state was sufficient

**V3.** Both the edit-distance DP (Section 8.2) and the CKY parsing DP (Section 8.6) end up with the exact same `O(n³)`-shaped recurrence structure as the minimum weight triangulation problem (Section 8.6.1) — a `min`/`max` over a split point `k` between two indices, each piece solved as a smaller instance of the same problem. What does this recurring shape most strongly suggest about dynamic programming as a design technique, per the chapter's own framing?
A. That all DP problems are secretly the same problem with different variable names
B. That recognizing an already-solved recurrence *shape* (not the problem's surface domain — strings vs. grammars vs. polygons) is often the actual transferable skill, since the same interval-split structure recurs across genuinely unrelated application domains
C. That O(n³) is the best possible complexity for any DP algorithm
D. That triangulation, parsing, and string editing should always be solved with the same code
