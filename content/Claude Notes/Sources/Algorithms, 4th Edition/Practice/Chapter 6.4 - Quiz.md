---
title: "Chapter 6.4 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 6.4 — Quiz
Unit note: [[Chapter 6.4 - Network-Flow Algorithms]] · Answers: [[Chapter 6.4 - Quiz - Answers]]

## Medium

**M1.** What condition must every vertex except `s` and `t` satisfy in a feasible st-flow?
A. Its total flow must equal its total capacity
B. Local equilibrium — total inflow equals total outflow (netflow zero)
C. It must have exactly one incoming and one outgoing edge
D. It must not appear on any augmenting path

**M2.** What defines an augmenting path?
A. Any path from `s` to `t` in the original network, regardless of capacity
B. A path with no full forward edges and no empty backward edges, with respect to the current flow
C. The path with the fewest edges from `s` to `t`
D. A path that visits every vertex in the network exactly once

**M3.** What is the capacity of an st-cut?
A. The sum of the capacities of all edges in the network
B. The sum of the capacities of the cut's crossing st-edges only
C. The number of vertices on the source's side of the cut
D. The value of the maxflow, by definition

## Hard

**H1.** Per the maxflow-mincut theorem (Proposition F), which of the following is NOT one of the three equivalent conditions?
A. There exists an st-cut whose capacity equals the flow's value
B. The flow is a maxflow
C. There is no augmenting path with respect to the flow
D. Every edge in the network is at full capacity

**H2.** In the residual network, what does a backward edge `w->v` (built from an original edge `v->w` with positive flow `f`) represent?
A. The remaining unused capacity on the original edge
B. The amount of flow that could be removed ("undone") from the original edge
C. A brand-new edge not present in the original network's capacity structure
D. An error state indicating infeasible flow

**H3.** Why does `FordFulkerson`'s `hasAugmentingPath()` implementation look almost identical to ordinary breadth-first search from Section 4.1?
A. It is pure coincidence; the algorithms are unrelated
B. Because finding an augmenting path is, once the residual network is defined, literally just a graph-reachability search — BFS finds the shortest one, exactly as BFS finds shortest paths in any digraph
C. Because FlowEdge extends DirectedEdge directly
D. Because the residual network is always a tree, which forces BFS-like traversal

## Very Hard

**V1.** The book proves Proposition G's bound (at most `EV/2` augmenting paths) using the idea of a path's "critical edge." Why must a specific edge's critical-path length increase by at least 2 each time that edge is critical again?
A. It doesn't need to increase; the bound comes from a completely different argument
B. Once an edge becomes critical, it is removed from the residual network (filled or emptied); for it to become critical again, a path must exist through it once more, but reaching it again after the network has changed requires at least one extra "detour" edge in each direction compared to before, due to how BFS discovers paths in nondecreasing length order
C. Edges are only ever critical exactly once in any execution, making the question's premise false
D. The increase is always exactly 1, not 2

**V2.** The book explicitly states that whether an `O(V+E)` (linear-time) maxflow algorithm exists was, at the time of writing, an open question. What does this tell you about the maxflow problem's position relative to other problems covered earlier in the book?
A. Maxflow is considered an unsolved, intractable problem with no known efficient algorithm at all
B. Polynomial-time algorithms with good (though not optimal) worst-case bounds are known and used in practice, but closing the specific gap down to linear time remains a genuine, unresolved research question — a rarer situation in this book than for most earlier topics, where either a tight bound or a linear-time solution was already established
C. The problem has since been proven impossible to solve in linear time, making the open question moot
D. This openness applies equally to literally every algorithm covered anywhere else in the book
