---
title: "Grokking Algorithms - Cheat Sheet"
tags: [book-notes, cheat-sheet, reference, algorithms]
---

# Grokking Algorithms — Cheat Sheet

One-page, low-prose quick reference, organized by chapter.

## 1 — Introduction to Algorithms
See [[Chapter 1 - Introduction to Algorithms]] for full explanations.

| Term | One-line definition |
|---|---|
| Algorithm | A step-by-step procedure for solving a task |
| Binary search — `O(log n)` | Repeatedly halves a *sorted* list's search range |
| Simple (linear) search — `O(n)` | Checks elements one at a time; no sorting required |
| Big O notation | Measures growth of operation count vs. input size n, worst case |
| 5 common run times | `O(log n)`, `O(n)`, `O(n log n)`, `O(n²)`, `O(n!)` |
| Traveling salesperson — `O(n!)` | Brute-force tries every city permutation; unsolved exactly at scale |

## 2 — Selection Sort
See [[Chapter 2 - Selection Sort]] for full explanations.

| Term | One-line definition |
|---|---|
| Array | Contiguous memory, O(1) indexed reads, O(n) insert/delete |
| Linked list | Scattered memory + pointers, O(n) reads, O(1) insert/delete (with a reference) |
| Selection sort — `O(n²)` | Repeatedly scans remaining list for the extreme element |

## 3 — Recursion
See [[Chapter 3 - Recursion]] for full explanations.

| Term | One-line definition |
|---|---|
| Recursion | A function calling itself |
| Base case | The non-recursive branch that stops the recursion |
| Recursive case | The branch that calls itself again, moving toward the base case |
| Call stack | Automatic stack of in-progress function calls, one frame per call |
| Stack frame | Each call's own memory allocation for its own local variables |

## 4 — Quicksort
See [[Chapter 4 - Quicksort]] for full explanations.

| Term | One-line definition |
|---|---|
| Divide and conquer (D&C) | Find the base case, shrink the problem toward it each recursive call |
| Pivot | Element chosen to partition the array around |
| Quicksort — `O(n log n)` avg/best, `O(n²)` worst | Pick pivot → partition into less/greater → recurse on both |
| Quicksort vs. mergesort | Same avg class; quicksort usually faster in practice (smaller constant) |

## 5 — Hash Tables
See [[Chapter 5 - Hash Tables]] for full explanations.

| Term | One-line definition |
|---|---|
| Hash function | Maps any key to an array index; consistent + well-distributed |
| Hash table — `O(1)` avg, `O(n)` worst | Hash function + array; search/insert/delete |
| Collision | Two keys hash to the same slot — mathematically unavoidable |
| Separate chaining | This book's collision fix: a linked list per slot |
| Load factor | occupied slots ÷ total slots; resize (commonly double) once > 0.7 |

## 6 — Breadth-First Search
See [[Chapter 6 - Breadth-First Search]] for full explanations.

| Term | One-line definition |
|---|---|
| Graph | Nodes (vertices) + edges (connections) |
| Directed / undirected graph | One-way arrows vs. symmetric relationships |
| BFS — `O(V+E)` | Explores outward in rings via a queue; guarantees shortest hop-count path |
| Queue (FIFO) | Enqueue at back, dequeue from front — BFS's core structure |
| `searched` set | Prevents duplicate work and infinite loops on cyclic graphs |
| Topological sort | Orders a dependency graph so every node follows its dependencies |

## 7 — Trees
See [[Chapter 7 - Trees]] for full explanations.

| Term | One-line definition |
|---|---|
| Tree | Connected, acyclic, rooted graph |
| DFS | Descends into a branch immediately instead of queuing it; no shortest-path guarantee |
| Binary tree | Every node has at most two children (left, right) |
| Huffman coding | Builds a binary tree from character frequencies → variable-length, prefix-free codes |
| Prefix-free code | No codeword is a prefix of another — unambiguous decoding |

## 8 — Balanced Trees
See [[Chapter 8 - Balanced Trees]] for full explanations.

