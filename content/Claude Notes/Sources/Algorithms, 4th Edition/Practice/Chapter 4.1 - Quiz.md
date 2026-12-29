---
title: "Chapter 4.1 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 4.1 — Quiz
Unit note: [[Chapter 4.1 - Undirected Graphs]] · Answers: [[Chapter 4.1 - Quiz - Answers]]

## Medium

**M1.** Which graph representation does the book use throughout the chapter, and why?
A. Adjacency matrix, for O(1) edge-existence checks
B. Adjacency lists, because typical applications involve huge sparse graphs
C. A flat edge list, for simplicity
D. Adjacency sets, for O(log V) operations

**M2.** In the adjacency-list representation, how many times does each undirected edge appear in the data structure?
A. Once
B. Twice
C. V times
D. It depends on the edge's degree

**M3.** What is the key difference between DFS and BFS in terms of data structure used for the "frontier"?
A. DFS uses a queue, BFS uses a stack
B. DFS uses a stack (via recursion), BFS uses a queue
C. Both use the same structure; only the starting vertex differs
D. DFS uses a priority queue, BFS uses a stack

**M4.** What does the `CC` class's `id(v)` method return?
A. The degree of vertex v
B. A unique identifier for vertex v
C. The connected-component number (0 to count()-1) that v belongs to
D. The distance from v to the nearest other vertex

**M5.** Why does `SymbolGraph` need two passes over the input file?
A. To detect duplicate edges
B. The first pass builds the name-to-index symbol table (needed to know V before building Graph); the second adds the actual edges
C. Java requires reading text files twice for correctness
D. To support parallel edges

## Hard

**H1.** A `Cycle` detector naively flags "any edge to an already-marked vertex" as a cycle, without excluding the parent. What happens on a simple tree (acyclic) graph?
A. It correctly reports no cycle
B. It falsely reports a cycle on every edge, since each edge is walked twice and the second traversal always finds the other endpoint marked
C. It throws a StackOverflowError
D. It works correctly only for bipartite graphs

**H2.** Why is union-find described as "online" while DFS-based `CC` is not?
A. Union-find requires an internet connection to run; DFS does not
B. Union-find can answer connectivity queries correctly even while edges are still being added, in near-constant time per operation; DFS-based `CC` must see the entire graph before its first query is valid
C. DFS is always faster in practice, making "online" irrelevant
D. Union-find cannot recover an actual path, which is why it's called "online"

**H3.** For the movie/performer graph built by `SymbolGraph` from `movies.txt`, why does BFS (not DFS) correctly compute someone's "Kevin Bacon number"?
A. BFS happens to run faster on bipartite graphs
B. The Kevin Bacon number is defined as the fewest number of movie-hops, which is exactly what BFS guarantees (Proposition B) and DFS does not
C. DFS cannot run on bipartite graphs at all
D. BFS is required because the graph has parallel edges

**H4.** What is the asymptotic running time of `CC`'s constructor, and why?
A. O(V), since it only visits each vertex once
B. O(V + E), since each adjacency-list entry (2E of them) is examined exactly once across all the DFS calls, plus O(V) for the vertex loop
C. O(V log V), due to the union-find-like bookkeeping
D. O(E²), since every edge must be compared to every other edge

**H5.** Two drawings of the same vertex/edge set can look completely different (different layouts) yet represent the exact same graph. What does this imply about any graph algorithm's correctness?
A. Graph algorithms must account for vertex coordinates to be correct
B. A correct graph algorithm's output must depend only on the vertex/edge set, never on how the graph happens to be drawn or laid out
C. Different drawings imply different connected-component counts
D. DFS and BFS will produce different results depending on the drawing

## Very Hard

**V1.** Consider a graph that is a single long path of a million vertices (0-1-2-...-999999), implemented with the book's plain recursive DFS. What is the most realistic practical risk?
A. None — DFS is always safe regardless of graph shape
B. A StackOverflowError, since each recursive call adds a stack frame and the recursion depth equals the path length
C. An infinite loop, since DFS cannot terminate on a path graph
D. Incorrect results, since DFS cannot handle graphs with more than 1000 vertices

**V2.** A graph has two connected components, and you run `DepthFirstPaths` with source `s` in component A, then query `pathTo(t)` for a `t` in component B. What happens?
A. It throws a NullPointerException
B. `hasPathTo(t)` returns false and `pathTo(t)` returns null, since t was never marked during the DFS from s
C. It returns a path via a nonexistent bridge edge
D. It triggers a StackOverflowError

**V3.** Combining BFS's shortest-path guarantee with the bipartite structure of `movies.txt`: if performer X's Kevin Bacon number (number of movies on the shortest connecting chain) is exactly 3, how many graph *edges* does the shortest BFS path from Bacon to X contain?
A. 3 edges
B. 6 edges, since the path alternates performer\u2192movie\u2192performer\u2192movie\u2192performer\u2192movie\u2192performer, crossing 2 edges per movie-hop
C. 9 edges
D. The edge count can't be determined from the Bacon number alone

**V4.** Why can't `TwoColor`'s simple DFS-based approach be directly generalized to efficiently decide 3-colorability (can the graph be properly colored with 3 colors)?
A. It can be generalized trivially by just using 3 boolean arrays instead of 1
B. General k-colorability for k ≥ 3 is NP-complete, so no efficient (polynomial-time) algorithm analogous to the simple 2-coloring DFS is known to exist
C. DFS cannot be used for any graph coloring problem
D. 3-colorability only applies to directed graphs
