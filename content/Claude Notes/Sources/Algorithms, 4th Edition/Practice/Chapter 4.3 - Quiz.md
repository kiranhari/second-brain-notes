---
title: "Chapter 4.3 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 4.3 — Quiz
Unit note: [[Chapter 4.3 - Minimum Spanning Trees]] · Answers: [[Chapter 4.3 - Quiz - Answers]]

## Medium

**M1.** What is a cut of a graph?
A. The minimum-weight edge in the graph
B. A partition of the graph's vertices into two nonempty, disjoint sets
C. Any edge that, if removed, disconnects the graph
D. A spanning tree with the fewest edges

**M2.** What does the cut property (Proposition J) state?
A. Every edge in a cut is in the MST
B. The minimum-weight crossing edge of any cut is in the MST
C. A cut can have at most one crossing edge
D. Cuts only exist in disconnected graphs

**M3.** Why does the book assume edge weights are all distinct?
A. Because equal weights make the algorithms produce incorrect results
B. Purely to simplify the correctness proofs and guarantee a unique MST; the algorithms work unmodified with equal weights too
C. Because Edge.compareTo() cannot handle ties
D. Distinct weights are required by the Java language for Comparable types

**M4.** What is the purpose of `Edge`'s `either()` and `other(v)` methods?
A. To sort edges by weight
B. To let client code access an edge's two vertices without needing to know which one is "first"
C. To check whether an edge is part of the MST
D. To compute the edge's weight dynamically

**M5.** What is the one key difference between lazy Prim's and eager Prim's algorithms?
A. Lazy Prim's uses Kruskal's algorithm internally
B. Eager Prim's keeps only the single best known crossing edge per non-tree vertex on its priority queue, instead of every edge ever seen
C. Lazy Prim's does not use a priority queue at all
D. Eager Prim's does not require the graph to be connected

## Hard

**H1.** Why is a cycle created when you add any single edge to an existing spanning tree?
A. It isn't always created — it depends on the edge's weight
B. A tree is defined as acyclic and connected; adding any edge between two of its vertices creates exactly one new path between them in addition to the existing unique tree path, closing a cycle
C. Only true for edge-weighted trees, not unweighted ones
D. Cycles only form if the added edge has the minimum weight in the graph

**H2.** In the cut-property proof, why must the cycle formed by adding the minimum crossing edge `e` to the MST contain at least one OTHER crossing edge `f`?
A. It doesn't have to — the proof works even if e is the only crossing edge in the cycle
B. Because a cycle, viewed as a closed loop, must cross any given cut an even number of times to return to its starting side, and it already crosses once via e, so at least one more crossing is required
C. Because all cycles in a graph contain exactly two edges
D. f is assumed to exist by definition, not derived from any structural property

**H3.** Why is Kruskal's algorithm generally slower in practice than Prim's, despite having the same `O(E log E)` worst-case bound as lazy Prim's?
A. It isn't slower in practice; the two perform identically on all graphs
B. Kruskal's must perform a union-find `connected()` query for every edge examined, in addition to the priority-queue work both algorithms share, adding real per-edge overhead
C. Kruskal's requires recomputing the entire graph's adjacency list at each step
D. Kruskal's cannot use a binary heap for its priority queue

**H4.** What does eager Prim's `distTo[]` array represent, and why does the book note that `marked[]` is technically redundant given it?
A. distTo[v] is v's total distance from the root along the whole MST path; marked[] is never actually redundant
B. distTo[v] is the weight of the single best known edge connecting non-tree vertex v to the tree; since distTo[w] is infinite exactly when w has not yet been reached from any tree vertex, checking marked[w] is logically equivalent to checking whether distTo[w] is still infinite
C. distTo[v] tracks the number of edges from v to the nearest tree vertex; marked[] tracks only self-loops
D. distTo[] and marked[] serve entirely unrelated purposes with no redundancy

**H5.** Borůvka's algorithm (only briefly mentioned by the book) grows the MST differently from both Prim's and Kruskal's. What is its core distinguishing idea?
A. It is identical to Kruskal's algorithm under a different name
B. At each stage, it finds the minimum-weight edge connecting EACH current tree in the forest to a different tree, and adds all such edges at once, in parallel, rather than growing one tree or merging edges one at a time
C. It requires a priority queue holding every edge in the graph simultaneously, like lazy Prim's
D. It only works correctly on digraphs, not undirected graphs

## Very Hard

**V1.** Suppose a connected edge-weighted graph has several pairs of equal-weight edges. The book says the MST "may not be unique" in this case. What specifically breaks in the cut-property proof's uniqueness argument (from the Exercises) when weights are not distinct?
A. Nothing breaks; the proof holds regardless of weight distinctness
B. The step asserting the swapped-in edge f must have "strictly higher weight than e, since e is minimal and all weights are different" no longer holds when e and f can tie in weight — f could cost exactly the same as e, so swapping produces an equally-good (not strictly worse) alternative tree, allowing more than one true minimum
C. Cut properties only exist for graphs with distinct weights, so the question is meaningless otherwise
D. The algorithms themselves fail to terminate when weights are equal

**V2.** A graph has negative edge weights but is otherwise a normal connected edge-weighted graph with distinct weights. Do Prim's and Kruskal's algorithms still correctly compute the MST?
A. No — negative weights break the cut property, since "minimum" becomes ambiguous
B. Yes — the cut property's proof never assumes weights are positive, only that they are well-ordered (comparable) and distinct; "minimum crossing edge" is well-defined regardless of sign
C. Only Kruskal's works correctly with negative weights; Prim's requires nonnegative weights
D. Negative weights require switching to a shortest-path algorithm instead of an MST algorithm

**V3.** Why does the existence of a provably-nonlinear-but-"indistinguishable from linear in practice" algorithm (Chazelle, 1997) not settle the open question of whether a true linear-time MST algorithm exists for all graphs?
A. It does settle the question — Chazelle's result proves linear time is achievable
B. Chazelle's algorithm is provably NOT linear time (just extremely close, with a growth rate indistinguishable from linear for any feasible input size); a genuinely unconditional O(V+E) worst-case algorithm for ALL graphs, with no hidden super-linear factor whatsoever, remains unproven to exist or not exist
C. The question was already settled by Fredman and Tarjan's 1984 result, making Chazelle's work redundant
D. Chazelle's algorithm only applies to graphs with fewer than 1000 vertices, so it says nothing about the general case

**V4.** The book notes a randomized linear-time MST algorithm exists. Why might a correct randomized linear-time algorithm NOT fully resolve the "open question" framing in the way a deterministic one would?
A. Randomized algorithms are always slower in practice than deterministic ones, regardless of asymptotic bounds
B. The open question, as traditionally posed, asks about worst-case DETERMINISTIC guarantees; a randomized algorithm's expected linear-time guarantee (correct with high probability, or always correct but with expected-case linear time) is a meaningfully different, weaker kind of guarantee than an unconditional deterministic worst-case bound
C. Randomized algorithms cannot compute MSTs at all; the book is referring to a different problem
D. There is no meaningful difference; the question is fully resolved either way
