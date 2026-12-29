---
title: "Chapter 4.3 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 4.3 — Exercises
Unit note: [[Chapter 4.3 - Minimum Spanning Trees]]

1. Prove that adding a positive constant to every edge weight, or multiplying every edge weight by a positive constant, never changes which edges form the MST.
2. Explain why a graph whose edges all have distinct weights is guaranteed to have a unique MST, using the cut property.
3. Give a counterexample showing why "start at any vertex, then always add a min-weight edge incident to the vertex most recently added" does NOT necessarily find the MST (this is subtly different from Prim's algorithm — spot the difference).
4. Trace both lazy Prim's and Kruskal's algorithms by hand on a 4-vertex graph with edges `0-1 (0.3), 1-2 (0.1), 2-3 (0.4), 0-3 (0.2), 0-2 (0.5)`. Do they produce the same MST edge set?
5. Why does Kruskal's algorithm need a union-find data structure specifically, rather than the DFS-based `CC` from Section 4.1?
6. What goes wrong (if anything) if you run either MST algorithm on a graph that is not connected? How would you detect this failure case before running the algorithm?
