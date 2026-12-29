---
title: "Chapter 7 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 7 — Quiz
Unit note: [[Chapter 7 - Combinatorial Search and Heuristic Methods]] · Answers: [[Chapter 7 - Quiz - Answers]]

## Medium

**M1.** What are the five application-specific hooks that make the book's generic `backtrack()` engine solvable for any particular combinatorial problem?
A. init, step, check, undo, finish
B. is_a_solution, construct_candidates, process_solution, make_move, unmake_move
C. push, pop, peek, visit, backtrack
D. start, extend, prune, accept, report

**M2.** Why does the book prefer depth-first search over breadth-first search for enumerating backtracking configurations?
A. DFS always finds the optimal solution first
B. DFS's space requirement is proportional to the tree's height, while BFS's frontier is proportional to its width, which grows exponentially for interesting problems
C. BFS cannot be implemented recursively
D. DFS visits fewer total nodes than BFS on the same tree

**M3.** On the 48-capitals TSP benchmark, how did the three heuristic search methods from Section 7.5 rank in solution quality (best to worst), using the same ~1.5 million total evaluations?
A. Random sampling best, hill climbing second, simulated annealing worst
B. Simulated annealing best (9.2% over optimal), hill climbing second (19.6% over optimal), random sampling worst (>3x optimal)
C. All three produced essentially identical results
D. Hill climbing best, simulated annealing second, random sampling worst

## Hard

**H1.** In the Sudoku pruning experiment (Table 7.1), what was the single biggest factor in turning a search that "never finished" into one that completed in 10,374 steps on the Hard puzzle?
A. Switching from C to a faster programming language
B. Adding look-ahead (checking whether any other open square is left with zero candidates) combined with most-constrained-square selection
C. Reducing the puzzle from 81 cells to 64
D. Increasing the computer's clock speed

**H2.** In the chessboard-covering war story, what made the final "weak attack" approach so much faster than the earlier mobility-ordered pruning approach, despite both being pruning strategies?
A. Weak attacks only consider the queen's moves, ignoring all other pieces
B. Weak attacks ignore blocking pieces (cheap to compute) and, since any strong-attack set is a subset of a weak-attack set, an entire board configuration can be pruned in one cheap check instead of requiring an expensive blocking-aware computation per piece
C. The weak-attack approach used a different programming language that ran faster
D. Weak attacks only needed to check 7 pieces instead of 8

## Very Hard

**V1.** Why did Skiena's first attempt to model the "Not a Radio" assembly problem as graph matching fail, and what problem family did the corrected model fall into instead?
A. Matching doesn't apply to weighted graphs; the corrected model used shortest paths
B. Matching only works for 2-part assemblies, but not-radios have more than 2 parts, turning it into NP-complete hypergraph matching; the corrected model used constrained bin packing
C. The graph was too large to build in memory; the corrected model used a smaller graph
D. Matching requires a bipartite graph, but the parts graph wasn't bipartite; the corrected model used flow networks

**V2.** The chapter argues that "speedup means nothing" when evaluating a parallel algorithm. What is the actual flaw in using speedup (parallel time vs. 1-processor time of the *same* code) as your main performance metric?
A. Speedup can never exceed 2x in practice, making it a useless metric
B. The 1-processor baseline is usually an easily-parallelized but otherwise weak sequential algorithm, so high speedup over it says nothing about how it compares to a genuinely well-designed sequential algorithm
C. Speedup only applies to numerical computing, not combinatorial search
D. Speedup measurements are always inflated by cache effects
