---
title: "Chapter 6 — Exercises — Answers"
tags: [book-notes, algorithm-design-manual, exercises, answers]
---

# Chapter 6 — Exercises — Answers
Unit note: [[Chapter 6 - Weighted Graph Algorithms]] · Exercises: [[Chapter 6 - Exercises]]

**1. Trace Prim's and Kruskal's by hand.**
Graph: `1-2(7), 1-3(5), 2-3(8), 2-4(7), 2-5(5), 3-5(6), 4-5(9), 4-6(4), 5-6(2)`.
**Prim's from vertex 1**: tree={1}. Cheapest fringe edge: `1-3(5)` → add 3. Fringe now includes `2-3(8)` wait, cheaper is `1-2(7)`? Fringe from {1,3}: `1-2(7)`, `3-2(8)`, `3-5(6)` → cheapest is `3-5(6)` → add 5. Fringe from {1,3,5}: `1-2(7)`, `2-5(5)`, `5-6(2)`, `5-4(9)` → cheapest is `5-6(2)` → add 6. Fringe from {1,3,5,6}: `1-2(7)`, `2-5(5)`, `6-4(4)` → cheapest is `6-4(4)` → add 4. Fringe from {1,3,5,6,4}: `1-2(7)`, `2-5(5)` → cheapest is `2-5(5)` → add 2. **Prim's edges**: `1-3(5), 3-5(6), 5-6(2), 6-4(4), 2-5(5)`, **total = 22**.
**Kruskal's** (sorted by weight): `5-6(2), 6-4(4), 1-3(5), 2-5(5), 3-5(6), 1-2(7), 2-4(7), 3-2(8), 4-5(9)`. Add `5-6` (different components, add); `6-4` (add); `1-3` (add); `2-5` (add); `3-5` — 3's component is now `{1,3}`, 5's component is `{2,4,5,6}` — different, **add**; now all 6 vertices are in one component (5 edges placed), stop. **Kruskal's edges**: `5-6(2), 6-4(4), 1-3(5), 2-5(5), 3-5(6)`, **total = 22**. Both reach the same total weight (22), as the book's correctness proofs guarantee, even though the edge-insertion order differs.

**2. Union-find by hand.**
Starting singletons `{1},{2},{3},{4},{5},{6}`, applying Kruskal's union order from Q1:
- `union(5,6)`: sizes equal (1,1) → `p[6]=5`, `size[5]=2`. Tree: 5 is root of {5,6}.
- `union(6,4)`: `find(6)=5` (size 2), `find(4)=4` (size 1) → smaller attaches to bigger: `p[4]=5`, `size[5]=3`. Tree: 5 is root of {4,5,6}.
- `union(1,3)`: sizes equal (1,1) → `p[3]=1`, `size[1]=2`. Tree: 1 is root of {1,3}.
- `union(2,5)`: `find(2)=2` (size 1), `find(5)=5` (size 3) → smaller attaches to bigger: `p[2]=5`, `size[5]=4`. Tree: 5 is root of {2,4,5,6}.
- `union(3,5)`: `find(3)=1` (size 2), `find(5)=5` (size 4) → smaller attaches to bigger: `p[1]=5`, `size[5]=6`. Final: 5 is root of everything; `p[1]=5, p[2]=5, p[3]=1, p[4]=5, p[6]=5, p[5]=5`. Every tree stays height ≤2, consistent with the "attach smaller under bigger" bound.

**3. Trace Dijkstra's by hand.**
Same graph, from vertex 1. `distance = {1:0, rest:∞}`. Add 1 (dist 0): relax `1-2→7`, `1-3→5`. Add 3 (dist 5, cheapest fringe): relax `3-2`: `5+8=13 > 7`, no change; `3-5`: `5+6=11 < ∞` → `distance[5]=11`. Add 2 (dist 7): relax `2-4`: `7+7=14` → `distance[4]=14`; `2-5`: `7+5=12 > 11`, no change. Add 5 (dist 11): relax `5-6`: `11+2=13` → `distance[6]=13`; `5-4`: `11+9=20 > 14`, no change. Add 6 (dist 13): relax `6-4`: `13+4=17 > 14`, no change. Add 4 (dist 14). Final `distance = {1:0, 2:7, 3:5, 4:14, 5:11, 6:13}`. Shortest path 1→6, following `parent[]` backward: **1, 3, 5, 6** (cost 5+6+2=13) — matching `Examples/dijkstra_shortest_path.py`'s verified output exactly.

**4. Break Dijkstra's with a negative edge.**
Graph: `A→B` weight 5, `A→C` weight 2, `C→B` weight -4 (directed). Dijkstra's from A: visits A (dist 0), relaxes `A→B→5`, `A→C→2`. Next cheapest unvisited is C (dist 2) — Dijkstra's marks C **finished** here and never revisits it. Relaxing `C→B`: `2+(-4)=-2 < 5` → `distance[B]` updates to `-2`. In this small example Dijkstra's actually recovers because B hadn't been finished yet — so construct the sharper counterexample: `A→B` weight 1, `B→C` weight 1, `A→C` weight 5, `C→D` weight -10, with Dijkstra's processing order A(0), B(1), C(2, now finished since it's cheapest remaining) before ever considering that a path through a not-yet-discovered negative edge could help — the real failure mode is that **once a vertex is marked `intree`/finished, Dijkstra's never revisits it**, so any negative edge discovered later that would have improved an already-finished vertex's distance is simply ignored, silently returning a distance that's too high (or, as in the first graph, can produce internally inconsistent results depending on finish order) rather than flagging an error. The book's own one-line fix for understanding this: Dijkstra's greedy assumption ("the cheapest unfinished vertex's distance is already final") is only valid when no later edge can ever decrease it below an already-finished vertex's label — negative edges violate exactly that.

**5. Model a matching problem.**
Example: assigning conference reviewers to papers. `L` = reviewers, `R` = papers. Source `s` connects to every reviewer in `L` with capacity equal to that reviewer's maximum paper load (e.g. 3), not necessarily 1 — a direct generalization of Section 6.5.1's unit-capacity bipartite matching to "capacitated" matching. Every paper in `R` connects to sink `t` with capacity equal to how many reviewers that paper needs (e.g. 2). An edge `(reviewer, paper)` exists with capacity 1 wherever that reviewer is qualified/non-conflicted for that paper. Maximum flow from `s` to `t` gives the largest valid reviewer-paper assignment respecting everyone's load and every paper's coverage requirement — the same max-flow machinery as Section 6.5.2, just with non-unit source/sink capacities instead of the book's simplest 1-1 marriage case.

**6. Apply "Design Graphs, Not Algorithms."**
Example: scheduling a set of house-painting jobs across a small crew, where some jobs must finish before others can start (e.g. "prime before paint") and each job has a different estimated duration. This reduces to **shortest/longest path on a DAG**: one vertex per job, a directed edge `(a,b)` whenever `a` must finish before `b` starts, weighted by job duration. The earliest possible finish time for the whole project is the **longest** path through this DAG (the "critical path") — a direct variant of Section 6.3's shortest-path machinery (the book notes in 6.1.4 that negating weights adapts MST to "maximum," and the same negation trick adapts a DAG shortest-path algorithm to find the longest path, since DAGs have no cycles to create the usual negative-cycle problem).
