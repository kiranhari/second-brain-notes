---
title: "Chapter 9 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 9 — Quiz — Answers

Answer key and explanations for [[Chapter 9 - Quiz]].

## Medium

**M1. B — Finding the lowest-total-weight path in a graph where edges have different costs.**
Directly stated: BFS finds fewest *segments*; Dijkstra's algorithm finds the path that minimizes total *weight*. A describes a weaker guarantee both algorithms share on connected graphs. C and D are unrelated to either algorithm's actual purpose.

**M2. C — A weighted graph.**
Directly defined: "A graph with weights is called a weighted graph. A graph without weights is called an unweighted graph" (B). A describes edge direction, an orthogonal property. D is not a term used in this chapter.

**M3. B — Find the cheapest node, update its out-neighbors' costs, repeat for every node, calculate the final path.**
This is the book's own explicit four-step list, repeated twice in the chapter (once early, once in the terminology recap). A, C, and D all misdescribe or fabricate steps not in the chapter.

**M4. B — Which node to back-track through to reconstruct the shortest path.**
Directly from the implementation section: the `parents` table records, for each node, the node you'd trade/travel from to achieve its current best cost — used in step 4 to walk backward from the destination. A, C, and D describe data the book doesn't store this way.

**M5. B — Every weight must be non-negative.**
Directly stated in the chapter's recap: "Dijkstra's algorithm works when all the weights are nonnegative." A, C, and D are fabricated constraints with no basis in the text.

## Hard

**H1. B — Because the 3-segment path has a lower total weight (6 minutes) than the 2-segment path (7 minutes), and Dijkstra's algorithm optimizes for total weight, not hop count.**
Start→A→Finish costs 6+1=7; Start→B→A→Finish costs 2+3+1=6. Dijkstra's algorithm correctly finds the cheaper total, even with an extra hop — this is the chapter's central illustration of "shortest ≠ fewest segments" in a weighted graph. A and D are fabricated absolute rules; C is false, both paths genuinely exist in the book's graph.

**H2. B.**
This is the key invariant's actual mechanism: any node Y still unprocessed has cost(Y) ≥ cost(X) (X being the just-confirmed cheapest), and any already-processed node was finalized at a cost ≤ cost(X) earlier. Routing through either and adding one more non-negative edge weight can only produce a total ≥ cost(X), never less — which is exactly why X's cost can never improve later. A dismisses a provable mathematical fact as arbitrary. C is false — graphs routinely have multiple paths between two nodes; that's the entire reason the algorithm needs to compare costs. D is a fabricated, irrelevant claim about Python internals.

**H3. A — Being processed first and being cheapest doesn't guarantee a node ends up on the eventual shortest path to every other node — it only guarantees its own cost is already optimal.**
Poster's $0 cost is genuinely optimal (nothing can reach Poster for less) — but that doesn't mean every *other* node's shortest path must route through Poster. LP → Drums → Piano turns out cheaper overall ($35) than any route through Poster ($30+ via Guitar, or more via Drums). B is false — this is a deliberate, correct teaching example, not an error. C and D are fabricated.

**H4. B.**
This is the precise mechanism walked through in the chapter note: Poster is processed and finalized at $0 in step 1 (before the negative edge from LP is even discovered), and because Dijkstra's algorithm's core loop never revisits `processed` nodes, the subsequently-discovered cheaper −$2 route is permanently ignored. A, C, and D are fabricated failure modes — the algorithm runs to completion without crashing; it just silently produces a wrong final answer.

**H5. B — O(V²), because finding the cheapest unprocessed node requires a full O(V) scan, repeated once per processed node.**
Directly stated as the book's own analysis: the naive `find_lowest_cost_node` scans every node in `costs` on each call, and this call happens once per node processed, giving O(V²) overall — which the book contrasts with the O((V+E) log V) heap-based alternative it names but doesn't implement. A, C, and D misstate the book's own stated complexity.

## Very Hard

**V1. B.**
Because every edge in the cycle has weight +4 (non-negative), each additional trip around it only adds +4 (or a multiple thereof) to the running cost — it can never make a path cheaper. Dijkstra's greedy "always pick the currently cheapest option" logic therefore never has a reason to select a path that loops the cycle, without needing any explicit rule forbidding it. A and D are fabricated absolute behaviors; C is a non-sequitur — directedness doesn't change whether a cycle is cost-positive.

**V2. A.**
Cycles made entirely of non-negative edges can never produce a shorter path by being looped (as shown in V1's reasoning), so they pose no correctness threat to Dijkstra's algorithm — only a *negative*-weight cycle (where looping could make a path arbitrarily cheap, and where "shortest path" becomes ill-defined) is the real danger the "no cycles" shorthand is protecting against. B is false — the book's own terminology section explicitly discusses a graph with a (non-negative) cycle and shows Dijkstra-style reasoning handling it correctly. C and D are fabricated.

**V3. B.**
This is the documented community finding (Wikipedia's "Negative edge issues" section): extending Dijkstra's algorithm to tolerate negative edges by allowing re-relaxation can degrade to Θ(2^V) worst-case running time on certain constructed graphs — dramatically worse than Bellman–Ford's guaranteed polynomial O(VE). A and C overstate the benefit with no real-world grounding; D is false — such an extension is implementable, just asymptotically dangerous.

**V4. B.**
This is exactly A* search: it adds a heuristic estimate of remaining distance to the priority calculation (f = g + h), letting it explore toward the goal rather than uniformly in all directions, while still guaranteeing the optimal path if the heuristic never overestimates (is "admissible") — the chapter's real-world implementation guide names this as the natural next step beyond plain Dijkstra for a single source/single target query. A and C are unrelated or nonsensical in this context; D ignores that the heuristic is precisely the kind of extra information A* is designed to exploit.

**V5. B.**
Without the `not in processed` check, the scan could repeatedly return a node that's already been finalized (if its cost happens to still be the smallest value remaining in the `costs` dict), causing the algorithm to redo work on it indefinitely or fail to make progress onto genuinely unprocessed nodes — breaking the "process each node exactly once" structure the whole algorithm depends on. A understates the bug's severity; C and D are fabricated, unrelated failure modes.
