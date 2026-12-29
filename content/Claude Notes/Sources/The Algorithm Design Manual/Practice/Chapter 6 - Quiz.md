---
title: "Chapter 6 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 6 — Quiz
Unit note: [[Chapter 6 - Weighted Graph Algorithms]] · Answers: [[Chapter 6 - Quiz - Answers]]

## Medium

**M1.** According to the chapter, what is the only real difference between the book's C implementation of Prim's algorithm and its implementation of Dijkstra's algorithm?
A. Dijkstra's requires an adjacency matrix while Prim's uses an adjacency list
B. Dijkstra's rates a fringe vertex by cumulative path distance from the start (`distance[v]+weight`), while Prim's rates it only by the next edge's weight
C. Dijkstra's can handle negative weights and Prim's cannot
D. Prim's only works on directed graphs

**M2.** Why does Kruskal's algorithm need the union-find data structure specifically, rather than some simpler structure?
A. Because sorting the edges is otherwise impossible
B. Because it needs both `same_component` and `merge_components` to run efficiently, and the two "obvious" alternative structures (explicit component labels, or re-running a full graph traversal) each support only one of those operations efficiently
C. Because Kruskal's algorithm is recursive and union-find is the only recursive data structure
D. Because Prim's algorithm already requires it as a subroutine

## Hard

**H1.** In the correctness proof of Prim's algorithm, why does finding the "first fatal edge" `(x,y)` lead to a contradiction rather than an actual counterexample?
A. It doesn't — Prim's algorithm actually can fail, and the book is wrong
B. Because the alternate path edge `(v1,v2)` crossing from tree to non-tree must have weight at least that of `(x,y)` (or Prim's would have picked it first), so swapping `(v1,v2)` for `(x,y)` in the supposed minimum spanning tree produces a tree no heavier than before — meaning `(x,y)` was never actually a mistake
C. Because minimum spanning trees are always unique, so no alternate path can exist
D. Because Prim's algorithm never considers non-tree vertices

**H2.** Why is the restriction to non-negative edge weights essential for Dijkstra's algorithm but irrelevant for Prim's algorithm?
A. Both algorithms actually require non-negative weights equally
B. Prim's only cares about total spanning-tree weight, which is well-defined regardless of sign; Dijkstra's relies on the greedy assumption that a vertex's finalized distance can never be improved later, which a sufficiently negative later edge could violate
C. Negative weights are impossible to represent in the adjacency list data structure
D. Dijkstra's handles negative weights fine as long as there are no cycles at all

## Very Hard

**V1.** The chapter states that max flow always equals the weight of the minimum s-t cut. What is the structural reason the augmenting-path algorithm's termination condition ("no augmenting path remains in the residual graph") automatically produces a cut whose capacity equals the current flow?
A. It's a coincidence specific to small graphs
B. The set of vertices still reachable from s in the residual graph, versus the set that isn't, defines a cut whose forward edges must all be fully saturated (or they'd still be traversable) and whose backward edges must carry zero flow (or they'd be traversable too) — so the cut's capacity already equals the flow volume
C. Because the Edmonds-Karp bound of O(n³) augmentations guarantees it
D. Because bipartite graphs always have exactly one minimum cut

**V2.** Both this chapter's "Nothing but Nets" war story and Section 6.6's "Design Graphs, Not Algorithms" thesis converge on a similar lesson, despite being about different specific topics (clustering vs. explicit reformulation prompts). What is that shared lesson?
A. That minimum spanning trees are the only genuinely useful graph algorithm
B. That the hardest and most valuable part of solving a real graph-shaped problem is usually the modeling step itself — choosing the right graph, weights, and metric (as the L∞ distance choice in "Nothing but Nets" shows) — not inventing new algorithmic machinery once the model is right
C. That real-world clients always misunderstand their own problems
D. That network flow and minimum spanning trees are mathematically equivalent
