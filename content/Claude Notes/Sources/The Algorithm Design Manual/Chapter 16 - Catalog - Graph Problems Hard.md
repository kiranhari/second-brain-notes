---
title: "Part II Catalog — Graph Problems: Hard Problems"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 16
tags: [book-notes, algorithms, algorithm-design-manual, catalog-reference]
status: done
---

# Chapter 16 — Catalog: Graph Problems: Hard Problems

> [!note] What this note is
> This is a **Part II catalog reference note**, not a full-recipe chapter unit. Part II of *The Algorithm Design Manual* catalogs roughly 75 reference problems across chapters 15–21; per this project's scoping decision, each top-level catalog chapter gets ONE compact reference note here rather than a full-recipe note per individual problem. Each entry below captures the problem's one-line definition, input/output, the book's real discussion (applications, hardness results, approximation guarantees), its own cross-references, and implementation pointers — enough to recognize the problem in the wild and know where to go next, not a standalone tutorial.

Skiena opens the chapter bluntly: unlike Chapter 15 (polynomial-time graph problems), **every problem here is NP-complete except graph isomorphism**, whose complexity status is still open. His recommended references for working with NP-complete problems generally: Garey & Johnson's catalog of 400+ NP-complete problems, the Compendium of NP Optimization Problems (Crescenzi & Kann), Vazirani's and Hochbaum's approximation-algorithms texts, and Gonzalez's handbook.

