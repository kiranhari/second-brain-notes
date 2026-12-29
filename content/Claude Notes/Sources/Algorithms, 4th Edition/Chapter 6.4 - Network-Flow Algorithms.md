---
title: "Chapter 6.4 — Network-Flow Algorithms"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 6.4
tags: [book-notes, algorithms, context, graphs]
status: done
---

# Chapter 6.4 — Network-Flow Algorithms

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 6 "Context," "Network-flow algorithms," pp. 886–902. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> The maxflow problem — push as much "flow" as possible from a source to a sink through a capacity-limited network — has a beautifully simple generic solution (the Ford-Fulkerson augmenting-path method) whose correctness rests on a deep duality: the maximum flow a network can carry always exactly equals the minimum capacity of any cut that separates source from sink.

## Why this matters
Network-flow problems look narrow (oil in pipes) but the model turns out to capture an enormous range of other problems through reduction (covered next, in [[Chapter 6.5 - Reductions]]) — bipartite matching, scheduling, baseball elimination, image segmentation, and more. This section is also a capstone demonstration of the book's recurring theme: a generic algorithm (here, "repeatedly augment along a valid path") is useful precisely because it proves correctness for an entire family of specific implementations at once, the same pattern seen with greedy MST (Section 4.3) and the generic shortest-paths method (Section 4.4).

## Direct quotes from the source
> [!quote] On the physical intuition
> "Imagine a collection of interconnected oil pipes of varying sizes, with switches controlling the direction of flow at junctions... Suppose further that the network has a single source (say, an oil field) and a single sink (say, a large refinery)... What switch settings will maximize the amount of oil flowing from source to sink?"

> [!quote] On the Ford-Fulkerson algorithm's generality
> "It is a generic method for increasing flows incrementally along paths from source to sink that serves as the basis for a family of algorithms... We are free to use any method whatever to choose the path."

> [!quote] On the maxflow-mincut theorem
> "Proposition F. (Maxflow-mincut theorem) Let f be an st-flow. The following three conditions are equivalent: i. There exists an st-cut whose capacity equals the value of the flow f. ii. f is a maxflow. iii. There is no augmenting path with respect to f."

> [!quote] On the gap between theory and practice
> "The analysis of maxflow algorithms remains an interesting and active area of research... the bounds are generally substantially higher than the actual costs observed in applications... This gap between what is known and what is possible is larger than for any other problem that we have considered (so far) in this book."

## The chapter in full (so you never need to go back to the source)

### 1. The physical model and formal definitions
A **flow network** is an edge-weighted digraph with positive edge weights called **capacities**. An **st-flow network** identifies a source `s` and a sink `t`, with the simplifying assumption that no edges leave `t` or enter `s`. An **st-flow** assigns a nonnegative **flow** value to each edge. A flow is **feasible** if (a) no edge's flow exceeds its capacity, and (b) every vertex except `s` and `t` satisfies **local equilibrium** (inflow equals outflow — netflow zero). The sink's total inflow is called the **flow's value** (Proposition E below shows this equals the source's outflow too).

**Maximum st-flow (maxflow) problem**: given an st-flow network, find a feasible flow whose value is at least as large as every other feasible flow's value.

### 2. APIs: FlowEdge and FlowNetwork
`FlowEdge` extends the weighted-edge idea from Section 4.4 with a mutable `flow` field alongside the fixed `capacity`, plus two key methods that implement the **residual network** abstraction (next section): `residualCapacityTo(v)` and `addResidualFlowTo(v, delta)`. Unlike `DirectedEdge`, a `FlowEdge` must appear in the adjacency lists of *both* its endpoints, because residual-network traversal needs to walk edges in either direction. `FlowNetwork` is structurally identical to `EdgeWeightedGraph` (Section 4.3) with `FlowEdge` in place of `Edge`. By convention, the source is always vertex `0` and the sink is always vertex `V-1`.

