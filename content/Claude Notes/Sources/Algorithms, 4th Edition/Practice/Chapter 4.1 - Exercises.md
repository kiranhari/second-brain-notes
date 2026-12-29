---
title: "Chapter 4.1 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 4.1 — Exercises
Unit note: [[Chapter 4.1 - Undirected Graphs]]

1. What is the maximum number of edges in a simple graph (no parallel edges) with V vertices? What is the minimum number of edges in a graph with V vertices, none of which are isolated?
2. Add a method `hasEdge(int v, int w)` to `Graph` that returns `true` if an edge `v-w` exists. What is its running time, and why can't it be faster without changing the representation?
3. Implement the `Search` API (page 528 of the book) using union-find instead of DFS, as the book describes but leaves as an exercise.
4. Trace `CC`'s construction on the book's `tinyG.txt` graph (adjacency lists on page 544 of the book) and state the final `id[]` array and `count()`.
5. Explain why `Cycle`'s `dfs(G, v, u)` must track the parent `u` and ignore the edge back to it, rather than just checking "is any neighbor already marked."
6. Prove (informally) that a graph is two-colorable if and only if it contains no odd-length cycle, and relate this to why `TwoColor`'s DFS-based check works.
