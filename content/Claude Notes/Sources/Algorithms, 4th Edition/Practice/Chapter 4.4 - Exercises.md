---
title: "Chapter 4.4 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 4.4 — Exercises
Unit note: [[Chapter 4.4 - Shortest Paths]]

1. True or false: adding a constant to every edge weight does not change the solution to the single-source shortest-paths problem. Justify your answer.
2. Why does Dijkstra's algorithm fail on a digraph with negative edge weights? Give a small concrete example where it produces a wrong answer.
3. What happens to Bellman-Ford's queue if a negative cycle is reachable from the source? How does the implementation avoid looping forever?
4. Explain, in your own words, why the topological-sort-based shortest-paths algorithm for DAGs tolerates negative weights while Dijkstra's algorithm does not.
5. Describe the critical path method's reduction of job scheduling to a longest-paths problem, and explain why the longest (not shortest) path is the relevant quantity.
6. Why is detecting the single BEST arbitrage opportunity (the most negative cycle) harder than just detecting THAT an arbitrage opportunity exists?
