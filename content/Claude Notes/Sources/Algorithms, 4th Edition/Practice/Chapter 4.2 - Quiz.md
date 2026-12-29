---
title: "Chapter 4.2 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 4.2 — Quiz
Unit note: [[Chapter 4.2 - Directed Graphs]] · Answers: [[Chapter 4.2 - Quiz - Answers]]

## Medium

**M1.** In a digraph's adjacency-list representation, how many times does a directed edge v->w appear?
A. Twice, once in v's list and once in w's list
B. Once, in v's list only
C. It depends on whether a reverse edge also exists
D. Zero times; digraphs use adjacency matrices only

**M2.** What does it mean for reachability to be "not symmetric" in a digraph?
A. Every vertex is reachable from every other vertex
B. If w is reachable from v, that tells you nothing about whether v is reachable from w
C. Reachability only applies to undirected graphs
D. Self-loops make reachability symmetric

**M3.** What is a DAG?
A. A digraph with no directed cycles
B. A digraph where every vertex has outdegree 1
C. A digraph with exactly one strong component
D. Any digraph with fewer edges than vertices

**M4.** What does `Digraph.reverse()` return, and why is it needed?
A. A sorted copy of the vertex list; needed for binary search
B. A copy of the digraph with every edge's direction flipped; needed because adj(v) only exposes edges pointing from v, not to it
C. The same digraph, unchanged; it's a no-op for digraphs
D. A digraph with all self-loops removed

**M5.** What does `Topological.isDAG()` check, and how?
A. It checks whether order() is null, which happens exactly when DirectedCycle found a cycle
B. It directly counts the number of edges and compares to V-1
C. It runs KosarajuSCC and checks if count() equals V
D. It is unrelated to cycle detection; it checks vertex count only

## Hard

**H1.** `DirectedCycle` finds an edge v->w where w is marked but NOT on the current call stack (onStack[w] is false). What does this mean?
A. A cycle has definitely been found
B. w was already fully explored via a different path earlier; this is NOT evidence of a cycle
C. The digraph must be a DAG
D. This situation is impossible in any digraph

**H2.** Why does `Topological`'s constructor run `DirectedCycle` BEFORE computing `DepthFirstOrder.reversePost()`, rather than just always returning the reverse postorder?
A. For performance reasons only — running them in the other order would be slower
B. Because reverse postorder is only guaranteed to be a valid topological sort when the digraph is a DAG (Proposition F); on a cyclic digraph, no valid topological order exists at all, so the result must be null
C. DepthFirstOrder cannot be computed at all on a digraph with a cycle
D. DirectedCycle modifies the digraph in a way DepthFirstOrder depends on

**H3.** A digraph has 5 strong components. What can you conclude about whether it's a DAG?
A. It must be a DAG, since DAGs have exactly V strong components, and having multiple (not 1) components indicates acyclicity
B. It's a DAG only if the number of strong components equals V (the number of vertices); 5 components alone doesn't tell you that
C. It cannot be a DAG, since DAGs always have exactly 1 strong component
D. Strong component count is unrelated to DAG status in any way

**H4.** Why is the transitive closure of a sparse digraph often dense?
A. It never is — transitive closures are always as sparse as the original
B. Reachability is transitive: if A can reach B and B can reach C, then A can reach C, so a single original edge can imply many additional "reachability edges," compounding especially in digraphs with long chains or cycles
C. Transitive closure only applies to dense digraphs by definition
D. Dense transitive closures only occur in digraphs with self-loops

**H5.** In Kosaraju's algorithm, why does it compute `DepthFirstOrder` on `G.reverse()` rather than directly on `G`?
A. It's an arbitrary implementation choice with no effect on correctness
B. The specific visiting order needed for correctness (per Proposition H's proof) must come from a DFS of the reverse digraph; using G's own order instead does not guarantee each top-level DFS call on G corresponds to exactly one strong component
C. G.reverse() runs faster than G in all cases
D. DepthFirstOrder cannot be computed on the original digraph G at all

## Very Hard

**V1.** A digraph is strongly connected (1 strong component). What can you say about whether every pair of vertices has a cycle containing both of them?
A. Nothing can be concluded about cycles from strong connectivity alone
B. Since two vertices are strongly connected iff there is a general directed cycle containing both (composing the v\u2192w path and the w\u2192v path), and the digraph is strongly connected (all pairs mutually reachable), every pair of vertices does lie on some general directed cycle together
C. Strong connectivity implies the digraph has exactly one simple cycle total
D. Strong connectivity is unrelated to cycles; it only concerns paths

**V2.** Consider running `Topological` on a digraph that is a DAG except for one single self-loop at vertex v (v->v). What happens?
A. `isDAG()` returns true and a valid order is produced, since self-loops don't count as cycles
B. `DirectedCycle` detects the self-loop as a cycle (per the book's Q&A: "is a self-loop a cycle? Yes"), so isDAG() returns false and order() returns null
C. The program throws a StackOverflowError due to infinite self-recursion
D. Self-loops are silently ignored by addEdge(), so this scenario cannot occur

**V3.** Suppose a digraph's transitive closure has exactly V edges total (all self-loops, one per vertex) and no other edges. What must be true of the original digraph?
A. The original digraph must have at least one cycle through every vertex
B. No vertex can reach any other DISTINCT vertex — the only reachability is each vertex reaching itself (true by convention), meaning the original digraph has no edges connecting distinct vertices
C. The original digraph must be a complete digraph
D. This situation is impossible for any digraph with at least one edge

**V4.** Why does solving "all-pairs reachability with O(1) query time and sub-quadratic space" remain an open problem in the fully general case, even though `CC` solves the analogous problem for undirected graphs in linear space and O(1) time?
A. It's simply an engineering gap that any sufficiently motivated programmer could close with existing techniques
B. In undirected graphs, connectivity is captured by a simple equivalence relation (connected components) needing only one integer label per vertex; in digraphs, reachability is not an equivalence relation in general (only strong connectivity is), so the full reachability relation can require information proportional to the (potentially dense) transitive closure itself, not just a compact per-vertex label
C. Digraphs are always larger than undirected graphs, making any digraph algorithm automatically slower
D. The problem was actually solved by Tarjan in the 1970s and the book is simply out of date
