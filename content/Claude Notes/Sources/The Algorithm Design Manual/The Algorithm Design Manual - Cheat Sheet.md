---
title: "The Algorithm Design Manual — Cheat Sheet"
tags: [book-notes, algorithms, algorithm-design-manual, cheat-sheet]
status: done
---

# The Algorithm Design Manual — Cheat Sheet
One-page quick reference across the whole book. MOC: [[The Algorithm Design Manual - MOC]].

## Core complexity classes (Chapter 2)
`1 ≪ log n ≪ n ≪ n log n ≪ n² ≪ n³ ≪ 2ⁿ ≪ n!`
- **O(f)**: upper bound. **Ω(f)**: lower bound. **Θ(f)**: tight bound (both). **o(f)**: strict upper bound ("better than").
- Adding Big-Oh terms → keep the max. Multiplying by a constant → discard the constant.
- Worst-case is the default because it's easy to calculate and "distressingly likely to happen."

## Data structures at a glance (Chapter 3, Catalog Ch 12)
| Structure | Search | Insert | Delete | Notes |
|---|---|---|---|---|
| Unsorted array | O(n) | O(1) | O(1)* | *needs a pointer to the item |
| Sorted array | O(log n) | O(n) | O(n) | binary search works |
| Singly-linked list | O(n) | O(1) | O(n) | delete needs predecessor |
| Doubly-linked list | O(n) | O(1) | O(1)* | *given a pointer to the node |
| Binary search tree (unbalanced) | O(h) | O(h) | O(h) | h can be O(n) worst case |
| Balanced BST (red-black, splay) | O(log n) | O(log n) | O(log n) | height always O(log n) |
| Hash table (chaining) | O(1) expected | O(1) | O(1) | O(n) worst case on bad hash |
| Binary heap (priority queue) | — | O(log n) | O(log n) min | O(n) to build from scratch |
| Union-find (union-by-size + path compression) | O(α(n)) | — | — | α = inverse Ackermann, effectively ≤4 |

## Sorting & searching (Chapter 4, Catalog Ch 14)
| Algorithm | Time | Space | Notes |
|---|---|---|---|
| Selection sort | Θ(n²) | O(1) | simplest, always quadratic |
| Insertion sort | O(n²), O(n) best | O(1) | fast on nearly-sorted data; good under n≈100 |
| Heapsort | O(n log n) | O(1) | in-place, no worst-case blowup |
| Mergesort | Θ(n log n) | O(n) | stable, needs extra space |
| Quicksort | O(n log n) expected, O(n²) worst | O(log n) | fastest in practice (cache locality); randomize the pivot |
| Binary search | O(log n) | O(1) | needs sorted input |
| Comparison-sort lower bound | Ω(n log n) | — | decision-tree argument, n! leaves |

**Rule of thumb** (Catalog 14.1): insertion sort under ~100 items; an O(n log n) algorithm beyond that; external-memory sort past ~5,000,000 items.

## Graphs — traversal (Chapter 5, Catalog Ch 15)
| Task | Algorithm | Time |
|---|---|---|
| Shortest path, unweighted | BFS | O(n+m) |
| Connected components | BFS or DFS | O(n+m) |
| Two-coloring / bipartiteness | BFS | O(n+m) |
| Cycle detection | DFS (back edge found) | O(n+m) |
| Articulation vertices / bridges | DFS + low-link | O(n+m) |
| Topological sort | DFS, reverse finish order | O(n+m) |
| Strongly connected components | DFS + low-link (Tarjan-style) | O(n+m) |

## Graphs — weighted (Chapter 6, Catalog Ch 15)
| Task | Algorithm | Time |
|---|---|---|
| MST | Prim's (dense) | O(n²) naive, O(m log n) with heap |
| MST | Kruskal's (sparse) | O(m log m) |
| Shortest path, nonnegative weights | Dijkstra's | O((n+m) log n) with heap |
| Shortest path, negative weights OK, no negative cycles | Bellman-Ford | O(nm) |
| All-pairs shortest path | Floyd-Warshall | O(n³) |
| Transitive closure | Floyd-Warshall variant | O(n³) |
| Bipartite matching | reduce to network flow | O(flow · (n+m)) |
| Max flow | Ford-Fulkerson / Edmonds-Karp (shortest augmenting path) | O(nm²) / O(n³) augmentations |

**Max-flow-min-cut theorem**: max s-t flow = min s-t cut weight.

## Combinatorial search & heuristics (Chapter 7)
- **Backtracking** = exact, DFS-based enumeration with 5 hooks: `is_a_solution`, `construct_candidates`, `process_solution`, `make_move`, `unmake_move`.
- **Pruning**: cost-bound (stop once worse than best found) + symmetry pruning (fix a canonical start).
- **Practical backtracking range**: roughly 15 ≤ n ≤ 50, problem-dependent.
- **Random sampling**: good when acceptable solutions are common, or the space has no "getting warmer" structure.
- **Local search / hill climbing**: fast, but stuck at the first local optimum — no escape mechanism.
- **Simulated annealing**: accepts worsening moves with probability `e^(-Δ/kT)`; cooling schedule `T_k = α·T_{k-1}`, α ∈ [0.8, 0.99].

