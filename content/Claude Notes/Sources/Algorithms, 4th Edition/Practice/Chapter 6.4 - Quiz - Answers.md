---
title: "Chapter 6.4 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 6.4 — Quiz — Answers
Questions: [[Chapter 6.4 - Quiz]]

## Medium
**M1. B.** Local equilibrium (netflow zero, i.e., inflow equals outflow) is required at every vertex except `s` and `t`, by the book's definition of a feasible flow. (A) describes a full edge, not a vertex condition. (C)/(D) describe unrelated or invented constraints.

**M2. B.** An augmenting path is specifically a path (through the underlying undirected graph) with no full forward edges and no empty backward edges with respect to the *current* flow — this is what allows flow to still be increased along it. (A) ignores capacity entirely. (C)/(D) describe unrelated properties (shortest-path and Hamiltonian-path concepts, respectively).

**M3. B.** The cut's capacity sums only the capacities of its crossing st-edges (the cut set), not ts-edges or non-crossing edges. (A) overcounts by including the whole network. (C) is unrelated. (D) is only true for a mincut, by the maxflow-mincut theorem — not true of an arbitrary cut.

## Hard
**H1. D.** The three equivalent conditions in Proposition F are: a matching-capacity cut exists, the flow is maximum, and no augmenting path exists — not "every edge is at full capacity" (many maxflow configurations leave some edges below capacity, as long as no augmenting path remains). (A), (B), (C) are the genuine three conditions.

**H2. B.** A residual backward edge represents flow that could be removed from the original edge — traversing it in an augmenting path corresponds to decreasing that edge's flow. (A) describes the residual forward edge instead. (C)/(D) are incorrect.

**H3. B.** Once the residual network is defined, "find an augmenting path" is identical in structure to "find a path from `s` to `t`" in an ordinary digraph — so the same BFS logic from Section 4.1 applies directly, just operating on residual capacities instead of plain adjacency. (A) understates the real structural connection. (C) is false — FlowEdge does not extend DirectedEdge, precisely because it needs to appear in both endpoints' adjacency lists (as the unit note explains). (D) is false — residual networks are not generally trees.

## Very Hard
**V1. B.** BFS always finds paths in nondecreasing order of length as the algorithm progresses (a core property proven for the shortest-augmenting-path method). Once a critical edge disappears from the residual network, finding a path through that same edge again requires the network to have changed enough that a new (necessarily longer, by at least 2, due to how augmenting paths interact with residual-edge reversals) path becomes available — this strictly-increasing-length property is exactly what caps the number of times any one edge can be critical. (A) is false — this is precisely the proof's key mechanism. (C) is false — an edge generally can be critical more than once across a full execution. (D) misstates the specific increment the proof establishes (2, not 1).

**V2. B.** Polynomial, practically-useful algorithms were (and are) well known for maxflow, but pinning down the exact optimal complexity (specifically whether linear time is achievable) remained unresolved at the time of the book's writing, which the text itself explicitly flags as unusual relative to other, more fully "closed" topics covered earlier. (A) overstates the situation — maxflow is efficiently solvable in practice, just not provably optimally. (C) is false — the field has made major progress (see the 2024 community-perspective section in the unit note on the 2022 near-linear-time result) but the question of true linear time was not resolved by this book's writing and the exact boundary remains a nuanced research area. (D) overgeneralizes a specific, narrow statement about maxflow into a blanket claim the book never makes.
