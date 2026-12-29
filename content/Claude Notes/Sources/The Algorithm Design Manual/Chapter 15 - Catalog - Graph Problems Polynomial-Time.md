---
title: "Part II Catalog — Graph Problems: Polynomial-Time"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 15
tags: [book-notes, algorithms, algorithm-design-manual, catalog-reference]
status: done
---

# Chapter 15 — Catalog: Graph Problems: Polynomial-Time

> [!info] What this note is
> This is a **Part II catalog reference note**, not a full chapter-equivalent unit. Part II of *The Algorithm Design Manual* ("The Hitchhiker's Guide to Algorithms") catalogs roughly 75 standard algorithmic problem types across Chapters 14-19. Rather than giving each of those ~75 problems the full quotes/diagrams/ELI5/quiz/flashcard treatment used for Part I chapters, this project treats each top-level catalog chapter as **one compact reference note**: a one-line definition, input/output, the book's key practical discussion points, its own cross-references, and implementation pointers — for every problem in the chapter. Use this as a "which algorithm do I need" lookup, the way Skiena intends the catalog to be used.

Graph problems make up roughly one third of the entire catalog, and this chapter covers only the ones with efficient (polynomial-time) algorithms — the harder, NP-complete graph formulations live in Chapter 16. Throughout, n is the vertex count and m the edge count. This chapter leans heavily on Part I's graph-traversal foundations (DFS/BFS in Ch 5, weighted graph algorithms in Ch 6), since almost every polynomial-time graph algorithm here is DFS/BFS or a greedy/flow technique built on top of it.

---

