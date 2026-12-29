---
title: "Chapter 6 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 6 — Quiz — Answers

Answer key and explanations for [[Chapter 6 - Quiz]].

## Medium

**M1. B — Nodes and edges.**
This is the chapter's explicit definition: "Each graph is made up of nodes and edges." A describes a table/matrix, not a graph's fundamental units. C describes a hash table. D omits edges entirely.

**M2. B — Rama is Alex's out-neighbor.**
Alex points to Rama, so Rama is the node being pointed *at* — Alex's out-neighbor — while Alex is Rama's in-neighbor. A reverses the terms. C is wrong because in-neighbor/out-neighbor is asymmetric by definition in a directed graph. D is directly contradicted — direction is the entire point of a directed graph.

**M3. B — A hash table (dict) mapping each node to a list of its out-neighbors.**
Directly from the chapter: `graph["you"] = ["alice", "bob", "claire"]`. A is close but imprecise (it's specifically a dict of lists, keyed by node name, not a bare list of lists with no node identity). C and D aren't used anywhere in the chapter's implementation.

**M4. B — A queue (FIFO).**
Explicitly stated and justified at length: searching in insertion order (FIFO) is what guarantees first-degree connections are checked before second-degree ones. A is DFS's structure, not BFS's. C would be needed for weighted-graph shortest path (Dijkstra's), not plain BFS. D provides no ordering guarantee at all.

**M5. C — To prevent checking the same node twice and avoid infinite loops.**
Directly stated: "once you search a person, you should mark that person as searched and not search them again... you could also end up in an infinite loop" otherwise. A and D describe things the set doesn't do. B is a side effect you *could* derive from it but isn't its purpose.

## Hard

**H1. B.**
This is the mechanical source of BFS's shortest-path guarantee: because the queue enforces strict discovery order, any node dequeued and found to match is guaranteed to have been discovered during an equal-or-earlier "ring" than any node still waiting in the queue — so no closer seller could still be unchecked at that point. A is false (no such ordering is applied to the graph's construction). C misdescribes `person_is_seller`, which only checks a name ending in "m," with no alphabetical logic. D is a fabricated property of sets.

**H2. B.**
This is exactly the scenario the book uses to motivate the `searched` set: Peggy, reachable via both Alice and Bob, gets enqueued twice, and without a guard would be checked twice — wasted work in the acyclic case, and a genuine infinite loop if a cycle exists elsewhere in the graph. A is false (dict lookups with `.get()` or pre-seeded empty lists don't raise KeyError here). C confuses this with directedness, an unrelated property. D ignores the chapter's explicit warning about redundant work and infinite loops.

**H3. B.**
This is the chapter's precise distinction, reinforced by its own examples (Alex→Rama is directed/one-way; ross—rachel is undirected/two-way). A, C, and D are all fabricated claims with no basis in the chapter.

**H4. C — O(V+E), where V is vertices (nodes) and E is edges.**
Directly stated: "Breadth-first search takes O(number of people + number of edges)... O(V+E)." A, B, and D don't match the chapter's analysis at all — BFS's cost scales with both how many nodes exist and how many edges must be followed.

**H5. B.**
Correctness is preserved (`list.pop(0)` still removes and returns the first element, same as `popleft()`), but performance degrades: `list.pop(0)` is O(n) per call (it must shift every remaining element), while `deque.popleft()` is O(1). A is false — lists can support FIFO removal, just inefficiently. C is false — no such error occurs. D is false — the performance difference is real and significant at scale.

## Very Hard

**V1. B.**
BFS guarantees shortest *hop count*, not shortest *real-world distance/cost* — those are only the same thing when every edge counts equally. With unequal road-segment lengths, you need Dijkstra's algorithm (or A* with an admissible heuristic) to correctly account for the varying weights; plain BFS will still terminate and return *an* answer, but it won't reliably be the shortest-distance path. A overstates BFS's guarantee. C is false — BFS works on directed or undirected graphs; the issue here is weighting, not directedness. D is an arbitrary, unsupported claim.

**V2. B.**
The book's own code marks a node as searched only after it's dequeued and checked (not at enqueue time) — this is a valid and sufficient choice because the critical invariant is simply "never re-process an already-fully-checked node." Marking too early (at enqueue) risks a subtle bug: if a node is discovered (enqueued) and immediately marked searched before it's actually dequeued and tested against `person_is_seller`, a careless implementation could skip testing it entirely when its turn comes, if the check is "already searched? skip without testing" rather than "already searched? skip enqueueing only." The exact placement matters for correctness, which rules out A. C and D are fabricated constraints/benefits not discussed in the chapter.

**V3. B.**
Strict FIFO order is what produces the ring-by-ring guarantee; any mechanism that lets a node "jump the queue" (a priority bypassing arrival order) breaks that guarantee even if the underlying structure is still nominally called a "queue." A affects which specific node is checked first *within* a ring (a minor, order-of-ties detail) but doesn't break the ring-by-ring guarantee itself, since all same-ring nodes are still fully processed before the next ring starts regardless of their internal ordering. C and D are irrelevant implementation details with no bearing on correctness.

**V4. B.**
O(V+E) means the E term directly reflects total edge count: more edges to follow (more out-neighbor lists to enqueue from, across all nodes) means more total work, even with V held constant. A ignores the E term entirely. C has the comparison backwards. D directly contradicts the chapter's own stated complexity, which explicitly includes edges.

**V5. B.**
A directed graph containing a cycle has at least one edge that, by definition, "points back" toward an already-visited ancestor in the traversal — this is exactly what the chapter's own tree definition excludes ("no edges ever point back"). A, C, and D all describe valid trees: A is the book's own family-tree example; C (a single isolated node) trivially satisfies "no edges point back" since it has no edges at all; D describes a structure where every path leads strictly toward one root with no backward edges, consistent with a tree.
