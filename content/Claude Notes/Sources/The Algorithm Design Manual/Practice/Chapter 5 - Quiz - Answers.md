---
title: "Chapter 5 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 5 — Quiz — Answers
Unit note: [[Chapter 5 - Graph Traversal]] · Quiz: [[Chapter 5 - Quiz]]

## Medium
**M1.** B — adjacency lists use `O(n+m)` space instead of `O(n²)`, and traverse in `Θ(m+n)` instead of `Θ(n²)`; the chapter's own comparison table names this as the "better for most problems" winner.

**M2.** B — the container: a FIFO queue for BFS, a LIFO stack (or equivalently, recursion) for DFS. Everything else in the traversal skeleton is identical.

## Hard
**H1.** B — every vertex reachable from `v` is fully expanded before the DFS call from `v` returns, so by the time you'd try to reach a "cousin" vertex, it has either already been found as a descendant (making the edge a back edge) or hasn't been touched at all (making it a tree edge) — a true unrelated cross edge is structurally impossible in an undirected graph.

**H2.** B — `reachable_ancestor[v] == v` means no back edge from `v`'s subtree escapes past `v` itself; the single tree edge `(parent[v], v)` is therefore a bridge, `parent[v]` is forced to be an articulation vertex, and `v` is too, unless `v` happens to be a DFS-tree leaf (deleting a leaf severs nothing).

## Very Hard
**V1.** B — a cross edge into an already-closed (fully assigned) component leads nowhere useful, since that component has already been "popped off" and cannot route back toward `x`'s own still-open ancestors; a back edge to a discovered-but-unprocessed ancestor, by contrast, is still part of the live, unresolved search and can always extend how far back `x`'s subtree can reach. Restricting cross-edge updates to `scc[y]==-1` therefore isn't an optimization — using an already-assigned cross edge's `low` value could incorrectly merge separate components.

**V2.** B — both chapters share the same underlying discipline: don't trust that something "looks fine" just because it worked on your current test case or today's scale — actively check a heuristic against an adversarial instance (Chapter 1's counter-examples) or check whether your data structure's *asymptotic* behavior, not just its performance at today's sizes, will hold up as your actual problem scales (Chapter 5's two war stories).