### 15.1 Connected Components
**Definition:** Identify the pieces of a graph where two vertices are in the same piece iff a path connects them.
**Input/Output:** Input — a directed or undirected graph G. Output — a partition of vertices into components.
**Key facts / practical notes:**
- Found via a single DFS/BFS pass in O(n+m) — restart the search from any unvisited vertex, incrementing the component number each time.
- Directed graphs have two distinct notions: *weakly* connected (ignoring edge direction) vs. *strongly* connected (directed path exists in both directions between every pair) — the one-way-street vs. two-way-street analogy.
- Strong connectivity: the classic two-pass algorithm reverses all edges and checks reachability from the same start vertex in both directions; full strongly-connected-components extraction uses a linear-time DFS-finishing-order algorithm (Kosaraju/Tarjan-style).
- Testing connectivity is cheap and should be a routine sanity check before running any other graph algorithm — silent bugs appear when algorithms are run on a disconnected graph unexpectedly.
- Biconnected components (cutting edges at a single vertex) are also found in linear time via DFS.
**Related problems:** [[#15.8 Edge and Vertex Connectivity|Edge/vertex connectivity]], [[#15.4 Shortest Path|Shortest path]].
**Implementation pointers:** Boost Graph Library (connected + strongly connected components); LEDA (plus bi-/triconnected components); JUNG, JGraphT (Java).

### 15.2 Topological Sorting
**Definition:** Find a linear ordering of a DAG's vertices consistent with all its edges.
**Input/Output:** Input — a directed acyclic graph (DAG) G=(V,E). Output — a vertex ordering where every edge (i,j) has i before j.
**Key facts / practical notes:**
- Only DAGs can be topologically sorted (any cycle is a contradiction); every DAG has at least one valid ordering, and often many (n! for n unconstrained jobs).
- Standard O(n+m) algorithm: repeatedly peel off source vertices (in-degree 0), delete their outgoing edges, repeat. Equivalent alternative: order by decreasing DFS finishing time.
- Models precedence-constrained task scheduling directly — any topological order is a valid linear extension respecting constraints.
- Counting *all* linear extensions is #P-complete (even harder than NP-hard); listing them all is backtracking-based and can be exponential.
- If your graph isn't acyclic, you must first remove a feedback vertex/edge set (itself NP-complete) — a quick-and-dirty heuristic deletes the offending edge/vertex as soon as the topological-sort algorithm gets stuck.
**Related problems:** [[#14.1 Sorting|Sorting (Ch 14)]], feedback edge/vertex set (Ch 16).
**Implementation pointers:** Boost Graph Library; LEDA; JDSL / JGraphT (Java); Combinatorial Object Server (linear extension generation).

### 15.3 Minimum Spanning Tree
**Definition:** Find the minimum-weight subset of edges that forms a tree spanning all vertices.
**Input/Output:** Input — a weighted graph G=(V,E). Output — edge subset E′⊂E of minimum total weight connecting all of V.
**Key facts / practical notes:**
- "MST is the mother of all network design problems" — classic application is minimum-wire telephone/network layout.
- Also useful for: clustering (delete the longest MST edges to reveal natural clusters), approximating hard problems (Steiner tree, TSP), and as a textbook example that greedy algorithms can be provably optimal.
- Three classic algorithms: **Kruskal's** (sort edges, add cheapest edge that doesn't create a cycle, via union-find; O(m lg m), good for sparse graphs), **Prim's** (grow a tree from one vertex, always adding the cheapest fringe edge; O(n²) naively, faster with better heaps; good for dense graphs), **Borůvka's** (merge each tree's cheapest outgoing edge in parallel rounds; O(m log n), historically first — 1926).
- Unweighted graphs: any spanning tree is already an MST — just run DFS/BFS.
- Geometric MST (points in the plane): compute via the Delaunay triangulation rather than the full O(n²) distance graph, for O(n lg n).
- Minimizing the *maximum degree* of a spanning tree is NP-complete (it's Hamiltonian path in disguise when degree ≤ 2).
**Related problems:** Steiner tree, traveling salesman problem (Ch 16).
**Implementation pointers:** Boost Graph Library; LEDA; JDSL (Java); Combinatorica (Mathematica).

### 15.4 Shortest Path
**Definition:** Find the lowest-cost path between two vertices in an edge-weighted graph.
**Input/Output:** Input — edge-weighted graph G, source s, target t. Output — the shortest s→t path (or distance).
**Key facts / practical notes:**
- Surprisingly broad applications beyond routing: image segmentation (cheapest boundary path through a pixel grid), speech recognition (best phoneme-to-word interpretation path), and locating a graph's "center" vertex.
- **Dijkstra's algorithm** is the default for single-source shortest paths on non-negative weights (O(n²) naive, O(m + n lg n) with Fibonacci heaps).
- Unweighted graphs: plain BFS is simpler and faster than Dijkstra.
- Negative edge weights: need **Bellman-Ford** instead of Dijkstra; negative cycles make shortest path undefined (you can loop forever to shrink the cost) — and naively offsetting weights to make them positive does NOT fix this, since it biases Dijkstra toward fewer-edge paths.
- DAGs: shortest (and longest) path is solvable in linear time via one pass in topological order — most dynamic-programming problems are secretly shortest-path-on-a-DAG. Longest path in a DAG matters for critical-path scheduling (14.9).
- All-pairs shortest path: run Dijkstra n times, or use **Floyd-Warshall** (O(n³) DP, simpler to code, handles negative edges but not negative cycles). The same matrix gives graph girth (shortest cycle), eccentricity, radius, diameter, and center.
**Related problems:** [[#15.9 Network Flow|Network flow]], motion planning (Ch 17).
**Implementation pointers:** Andrew Goldberg's MLB (C++, high-performance for non-negative integer weights); Boost Graph Library (Dijkstra, Bellman-Ford, Johnson's); LEDA; JGraphT (Java).

### 15.5 Transitive Closure and Reduction
**Definition:** Transitive closure adds all implied reachability edges; transitive reduction removes all edges redundant for reachability.
**Input/Output:** Input — directed graph G=(V,E). Output — closure: G′ with edge (i,j) iff a path i→j exists in G. Reduction: smallest G′ preserving the same reachability.
**Key facts / practical notes:**
- Closure answers "can I reach x from y?" in O(1) after preprocessing — the canonical example is spreadsheet dependency propagation (which cells must recompute when cell i changes), and database query optimization generally.
- Three algorithms: n separate BFS/DFS traversals (O(n(n+m)), simplest, good on sparse graphs); **Warshall's algorithm** (O(n³), structurally identical to Floyd's shortest-path algorithm, with a 1-bit-per-entry storage optimization); repeated matrix multiplication (O(lg n) matrix multiplications via fast exponentiation).
- Can be sped up by first collapsing each strongly connected component to a single node, since every vertex in an SCC reaches exactly the same external vertices.
- Transitive *reduction*: finding the smallest reduction using only original edges is NP-complete in general (reduces to Hamiltonian cycle on fully strongly-connected graphs); a practical O(n³) exact algorithm exists if arbitrary new edges are allowed, but a simple heuristic (collapse SCCs to cycles, test-and-delete redundant edges) usually suffices and is used heavily in graph-drawing to reduce visual clutter.
**Related problems:** [[#15.1 Connected Components|Connected components]], [[#15.4 Shortest Path|Shortest path]].
**Implementation pointers:** Boost Graph Library; LEDA (both closure and reduction); Combinatorica (Mathematica, plus transitive-reduction display of partial orders).

### 15.6 Matching
**Definition:** Find the largest (or max-weight) set of edges such that no vertex is incident to more than one.
**Input/Output:** Input — a (weighted) graph G=(V,E). Output — a maximum matching E′⊆E.
**Key facts / practical notes:**
- "A very powerful piece of algorithmic magic" — classic applications: assigning workers to tasks, stable marriage/pairing problems, and even string-shuffling (synthetic biology application cited in the book).
- Bipartite matching is both the most common case and the easiest to solve — reduces directly to network flow (15.9); Hopcroft-Karp's augmenting-path algorithm runs in O(√n·m), faster than a generic flow reduction.
- **Berge's theorem**: a matching is maximum iff it contains no augmenting path (an alternating out-of-M/in-M path) — this is the correctness basis for every matching algorithm.
- General (non-bipartite) graphs are harder because augmenting paths can form odd-length cycles ("blossoms"), impossible in bipartite graphs; Edmonds' blossom algorithm handles this, O(n³) via Gabow's implementation.
- Weighted bipartite matching needs the Hungarian algorithm (O(n(m + n lg n))), a genuinely different technique from unweighted matching.
- Maximum matching size equals minimum vertex cover size in bipartite graphs — this is why vertex cover and independent set are solvable in polynomial time on bipartite graphs even though they're NP-complete in general.
**Related problems:** [[#15.7 Eulerian Cycle/Chinese Postman|Eulerian cycle]], [[#15.9 Network Flow|Network flow]].
**Implementation pointers:** CSA, BIM (Goldberg et al., weighted/unweighted bipartite); Blossom IV (min-weight perfect matching); LEDA, GOBLIN (bipartite + general); Stanford GraphBase (Hungarian algorithm demo).

### 15.7 Eulerian Cycle/Chinese Postman
**Definition:** Find the shortest tour that visits every edge of a graph at least once.
**Input/Output:** Input — graph G=(V,E). Output — a closed walk traversing every edge (exactly once if an Eulerian cycle exists, else with minimal repeats).
**Key facts / practical notes:**
- Classic applications: garbage truck/snowplow/postal routes, and exhaustively testing every link of a telephone menu system.
- Clean existence tests: an undirected graph has an Eulerian cycle iff connected and every vertex has even degree; a directed graph has one iff strongly connected and in-degree = out-degree at every vertex (variants exist for Eulerian *paths*, allowing two odd/imbalanced vertices).
- Construction is linear time once existence is confirmed: find edge-disjoint cycles via DFS, splice them together at shared vertices.
- When the graph isn't naturally Eulerian (the real-world case), the **Chinese postman problem** — minimize total length of a tour covering every edge at least once — reduces to finding a minimum-weight perfect matching between the graph's odd-degree (undirected) or imbalanced (directed) vertices, then adding shortest paths between matched pairs to make the graph Eulerian.
- Directed Chinese postman reduces to bipartite matching (easier); undirected needs general (non-bipartite) matching.
- Named for the 1962 Chinese mathematician Mei-Ko Kwan who posed the postal-route version; traces back to Euler's 1736 Königsberg bridges problem, the founding problem of graph theory.
**Related problems:** [[#15.6 Matching|Matching]], Hamiltonian cycle (Ch 16).
**Implementation pointers:** Thimbleby's directed Chinese postman (Java); GOBLIN (directed + undirected Chinese postman); LEDA (Eulerian cycle + matching + shortest paths, composable).

### 15.8 Edge and Vertex Connectivity
**Definition:** Find the smallest set of edges (or vertices) whose removal disconnects the graph, or separates a specific pair of vertices.
**Input/Output:** Input — graph G, optionally vertices s,t. Output — the minimum cut size (and/or the cut set itself).
**Key facts / practical notes:**
- Models network reliability directly: vertex connectivity = fewest switching stations a saboteur must hit to split a network; edge connectivity = fewest wires/cables to cut.
- Vertex connectivity ≤ edge connectivity ≤ minimum vertex degree, always.
- **Biconnected** graphs have no single-vertex cut point (articulation vertex); a **bridge** is the single-edge analog. Both found in linear time via DFS (same family of algorithms as 15.1's SCC extraction).
- Both edge and vertex connectivity reduce to **network flow** (15.9): the max flow between any two vertices equals the min edge cut separating them; **Menger's theorem** gives the analogous vertex-disjoint-paths characterization for vertex connectivity (via a vertex-splitting graph transformation).
- The theoretically fastest min-cut algorithms today are randomized, contraction-based (Karger's algorithm), not flow-based.
- Splitting a graph into roughly equal-sized pieces with a small cut (graph partition) is a related but NP-complete problem (Ch 16), with good heuristics available.
**Related problems:** [[#15.1 Connected Components|Connected components]], [[#15.9 Network Flow|Network flow]], graph partition (Ch 16).
**Implementation pointers:** MINCUTLIB (Chekuri et al., flow + contraction methods); Boost Graph Library (edge connectivity); GOBLIN, LEDA (both edge and vertex connectivity, bi-/triconnected components).

### 15.9 Network Flow
**Definition:** Find the maximum (or minimum-cost) flow routable from a source to a sink subject to edge capacity constraints.
**Input/Output:** Input — directed graph G with edge capacities, source s, sink t. Output — a maximum (or min-cost) feasible flow.
**Key facts / practical notes:**
- "Applications of network flow go far beyond plumbing" — shipping/logistics, communications bandwidth allocation, and it's the computational engine behind bipartite matching, shortest path, and edge/vertex connectivity (all reduce to flow).
- Two primary problem classes: **maximum flow** (heaviest flow respecting capacities) and **minimum-cost flow** (cheapest way to push a target amount of flow, given per-edge costs).
- Multiple sources/sinks: just add a super-source/super-sink. Multicommodity flow (distinct source-destination pairs that can't be merged) is solvable by LP if fractional flow is allowed, but *integral* multicommodity flow is NP-complete even with only 2 commodities.
- Two algorithm families: augmenting-path methods (repeatedly find and add a positive-capacity path) and preflow-push methods (relax the flow-conservation constraint temporarily, push flow locally) — preflow-push is faster in practice and used in the best modern codes.
- Always use an existing high-performance implementation rather than hand-rolling flow algorithms — engineering effort for good performance is substantial.
**Related problems:** Linear programming (Ch 13); [[#15.6 Matching|Matching]], [[#15.8 Edge and Vertex Connectivity|Edge/vertex connectivity]].
**Implementation pointers:** HIPR, PRF (Goldberg, max flow); CS (Goldberg, min-cost flow); GOBLIN, LEDA (both flow types); DIMACS Implementation Challenge codes.

### 15.10 Drawing Graphs Nicely
**Definition:** Draw a graph so as to accurately and legibly reflect its structure.
**Input/Output:** Input — graph G. Output — a 2D drawing (vertex positions + edge routing).
**Key facts / practical notes:**
- Inherently ill-defined ("nice" is aesthetic), but has measurable proxy criteria: fewer edge crossings, smaller area, shorter edges, better angular resolution, target aspect ratio — these criteria conflict with each other, and optimizing any nonempty subset is typically NP-complete.
- Dense graphs (e.g. K100 ≈ 5,000 edges) simply cannot be drawn legibly on a normal display — know when to give up on "nice" and instead summarize/filter.
- Straight-line drawings are simplest; orthogonal polyline drawings (axis-aligned segments with bend points) work better for circuit-diagram-style graphs.
- If the graph has a natural application-specific layout (e.g. real geography for a road network), use it — it will beat any generic algorithm.
- Quick-and-dirty baseline: evenly space vertices on a circle (guarantees no crossing near the center, since no 3 points are collinear); improve with simulated annealing over vertex order.
- The standard general-purpose heuristic is **force-directed / spring-embedding**: attractive force (∝ log distance) between adjacent vertices, repulsive force (∝ distance) between all pairs, iterate to equilibrium.
**Related problems:** [[#15.11 Drawing Trees|Drawing trees]], [[#15.12 Planarity Detection and Embedding|Planarity testing]].
**Implementation pointers:** GraphViz (the book's default recommendation); Boost Graph Library (delegates to GraphViz); Tom Sawyer Software, yFiles, iLOG JViews (commercial); Pajek (social networks); Combinatorica (Mathematica).

### 15.11 Drawing Trees
**Definition:** Produce a legible drawing of a tree.
**Input/Output:** Input — tree T (acyclic graph). Output — a 2D drawing.
**Key facts / practical notes:**
- First decide **rooted** (hierarchy — family trees, file systems, parse trees; draw to reflect ancestor/descendant structure) vs. **free** (no inherent hierarchy — e.g. an MST; pick/compute a center vertex as a "faux-root" if a rooted-style drawing is wanted anyway).
- Trees are always planar — but full planar-drawing machinery (15.12) is overkill; purpose-built tree layouts are simpler.
- **Ranked embeddings**: root at top, recursively partition the page into per-subtree vertical strips below it — good for showing hierarchy depth, but strips get cramped for deep/unbalanced trees.
- **Radial embeddings**: root/center in the middle, subtrees get angular sectors — better space utilization and more natural for free trees; concentric circles show distance-from-center.
- A tree's center (1 or 2 adjacent vertices, minimizing max distance to any other vertex) is found in linear time by iteratively trimming leaves.
- Under certain aesthetic criteria, optimal tree layout is itself NP-complete.
**Related problems:** [[#15.10 Drawing Graphs Nicely|Drawing graphs]], [[#15.12 Planarity Detection and Embedding|Planar drawings]].
**Implementation pointers:** GraphViz; Tom Sawyer Software, yFiles, iLOG JViews (commercial); Combinatorica (radial + rooted embeddings).

### 15.12 Planarity Detection and Embedding
**Definition:** Determine whether a graph can be drawn with no crossing edges, and if so produce such a drawing.
**Input/Output:** Input — graph G. Output — yes/no (planarity), plus a crossing-free embedding if planar.
**Key facts / practical notes:**
- Planar graphs are provably sparse: Euler's formula gives |E| ≤ 3|V| − 6, guaranteeing a vertex of degree ≤5 always exists — the basis for many faster algorithms on planar graphs specifically.
- Road networks and printed-circuit-board layouts are inherently planar since they're defined by physical surface constraints.
- Planarity *testing* and planarity *embedding* (actually constructing the drawing) are both solvable in linear time, but the standard DFS-based algorithms are intricate — use an existing implementation rather than writing your own.
- Naive incremental embedding algorithms can cram many vertices into a small region; better algorithms guarantee a planar-grid embedding on a (2n−4)×(n−2) grid to bound this.
- For non-planar graphs, minimizing crossing number is NP-complete; a practical heuristic extracts a large planar subgraph, embeds it, then reinserts remaining edges minimizing new crossings — works well for "almost planar" graphs (road networks with overpasses, multilayer PCBs).
- In practice a relatively rare need: the book notes planarity testing was among the least-visited pages of its companion Algorithm Repository.
**Related problems:** [[#15.10 Drawing Graphs Nicely|Drawing graphs]], [[#15.11 Drawing Trees|Drawing trees]].
**Implementation pointers:** LEDA (linear-time planarity testing + straight-line planar-grid embedding; returns an obstructing Kuratowski subgraph as a certificate of nonplanarity).

---

## Cross-reference map

```mermaid
graph TD
  DFSBFS["Ch 5: DFS/BFS"] --> CC["15.1 Connected Components"]
  DFSBFS --> Topo["15.2 Topological Sorting"]
  CC --> SCC_Note["Strongly/weakly connected, biconnected"]
  Topo --> Sched["14.9 Job Scheduling"]
  WeightedGraphAlgos["Ch 6: Weighted graph algorithms"] --> MST["15.3 MST"]
  WeightedGraphAlgos --> SP["15.4 Shortest Path"]
  SP --> TransClosure["15.5 Transitive Closure/Reduction"]
  CC --> TransClosure
  SP --> Flow["15.9 Network Flow"]
  Flow --> Match["15.6 Matching"]
  Flow --> Connectivity["15.8 Edge/Vertex Connectivity"]
  CC --> Connectivity
  Match --> Euler["15.7 Eulerian Cycle / Chinese Postman"]
  DrawG["15.10 Drawing Graphs"] --> DrawT["15.11 Drawing Trees"]
  DrawG --> Planar["15.12 Planarity Detection"]
  DrawT --> Planar
```

| Problem | Leans on (Part I) | Feeds into |
|---|---|---|
| 15.1 Connected Components | Ch 5 DFS/BFS | 15.5, 15.8 |
| 15.2 Topological Sorting | Ch 5 DFS | 14.9 Job Scheduling |
| 15.3 Minimum Spanning Tree | Ch 6 greedy/union-find | Steiner tree, TSP (Ch 16) |
| 15.4 Shortest Path | Ch 6 Dijkstra/Floyd | 15.9, motion planning (Ch 17) |
| 15.5 Transitive Closure/Reduction | 15.1, 15.4 | database query optimization |
| 15.6 Matching | 15.9 Network Flow | 15.7, 14.9 Job Scheduling |
| 15.7 Eulerian Cycle/Chinese Postman | 15.6 Matching | route planning |
| 15.8 Edge/Vertex Connectivity | 15.9 Network Flow, Ch 5 DFS | network reliability, graph partition (Ch 16) |
| 15.9 Network Flow | Ch 13 linear programming | 15.6, 15.8 |
| 15.10 Drawing Graphs Nicely | — | 15.11, 15.12 |
| 15.11 Drawing Trees | 15.10 | — |
| 15.12 Planarity Detection | Ch 5 DFS, 15.10 | — |

## Claude's pick

For a working engineer, the three most practically useful entries here are:
1. **15.4 Shortest Path** — Dijkstra/Floyd-Warshall show up constantly disguised as other problems (routing, dependency resolution, "best interpretation" scoring), and the decision tree here (weighted vs. unweighted, negative weights, DAG, all-pairs) is the fastest way to pick the right tool without over-engineering.
2. **15.9 Network Flow** — because so much else in this chapter (matching, connectivity) literally reduces to it; recognizing "this is a flow problem" is the single highest-leverage modeling skill in the chapter.
3. **15.6 Matching** — bipartite matching's practical reach (task assignment, resource allocation, even string problems) is wider than it first looks, and Hopcroft-Karp is fast enough to just use directly rather than approximate.

## Related
- [[The Algorithm Design Manual - MOC]]
- [[Chapter 14 - Catalog - Combinatorial Problems]]
