---
title: "Chapter 4.3 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 4.3 — Quiz — Answers
Questions: [[Chapter 4.3 - Quiz]]

## Medium
**M1.** B — A cut is a partition of the vertices into two nonempty, disjoint sets.
**M2.** B — The cut property: the minimum-weight crossing edge of any cut is guaranteed to be in the MST.
**M3.** B — Distinct weights simplify the proofs and guarantee MST uniqueness; the algorithms themselves still work correctly with equal weights, just without the uniqueness guarantee.
**M4.** B — `either()`/`other(v)` let client code walk an edge's two endpoints without caring which was stored as "v" and which as "w."
**M5.** B — Eager Prim's `IndexMinPQ` holds only the single cheapest known edge per non-tree vertex, updating it in place; lazy Prim's `MinPQ` accumulates every edge ever seen, including many that later become ineligible.

## Hard
**H1.** B — A tree already has a unique path between any two vertices; adding a direct edge between them creates a second path, and the two paths together form a cycle.
**H2.** B — A cycle is a closed loop, so it must cross any given cut an even number of times to return to its starting side; having already crossed once via e, it needs at least one more crossing edge f to close back up.
**H3.** B — Kruskal's needs a `connected()` union-find query per edge examined on top of the shared priority-queue cost, which is real per-edge overhead that lazy Prim's doesn't pay.
**H4.** B — `distTo[v]` is the weight of the cheapest known tree-connecting edge for non-tree vertex v; since it starts at infinity and only becomes finite once some tree edge reaches v, checking `distTo[w] == infinity` is logically equivalent to checking `!marked[w]`.
**H5.** B — Borůvka's algorithm adds, in one parallel stage, the cheapest edge connecting EACH current tree to a different tree, simultaneously across the whole forest — not one edge/tree at a time like Prim's or Kruskal's.

## Very Hard
**V1.** B — The claim "f has strictly higher weight than e, since e is minimal and all weights are different" is exactly the step that fails when weights can tie; f could equal e in weight, producing an equally good (not strictly worse) alternative spanning tree, which is precisely why multiple MSTs can exist with equal weights.
**V2.** B — The cut-property proof never uses the sign of the weights, only that weights are comparable and (for the clean version of the proof) distinct; "minimum crossing edge" and the swap argument both work identically whether weights are positive, negative, or zero.
**V3.** B — Chazelle's algorithm is proven to NOT be linear time — it is just so close to linear that no practical input could ever reveal the difference; this says nothing about whether a truly unconditional linear-time algorithm exists, which remains open.
**V4.** B — The open question is traditionally about worst-case DETERMINISTIC time; a randomized algorithm's "expected linear time" (or "always correct, usually fast") is a genuinely different and weaker class of guarantee, so proving one exists doesn't resolve whether a deterministic worst-case-linear algorithm also exists.
