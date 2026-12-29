---
title: "Chapter 6.4 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 6.4 — Exercises
Unit note: [[Chapter 6.4 - Network-Flow Algorithms]]

1. **Forward vs. backward edges.** Explain, in your own words, why increasing flow on a forward edge and decreasing flow on a backward edge are both valid ways to increase a path's total flow, using the local-equilibrium condition to justify each.

2. **Why the residual network works.** Explain why a path through the residual network corresponds exactly to an augmenting path in the original network — specifically, what does a residual forward edge represent, and what does a residual backward edge represent?

3. **The mincut as a byproduct.** After `FordFulkerson` terminates (no more augmenting paths), `inCut(v)` returns whether `v` was reachable from `s` in the final residual-network search. Explain why this exact set of reachable vertices defines a mincut, referencing Proposition F's proof.

4. **Critical edges and Proposition G.** Explain, in your own words, what a "critical edge" is and why each edge can only be critical a bounded number of times (at most `V/2`) across the whole run of the shortest-augmenting-path algorithm.

5. **Integer vs. real capacities.** The integrality corollary guarantees Ford-Fulkerson finds an integer-valued maxflow when capacities are integers. Explain why each augmenting path's bottleneck amount is guaranteed to be a positive integer in that case, and why this guarantees the algorithm terminates (as opposed to the real-valued case, where the book notes pathological non-convergent sequences are possible in principle).