### 3. The Ford-Fulkerson (augmenting-path) algorithm
Consider any path from source to sink. Classify each edge on the path as a **forward edge** (traversed source-to-destination, i.e. "with the flow") or a **backward edge** (traversed destination-to-source, "against the flow"). If a path has no full forward edges and no empty backward edges, it is an **augmenting path** — flow can be increased along it by increasing forward-edge flow and decreasing backward-edge flow, by an amount bounded by the minimum unused forward capacity and minimum backward flow on the path (the path's **bottleneck**).

**Ford-Fulkerson maxflow algorithm**: start with zero flow everywhere; repeatedly find an augmenting path and push its bottleneck amount of flow along it; stop when no augmenting path exists. Remarkably, this generic method — with no constraint on *how* paths are chosen — always converges to a maxflow (under standard conditions), which is precisely why it is a template for a whole family of algorithms rather than one single algorithm.

### 4. Cuts, and the maxflow-mincut theorem
An **st-cut** partitions the vertices into two sets, one containing `s`, the other containing `t`. Crossing edges that go from the `s`-side to the `t`-side are the cut's **st-edges** (its "cut set"); the **capacity** of the cut is the sum of its st-edges' capacities. The **minimum st-cut (mincut)** problem asks for the cut of smallest capacity.

- **Proposition E**: for any st-flow, the flow across *any* st-cut equals the flow's value. (Proof by induction on cut-set construction, using local equilibrium.) Corollaries: the source's outflow equals the sink's inflow (the flow's value); and no flow's value can exceed any cut's capacity (an immediate upper bound).
- **Proposition F (maxflow-mincut theorem)**: for a flow `f`, these are equivalent: (i) some st-cut's capacity equals `f`'s value; (ii) `f` is a maxflow; (iii) there is no augmenting path with respect to `f`. The proof that (iii) implies (i) is constructive: take `C_s` = every vertex reachable from `s` via a residual-network path (no full forward / empty backward edges) — this defines exactly the mincut, and it is found "for free" as a byproduct of the augmenting-path search that just failed to find another path.
- **Corollary (integrality property)**: when capacities are integers, Ford-Fulkerson finds an integer-valued maxflow (each augmenting path increases flow by a positive integer amount).

This duality — maxflow always exactly equals mincut — is the deep reason the algorithm is correct: when you can no longer find an augmenting path, you have *simultaneously* found both a maxflow and a matching mincut certificate, with no gap between them.

### 5. The residual network: making "augmenting path" computable
To search for augmenting paths algorithmically, build the **residual network**: for each original edge `v->w` with flow `f` and capacity `c`, include an edge `w->v` with capacity `f` (if `f > 0`, representing flow that can be "undone") and/or an edge `v->w` with capacity `c-f` (if `f < c`, representing remaining capacity). A path in the residual network from `s` to `t` corresponds *exactly* to an augmenting path in the original network — so finding an augmenting path reduces to ordinary graph search (BFS or DFS) in the residual network. Crucially, the implementation never actually builds a separate residual graph data structure: `residualCapacityTo()`/`addResidualFlowTo()` compute residual capacities on the fly from the same `FlowEdge` objects, so updating flow automatically updates the (implicit) residual network.

### 6. The shortest-augmenting-path implementation (Algorithm 6.14)
Suggested by Edmonds and Karp (1972): always augment along the *shortest* augmenting path (fewest edges), found via ordinary BFS over the residual network — mechanically almost identical to the BFS from Section 4.1. `FordFulkerson`'s constructor repeatedly calls `hasAugmentingPath()` (BFS, recording `edgeTo[]`), computes the path's bottleneck by walking backward from `t` to `s`, then augments by walking the same path again and calling `addResidualFlowTo()`. `inCut(v)` exposes which vertices were last reachable in the residual network — directly giving the mincut for free, per Proposition F's constructive proof.

