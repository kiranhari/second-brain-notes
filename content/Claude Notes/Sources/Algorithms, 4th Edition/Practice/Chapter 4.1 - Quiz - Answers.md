---
title: "Chapter 4.1 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 4.1 — Quiz — Answers
Questions: [[Chapter 4.1 - Quiz]]

## Medium
**M1. B.** The book is explicit: "Typical applications process huge sparse graphs, so we use the adjacency-lists representation throughout" — it gives O(V+E) space and O(1)/O(degree) operation costs, versus an adjacency matrix's prohibitive O(V²) space for huge sparse graphs (A), a flat edge list's O(E) `adj()` cost (C), or adjacency sets' added complexity and log V penalty for operations the book's clients don't need (D).

**M2. B.** `addEdge(v,w)` adds `w` to `v`'s list AND `v` to `w`'s list — every edge is stored from both endpoints' perspectives, which is also why DFS/BFS traversals examine each edge twice.

**M3. B.** DFS's "always go deeper into the most recently discovered vertex" behavior is exactly what a stack provides (and recursion provides this implicitly via the call stack); BFS's "explore in discovery order" behavior is exactly what a FIFO queue provides. (A) has this backwards; (C) and (D) are fabricated.

**M4. C.** `id(v)` is the connected-component number assigned during `CC`'s construction, in the range `[0, count()-1]` — used for indexing component-specific arrays, per the book's own test client example. (A) confuses it with degree; (B) confuses it with a vertex index (already given); (D) is unrelated to what `id()` does.

**M5. B.** The constructor must know `V` (the number of distinct vertex names) before it can even construct the underlying `Graph`, so pass one builds the name→index table, and pass two actually adds edges using those now-known indices. (A), (C), (D) are all fabricated reasons not stated anywhere in the source.

## Hard
**H1. B.** Because every edge is walked from both endpoints (per M2), a naive check would find the *same* edge's other endpoint already marked on its second traversal and incorrectly flag a cycle — on every single edge of even a plain tree. This is exactly why `Cycle` must track and exclude the parent vertex. (A) is wrong — this is precisely the bug the parent-tracking avoids. (C)/(D) describe unrelated failure modes.

**H2. B.** "Online" means the algorithm correctly answers queries as the input is still arriving (new edges added incrementally) — union-find does this in near-constant time per operation. DFS-based `CC` needs to see the whole graph before building `id[]`, so it cannot correctly answer a connectivity query mid-construction. (A) is a nonsensical literal reading of "online." (C) conflates "fast in practice" with "online," which the book explicitly treats as separate properties. (D) states a true fact about DFS's advantage over union-find but doesn't explain why union-find specifically is "online."

**H3. B.** The Kevin Bacon number is explicitly defined by the book as the length of the *shortest* connecting chain of movies — and Proposition B is precisely the guarantee that BFS (not DFS) finds shortest paths in an unweighted graph. DFS would find *some* valid chain but with no guarantee it's the shortest, which is why the book explicitly uses `BreadthFirstPaths`, not `DepthFirstPaths`, for `DegreesOfSeparation`. (A), (C), (D) are fabricated justifications.

**H4. B.** Proposition C states this directly: "DFS uses preprocessing time and space proportional to V+E" — every adjacency-list entry (2E total, since each edge appears twice per M2) is examined exactly once across all the DFS calls triggered by the constructor's vertex loop, plus O(V) for that loop itself and the instance-variable initialization. (A) ignores edge-examination cost entirely. (C) and (D) invent costs not present in this algorithm.

**H5. B.** The book states the graph "is defined independently of the drawing" — two different-looking layouts of the same vertex/edge set are the same graph, so any correct algorithm's output (connectivity, shortest paths, cycles, etc.) must be a function of the abstract vertex/edge structure alone, never of incidental drawing choices like vertex position. (A), (C), (D) all incorrectly assume drawing/layout affects the actual graph structure or algorithm output, which it does not.

## Very Hard
**V1. B.** Plain recursive DFS allocates one stack frame per recursive call; on a path graph of a million vertices, the recursion depth equals the path length (a million), which is a realistic and commonly-hit `StackOverflowError` scenario for naive recursive DFS on deep/path-like graphs — a well-known gotcha when porting textbook DFS to production-scale graphs (flagged in this unit's "community perspective" section). (A) is the common false assumption; (C) and (D) describe failure modes that don't actually occur (DFS does terminate correctly on any finite graph in principle — the real-world risk is specifically stack exhaustion, not incorrectness or non-termination).

**V2. B.** `marked[]` is never set for any vertex in component B during a DFS/BFS rooted at a source in component A, since no edge connects the two components — so `hasPathTo(t)` (which just returns `marked[t]`) correctly returns `false`, and `pathTo(t)`'s guard clause returns `null` rather than attempting to build a nonexistent path. (A), (C), (D) describe behaviors `DepthFirstPaths`'s actual code (shown in the note) does not produce — the `hasPathTo` guard specifically prevents the null-path-construction issue from ever manifesting as an exception or garbage output.

**V3. B.** Each "movie-hop" in the Kevin Bacon game crosses two graph edges (performer→movie, then movie→performer), since the underlying graph is bipartite and alternates strictly between movie and performer vertices. A Bacon number of 3 (three movies on the chain) therefore corresponds to a 6-edge shortest path: performer→movie→performer→movie→performer→movie→performer. (A) confuses movie-count with edge-count directly; (C) and (D) are arithmetically wrong given the strict alternation.

**V4. B.** `TwoColor`'s efficient DFS-based check works specifically *because* 2-colorability has a clean characterization (no odd cycles) checkable in one linear-time pass. For k ≥ 3 colors, the general graph k-coloring decision problem is NP-complete — no known algorithm solves it in polynomial time for all graphs, so there is no analogous "just extend `TwoColor`'s DFS trick" efficient generalization; this is a fundamental complexity-theoretic barrier, not a missing implementation detail. (A) proposes exactly the naive (and incorrect/inefficient) extension that doesn't actually work for 3-coloring. (C) and (D) are false statements about coloring and DFS in general.
