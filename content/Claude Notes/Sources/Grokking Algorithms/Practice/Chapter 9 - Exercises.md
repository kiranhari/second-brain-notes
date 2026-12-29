---
title: "Chapter 9 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 9 — Exercises

Applied practice questions for [[Chapter 9 - Dijkstra's Algorithm]]. No answers here — see [[Chapter 9 - Exercises - Answers]].

1. Trace Dijkstra's algorithm by hand on a graph with nodes Start, X, Y, Finish, where Start→X costs 4, Start→Y costs 1, Y→X costs 1, X→Finish costs 1, Y→Finish costs 10. Write out the `costs` and `parents` tables after each node is processed, and state the final shortest path and its total cost.

2. A colleague claims that because Dijkstra's algorithm "always picks the cheapest node first," it's just breadth-first search with extra steps. Explain, using the book's Start/A/B/Finish example, exactly one scenario where Dijkstra's algorithm and BFS would report different paths as "shortest," and why.

3. Design a graph (in plain English — nodes and edge weights only, no code) with at least one non-negative-weight cycle, and explain in your own words why Dijkstra's algorithm would never choose to loop that cycle, even though looping it is technically a valid path.

4. Modify the book's negative-weight trading counter-example by changing the LP→Poster edge from −$7 to −$3 instead. Recompute whether Dijkstra's algorithm still produces a wrong answer, and if so, what the correct vs. computed costs for Poster would be.

5. The book's `find_lowest_cost_node` function scans every node in `costs` on every call. Describe, step by step, how you would replace it with Python's `heapq` module to get the O((V+E) log V) running time the book mentions but doesn't implement — focus on what changes about how "already processed" nodes are handled, since a heap doesn't support efficient arbitrary removal.

6. You're building a flight-booking tool where each flight leg has a dollar cost, but airlines occasionally offer a "bonus credit" that's larger than the leg's own cost, making that leg's *net* cost negative. Decide whether Dijkstra's algorithm is safe to use here, and if not, name the algorithm from this chapter you'd reach for instead and why.
