---
title: "Chapter 4.3 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 4.3 — First-Principles Assignments
Unit note: [[Chapter 4.3 - Minimum Spanning Trees]] · Answers: [[Chapter 4.3 - First-Principles Assignments - Answers]]

**1. The cut property.**
Restate, in one sentence with no jargon, why the cheapest edge crossing any split of the vertices must belong to the MST. Name the one assumption (about weight distinctness) the clean version of this argument depends on. Identify the ground truth about trees (what adding one edge to a tree always does) that the whole proof is built from. Rebuild the proof in your own words from that ground truth. Find the exact point in the proof where equal weights would break the "strictly lower weight" conclusion, and explain concretely why.

**2. Why Prim's and Kruskal's are "the same algorithm."**
Restate, without naming either algorithm by name, what single repeated action both algorithms are actually performing at every step. Name the assumption the greedy MST algorithm (Proposition K) depends on for its stopping condition to make sense. Identify the ground truth about connected graphs that guarantees a cut with no black edges always exists until the process is done. Rebuild, in your own words, why Prim's "grow one tree" and Kruskal's "merge a forest" are both just different bookkeeping for finding that one repeated action. Find a concrete point of divergence: describe one situation where the two algorithms would examine edges in a visibly different order, even though both land on the same final MST.

**3. Why Kruskal's needs union-find, not DFS.**
Restate why answering "would adding this edge create a cycle" incrementally, one edge at a time, is a fundamentally different kind of question than answering "which component is vertex v in," asked once on a complete, static graph. Name the assumption about how `CC` (Section 4.1) is computed that makes it unsuitable for Kruskal's incremental needs without modification. Identify the ground truth about union-find's `union()`/`connected()` operations that makes them well-suited to an incrementally-growing edge set. Rebuild, in your own words, exactly what would have to change about `CC` for it to support Kruskal's use case efficiently. Find the boundary: describe a (different) graph algorithm from earlier in the book where a static, precompute-once structure like `CC` actually IS the right tool, and explain what's different about its access pattern compared to Kruskal's.