### 16.1 Clique
**Definition**: Find the largest complete subgraph (every pair of vertices connected).
**Input/Output**: Graph G=(V,E) → largest S⊂V such that all x,y∈S have (x,y)∈E.
**Key facts / practical notes**
- Real applications: IRS tax-fraud detection (large cliques in a "suspiciously similar returns" graph), social-network cluster detection.
- NP-complete, and provably hard to approximate even within a factor of n^(1/2−ε) (Håstad) — "about as hard as a problem in this book can get."
- Maximal (not maximum) clique via greedy highest-degree-first insertion runs in O(n+m) — easy but no size guarantee.
- Planar graphs cap at clique size 4 (cliques >4 break planarity), enabling constant-time local checks.
- Karp's 1972 reduction ties clique, vertex cover, and independent set together — a heuristic/solver for one works (via complement/transformation) for all three.
**Related problems**: [[#16.2 Independent Set|Independent Set]], [[#16.3 Vertex Cover|Vertex Cover]].
**Implementation pointers**: Cliquer (C, exact branch-and-bound), DIMACS 2nd Implementation Challenge codes (dfmax.c, dmclique.c), GOBLIN (branch-and-bound, graphs up to 150–200 vertices).

### 16.2 Independent Set
**Definition**: Find the largest set of vertices with no edge between any pair.
**Input/Output**: Graph G=(V,E) → largest S⊆V such that no edge has both endpoints in S.
**Key facts / practical notes**
- Applications: facility dispersion (franchise placement without cannibalizing sales), coding theory (max code size under a confusion/noise graph), scheduling.
- Complement of clique: max independent set in G = max clique in G's complement — same algorithms apply.
- Each color class in a vertex coloring is an independent set; the largest color class from any coloring heuristic is a usable independent-set heuristic.
- Dual to graph matching (max vertex set with no shared edge vs. max edge set with no shared vertex) — sometimes easier to reformulate as matching.
- Solvable in linear time on trees (strip leaves, add to set, delete neighbors, repeat) and efficiently on bipartite graphs.
**Related problems**: [[#16.1 Clique|Clique]], [[#16.7 Vertex Coloring|Vertex Coloring]], [[#16.3 Vertex Cover|Vertex Cover]].
**Implementation pointers**: Same clique-finding codes (complement the graph); GOBLIN ("stable sets"); GRASP heuristics (ACM Algorithm 787).

### 16.3 Vertex Cover
**Definition**: Find the smallest set of vertices touching every edge.
**Input/Output**: Graph G=(V,E) → smallest S⊂V such that every (x,y)∈E has x∈S or y∈S.
**Key facts / practical notes**
- Special case of set cover (restricted because each edge belongs to exactly 2 vertex-subsets) — "a relative lightweight among NP-complete problems."
- V−S of a vertex cover S is exactly an independent set, so the two problems are equivalent (minimizing S = maximizing V−S).
- Simple highest-degree-first heuristic can be lg(n) times worse than optimal, but a maximal-matching-based heuristic (take both endpoints of every edge in a maximal matching) guarantees ≤2× optimal — and no better than a 1.1666-factor approximation is possible (Håstad), with the long-open question being whether a better-than-2-factor algorithm exists at all.
- Related but distinct: dominating set (cover all vertices via adjacency, solvable via greedy set-cover to within Θ(lg n)) and edge cover (cover all vertices with few edges, solvable efficiently via maximum matching).
**Related problems**: [[#16.2 Independent Set|Independent Set]], set cover (Ch. 18).
**Implementation pointers**: Clique-finding codes (complement + exclude clique vertices); COVER (stochastic local search); JGraphT (greedy + 2-approximation heuristics).

### 16.4 Traveling Salesman Problem
**Definition**: Find the minimum-cost cycle visiting every vertex exactly once.
**Input/Output**: Weighted graph G → minimum-cost Hamiltonian cycle.
**Key facts / practical notes**
- "The most notorious NP-complete problem" — applications in routing/logistics and tool-path optimization (e.g., circuit-board soldering robots).
- Key diagnostic questions: unweighted (→ reduces to Hamiltonian cycle)? Triangle inequality satisfied (geometric instances always do; air fares famously don't)? Points or graph given? Repeat visits allowed (solve via all-pairs shortest path reduction)? Symmetric or asymmetric (ATSP is much harder; a reduction converts ATSP→STSP at 2× the vertices)?
- Heuristics, roughly best-to-cheapest-effort: MST + DFS walk (≤2× optimal under triangle inequality, ~15-20% over in practice, O(n lg n) for planar points); furthest-point insertion (~5-10% over optimal); k-opt / Kernighan-Lin local refinement (3-opt usually within a few percent).
- Christofides' heuristic guarantees ≤1.5× optimal on Euclidean graphs (O(n³), bottlenecked by min-weight perfect matching). PTAS exist for Euclidean TSP (Arora, Mitchell) — 1+ε approximation in polynomial time, though mainly of theoretical interest.
- Exact solving (cutting-plane / branch-and-bound) has scaled from 42 cities (1954) to over 15,000+ cities (Concorde) — "if the stakes are high enough," but they rarely are.
**Related problems**: [[#16.5 Hamiltonian Cycle|Hamiltonian Cycle]], minimum spanning tree (Ch. 15), convex hull (Ch. 17).
**Implementation pointers**: Concorde ("the clear choice" — solved 106/110 TSPLIB instances, largest at 15,112 cities); TSPLIB (standard hard-instance library); tspsolve (C++, heuristic + optimal, up to ~100 points).

### 16.5 Hamiltonian Cycle
**Definition**: Find a cycle through all vertices using only existing graph edges, each vertex visited exactly once.
**Input/Output**: Graph G=(V,E) → tour using edges of G visiting every vertex exactly once.
**Key facts / practical notes**
- Special case of TSP: assign distance 1 to real edges, 2 to non-edges in a derived graph G′ — G has a Hamiltonian cycle iff G′ has a TSP tour of cost n.
- Longest path/cycle in a general graph is NP-complete even on restrictive graph classes, but longest path in a DAG is solvable in linear time (same algorithm as shortest path in a DAG, with min replaced by max).
- Sufficiently dense graphs are guaranteed Hamiltonian (e.g., every vertex with degree ≥ n/2).
- Watch for vertex-tour vs. edge-tour confusion: Eulerian cycles (visit every edge) have fast algorithms, unlike Hamiltonian cycle — sometimes a problem can be reformulated from one to the other (e.g., de Bruijn sequences).
- Must-check precondition: a graph with an articulation vertex (cut vertex) cannot be Hamiltonian — verify biconnectivity before expensive backtracking search.
**Related problems**: Eulerian cycle (Ch. 15), [[#16.4 Traveling Salesman Problem|Traveling Salesman Problem]].
**Implementation pointers**: Reduces to TSP solvers — Concorde; Vandegriend's Hamiltonian-cycle-specific solver (from his master's thesis).

### 16.6 Graph Partition
**Definition**: Split vertices into m roughly equal-sized groups minimizing the total edge cost crossing group boundaries.
**Input/Output**: Weighted graph G=(V,E), integers k and m → partition of V into m roughly equal subsets with total cross-cut cost ≤k.
**Key facts / practical notes**
- Applications: divide-and-conquer load balancing, clustering, parallelizing finite-element methods (minimizing inter-partition communication).
- Minimum cut set (unbalanced, solvable via network flow) is easy; *balanced* graph partition is NP-complete.
- Special structure gives free wins: trees always have a single-vertex separator splitting off ≤n/2 vertices (linear time via DFS); planar graphs always have an O(√n)-vertex separator leaving no component >2n/3 (the planar separator theorem).
- Maximum cut (NP-complete, Karp 1972) has a best known 0.878-factor approximation via semidefinite programming (Goemans-Williamson); a random partition already expects to cut half the edges.
- Standard heuristic: initial partition (random or problem-specific), then iteratively move vertices across the cut when beneficial (Kernighan-Lin / Fiduccia-Mattheyses style), plus spectral bisection (second-lowest eigenvector of the graph Laplacian) for a good starting point.
**Related problems**: Edge/vertex connectivity (Ch. 15), network flow (Ch. 15).
**Implementation pointers**: Chaco (Kernighan-Lin + spectral); METIS (scales to 1M+ vertices; parallel and hypergraph variants); Scotch; JOSTLE.

### 16.7 Vertex Coloring
**Definition**: Color vertices with the fewest colors so that no edge connects two same-colored vertices.
**Input/Output**: Graph G=(V,E) → coloring of V minimizing colors used, with (i,j)∈E always differently colored.
**Key facts / practical notes**
- Canonical application: compiler register allocation (vertices = variables, edges = overlapping live ranges; colors = registers).
- Bipartite testing (2-colorable) is easy: DFS coloring opposite-of-parent, O(n+m); failure to 2-color means an odd cycle exists.
- Four-color theorem: every planar graph is 4-colorable (Appel & Haken, 1976) — yet deciding if 3 colors suffice is still NP-complete for planar graphs. A simple 6-coloring algorithm for planar graphs exploits the guaranteed degree-≤5 vertex.
- Brook's theorem: chromatic number ≤ Δ(G)+1, with equality only for odd cycles and complete graphs.
- Computing the exact chromatic number is NP-complete and provably hard to approximate; incremental heuristics (highest-degree-first, Brélaz's dynamic saturation-degree heuristic) plus color interchange are the practical tools.
**Related problems**: [[#16.2 Independent Set|Independent Set]], [[#16.8 Edge Coloring|Edge Coloring]].
**Implementation pointers**: DSATUR (via Culberson's and Trick's graph-coloring pages); Boost Graph Library (greedy incremental); GraphCol (tabu search + simulated annealing); GOBLIN; Combinatorica (Mathematica).

### 16.8 Edge Coloring
**Definition**: Color edges with the fewest colors so that no two same-colored edges share a vertex.
**Input/Output**: Graph G=(V,E) → edge coloring minimizing colors, no shared-vertex edges sharing a color.
**Key facts / practical notes**
- Applications: scheduling non-conflicting simultaneous meetings/rounds — explicitly the NFL's weekly schedule-construction problem.
- Vizing's theorem: any graph needs at most Δ+1 colors (Δ = max vertex degree) — and the proof is constructive, giving an O(nmΔ) algorithm. Since every coloring needs ≥Δ colors, this pins the answer to within 1.
- Deciding whether Δ colors (rather than Δ+1) suffice is NP-complete — "hardly seems worth the effort to worry about it."
- Reducible to vertex coloring via the line graph L(G) (one vertex per edge of G, connected if the original edges share a vertex) — but Vizing's constructive theorem is the better-informed route, since it's a direct reward for recognizing the problem as edge coloring rather than defaulting to vertex coloring.
- Bipartite graphs are edge-colorable in polynomial time exactly with Δ colors.
**Related problems**: [[#16.7 Vertex Coloring|Vertex Coloring]], scheduling (Ch. 14/Ch. 1).
**Implementation pointers**: Yan Dong's C++ implementation of Vizing's theorem (Stony Brook algorithm repository); GOBLIN; Combinatorica (line-graph + vertex-coloring route).

### 16.9 Graph Isomorphism
**Definition**: Find a vertex mapping showing two graphs are structurally identical.
**Input/Output**: Graphs G and H → mapping f from V(G) to V(H) such that (x,y)∈E(G) iff (f(x),f(y))∈E(H).
**Key facts / practical notes**
- Applications: deduplicating graph collections, chemical-structure/substructure matching, symmetry detection (automorphisms — K_n has n! automorphisms, a random graph typically has just the identity).
- Complexity status genuinely open — not known to be in P, not known to be NP-complete. Along with integer factorization, one of the few major algorithmic problems with unresolved rough complexity (conjectured to sit strictly between P and NP-complete).
- In practice, usually not hard: backtracking over vertex relabelings, sped up massively by first partitioning vertices into equivalence classes using invariants independent of labeling — vertex degree, the all-pairs shortest-path distance multiset per vertex, or counts of length-k paths (powers of the adjacency matrix).
- Subgraph isomorphism and induced subgraph isomorphism are both harder than plain isomorphism (and are themselves NP-complete — clique and Hamiltonian cycle are special cases).
- Tree isomorphism is solvable efficiently (linear time) via a leaves-inward labeling process; planar graph isomorphism and bounded-max-degree graph isomorphism also have polynomial algorithms.
**Related problems**: Shortest path (Ch. 15), string matching (Ch. 18).
**Implementation pointers**: nauty (the benchmark tool — tests most <100-vertex graphs in well under a second, also computes automorphism groups and canonical labelings); VFLib (graph/subgraph isomorphism); GraphGrep (graph-database mining).

### 16.10 Steiner Tree
**Definition**: Find the smallest tree connecting a required subset of vertices, allowed to use extra (Steiner) points.
**Input/Output**: Graph G=(V,E), subset T⊆V → smallest tree connecting all vertices of T.
**Key facts / practical notes**
- Applications: network/wiring design (minimum wire to connect sites), VLSI circuit design, phylogenetic tree construction (an evolutionary-biology special case).
- Differs from MST in being allowed to introduce new intermediate connection points to shorten the tree; when T=V it reduces exactly to MST, and for |T|=2 it reduces to shortest path — yet the general problem is NP-hard under a broad range of restrictions.
- Geometric Steiner points have strict structure: degree exactly 3 with 120° angles between edges (Euclidean) vs. degree ≤4 with 90°-multiple angles (rectilinear, for wiring restricted to horizontal/vertical runs).
- Strong, well-characterized approximation via MST: the Gilbert-Pollak ratio guarantees Steiner tree / MST ≥ √3/2 ≈ 0.866 (Euclidean, proven by Du & Hwang after 20 years open), and ≥2/3 (rectilinear) — in practice the easy-to-compute MST is usually within a few percent of optimal, and can be further refined by inserting Steiner points wherever MST edges meet at <120°.
**Related problems**: Minimum spanning tree (Ch. 15), shortest path (Ch. 15).
**Implementation pointers**: GeoSteiner ("almost certainly the best code" for geometric instances, solves to optimality up to 10,000 points); FLUTE (fast rectilinear); PHYLIP / PAUP (phylogenetic tree construction, 20+ algorithms).

### 16.11 Feedback Edge/Vertex Set
**Definition**: Find the smallest set of edges (or vertices) whose removal makes a directed graph acyclic.
**Input/Output**: (Directed) graph G → smallest edge set E′ or vertex set V′ whose deletion leaves an acyclic graph.
**Key facts / practical notes**
- Also called the maximum acyclic subgraph problem. Applications: resolving cyclic precedence constraints in job scheduling, eliminating race conditions in circuit design, ranking tournament players by deleting the minimum set of "upset" edges to get a clean topological order.
- NP-complete on directed graphs for both edge and vertex variants.
- Practical heuristic: pick a vertex ordering (e.g., by in-degree minus out-degree, or recursively by in/out neighbor placement), delete every arc going the "wrong" direction — at least half of all arcs must go one way or the other for any ordering, so keeping the smaller violating set bounds you to ≤50% of edges.
- Feedback vertex set from a feedback edge solution reduces to vertex cover (cover the identified back edges with few vertices).
- Undirected graphs are a fundamentally different (easier) case for the edge version: minimum feedback edge set size is exactly |E|−(n−c) where c = number of connected components, and DFS back edges already constitute a minimum feedback edge set. The undirected feedback *vertex* set problem remains NP-complete; a BFS find-shortest-cycle-and-delete loop is the standard heuristic.
**Related problems**: Topological sort (Ch. 15), [[#16.3 Vertex Cover|Vertex Cover]].
**Implementation pointers**: No dedicated library cited by name beyond the heuristic constructions above; vertex-cover solvers (§16.3) apply to the derived feedback-vertex-set subproblem.

## Cross-reference map

```mermaid
graph LR
    subgraph "Complement / equivalence"
        Clique["16.1 Clique"] -- "complement graph" --> IS["16.2 Independent Set"]
        IS -- "V minus S" --> VC["16.3 Vertex Cover"]
    end
    IS -- "color classes" --> VCol["16.7 Vertex Coloring"]
    VCol -- "line graph" --> EC["16.8 Edge Coloring"]
    VC -- "covers back-edges of" --> FS["16.11 Feedback Edge/Vertex Set"]
    TSP["16.4 TSP"] -- "unweighted special case" --> HC["16.5 Hamiltonian Cycle"]
    TSP -. "MST heuristic basis" .-> ST["16.10 Steiner Tree"]
    GP["16.6 Graph Partition"] -. "max-cut variant" .-> GP
    GI["16.9 Graph Isomorphism"] -. "subgraph special cases" .-> Clique
    GI -. "subgraph special cases" .-> HC
    Ch9["Chapter 9: Intractable Problems (NP-completeness)"] -.->|"Karp's reduction web"| Clique
    Ch9 -.-> IS
    Ch9 -.-> VC
    Ch9 -.-> HC
    Ch9 -.-> TSP
```

All eleven problems here are NP-complete except graph isomorphism (open). Karp's original 1972 reduction (discussed in Chapter 9) is the backbone connecting clique, independent set, vertex cover, Hamiltonian cycle, and TSP — proving one hard automatically implicates the others, and a decent heuristic for one is usually portable to its relatives via the complement/equivalence transformations noted above.

## Claude's pick

1. **16.4 Traveling Salesman Problem** — the most practically encountered of the eleven; the book's own diagnostic checklist (triangle inequality? symmetric? geometric?) is directly reusable for routing/logistics work, and Concorde is a genuinely deployable tool.
2. **16.3 Vertex Cover** — the "lightest" NP-complete problem here, with a dead-simple, provably-2-approximate heuristic (maximal matching) that is easy to implement from scratch when no library is at hand.
3. **16.7 Vertex Coloring** — register allocation and scheduling-by-coloring come up constantly in systems work; Brélaz's heuristic plus color interchange is implementable in an afternoon and performs well in practice despite zero worst-case guarantees.

## Related
[[The Algorithm Design Manual - MOC]]
[[Chapter 17 - Catalog - Computational Geometry]]
