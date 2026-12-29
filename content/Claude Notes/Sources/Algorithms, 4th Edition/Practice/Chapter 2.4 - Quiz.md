---
title: "Chapter 2.4 — Quiz"
tags: [book-notes, algorithms, practice, quiz]
---

# Chapter 2.4 — Quiz

## Medium
1. In the array representation of a binary heap (1-indexed), what is the index of the parent of the node at index `k`?
2. What does `swim(k)` do, and when is it called?
3. What does `sink(k)` do, and when is it called?
4. Name the two elementary priority-queue implementations discussed, and state which operation is O(N) for each.
5. What problem does the `TopM` client solve, and which heap variant (min or max) does it use?

## Hard
6. State Proposition Q precisely: what are the worst-case compare bounds for `insert()` and `delMax()` on a heap of size N?
7. Explain why bottom-up heap construction (Proposition R, < 2N compares) is asymptotically cheaper than inserting N items one at a time (which costs O(N log N)).
8. What are the two phases of heapsort, and what does each one do to the array?
9. What is an index priority queue, and what new capability does it provide beyond a plain priority queue?
10. Why is heapsort described as "optimal in both time and space," and what is the one practical drawback that keeps it from being the default choice in most libraries?

## Very Hard
11. Derive, at a high level, why a complete binary tree of N nodes has height `⌊lg N⌋` (Proposition P), and explain how this fact alone is sufficient to prove `swim()`/`sink()` run in O(log N) time.
12. Explain Floyd's "sink to the bottom, then swim" optimization for heapsort's sortdown phase: what does it skip, and why does skipping it save compares?
13. Walk through why `java.util.PriorityQueue` is an unsuitable building block for the `IndexMinPQ` pattern used in Dijkstra's algorithm, and what capability it's specifically missing.
14. Three sorts have now been covered that are all "asymptotically optimal" in compare count (mergesort, quicksort with entropy-optimal 3-way partitioning, heapsort), yet production systems still largely favor a tuned quicksort or mergesort over heapsort. Explain the specific reason, grounded in the physical cost model vs. the abstract compare-based model.
