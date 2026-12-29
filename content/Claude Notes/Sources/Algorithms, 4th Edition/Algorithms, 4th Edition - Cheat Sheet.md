---
title: "Algorithms, 4th Edition - Cheat Sheet"
tags: [book-notes, cheat-sheet, reference, algorithms]
---

# Algorithms, 4th Edition — Cheat Sheet

One-page, low-prose quick reference, organized by section.

## 1.1 — Basic Programming Model
See [[Chapter 1.1 - Basic Programming Model]] for full explanations.

| Term | One-line definition |
|---|---|
| Static method | Behavior not tied to an object instance; `public static` |
| Binary search | Halve the search range each step; `O(log N)` on a sorted array |
| Recursion | A method calling itself, with a base case to terminate |
| API | The set of operations a data type/library exposes to clients |

## 1.2 — Data Abstraction
See [[Chapter 1.2 - Data Abstraction]] for full explanations.

| Term | One-line definition |
|---|---|
| Abstract data type (ADT) | A data type defined by its operations, independent of implementation |
| Instance variable | Per-object state field |
| Immutable type | Once constructed, state never changes (e.g., `String`, `Point2D`) |
| `equals()`/`compareTo()` contracts | Reflexive, symmetric, transitive — required for correct use in collections |

## 1.3 — Bags, Queues, and Stacks
See [[Chapter 1.3 - Bags, Queues, and Stacks]] for full explanations.

| Term | One-line definition |
|---|---|
| Bag | Unordered collection, add-only, iterable |
| Queue (FIFO) | First-in-first-out; `enqueue`/`dequeue` |
| Stack (LIFO) | Last-in-first-out; `push`/`pop` |
| Linked-list implementation | `O(1)` per operation, no resizing needed |
| Resizing-array implementation | Amortized `O(1)` per operation via doubling/halving |

## 1.4 — Analysis of Algorithms
See [[Chapter 1.4 - Analysis of Algorithms]] for full explanations.

| Term | One-line definition |
|---|---|
| Tilde approximation | `~f(N)`: leading term only, ignoring lower-order terms |
| Order of growth | The function class (`log N`, `N`, `N log N`, `N²`, `2^N`, ...) describing worst-case cost |
| Doubling test | Empirically estimate order of growth by measuring time ratios as N doubles |
| Amortized analysis | Average cost per operation over a worst-case sequence, not any single operation |

## 1.5 — Case Study: Union-Find
See [[Chapter 1.5 - Case Study — Union-Find]] for full explanations.

| Term | One-line definition |
|---|---|
| Dynamic connectivity | Online queries: are these two sites connected? |
| Quick-find | `O(1)` find, `O(N)` union |
| Quick-union | `O(N)` worst-case find/union (tall trees) |
| Weighted quick-union | Always attach smaller tree under larger root; `O(log N)` |
| Path compression | Flatten tree during find; near-`O(1)` amortized with weighting |

## 2.1 — Elementary Sorts
See [[Chapter 2.1 - Elementary Sorts]] for full explanations.

| Term | One-line definition |
|---|---|
| Selection sort | Repeatedly select the minimum remaining; `O(N²)` always |
| Insertion sort | Insert each element into its sorted position among those processed; `O(N²)` worst, fast on nearly-sorted input |
| Shellsort | Insertion sort with decreasing gap sequence; sub-quadratic |
| Inversion | A pair out of order; insertion sort's cost is proportional to inversion count |

## 2.2 — Mergesort
See [[Chapter 2.2 - Mergesort]] for full explanations.

| Term | One-line definition |
|---|---|
| Mergesort | Divide, recursively sort halves, merge; `O(N log N)` guaranteed |
| Merge | Combine two sorted subarrays into one sorted array, `O(N)` |
| Stability | Equal elements keep their relative input order |
| Bottom-up mergesort | Iterative, non-recursive variant merging successively larger subarrays |

## 2.3 — Quicksort
See [[Chapter 2.3 - Quicksort]] for full explanations.

| Term | One-line definition |
|---|---|
| Partitioning | Rearrange so pivot is in its final sorted position, smaller left, larger right |
| Quicksort | Partition, then recursively sort both sides; `O(N log N)` average, `O(N²)` worst |
| Randomized pivot | Shuffle before sorting (or pick a random pivot) to avoid worst-case input patterns |
| 3-way partitioning | Dutch National Flag scheme; linear time on arrays with many duplicate keys |

## 2.4 — Priority Queues
See [[Chapter 2.4 - Priority Queues]] for full explanations.

| Term | One-line definition |
|---|---|
| Binary heap | Complete binary tree, heap-ordered, array-backed (1-indexed) |
| Swim | Restore heap order upward after insertion |
| Sink | Restore heap order downward after removing the max/min |
| Heapsort | In-place `O(N log N)` sort using a binary heap |

## 2.5 — Applications (Sorting)
See [[Chapter 2.5 - Applications]] for full explanations.

