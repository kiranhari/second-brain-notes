---
title: "Chapter 9 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 9 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 9 - Dijkstra's Algorithm]]. No answers here — see [[Chapter 9 - Quiz - Answers]].

## Medium

**M1.** What problem does Dijkstra's algorithm solve that breadth-first search cannot?
A. Finding any path at all between two nodes
B. Finding the lowest-total-weight path in a graph where edges have different costs
C. Detecting whether a graph has a cycle
D. Sorting the nodes of a graph alphabetically

**M2.** In the book's terminology, what is a graph where every edge carries a number called?
A. A directed graph
B. An unweighted graph
C. A weighted graph
D. A balanced graph

**M3.** What are the four steps of Dijkstra's algorithm, in order?
A. Sort nodes, assign weights, run BFS, reverse the path
B. Find the cheapest node, update its out-neighbors' costs, repeat for every node, calculate the final path
C. Build a hash table, build a heap, pop the minimum, push the neighbors
D. Initialize costs to zero, run BFS, run DFS, compare results

**M4.** What does the `parents` table in the book's implementation store?
A. The total number of nodes processed so far
B. Which node to back-track through to reconstruct the shortest path
C. A sorted list of all nodes by cost
D. The original, unweighted version of the graph

**M5.** According to the chapter, what must be true of every edge weight for Dijkstra's algorithm to work correctly?
A. Every weight must be an integer
B. Every weight must be non-negative
C. Every weight must be greater than 1
D. Every weight must be unique

## Hard

**H1.** In the book's Start/A/B/Finish example, why does Dijkstra's algorithm find a 3-segment path (Start→B→A→Finish) instead of the 2-segment path BFS would report (Start→A→Finish)?
A. Because 3-segment paths are always preferred by Dijkstra's algorithm
B. Because the 3-segment path has a lower total weight (6 minutes) than the 2-segment path (7 minutes), and Dijkstra's algorithm optimizes for total weight, not hop count
C. Because the book's graph doesn't actually have a 2-segment path
D. Because BFS and Dijkstra's algorithm always produce identical results on weighted graphs

**H2.** Why is it true that "once a node is confirmed as the cheapest unprocessed node, no cheaper path to it can be found later" — assuming all weights are non-negative?
A. Because the book arbitrarily defines it to be true
B. Because any alternate path would have to route through some other node whose own cost is already ≥ the confirmed node's cost, and adding a non-negative edge weight on top can't produce a smaller total
C. Because graphs can only have one path between any two nodes
D. Because Python processes dictionary keys in sorted order

**H3.** In the "trading for a piano" example, why does the final shortest path (Book→LP→Drums→Piano) skip over Poster, even though Poster was the very first node processed (at the lowest cost, $0)?
A. Being processed first and being cheapest doesn't guarantee a node ends up on the eventual shortest path to every other node — it only guarantees its *own* cost is already optimal
B. The book made an error in its own example
C. Poster was removed from the graph before the algorithm finished
D. Dijkstra's algorithm always ignores the first node it processes

**H4.** What specifically breaks when Dijkstra's algorithm encounters a negative-weight edge, using the book's LP→Poster (−$7) example?
A. The algorithm crashes with a runtime error
B. Poster gets marked "processed" with a cost of $0 before the cheaper −$2 route through LP is discovered, and the algorithm never revisits processed nodes, so it keeps the stale, wrong value
C. The graph becomes disconnected automatically
D. Negative weights cause an infinite loop in every case

**H5.** What is the stated running time of the book's own `find_lowest_cost_node`-based implementation of Dijkstra's algorithm, and why?
A. O(log n), because it uses a heap internally
B. O(V²), because finding the cheapest unprocessed node requires a full O(V) scan, repeated once per processed node
C. O(V+E), identical to breadth-first search
D. O(1), because hash table lookups are constant time

## Very Hard

**V1.** A graph has a cycle made entirely of edges with weight +4 each. What does the chapter's reasoning say about whether Dijkstra's algorithm would ever route through that cycle more than zero times on a shortest path?
A. It would always loop the cycle exactly once for safety
B. It would never find looping advantageous, since every additional trip around a non-negative-weight cycle can only add cost, never reduce it
C. It depends on whether the cycle is directed or undirected
D. Dijkstra's algorithm cannot run at all on any graph containing a cycle

**V2.** Why does the book describe Dijkstra's algorithm's "no cycles" constraint in its recap as really meaning "no negative-weight cycles," per this note's first-principles breakdown?
A. Because cycles made entirely of non-negative edges are provably harmless — looping them can't produce a shorter path, so they don't threaten correctness
B. Because the book's code physically cannot execute on any graph containing a cycle
C. Because cycles always indicate a bug in the graph's construction
D. Because undirected graphs never contain cycles

**V3.** Suppose you extend Dijkstra's algorithm to tolerate negative edges by letting it revisit and re-relax already-processed nodes whenever a cheaper path is found. What tradeoff does this introduce, per community research on this topic?
A. None — this makes Dijkstra's algorithm strictly better with no downside
B. This can make the running time degrade to a known exponential worst case (Θ(2^V) on certain graphs), far worse than simply switching to Bellman–Ford's guaranteed O(VE)
C. This change makes the algorithm faster than the original Dijkstra's algorithm
D. This change is mathematically impossible to implement at all

**V4.** You need the shortest path from exactly one source to exactly one target in a huge road-network graph, and you have a reasonable estimate of each node's straight-line distance to the target. Per the chapter's real-world implementation guidance, what should you consider instead of plain Dijkstra's algorithm?
A. Breadth-first search, since it's always faster
B. A* search, which adds the distance estimate (heuristic) to prioritize exploration toward the goal, exploring far fewer nodes while still guaranteeing the optimal path if the heuristic never overestimates
C. Selection sort, applied to the list of all possible paths
D. There is no algorithm that could use this extra information

**V5.** In the book's own `find_lowest_cost_node` function, the condition is `if cost < lowest_cost and node not in processed`. What would most likely go wrong if the `and node not in processed` clause were removed entirely?
A. Nothing — the algorithm would behave identically
B. The function could repeatedly re-select and re-process already-finalized nodes, potentially never making forward progress through the rest of the graph, or at minimum doing large amounts of redundant work
C. The algorithm would immediately throw a KeyError
D. The graph's weights would all become negative
