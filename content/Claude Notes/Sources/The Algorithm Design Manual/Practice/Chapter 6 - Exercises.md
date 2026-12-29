---
title: "Chapter 6 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 6 — Exercises
Unit note: [[Chapter 6 - Weighted Graph Algorithms]]

1. **Trace Prim's and Kruskal's by hand.** For the weighted undirected graph with edges `1-2(7), 1-3(5), 2-3(8), 2-4(7), 2-5(5), 3-5(6), 4-5(9), 4-6(4), 5-6(2)`, hand-trace Prim's algorithm starting from vertex 1 and Kruskal's algorithm (ties broken by numeric vertex order), listing the edges each adds in order. Confirm both reach the same total weight.

2. **Union-find by hand.** Starting from 6 singleton sets `{1},{2},{3},{4},{5},{6}`, trace the sequence of `union` calls Kruskal's algorithm from Q1 would make (in the order it adds edges), showing the `parent[]` array and tree shape after each union, using the "attach smaller tree under bigger" rule from Section 6.1.3.

3. **Trace Dijkstra's by hand.** Using the same graph as Q1, hand-trace Dijkstra's algorithm from vertex 1, reporting the `distance[]` array after each vertex is added to the tree, and the final shortest path from 1 to 6.

4. **Break Dijkstra's with a negative edge.** Construct a small (4-vertex or fewer) weighted graph containing one negative-weight edge on which Dijkstra's algorithm provably returns a wrong shortest-path distance. Show both Dijkstra's (wrong) answer and the actual shortest path.

5. **Model a matching problem.** Pick a real assignment problem from your own work or life (e.g. assigning reviewers to papers, roommates to rooms) and describe, using Section 6.5.1's source/sink construction, exactly how you'd build the flow network — which vertices are in `L`, which are in `R`, and what each edge and its capacity represents.

6. **Apply "Design Graphs, Not Algorithms."** Describe, in 3-4 sentences, a real problem of your own (not one of the five "Stop and Think" examples in Section 6.6) that you believe reduces to shortest path, MST, or bipartite matching, and explain your graph construction (vertices, edges, weights).