| Term | One-line definition |
|---|---|
| Comparator | Alternate ordering, decoupled from a type's natural `compareTo()` |
| Order statistics / selection | Find the k-th smallest without fully sorting (quickselect) |
| Duplicate removal via sort | Sort then scan adjacent pairs — turns an all-pairs problem into a linear scan |

## 3.1 — Symbol Tables
See [[Chapter 3.1 - Symbol Tables]] for full explanations.

| Term | One-line definition |
|---|---|
| Symbol table / map | Key-value store supporting `put`/`get`/`delete` |
| `BinarySearchST` | Sorted-array-backed; `O(log N)` get, `O(N)` put (shifting) |
| Ordered symbol table | Also supports `min`/`max`/`floor`/`ceiling`/`rank`/`select` |

## 3.2 — Binary Search Trees
See [[Chapter 3.2 - Binary Search Trees]] for full explanations.

| Term | One-line definition |
|---|---|
| BST | Binary tree with the BST invariant: left < node < right |
| Height-dependent cost | `O(height)` per operation; worst case `O(N)` on sorted-order insertion |
| Hibbard deletion | Classic (not perfectly balanced-preserving) BST delete via successor swap |

## 3.3 — Balanced Search Trees
See [[Chapter 3.3 - Balanced Search Trees]] for full explanations.

| Term | One-line definition |
|---|---|
| 2-3 tree | Nodes with 1 or 2 keys, perfectly balanced by construction |
| Red-black BST | Binary-tree encoding of a 2-3 tree via colored "glue" links |
| Left-leaning convention | Red links always lean left — simplifies the implementation significantly |
| Rotation / color flip | The three local operations maintaining red-black invariants on insert |

## 3.4 — Hash Tables
See [[Chapter 3.4 - Hash Tables]] for full explanations.

| Term | One-line definition |
|---|---|
| Hash function | Maps a key to an array index; uniform distribution is the goal |
| Separate chaining | Each array slot holds a linked list (or similar) of colliding entries |
| Linear probing | Open addressing: on collision, scan forward for the next empty slot |
| Load factor | `N/M` (items / table size); keep below ~0.5 for linear probing |

## 3.5 — Applications (Symbol Tables)
See [[Chapter 3.5 - Applications]] for full explanations.

| Term | One-line definition |
|---|---|
| Inverted index | Word → list of documents containing it |
| Sparse vector/matrix | Symbol-table-backed representation storing only nonzero entries |
| Dictionary client | Lookup/reverse-lookup tool built directly on a symbol table |

## 4.1 — Undirected Graphs
See [[Chapter 4.1 - Undirected Graphs]] for full explanations.

| Term | One-line definition |
|---|---|
| Adjacency list | Per-vertex list of neighbors; the standard sparse-graph representation |
| DFS | Depth-first search; marks reachable vertices, `O(V+E)` |
| BFS | Breadth-first search; finds shortest path (fewest edges) from a source |
| Connected components | Maximal sets of mutually reachable vertices |

## 4.2 — Directed Graphs
See [[Chapter 4.2 - Directed Graphs]] for full explanations.

| Term | One-line definition |
|---|---|
| Digraph | Graph with directed edges; reachability is asymmetric |
| Topological sort | Linear order respecting all edge directions; exists iff the digraph is a DAG |
| Strongly connected components | Maximal sets of mutually reachable vertices (Kosaraju-Sharir: two DFS passes) |
| Cycle detection | DFS with an on-stack marker array |

## 4.3 — Minimum Spanning Trees
See [[Chapter 4.3 - Minimum Spanning Trees]] for full explanations.

| Term | One-line definition |
|---|---|
| MST | Minimum-total-weight tree connecting all vertices |
| Cut property | The minimum-weight crossing edge of any cut is in some MST |
| Prim's algorithm | Grow one tree, always add the minimum-weight crossing edge |
| Kruskal's algorithm | Process edges by increasing weight, add if no cycle (union-find) |

## 4.4 — Shortest Paths
See [[Chapter 4.4 - Shortest Paths]] for full explanations.

| Term | One-line definition |
|---|---|
| Edge relaxation | If going through this edge improves a vertex's known distance, update it |
| Dijkstra's algorithm | Nonnegative weights; greedily finalize the closest unvisited vertex each step |
| DAG shortest paths | Relax edges in topological order; linear time, works with negative weights |
| Bellman-Ford | Handles negative weights (no negative cycles); relax all edges, V-1 passes |

## 5.1 — String Sorts
See [[Chapter 5.1 - String Sorts]] for full explanations.

| Term | One-line definition |
|---|---|
| LSD radix sort | Sort fixed-length strings right-to-left by digit, using key-indexed counting |
| MSD radix sort | Sort variable-length strings left-to-right by digit, recursively |
| 3-way string quicksort | Partition by one character at a time (less/equal/greater); handles variable lengths well |