### 7. Performance
- **Proposition G**: the shortest-augmenting-path method needs at most `EV/2` augmenting paths, for a network with `V` vertices and `E` edges. (Proof sketch: every augmenting path has a *critical edge* that becomes full/empty and disappears from the residual network; each edge can be critical on at most `V/2` paths before the shortest-path length through it would have to exceed the longest possible simple path, `V`; since the critical edge's path-length must increase by 2 each time it is critical again.)
- **Corollary**: total running time is `O(VE²)` in the worst case (each BFS costs `O(E)`, times at most `O(EV)` paths... actually `O(EV/2)` paths times `O(E)` each gives `O(VE²)`).
- This bound is very conservative in practice — the book's own larger example graph (11 vertices, 20 edges) has a theoretical bound of 110 augmenting paths but needs only 14 in practice.
- Other Ford-Fulkerson variants exist: maximum-capacity augmenting path (Edmonds-Karp, via a modified Dijkstra/priority-queue search), longest augmenting path, random choice, and non-augmenting-path methods like preflow-push. The book presents a comparison table of worst-case bounds (`VE²` for shortest-augmenting-path; `E² log C` for maximum-capacity; `EV log(E/V²)` for preflow-push), explicitly noting that whether an `O(V+E)` (linear-time) maxflow algorithm exists remains an **open research question** — one of relatively few genuinely open problems presented directly in this book.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Flow network | Edge-weighted digraph, positive capacities, single source `s` and sink `t` |
| Feasible flow | Nonnegative, ≤ capacity on every edge, local equilibrium (netflow 0) everywhere except `s`, `t` |
| Augmenting path | A path with no full forward edges and no empty backward edges — flow can still be increased along it |
| Ford-Fulkerson algorithm | Generic: repeat "find an augmenting path, push its bottleneck flow" until none remain |
| st-cut / mincut | A vertex partition separating `s` from `t`; mincut = smallest-capacity such partition |
| Maxflow-mincut theorem (Prop. F) | Maxflow value always exactly equals mincut capacity — these are dual, not just related |
| Residual network | Encodes "remaining capacity" (forward) and "undoable flow" (backward) as a digraph; BFS/DFS on it finds augmenting paths |
| Shortest-augmenting-path method | Ford-Fulkerson + BFS for path choice; at most `EV/2` paths, `O(VE²)` worst case |
| Open question | Whether a linear-time (`O(V+E)`) maxflow algorithm exists is still unresolved |

## Explain it simply (the Feynman test)
Picture a maze of pipes carrying oil from a well to a refinery, each pipe with its own maximum flow rate. You want to know the absolute most oil per second you can push through, obeying every pipe's limit and never letting oil pile up anywhere except the well and refinery themselves. The trick: start pumping nothing, then find *any* route from well to refinery that still has spare capacity (or — the clever part — a route that lets you "undo" some flow somewhere to free up room elsewhere) and push as much as that route allows. Keep doing this. Eventually, you reach a point where no such route exists, and at that exact moment you've found not just a maxflow, but a secret matching "road closure" (the mincut) that, if applied, would completely sever the well from the refinery, where that closure's total capacity is exactly the flow you achieved — proving you can't do any better, because that road closure is itself an upper bound on how much oil could ever get through.

## First-principles breakdown
**Claim: the moment no augmenting path exists, the flow found so far is provably maximum.**
1. *Plain statement*: when you truly cannot find any way to push more flow from source to sink, you must have reached the best possible flow — not just "a good flow," but mathematically the best one possible.
2. *Fundamentals it depends on*: that "no augmenting path" is equivalent to "there exists a cut whose capacity equals this flow's value" (one direction of Proposition F), combined with the separate, simpler fact that *no* flow can ever exceed *any* cut's capacity (an immediate corollary of Proposition E).
3. *Ground truth*: Proposition E's induction (that local equilibrium at every internal vertex forces the *same* net flow to cross every possible cut) is really just a conservation law — exactly like saying "whatever amount of water enters a sealed pipe system must also be the amount crossing any complete cross-section of it," which is just as true for a complex branching network as for a single pipe.
4. *Rebuild*: because the flow across *every* cut is the same fixed number (the flow's value), and because the mincut by definition has the *smallest* capacity of all cuts, the mincut gives the tightest possible upper bound on any flow's value. If you can exhibit a flow and a cut whose numbers are *equal*, you've proven — with no further argument needed — that this flow cannot be beaten, since beating it would require exceeding a cut's capacity, which Proposition E's corollary forbids.
5. *Boundary*: this entire argument assumes a well-defined, finite notion of "cut capacity" and "flow value" that satisfy the equilibrium and capacity constraints exactly as defined — real-valued (not just integer) capacities still work (the algorithm the book presents is specifically engineered to converge even then), but the book notes that *naively* allowing arbitrary real flows and bad path-choice strategies can, in principle, lead to pathological non-converging sequences of augmenting paths, which is why the specific algorithm (not just "any" augmenting-path strategy) matters for guaranteed termination.

## Visual representation

```mermaid
flowchart LR
    S((s)) -->|"cap 2"| A((1))
    S -->|"cap 3"| B((2))
    A -->|"cap 3"| C((3))
    A -->|"cap 1"| D((4))
    B -->|"cap 1"| C
    B -->|"cap 1"| D
    C -->|"cap 2"| T((t))
    D -->|"cap 3"| T
```

```mermaid
flowchart TD
    Start["Zero flow everywhere"] --> Find["Find an augmenting path\n(BFS in residual network)"]
    Find -->|"path found"| Bottle["Compute bottleneck\n(min residual capacity on path)"]
    Bottle --> Push["Push bottleneck flow\nalong the path"]
    Push --> Find
    Find -->|"no path found"| Done["Current flow IS a maxflow\n(residual-reachable set = a mincut)"]
```

## Worked example — built directly in your vault
Built the book's `FlowEdge.java`, `FlowNetwork.java` (identical structure to this vault's [Chapter 4.3 - Minimum Spanning Trees](<Chapter 4.3 - Minimum Spanning Trees.md>) `EdgeWeightedGraph`, with `FlowEdge` in place of `Edge`), and `FordFulkerson.java` (Algorithm 6.14, the shortest-augmenting-path method, reusing this vault's `MyQueue` for the BFS exactly as [Chapter 4.1 - Undirected Graphs](<Chapter 4.1 - Undirected Graphs.md>)'s BFS does). Verified against the book's own `tinyFN.txt` example (6 vertices, 8 edges): `java FordFulkerson tinyFN.txt` correctly reports `Max flow value = 4.0`, matching the book's documented output exactly, with every individual edge's final flow matching the book's trace as well.

## Real-world implementation guide
You will rarely hand-roll a maxflow algorithm for production use, but recognizing *when a problem is secretly a maxflow problem* is a genuinely valuable, transferable skill (expanded on directly in the next section, [[Chapter 6.5 - Reductions]]):
1. Any "assign limited resources across a constrained network" problem — bandwidth allocation, scheduling with capacity limits, bipartite matching (job assignment, dating-app-style matching) — is a maxflow candidate.
2. Production implementations almost always use more sophisticated algorithms than the book's shortest-augmenting-path method — Dinic's algorithm, push-relabel variants, or specialized bipartite-matching algorithms (Hopcroft-Karp) — chosen because real inputs can be large enough that `O(VE²)` is too slow, but all of them still rely on the same maxflow-mincut duality this section establishes as the correctness foundation.
3. Many production graph libraries (NetworkX, Boost Graph Library, igraph) expose a maxflow/mincut function directly — look for one before implementing Ford-Fulkerson yourself.

Checklist:
- [ ] Before implementing a complex resource-allocation or matching algorithm from scratch, check whether it can be reduced to maxflow (see [[Chapter 6.5 - Reductions]] for the formal reduction toolkit).
- [ ] If using a library's maxflow function, check which specific algorithm it implements, since worst-case performance varies significantly by method (see the comparison table in the chapter summary above).

## What the source doesn't tell you — community perspective (2024–2025)
- **Dinic's algorithm (1970)**, not covered in this edition, is widely taught as the modern standard baseline for maxflow, running in `O(V²E)` worst case and much faster in practice on many graph classes — it generalizes the shortest-augmenting-path idea by finding *all* shortest augmenting paths in a phase via a single blocking-flow computation, rather than one path at a time.
- **A genuinely major theoretical breakthrough happened after this book's publication**: in 2022, a result by Chen, Kyng, Liu, Peng, Probst Gutenberg, and Sachdeva gave an almost-linear-time algorithm for maxflow (and mincost flow) on graphs with general capacities — a result that would have directly answered the book's own "possible?" question in the performance table, at least in the almost-linear (not quite strictly linear) sense. This book predates that result entirely.
- **Maxflow/mincut algorithms are now foundational in computer vision** (image segmentation via graph cuts, treating each pixel as a vertex and using mincut to partition foreground from background) and in machine learning fairness/allocation research — applications far outside the book's own oil-pipe framing.

## Deeper commentary — how this applies to your setup specifically
The maxflow-mincut duality is one of the cleanest examples in all of algorithms of a *certificate-based* correctness proof: rather than trusting the algorithm because you trust its logic, the algorithm hands you an independently-checkable proof (the mincut) alongside its answer. This "compute an answer and a matching certificate of optimality" pattern recurs throughout optimization (linear programming duality is the general form of exactly this idea) and is worth recognizing whenever you see "the algorithm also happens to expose X as a side effect" in any optimization context.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Recognize "limited-capacity resource allocation across a network" problems as maxflow candidates before reaching for a bespoke algorithm.
- [ ] Remember the maxflow-mincut theorem's practical payoff: a maxflow algorithm that terminates has, for free, also found a matching mincut certificate proving optimality.
- [ ] Know that `O(VE²)`-class Ford-Fulkerson variants are a correctness baseline, not what production systems actually run (Dinic's, push-relabel, or specialized matching algorithms are used instead).
- [ ] Remember that whether a strictly linear-time maxflow algorithm exists was, as of this book's writing, open — and that near-linear-time progress has since been made (2022), without fully closing the question.

## Questions / things to decide for your own vault
- Do you want a dedicated note on Dinic's algorithm or the 2022 near-linear-time maxflow result, since both are significant, well-documented advances beyond what this 2011-era edition covers?

## Practice
- Exercises: [[Chapter 6.4 - Exercises]] · Answers: [[Chapter 6.4 - Exercises - Answers]]
- Quiz: [[Chapter 6.4 - Quiz]] · Answers: [[Chapter 6.4 - Quiz - Answers]]
- First-principles assignments: [[Chapter 6.4 - First-Principles Assignments]] · Answers: [[Chapter 6.4 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch6-4` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
- The 2022 almost-linear-time maxflow result (Chen, Kyng, Liu, Peng, Probst Gutenberg, Sachdeva) and Dinic's algorithm are referenced above as widely known, well-documented developments in the field, provided as background context rather than from a single specific citation.

## Footnotes
No numbered endnotes in the book's own back matter correspond specifically to this section.

## Claude's pick — what I'd flag as most important
- The maxflow-mincut theorem (Proposition F) is one of the most elegant duality results in all of algorithms — internalizing "maxflow = mincut, always, exactly" pays off far beyond this one section, since the same certificate-based-optimality pattern recurs throughout optimization.
- The explicit acknowledgment that "is there a linear-time maxflow algorithm?" was an open question is a valuable reminder that even foundational, decades-old algorithmic problems can still have real open research frontiers.

## Related
- Previous: [[Chapter 6.3 - Suffix Arrays]]
- Next: [[Chapter 6.5 - Reductions]]
- MOC: [[Algorithms, 4th Edition - MOC]]
