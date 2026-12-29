---
title: "Chapter 5 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 5 — Exercises
Unit note: [[Chapter 5 - Graph Traversal]]

1. **Classify the flavor.** Take a graph modeling a Slack workspace's "who has DMed whom" relationship over the last month. Walk through Section 5.1's flavor questions (directed/undirected, weighted/unweighted, simple/non-simple, sparse/dense, embedded/implicit, labeled/unlabeled) and justify an answer for each.

2. **Trace BFS by hand.** For the undirected graph with edges `1-2, 1-3, 2-4, 3-4, 4-5, 5-6`, trace `BFS(G,1)` (ties broken by numeric order) and report the resulting `parent[]` array and the shortest path from vertex 1 to vertex 6.

3. **Trace DFS by hand and classify edges.** For the same graph as Q2, trace `DFS(G,1)` (ties broken by numeric order) and classify every non-tree edge as tree or back (this is an undirected graph, so no forward/cross edges exist).

4. **Two-color it.** Using the `twocolor` logic from Section 5.7.2, determine whether the graph `A-B, B-C, C-D, D-A, A-C` is bipartite. If not, name the specific edge that creates the conflict.

5. **Find the articulation vertices.** For the undirected graph with edges `1-2, 2-3, 3-1, 3-4, 4-5, 5-6, 6-4`, identify every articulation vertex by reasoning about which single-vertex deletions would disconnect the graph, then cross-check your answer against the `reachable_ancestor` logic from Section 5.9.2.

6. **Topologically sort it.** Given the directed edges `shirt->jacket, undershorts->pants, pants->jacket, pants->shoes, socks->shoes`, produce one valid topological order and explain, using Section 5.10.1's edge-classification reasoning, why `undershorts` must appear before `jacket`.
