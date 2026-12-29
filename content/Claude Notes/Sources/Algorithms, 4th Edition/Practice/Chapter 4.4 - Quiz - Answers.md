---
title: "Chapter 4.4 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 4.4 — Quiz — Answers
Questions: [[Chapter 4.4 - Quiz]]

## Medium
**M1.** B — Relaxing v->w tests whether distTo[v] + weight(v->w) beats the current distTo[w], updating distTo[]/edgeTo[] if so.
**M2.** B — `from()`/`to()` replace `either()`/`other()` because a directed edge's vertices are no longer interchangeable; one is fixed as source, the other as destination.
**M3.** B — An SPT is a directed tree rooted at s, containing every vertex reachable from s, where every tree path IS a genuine shortest path.
**M4.** B — Dijkstra's requires nonnegative edge weights; its correctness proof depends on this.
**M5.** B — The topological-order algorithm skips priority-queue operations entirely, giving O(E+V) instead of Dijkstra's O(E log V).

## Hard
**H1.** B — Dijkstra's proof needs "once dequeued, a vertex's distTo[] can't improve," which only holds because nonnegative weights prevent a longer-looking path from later becoming shorter; negative edges can violate exactly this.
**H2.** B — Proposition Q says any order that relaxes every edge to exhaustion is correct; this means each of the three algorithms' correctness proofs just needs to show ITS order achieves that, independent of what the other two algorithms do.
**H3.** B — A job can't start until ALL prerequisite chains finish; the longest (slowest) chain is the real bottleneck, so longest paths — not shortest — give the earliest truly achievable start time.
**H4.** B — A cycle surviving in edgeTo[] after enough relaxation passes must be negative, since Proposition Y's proof shows a non-negative cycle could not have survived that many passes without being broken by a successful relaxation.
**H5.** B — Logarithms convert rate multiplication into weight addition (matching shortest-path machinery's additive structure), and negation aligns "profitable" (rate product > 1) with "negative" (weight sum < 0).

## Very Hard
**V1.** B — Proposition W's condition is about TOTAL cycle weight being negative; a zero-weight cycle doesn't let you generate arbitrarily cheap paths by looping (each loop adds exactly 0), so shortest paths stay well-defined.
**V2.** B — A uniform additive shift scales with the NUMBER OF EDGES in a path, changing relative ordering between paths with different edge counts regardless of how large the constant is, as long as it is nonzero.
**V3.** B — Certifying existence of a negative cycle is a side effect of Bellman-Ford's normal termination check; finding the globally most negative cycle requires comparing all possible cycles, a combinatorially much harder search with no known efficient shortcut.
**V4.** B — The DAG algorithm's O(E+V) genuinely achieves linear time, but only for the restricted acyclic case; the "open problem" framing specifically concerns the fully general case (cycles, negative weights, no structural restriction), which neither Dijkstra's nor the DAG algorithm addresses.
