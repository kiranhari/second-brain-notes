---
title: "Chapter 5 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 5 — Quiz
Unit note: [[Chapter 5 - Graph Traversal]] · Answers: [[Chapter 5 - Quiz - Answers]]

## Medium

**M1.** According to the chapter, what is the primary advantage of adjacency lists over adjacency matrices for most graph algorithms?
A. Adjacency lists make it faster to test whether a specific edge (i,j) exists
B. Adjacency lists use O(n+m) space instead of O(n²), and traverse the whole graph in Θ(m+n) instead of Θ(n²)
C. Adjacency lists are always faster to insert or delete an edge from
D. Adjacency lists only work for undirected graphs

**M2.** What is the only structural difference between the breadth-first search and depth-first search algorithms, per Section 5.8?
A. BFS uses recursion; DFS cannot be implemented recursively
B. The container used to store discovered-but-unprocessed vertices: a queue for BFS, a stack for DFS
C. DFS only works on directed graphs
D. BFS requires an adjacency matrix; DFS requires an adjacency list

## Hard

**H1.** Why does an undirected graph's depth-first search only ever produce tree edges and back edges, never "cross" edges to unrelated vertices?
A. Cross edges are possible, but the book ignores them for simplicity
B. All vertices reachable from a given vertex v are fully expanded before the traversal from v finishes, which structurally rules out an edge to an already-finished, unrelated vertex
C. Cross edges only happen in weighted graphs
D. Undirected graphs never have more than one connected component

**H2.** In the articulation-vertex algorithm (Section 5.9.2), what does it mean when `reachable_ancestor[v] == v`?
A. v is definitely not an articulation vertex
B. No back edge from v's subtree reaches any ancestor of v at all, meaning the edge (parent[v], v) is a bridge, and parent[v] is an articulation vertex (v is too, unless v is a leaf)
C. v is the root of the DFS tree
D. v has no children in the DFS tree

## Very Hard

**V1.** Consider the strongly-connected-components algorithm's `low[v]` update rule: it updates `low[x]` on a **cross** edge `(x,y)` only if `scc[y] == -1` (y's component not yet assigned). Why is this restriction necessary, given that `low[x]` is freely updated on any **back** edge?
A. It isn't necessary — cross edges could update low[x] unconditionally without any correctness issue
B. A cross edge to a vertex already assigned to a *finished* component cannot help reach back toward x's own ancestors (there's no path back out of an already-closed component), whereas a back edge to a discovered-but-unprocessed ancestor is still "live" and can always extend reachability
C. The restriction exists purely for performance, not correctness
D. Cross edges never occur in directed graphs, so this case is unreachable

**V2.** Both of this chapter's war stories (Moore's Law, Getting the Graph) and Chapter 1's counter-example discipline share an underlying theme even though they're about different specific issues. What is that shared theme?
A. That greedy algorithms are always the right choice for graph problems
B. That correctness and efficiency both require active verification against structure you might be tempted to ignore — whether that's checking a heuristic against an adversarial instance (Ch. 1) or checking whether your data structure's asymptotic behavior (not just its today-sized performance) matches the scale your problem will actually reach (Ch. 5)
C. That Mathematica is a poor choice of language for any serious algorithm work
D. That war stories are more important than the algorithms themselves