## 5.2 — Tries
See [[Chapter 5.2 - Tries]] for full explanations.

| Term | One-line definition |
|---|---|
| R-way trie | Each node has R children (one per alphabet character); fast but space-heavy |
| TST (ternary search trie) | 3 children per node (less/equal/greater); space-efficient trie alternative |
| `longestPrefixOf` | Find the longest dictionary key that's a prefix of a given string |

## 5.3 — Substring Search
See [[Chapter 5.3 - Substring Search]] for full explanations.

| Term | One-line definition |
|---|---|
| Brute-force search | Try every alignment; `O(NM)` worst case |
| KMP | Precompute a DFA/failure function to avoid re-scanning text on mismatch; `O(N)` |
| Boyer-Moore | Scan right-to-left, skip using the mismatched character's last occurrence |
| Rabin-Karp | Rolling hash; compare hashes, verify on match; good for multi-pattern search |

## 5.4 — Regular Expressions
See [[Chapter 5.4 - Regular Expressions]] for full explanations.

| Term | One-line definition |
|---|---|
| NFA | Nondeterministic finite automaton; multiple simultaneous active states |
| Thompson's construction | Build an NFA directly from a regex's structure (digraph of ε-transitions + match transitions) |
| Simulating nondeterminism | Track the *set* of all reachable states after each character, deterministically |

## 5.5 — Data Compression
See [[Chapter 5.5 - Data Compression]] for full explanations.

| Term | One-line definition |
|---|---|
| Run-length encoding | Encode repeated-character runs as (count) rather than the literal repeats |
| Huffman coding | Variable-length, prefix-free codes by frequency; optimal for a known distribution |
| LZW | Fixed-length codewords for a dynamically-built dictionary of growing substrings |
| Prefix-free code | No codeword is a prefix of another — enables unambiguous decoding |

## 6.1 — Event-Driven Simulation
See [[Chapter 6.1 - Event-Driven Simulation]] for full explanations.

| Term | One-line definition |
|---|---|
| Event-driven simulation | Advance time directly to the next predicted collision, not in fixed small steps |
| Priority queue of events | Ordered by predicted collision time; the core data structure |
| Lazy invalidation | Leave stale events on the PQ; check validity only when dequeued |
| `timeToHit()` | Returns `+infinity` when no collision is predicted |

## 6.2 — B-Trees
See [[Chapter 6.2 - B-Trees]] for full explanations.

| Term | One-line definition |
|---|---|
| Page / probe | A contiguous external block; the first access to it (the cost unit) |
| B-tree of order M | Multiway balanced tree, M/2 to M-1 key-link pairs per node |
| Internal vs. external node | Routing-only key copies vs. the actual stored data |
| Proposition B | `log_M N` to `log_(M/2) N` probes — effectively constant for large M |

## 6.3 — Suffix Arrays
See [[Chapter 6.3 - Suffix Arrays]] for full explanations.

| Term | One-line definition |
|---|---|
| Suffix array | All of a string's suffixes, sorted; found via a single sort + linear scan |
| `lcp(i)` | Longest common prefix length between adjacent sorted suffixes |
| Longest repeated substring | The longest `lcp` anywhere in the sorted suffix array |
| KWIC | Keyword-in-context search via `rank()` + `startsWith` over a contiguous block |

## 6.4 — Network-Flow Algorithms
See [[Chapter 6.4 - Network-Flow Algorithms]] for full explanations.

| Term | One-line definition |
|---|---|
| Flow network | Edge-weighted digraph, positive capacities, single source/sink |
| Augmenting path | No full forward edges, no empty backward edges — flow can still increase |
| Residual network | Encodes remaining capacity (forward) + undoable flow (backward); BFS finds augmenting paths |
| Maxflow-mincut theorem | Maxflow value always exactly equals mincut capacity |

## 6.5 — Reductions
See [[Chapter 6.5 - Reductions]] for full explanations.

| Term | One-line definition |
|---|---|
| Reduction | A reduces to B if an algorithm for B (via transform-solve-transform-back) solves A |
| Problem-solving model | Useful in its own right + efficient algorithms exist + many problems reduce to it |
| Bipartite matching → maxflow | Source/sink with capacity-1 edges; integrality guarantees a clean matching |
| Linear programming | The "parent" model — shortest paths and maxflow both reduce to it |

## 6.6 — Intractability
See [[Chapter 6.6 - Intractability]] for full explanations.

| Term | One-line definition |
|---|---|
| NP | All search problems (solutions polynomial-time *certifiable*) — "N" = nondeterminism |
| P | All search problems solvable in worst-case polynomial time |
| Poly-time reduction | Used to transfer hardness: if A is hard and A reduces to B, B is hard too |
| NP-complete | Every problem in NP poly-time reduces to it; solving one efficiently solves all of NP |
| Cook-Levin theorem | Boolean satisfiability is NP-complete — the foundational, non-reduction proof |