| Term | One-line definition |
|---|---|
| Binary search tree (BST) | left < node < right, recursively; O(height) per operation |
| Degenerate BST — `O(n)` height | Built from sorted input; collapses to a linked list |
| AVL tree — `O(log n)` | Self-balancing BST via rotations; balance factor kept in {−1,0,1} |
| Splay tree — amortized `O(log n)` | Self-adjusting; accessed node rotated up to root; good for temporal locality |
| B-tree | Multiway balanced tree; minimizes disk **seeks**, not comparisons; DB index default |

## 9 — Dijkstra's Algorithm
See [[Chapter 9 - Dijkstra's Algorithm]] for full explanations.

| Term | One-line definition |
|---|---|
| Weighted graph | Each edge carries a cost |
| Dijkstra's algorithm — `O(V²)` array-scan, `O((V+E) log V)` with a heap | Greedily finalize cheapest unprocessed node, relax its neighbors |
| Key invariant | Once a node is cheapest-unprocessed, no cheaper path to it appears later — **requires all weights ≥ 0** |
| Negative weights | Break the invariant; Dijkstra can finalize wrong; use Bellman–Ford instead (named, not implemented) |

## 10 — Greedy Algorithms
See [[Chapter 10 - Greedy Algorithms]] for full explanations.

| Term | One-line definition |
|---|---|
| Greedy algorithm | Pick the locally optimal choice at each step, never reconsider |
| Classroom scheduling | Greedy is provably exact here |
| Knapsack problem (greedy) | Greedy only approximates — can't see combinations beating one big item |
| Set-covering problem | Greedy — `O(n²)` approximation vs. brute force `O(2ⁿ)` |
| NP-hard / NP-complete | At least as hard as anything in NP / also verifiable in poly time |

## 11 — Dynamic Programming
See [[Chapter 11 - Dynamic Programming]] for full explanations.

| Term | One-line definition |
|---|---|
| Dynamic programming | Breaks a problem into subproblems, solves each once, builds a grid of answers |
| 0/1 knapsack (DP) — exact | `max(value without item, value of item + best value of remaining capacity)` |
| Fractional knapsack | Solved optimally by greedy instead — DP not needed |
| Longest common substring | Contiguous match; cell formula resets to 0 on mismatch |
| Longest common subsequence | Gaps allowed; cell formula carries forward `max(...)` on mismatch |

## 12 — K-Nearest Neighbors
See [[Chapter 12 - K-Nearest Neighbors]] for full explanations.

| Term | One-line definition |
|---|---|
| K-nearest neighbors (KNN) | Classify/predict from the k closest labeled points in feature space |
| Classification vs. regression | Majority vote → category, vs. average → number |
| Feature / feature extraction | Numeric measurement representing an item; turning raw data into a vector |
| Euclidean distance | `sqrt(sum((a_i - b_i)^2))` across all features |
| Training / validating | Fit on labeled data, then test against held-back known-correct data |

## 13 — Where to Go Next
See [[Chapter 13 - Where to Go Next]] for full explanations.

| Term | One-line definition |
|---|---|
| Linear regression | Fits a line to points to predict a continuous value |
| Inverted index | word → list of documents containing it; core of search engines |
| Fourier transform | Decomposes a signal into constituent frequencies |
| Parallel algorithms | Speedup capped by coordination overhead and Amdahl's law — never simply N× |
| map/reduce | Parallelism across machines; map transforms chunks, reduce combines |
| Bloom filter | Probabilistic set membership; false positives possible, false negatives impossible |
| HyperLogLog | Probabilistic distinct-count estimator, tiny memory footprint |
| Diffie–Hellman key exchange | Both sides derive an identical shared secret neither ever transmitted |
| Locality-sensitive hashing (Simhash) | Small input changes → small hash changes; near-duplicate detection |
| Min heap — `O(1)` peek, `O(log n)` extract | Smallest value always at the root; basis of heapsort and priority queues |
| Priority queue | Always serves highest-priority item next; speeds Dijkstra to `O((V+E) log V)` |
| Linear programming | Maximize/minimize a linear objective under linear constraints; solved via Simplex |

## Python construct quick-reference (from `Examples/`)

| Construct | Used in | What it's for |
|---|---|---|
| `collections.deque()` | `breadth_first_search.py` | O(1) append/popleft queue — BFS's FIFO structure |
| `heapq.heapify(list)` | `where_to_go_next.py`, `trees.py` | Turn a list into a min-heap in place, O(n) |
| `heapq.heappush(heap, item)` / `heapq.heappop(heap)` | `trees.py` (Huffman), `where_to_go_next.py` (min heap) | O(log n) insert / extract-min |
| `itertools.count()` | `trees.py` | Tie-breaker counter so heap comparisons never compare `Node` objects directly |
| `itertools.combinations(iterable, r)` | `greedy_set_cover.py` | Generate all r-subsets, for brute-force set-covering comparison |
| `math.inf` | `dijkstra.py`, `where_to_go_next.py` | Initial "unknown distance" sentinel in costs tables |
| `hashlib` | `hash_table.py` | A real (non-toy) hash function for the hash-table example |
| `bisect` (module, not used in `Examples/` but the book's real-world upgrade) | — | Production replacement for hand-rolled `binary_search` (ch. 1); O(log n) sorted-insert/search |

## If you're trying to do X, see technique Y in chapter

| Goal | Technique | Chapter |
|---|---|---|
| Find an item fast in a sorted list | Binary search | [[Chapter 1 - Introduction to Algorithms]] |
| Decide if your own code is "fast enough" at scale | Big O classification | [[Chapter 1 - Introduction to Algorithms]] |
| Choose between array and linked-list storage | Array vs. linked-list tradeoffs | [[Chapter 2 - Selection Sort]] |
| Sort a list in general-purpose code | Quicksort (or just call the language's built-in sort) | [[Chapter 4 - Quicksort]] |
| Break a problem into a smaller version of itself | Divide and conquer / recursion | [[Chapter 3 - Recursion]], [[Chapter 4 - Quicksort]] |
| Build O(1) average lookup/insert/delete | Hash table | [[Chapter 5 - Hash Tables]] |
| Find if A connects to B, or the fewest-hop path | Breadth-first search | [[Chapter 6 - Breadth-First Search]] |
| Compress data by frequency | Huffman coding | [[Chapter 7 - Trees]] |
| Keep search/insert fast under heavy, unordered inserts | AVL tree, splay tree, or B-tree | [[Chapter 8 - Balanced Trees]] |
| Index a large dataset backed by disk | B-tree | [[Chapter 8 - Balanced Trees]] |
| Find the cheapest path through a weighted graph (no negative weights) | Dijkstra's algorithm | [[Chapter 9 - Dijkstra's Algorithm]] |
| Find the cheapest path when some weights are negative | Bellman–Ford (named, not implemented in this book) | [[Chapter 9 - Dijkstra's Algorithm]] |
| Get a fast, "good enough" answer to a hard optimization problem | Greedy algorithm | [[Chapter 10 - Greedy Algorithms]] |
| Get the *exact* optimal answer to a constrained optimization problem | Dynamic programming | [[Chapter 11 - Dynamic Programming]] |
| Compare two strings/sequences for similarity | Longest common substring/subsequence (DP) | [[Chapter 11 - Dynamic Programming]] |
| Classify or predict from similar past examples | K-nearest neighbors | [[Chapter 12 - K-Nearest Neighbors]] |
| Test set membership with minimal memory, tolerating rare false positives | Bloom filter | [[Chapter 13 - Where to Go Next]] |
| Estimate distinct-item count cheaply | HyperLogLog | [[Chapter 13 - Where to Go Next]] |
| Speed up Dijkstra's "find cheapest unprocessed node" step | Min heap / priority queue | [[Chapter 13 - Where to Go Next]] |
| Securely agree on a shared secret over an insecure channel | Diffie–Hellman key exchange | [[Chapter 13 - Where to Go Next]] |
| Detect near-duplicate content | Locality-sensitive hashing | [[Chapter 13 - Where to Go Next]] |
