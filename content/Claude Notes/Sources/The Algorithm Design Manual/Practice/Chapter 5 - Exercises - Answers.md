---
title: "Chapter 5 — Exercises — Answers"
tags: [book-notes, algorithm-design-manual, exercises, answers]
---

# Chapter 5 — Exercises — Answers
Unit note: [[Chapter 5 - Graph Traversal]] · Exercises: [[Chapter 5 - Exercises]]

**1. Classify the flavor.**
A reasonable classification: **directed** (a DM from A to B doesn't imply B DMed A back, though it often happens in practice); **unweighted** in the simplest model, though you could weight edges by message count or recency; **simple**, assuming no self-DMs and you collapse repeated DMs between the same pair into one edge (or **non-simple**/multiedge if you want to preserve every individual message); almost certainly **sparse** (most workspace members DM only a small fraction of their colleagues, the same reason the Friendship Graph is sparse); **implicit**, in the sense that the full DM graph isn't something any one person can see, only Slack's backend can reconstruct it; **labeled** (each vertex is a specific named person, and that identity matters for the analysis).

**2. Trace BFS by hand.**
`BFS(G,1)` with adjacency `1:[2,3], 2:[1,4], 3:[1,4], 4:[2,3,5], 5:[4,6], 6:[5]`:
Queue progression: dequeue 1 → discover 2 (parent 1), discover 3 (parent 1); dequeue 2 → discover 4 (parent 2); dequeue 3 → 4 already discovered, nothing new; dequeue 4 → discover 5 (parent 4); dequeue 5 → discover 6 (parent 5); dequeue 6 → done.
`parent[] = {1:none, 2:1, 3:1, 4:2, 5:4, 6:5}`. Shortest path 1→6 (reconstructed backward via `find_path`): **1, 2, 4, 5, 6** (4 edges) — note vertex 3 is a dead end at distance 1 that never leads anywhere closer to 6.

**3. Trace DFS and classify edges.**
Same graph, `DFS(G,1)`, ties broken numerically: 1→2 (tree), 2→4 (tree, since 2's neighbor 1 is its own parent — skipped), 4→3 (tree; 4's neighbor 2 is its parent — skipped), 3's neighbors are 1 (discovered, not its parent 4 → **back edge (3,1)**) and 4 (its parent — skipped). Backing out of 3, back to 4 → next neighbor 5 (tree edge 4→5), 5→6 (tree edge), 6's only neighbor 5 is its parent — skipped. Final neighbor of 1, vertex 3, is already processed by the time 1 revisits it — no new edge to report (it was already classified as the back edge above, from the other direction).
**Tree edges**: (1,2), (2,4), (4,3), (4,5), (5,6). **Back edge**: (3,1).

**4. Two-color it.**
Start `A = WHITE`. Edge A-B colors `B = BLACK`. Edge B-C colors `C = WHITE` (opposite of B). Edge C-D colors `D = BLACK`. Edge D-A: D is BLACK, A is WHITE — no conflict (consistent). Edge A-C: **A is WHITE, C is WHITE — conflict.** The graph is **not bipartite**; the conflicting edge is **A-C**, which closes the odd 3-cycle A-B-C (A-B, B-C, A-C) hiding inside the outer 4-cycle.

**5. Find the articulation vertices.**
The graph is two triangles, `{1,2,3}` and `{4,5,6}`, joined by the single bridge edge `3-4`. Deleting vertex 1 or 2 leaves the rest connected (the other two triangle edges plus the bridge still link everything). Deleting vertex 3 disconnects `{1,2}` from `{4,5,6}` (no other path crosses the gap) — **3 is an articulation vertex**. Symmetrically, deleting vertex 4 disconnects `{1,2,3}` from `{5,6}` — **4 is an articulation vertex**. Deleting 5 or 6 leaves everything else connected. Via Section 5.9.2's logic: edge `3-4` is a bridge (no back edge spans it, since the two triangles share no other connection), so both its endpoints are cut-nodes unless they're leaves — neither is. **Articulation vertices: {3, 4}.**

**6. Topologically sort it.**
Edges: `undershorts→pants, pants→jacket, pants→shoes, socks→shoes, shirt→jacket`. One valid order: **undershorts, socks, pants, shirt, shoes, jacket** (every edge points left-to-right: undershorts(1) before pants(3); pants(3) before shoes(5) and jacket(6); socks(2) before shoes(5); shirt(4) before jacket(6)). `undershorts` must precede `jacket` because there is a **directed path** `undershorts → pants → jacket`: by Section 5.10.1's edge-by-edge argument, DFS finishes (and pushes) `pants` only after finishing everything reachable from it including `jacket`'s subtree if explored from there, and `undershorts` only after finishing `pants` — so in the finish-order-reversed topological sort, `undershorts` is forced to land strictly before `pants`, which is forced strictly before `jacket`, by transitivity of "finishes later must have been pushed earlier."
