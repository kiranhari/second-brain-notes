---
title: "Chapter 4.2 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 4.2 — Exercises
Unit note: [[Chapter 4.2 - Directed Graphs]]

1. What is the maximum number of edges in a digraph with V vertices and no parallel edges? What is the minimum number of edges with no isolated vertices?
2. Define `indegree`, `outdegree`, `source`, and `sink`. Can a sink be reachable from any other vertex? Can a source reach any other vertex, necessarily?
3. Trace `DirectedCycle` on a 4-vertex digraph with edges `0->1, 1->2, 2->3, 3->1`. Does it find a cycle, and which vertices does it report?
4. Prove that reverse postorder of a graph's reverse is NOT generally the same as the postorder of the graph itself (find a small counterexample).
5. What happens if you run Kosaraju's algorithm on a DAG? What will `count()` return?
6. Explain, using the mark-and-sweep garbage collection application, why `DirectedDFS`'s *multiple*-source constructor (not just single-source) is essential for this use case.
