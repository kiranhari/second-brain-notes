---
tags: [practice, exercises, cmu-adb, lecture10]
---

# Lecture 10 — Exercises

Related note: [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]]

1. You're given a 4-table cyclic join: `A(x,y) ⋈ B(y,z) ⋈ C(z,w) ⋈ D(w,x)`. Explain, in your own words, why every possible binary join ordering (pick any sequence of pairwise joins that eventually covers all four tables) risks producing an intermediate result larger than the final output, and why a worst-case optimal join avoids committing to that risk.

2. Trace through building a trie for a single table `R(a, b, c)` containing the tuples `(1, 5, 9)`, `(1, 5, 10)`, `(1, 7, 9)`, `(2, 5, 9)`, assuming the global attribute order is `a, b, c`. Draw (or describe in words) the resulting trie structure, being explicit about where de-duplication happens and where it doesn't.

3. Suppose Umbra's hash trie encounters a 64-bit hash collision between two different attribute values during a trie traversal. Walk through, step by step, what the algorithm must do to avoid returning an incorrect match, and explain why this doesn't undermine the performance benefit of comparing hashes instead of raw values.

4. The lecture states that TPC-H-style benchmarks show multi-way/WCOJ joins losing to binary joins, "even when it's not [pre-]filtered." Design a thought experiment: describe a hypothetical query and dataset where you'd expect a binary join to win, and a different hypothetical query/dataset where you'd expect a WCOJ to win, explaining what structural property of each query drives the difference.

5. The lecture's factorization idea (§12) stores a tuple once plus a count instead of materializing every duplicate. Explain what would go wrong if a query engine's `SUM(col)` aggregate operator were factorization-*unaware* and simply ignored the counter column when a factorized intermediate reached it. Give a concrete numeric example.

6. (Synthesis) Compare the "singleton" trie optimization (§9) and the "lazy expansion" optimization (§10). Both avoid doing unnecessary work in a trie, but at different points in the trie's lifecycle. Explain the distinction: what specific kind of waste does each one prevent, and could a trie implementation have one without the other?
