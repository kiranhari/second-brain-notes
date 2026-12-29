---
title: "Chapter 9 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 9 — Quiz
Unit note: [[Chapter 9 - Intractable Problems and Approximation Algorithms]] · Answers: [[Chapter 9 - Quiz - Answers]]

## Medium

**M1.** According to the chapter, what must be true of a reduction for it to prove that a translated problem inherits the hardness of its source problem?
A. The reduction must run in exponential time to be convincing
B. Every instance of the known-hard source problem must be translated into an instance of the target problem, in polynomial time, preserving the answer
C. The target problem must already be known to be in NP
D. The reduction only needs to work on the hardest instances of the source problem

**M2.** What is the key structural fact that makes Section 9.10.1's arbitrary-edge `VertexCover` algorithm provably at most 2x optimal?
A. It always selects the highest-degree vertex first
B. The edges it selects form a matching (no two share a vertex), so any true cover needs at least one vertex per selected edge
C. It runs in O(n log n) time
D. It only works on bipartite graphs

## Hard

**H1.** Why does Section 9.4.1's 3-SAT reduction construction work for any `k ≥ 3`-SAT but break down specifically for 2-SAT?
A. 2-SAT has no satisfying assignments by definition
B. The chaining construction for long clauses needs enough "free variable" slack to stuff into the chain of new clauses, and a 2-literal clause has no room to add such a chain
C. 2-SAT clauses cannot contain negated literals
D. The reduction works fine for 2-SAT; the book is simply mistaken

**H2.** In the vertex-cover-from-3-SAT reduction (Section 9.5.2), why must a vertex cover of exactly `n + 2c` vertices distribute its `2c` "extra" vertices at precisely two per clause-triangle gadget?
A. Because each triangle has only 3 vertices, and a triangle's edges cannot all be covered by fewer than 2 of its own vertices
B. Because the problem instance specifies this distribution directly as an input parameter
C. Because 2c is always an even number
D. Because the variable gadgets always contain exactly 2c vertices

## Very Hard

**V1.** The chapter states that proving any single NP-complete problem solvable in polynomial time would imply `P = NP`. What specific chain of facts makes this true, rather than just true for problems "similar to" the one solved?
A. All NP-complete problems happen to have similar-looking formal definitions
B. Cook's theorem shows every problem in NP reduces to satisfiability, and reductions chain transitively, so a fast algorithm for any NP-complete problem composes with the reduction chain to give a fast algorithm for literally every problem in NP
C. NP-complete problems are defined as those which are identical to each other, so solving one trivially solves all
D. P = NP would only follow if the solved problem were specifically satisfiability itself, not any other NP-complete problem

**V2.** Both the War Story in Section 9.7 (successful live reduction) and Section 9.8 (initial failure, later solved) end up using fundamentally the same *kind* of fix — adding new intermediary structure (new variables/clauses in 9.7; a new central vertex and sink in 9.8) that doesn't exist in either original problem. What does this pattern suggest about why "creative" reductions (as opposed to the elementary ones in Section 9.3) are harder to construct?
A. Creative reductions are harder because they are proven using different mathematical tools entirely, unrelated to elementary reductions
B. Creative reductions are harder because the two problems' native "vocabularies" (graph structure vs. logical clauses, undirected edges vs. directed arcs) don't align directly, so the reduction must invent new gadget structure purely to bridge that vocabulary gap, rather than just relabeling existing elements as the elementary reductions (vertex cover ↔ independent set) do
C. Creative reductions are harder only because they involve larger numbers of vertices
D. There is no real difference in difficulty; Section 9.6's framing of "art" is purely rhetorical
