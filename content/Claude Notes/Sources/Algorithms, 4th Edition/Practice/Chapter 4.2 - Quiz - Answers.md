---
title: "Chapter 4.2 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 4.2 — Quiz — Answers
Questions: [[Chapter 4.2 - Quiz]]

## Medium
**M1. B.** Unlike undirected graphs, a digraph edge is one-way, so `addEdge(v,w)` only calls `add()` once — stored only in `v`'s list. (A) describes the undirected case. (C)/(D) are fabricated.

**M2. B.** This is the book's central warning about digraphs: reachability in one direction implies nothing about the other direction (except trivially that every vertex reaches itself). (A), (C), (D) all misstate or fabricate the actual claim.

**M3. A.** A DAG is explicitly defined as "a digraph with no directed cycles." (B) describes a "map," a different, unrelated concept from an exercise in this section. (C) describes a strongly-connected digraph (opposite of a DAG in the extreme case). (D) is an arbitrary, unjustified criterion.

**M4. B.** `adj(v)` only exposes outgoing edges; to find edges pointing *to* v, you need the reversed digraph, which `reverse()` builds by flipping every edge — this is exactly what Kosaraju's algorithm uses. (A), (C), (D) are fabricated or wrong.

**M5. A.** `order` is set to `dfs.reversePost()` only inside the `if (!cyclefinder.hasCycle())` branch; if a cycle exists, `order` stays `null`, and `isDAG()` is literally `return order == null`. (B), (C), (D) describe mechanisms not present in the actual code shown in the note.

## Hard
**H1. B.** `onStack[]` specifically distinguishes "this vertex is marked because its *own* recursive call is still in progress" (would indicate a cycle if re-encountered) from "this vertex was marked and *fully finished* via some earlier, separate branch of the search" (not evidence of a cycle at all — it's just a DAG-like diamond/merge pattern, perfectly normal and common). (A) is the exact distinction `onStack[]` exists to avoid getting wrong. (C)/(D) are unsupported.

**H2. B.** Proposition F's guarantee ("reverse postorder of a DAG is a topological sort") explicitly requires the DAG precondition — on a cyclic digraph there is no valid topological order to return at all (Proposition E: a digraph has a topological order iff it's a DAG), so the constructor must check for a cycle first and leave `order` null rather than returning a meaningless ordering. (A) ignores the correctness requirement entirely. (C) is false — `DepthFirstOrder` can run on any digraph, cyclic or not, it just wouldn't represent a valid topological order if the digraph has a cycle. (D) is fabricated.

**H3. B.** The book states plainly "a DAG has V strong components" — but this is a one-directional fact (DAG implies V components), not an if-and-only-if from "5 components" specifically. A digraph could have exactly 5 strong components without being a DAG at all (e.g., if V happens to also be 5 and it's fully acyclic, or if V is larger and some components have more than one vertex while others are singletons mixed with cycles elsewhere — wait, more precisely: having *some number other than 1* component doesn't by itself prove acyclicity; only "exactly V components" does). (A) incorrectly treats "more than 1 component" as sufficient for DAG-ness. (C) incorrectly treats non-DAG as requiring exactly 1 component. (D) is false, since the book explicitly connects strong component count to DAG/strongly-connected extremes.

**H4. B.** Reachability composes: any chain of edges A→B→C→...→Z collapses into a single transitive-closure edge A→Z, so even a sparse original digraph (few direct edges) can imply a huge number of indirect reachability relationships once you account for every possible chain — exactly as the book's own tinyDG.txt example (13 edges → 102 closure edges) and the directed-cycle-to-complete-digraph example illustrate. (A) is directly contradicted by the book's own examples. (C)/(D) are fabricated constraints.

**H5. B.** Kosaraju's correctness proof (Proposition H) specifically depends on visiting unmarked vertices in the reverse postorder computed from a DFS of `G.reverse()` — this particular ordering is what guarantees each top-level `dfs()` call on `G` reaches exactly the vertices of one strong component, no more and no less; using some other order (including G's own reverse postorder) does not carry this guarantee. (A) understates how load-bearing this specific choice is to the algorithm's correctness. (C)/(D) are fabricated.

## Very Hard
**V1. B.** The book states this equivalence directly: "two vertices are strongly connected if and only if there exists a general directed cycle that contains them both" (proof: compose the v→w path and the w→v path into one cycle). A strongly connected digraph has every pair mutually reachable by definition, so by this equivalence, every pair does lie together on some general directed cycle (general meaning possibly with repeated vertices, not necessarily a *simple* cycle). (A) understates what strong connectivity directly implies here. (C) and (D) misstate the relationship.

**V2. B.** The book's own Q&A states explicitly: "Is a self-loop a cycle? Yes." A self-loop `v->v` is therefore a directed cycle (of length 1), so `DirectedCycle` correctly reports `hasCycle() == true`, making `isDAG()` false and `order()` null. (A) directly contradicts the book's stated Q&A answer. (C) describes a failure mode that doesn't occur — the algorithm correctly detects this as a normal (not infinite/erroring) cycle case. (D) is false — the book explicitly says its implementations "handle parallel edges and self-loops."

**V3. B.** If the transitive closure's only edges are the V mandatory self-loops (every vertex reachable from itself, by convention), then no vertex reaches any *other* distinct vertex — meaning the original digraph has no edges connecting distinct vertices at all (any such edge, even a single one, would immediately create at least one non-self-loop reachability edge in the closure). (A) is backwards — a cycle through every vertex would create many non-self-loop closure edges, not zero. (C) is the opposite extreme (maximum connectivity, not minimum). (D) incorrectly claims impossibility; a digraph can certainly have zero edges connecting distinct vertices (even while having, say, only self-loop edges, which still only ever produce self-loop closure edges).

**V4. B.** Undirected connectivity is an equivalence relation — each vertex needs only a single integer "component ID" to fully encode all connectivity information, giving CC its compact O(1)-query, linear-space solution. General digraph reachability is NOT an equivalence relation (it's not even symmetric), so a single per-vertex label cannot capture it — in the worst case (as the transitive-closure density examples show) the actual reachability relationship data can be as large as the dense transitive closure itself, which is why no known technique achieves CC-style compactness for the fully general reachability problem. (A) dismisses a genuine, still largely open theoretical/practical gap. (C) is a non sequitur about graph size. (D) misrepresents what Tarjan actually resolved (efficient strong-component computation, a different and more tractable problem than general all-pairs reachability with sub-quadratic space).
