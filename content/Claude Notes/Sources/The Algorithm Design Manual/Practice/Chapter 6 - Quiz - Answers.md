---
title: "Chapter 6 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 6 — Quiz — Answers
Questions: [[Chapter 6 - Quiz]]

## Medium

**M1. B.** The book shows the two C implementations side by side and marks the literal three changed lines: Prim's compares `distance[w] > weight`; Dijkstra's compares `distance[w] > (distance[v]+weight)`, rating a fringe vertex by cumulative path cost from the start rather than just the next edge's weight. (A) is false — both use the same adjacency-list structure. (C) is false — neither handles negative weights correctly (MST weight is sign-agnostic for Prim's, but Dijkstra's specifically fails on negative edges, as the chapter states). (D) is a fabricated constraint.

**M2. B.** Kruskal's needs both `same_component(v1,v2)` and `merge_components` to run fast; the book explicitly states "the two obvious data structures for this task each support only one of these operations efficiently" — explicit component labels make the same-component test O(1) but merging slow, while graph-based merging makes merging easy but testing connectivity slow (requires a full traversal). Union-find is the structure that supports both efficiently. (A), (C), (D) are fabricated or irrelevant claims.

## Hard

**H1. B.** The proof structure: if `(x,y)` were truly fatal, there's a path from `x` to `y` in the assumed minimum spanning tree `T_min`, crossing tree/non-tree boundary via some edge `(v1,v2)` that Prim's would have evaluated. Since Prim's chose `(x,y)` over `(v1,v2)` when it had the chance, `w(v1,v2) ≥ w(x,y)`, so swapping produces a tree no heavier than `T_min` — meaning `(x,y)` was never a mistake, a contradiction of the assumption that it was fatal. (A) misreads the chapter's point (the proof establishes Prim's correctness, not a flaw). (C) is false — MSTs need not be unique. (D) is false and irrelevant to the proof's structure.

**H2. B.** Prim's total weight is a property of the whole finished tree, indifferent to the sign of any individual edge — no greedy step is ever "undone" by a later discovery, since minimizing total weight doesn't depend on any ordering assumption about signs. Dijkstra's greedy step, by contrast, permanently finalizes a vertex's distance the moment it's chosen, assuming nothing processed later could ever make an already-finalized distance smaller — a negative edge discovered after a vertex is finalized can violate exactly that assumption (the chapter's bank-lobby analogy). (A), (C), (D) are fabricated or false claims.

## Very Hard

**V1. B.** When no augmenting path remains, partition vertices into "still reachable from `s` in the residual graph" and "not reachable." Every edge crossing from the reachable side to the unreachable side must be fully saturated (zero remaining residual capacity — otherwise it would still be traversable, contradicting "not reachable"), and every edge crossing backward must carry zero actual flow (otherwise its reverse residual edge would make the far side reachable too). This specific edge set is therefore a valid s-t cut, and its total capacity — by construction — already equals the current flow volume, which is why the two quantities are forced to coincide exactly at the point the algorithm terminates. (A), (C), (D) misattribute the mechanism to coincidence, to Edmonds-Karp's complexity bound (a separate fact), or to a false bipartite-specific claim.

**V2. B.** Both "Nothing but Nets" (discovering that Euclidean distance was the wrong metric, and that L∞ better captured the robot's actual simultaneous-axis motion) and "Design Graphs, Not Algorithms" (the chapter's explicit closing thesis, illustrated across five "Stop and Think" reformulations) converge on the same point: once you've correctly identified the right graph, weights, and metric for your real problem, the *algorithm* itself is usually already solved and well-understood — the actual engineering difficulty and actual value-add lives entirely in getting the model right, not in inventing new algorithmic machinery. (A), (C), (D) overstate or misattribute the shared lesson.
