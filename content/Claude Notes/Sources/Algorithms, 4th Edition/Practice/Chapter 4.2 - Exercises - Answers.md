---
title: "Chapter 4.2 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 4.2 — Exercises — Answers
Questions: [[Chapter 4.2 - Exercises]]

1. **Max/min edges.** Max: `V(V-1)` (every ordered pair of distinct vertices can have one directed edge, both directions allowed, no parallel edges). Min with no isolated vertices: `⌈V/2⌉` (pair vertices into single directed edges; each vertex needs at least one incident edge, in or out).

2. **Degree terms.** Indegree = edges pointing *to* a vertex; outdegree = edges pointing *from* it. A **sink** (outdegree 0) can certainly be reachable from other vertices (that's exactly what makes it a sink — things reach it, but it can't reach anything further). A **source** (indegree 0) is not necessarily able to reach *every* other vertex — it has no edges pointing to it, but its own outdegree could still be 0 too (an isolated vertex is both a source and a sink), or it might only reach a small subset of vertices depending on the digraph's structure.

3. **`DirectedCycle` trace.** `dfs(0)` finds no cycle (0 has no outgoing edges in this example, or if 0 isn't in this 4-vertex set, start from 1): `dfs(1)` → marks 1, onStack={1} → `dfs(2)` → marks 2, onStack={1,2} → `dfs(3)` → marks 3, onStack={1,2,3} → edge `3->1`: 1 is marked AND onStack → **cycle found**. Recovering via `edgeTo[]`: walk back from `v=3` to `w=1` pushing each vertex, giving the cycle `1, 2, 3, 1` (vertices 1→2→3→1).

4. **Reverse postorder of reverse ≠ postorder of original, in general.** Consider a simple 3-vertex path `0->1->2`. Postorder of the original (processing 0 first): `dfs(0)` calls `dfs(1)` calls `dfs(2)`; 2 finishes first, then 1, then 0 → postorder = `[2, 1, 0]`. Now the reverse graph has edges `2->1->0`: `dfs(2)` calls `dfs(1)` calls `dfs(0)`; postorder of the reverse (which is what "reverse postorder of the reverse" inverts) finishes in order `[0, 1, 2]`, so reverse postorder of the reverse = `[2, 1, 0]`. In this simple case they happen to coincide — but the book's Exercise 4.2.17 asks this specifically as a true/false question, and the general answer is **false**: for graphs with branching structure (a vertex with multiple children visited in different orders by the two different starting points), the specific traversal order followed when multiple unmarked choices exist at a branch point can differ between the forward and reverse DFS, producing different relative orderings among siblings even though both remain valid in the sense of respecting the edges each DFS actually followed. The key point for Kosaraju's correctness is not that these two orderings are literally identical, but that the topological-sort-like edge-direction property holds in each graph for its own DFS.

5. **Kosaraju's on a DAG.** Since no two distinct vertices in a DAG are strongly connected (no cycles means no mutual reachability except from a vertex to itself), each top-level call to the recursive `dfs()` reaches exactly one vertex — so `count()` returns exactly `V` (every vertex is its own strong component), matching the book's own stated fact: "a DAG has V strong components."

6. **Why multi-source `DirectedDFS` matters for garbage collection.** A running program typically has *multiple* simultaneously "directly accessible" roots at any moment (several stack frames' local variables, multiple static fields, etc.), not just one. Using only a single-source constructor would require running a separate `DirectedDFS` per root and merging the marked sets by hand; the multi-source constructor does this correctly and efficiently in one pass, matching exactly how real garbage collectors treat "the root set" as a single collective starting point for the reachability sweep.