## Dynamic programming (Chapter 8)
Three-step recipe: (1) formulate a recurrence, (2) bound distinct subproblem parameters polynomially, (3) specify a safe (acyclic) evaluation order.
- **Principle of optimality**: a DP state must be optimally extendable using *only* the state reached so far — not the history of how you got there. (Violating this is the classic DP correctness bug — see Ch 8's longest-simple-path counter-example.)
- **Edit distance**: `D[i,j] = min(D[i-1,j-1]+sub, D[i,j-1]+1, D[i-1,j]+1)`. O(nm) time/space, O(n+m) with Hirschberg's trick.
- **Needs an inherent left-to-right order** (strings, sequences, polygons, trees) to stay polynomial — without one, the state space usually explodes.

## Intractability & approximation (Chapter 9)
- **P** = poly-time solvable. **NP** = poly-time verifiable. **NP-complete** = NP-hard ∩ NP. **NP-hard** = at least as hard as all of NP (may not even be in NP).
- **Reduction direction for hardness proofs**: known-hard problem → your problem (never the reverse).
- **4 go-to source problems** for reductions: 3-SAT (default), Integer Partition (numeric), Vertex Cover (selection), Hamiltonian Path (ordering).
- **Known approximation results**: Vertex Cover 2x (greedy matching), Euclidean TSP 2x (MST-DFS-shortcut), Set Cover Θ(log n) (greedy), Maximum Acyclic Subgraph 2x (best-of-two-orderings).
- **P vs NP**: unresolved, Clay Millennium Prize Problem.

## The book's own 5-step design checklist (Chapter 10)
1. **Understand the problem** — exact input/output, a hand-worked small instance, optimal vs. "close enough," typical size, speed needs.
2. **Try brute force, then a simple heuristic** — and hunt for counter-examples against the heuristic (Ch 1 discipline).
3. **Check the catalog** (Part II) — browse pictures, check keywords, search the web.
4. **Look for a solvable special case** — and ask why it doesn't generalize.
5. **Match a standard paradigm** — sorting, divide-and-conquer, DP, the right data structure, randomization, LP, or recognize NP-completeness.

## Counter-example hunting tactics (Chapter 1 — reused throughout)
Think small · think exhaustively · hunt for the weakness · go for a tie · seek extremes.

## The 7 combinatorial objects for modeling (Chapter 1, Section 1.4)
Permutations (arrangements/orderings) · Subsets (selections) · Trees (hierarchy) · Graphs (arbitrary relationships) · Points (geometric locations) · Polygons (geometric regions) · Strings (character sequences).

## War story index (all 17, by chapter)
| Chapter | War story | One-line lesson |
|---|---|---|
| 1 | Psychic Modeling | Validate your model against a small hand-worked example before building the algorithm |
| 2 | Mystery of the Pyramids | Algorithmic speedup dwarfs hardware speedup |
| 3 | Stripping Triangulations | Combine a priority queue + dictionary to beat O(n²) |
| 3 | String 'em Up | Escalate BST → hash table → suffix tree as query patterns demand |
| 4 | Give me a Ticket on an Airplane | Exploit pre-sorted input with a priority queue instead of materializing all pairs |
| 4 | Skiena for the Defense | For huge files, disk I/O dominates — not comparison count |
| 5 | I was a Victim of Moore's Law | A simpler O(n²) structure is fine until scale outgrows it |
| 5 | Getting the Graph | Even reading input can become accidentally quadratic |
| 6 | Nothing but Nets | Model the real metric (L∞) correctly, not just the familiar one (Euclidean) |
| 6 | Dialing for Documents | Reduce ambiguous decoding to a shortest-path-over-DAG problem |
| 7 | Covering Chessboards | Prune cheap/approximate checks before expensive/exact ones |
| 7 | Only it is Not a Radio | Recognize when your model (2-part matching) doesn't fit (3+ part problems) and switch (bin packing) |
| 7 | Annealing Arrays | A cost function needs fine-grained partial-progress signal, not just the final goal |
| 7 | Going Nowhere Fast | Load-balance parallel work by estimated cost, not equal input size |
| 8 | Evolution of the Lobster | Non-crossing structure is what makes DP's independent-subproblem split valid |
| 8 | What's Past is Prolog | An ordering constraint bounds exponential groupings down to C(n,2) runs |
| 8 | Text Compression for Bar Codes | DP beat hand-tuned greedy heuristics by ~8% on average |
| 9 | Hard Against the Clock | Live NP-completeness proof via 3-SAT reduction |
| 9 | And Then I Failed | Split-vertex trick reduces a new problem to vertex cover |

## Related
- [[The Algorithm Design Manual - MOC]]
- [[The Algorithm Design Manual - Canvas]]
- [[The Algorithm Design Manual - Links]]
- [[The Algorithm Design Manual - Flashcards|Flashcards]]
