---
title: "Chapter 9 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 9 — Exercises — Answers

Full worked answers for [[Chapter 9 - Exercises]].

### 1. Hand-trace on Start/X/Y/Finish
Initial: `costs = {X: 4, Y: 1, Finish: inf}`, `parents = {X: start, Y: start, Finish: None}`, `processed = {}`.
- **Process Y (cost 1, cheapest).** Relax Y's neighbors: X via Y = 1+1 = 2, beats 4 → `costs[X] = 2`, `parents[X] = Y`. Finish via Y = 1+10 = 11, beats inf → `costs[Finish] = 11`, `parents[Finish] = Y`. `processed = {Y}`.
- **Process X (cost 2, now cheapest).** Relax X's neighbor: Finish via X = 2+1 = 3, beats 11 → `costs[Finish] = 3`, `parents[Finish] = X`. `processed = {Y, X}`.
- **Process Finish (cost 3, no out-neighbors).** `processed = {Y, X, Finish}`. Loop ends (`find_lowest_cost_node` returns `None`).

Final: `costs = {X: 2, Y: 1, Finish: 3}`. Reconstructing the path from `parents`: Finish ← X ← Y ← Start, reversed: **Start → Y → X → Finish, total cost 3** (1+1+1) — cheaper than going directly Start→X (4) or Start→Y→Finish (11).

### 2. Dijkstra's algorithm vs. BFS on the book's own example
On the book's Start/A/B/Finish graph (Start→A=6, Start→B=2, B→A=3, A→Finish=1, B→Finish=5), **BFS** (ignoring weights, counting only hops) would report **Start→A→Finish** as shortest, because it's only 2 segments — but its actual cost is 6+1 = 7 minutes. **Dijkstra's algorithm** correctly reports **Start→B→A→Finish**, 3 segments, costing 2+3+1 = 6 minutes — one minute cheaper despite having *more* hops. The two algorithms disagree precisely because BFS's "shortest" means fewest edges, while Dijkstra's "shortest" means lowest total edge weight, and this graph's cheapest-by-weight path happens to need an extra hop to achieve that.

### 3. A graph with a harmless non-negative cycle
Example: nodes Start, M, N, Finish, with Start→M = 2, M→N = 3, N→M = 3 (forming a 2-node cycle M↔N, total cycle weight 6), and M→Finish = 10, N→Finish = 1. Dijkstra's algorithm would never choose to loop M→N→M→N...→Finish, because every trip around the M↔N cycle adds a full 6 to the running total before you even get any closer to Finish — since both edges in the cycle are non-negative, looping can only make the eventual cost to Finish *equal or worse* than taking the cycle zero or one times. The algorithm naturally finds the best one-pass route (e.g., Start→M→N→Finish = 2+3+1 = 6) without ever needing to be told "don't loop" — the greedy cheapest-node-first step simply never finds looping advantageous when every edge adds non-negative cost.

### 4. Changing LP→Poster from −$7 to −$3
Recall the book's setup: Book→Poster = $0 (direct), Book→LP = $5, and the Sarah offer makes LP→Poster negative. With the original −$7, the true cheapest route to Poster is Book→LP→Poster = $5 + (−$7) = **−$2**, which beats the "already finalized" $0 — this is why Dijkstra's algorithm gets the wrong answer in the book's own version.

With LP→Poster changed to **−$3** instead: the route via LP costs $5 + (−$3) = **$2**, which is *more* expensive than the direct $0 route, not less. So in this modified version, Poster's true cheapest cost really is $0 (the direct edge), and that's exactly the value Dijkstra's algorithm finalizes in step 1 before ever discovering the LP route. **Dijkstra's algorithm gives the correct answer here** ($0), even though a negative-weight edge is still present in the graph. This is the key boundary the chapter note's first-principles breakdown predicts: a negative edge only breaks the algorithm when it creates a path that would have been cheaper than an already-finalized node's cost — not every graph containing a negative edge produces a wrong answer, only the ones where that specific condition is triggered.

### 5. Replacing `find_lowest_cost_node` with `heapq`
1. Maintain a min-heap (a Python list managed by `heapq.heappush`/`heapq.heappop`) storing `(cost, node)` tuples instead of scanning the `costs` dict directly. Push `(0, start)` to begin.
2. On each iteration, `heapq.heappop(heap)` gives the `(cost, node)` pair with the smallest cost in O(log size) time — no full linear scan needed.
3. **The key complication**: a heap doesn't support efficiently removing or updating an arbitrary entry (you can't cheaply "re-sort" a stale cost in place). The standard fix is **lazy deletion**: instead of updating an existing heap entry when a cheaper cost is found for a neighbor, just push a *new* `(new_cost, node)` tuple onto the heap, leaving the old, now-stale entry in place.
4. When popping an entry, first check whether `node` is already in `processed` (or whether the popped `cost` is strictly greater than the current best known `costs[node]`) — if so, it's a stale duplicate, so skip it and pop again instead of processing it.
5. Otherwise, process the node normally (relax its neighbors, push any updated costs as new heap entries, mark the node processed). Because each edge can only trigger one "genuinely useful" push (the first time it produces a cheaper cost), the heap holds at most O(E) entries total, and each push/pop costs O(log V) — giving the overall O((V + E) log V) running time the book names but leaves unimplemented.

### 6. Flight booking with bonus credits larger than the leg's cost
**Dijkstra's algorithm is not safe here.** A leg whose bonus credit exceeds its ticket price has a **negative net cost** — exactly the condition the chapter identifies as breaking Dijkstra's key invariant (a "finalized" cheapest itinerary could later turn out to not be cheapest once a bonus-credit leg is discovered). The right tool named in this chapter is the **Bellman–Ford algorithm**, since it doesn't rely on permanently finalizing a node's cost the moment it's first found cheapest — it keeps re-relaxing every edge until nothing can improve further, which correctly accounts for legs that effectively pay the traveler money.
