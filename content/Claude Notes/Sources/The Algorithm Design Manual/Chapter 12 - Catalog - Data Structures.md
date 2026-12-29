---
title: "Part II Catalog — Data Structures"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 12
tags: [book-notes, algorithms, algorithm-design-manual, catalog-reference]
status: done
---

# Chapter 12 — Catalog: Data Structures

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Part II, "The Hitchhiker's Guide to Algorithms," Chapter 12, "Data Structures," problems 12.1–12.6, pp. 365–392.

> [!info] Why this note looks different from the Part I chapter notes
> Part II is Skiena's catalog of ~75 standard algorithmic problems, each given a short, formulaic write-up (input/output, discussion, implementation pointers, related problems) rather than a narrative teaching chapter. Giving each of the ~75 entries a full Part-I-style "recipe" note (quotes, ELI5, exercises, flashcards per entry) would produce enormous redundancy for little benefit — the catalog's value is as a *reference*, not a story. This project therefore treats each top-level catalog chapter as **one** reference note, capturing each entry's one-line definition, input/output, the book's key practical discussion points, its own cross-references, and implementation pointers. Chapter 12 covers the six data-structure catalog entries: dictionaries, priority queues, suffix trees/arrays, graph representations, set structures, and kd-trees.

---

### 12.1 Dictionaries
**Definition**: The abstract data type for storing a set of records, each keyed by one or more fields, supporting efficient lookup, insertion, and deletion by key.
**Input/Output**: Input — a set of $n$ records, each identified by one or more key fields. Output — a structure that can efficiently locate, insert, and delete the record for any query key $q$.
**Key facts / practical notes**:
- It's more important to avoid a *bad* dictionary structure than to find the single best one — isolate the implementation behind an interface (explicit init/search/modify calls) so you can swap implementations later without rewriting the app.
- Decision questions: how many items (known in advance?), relative frequency of insert/delete/search, is access uniform/random or skewed+clustered (favors splay trees), and does total throughput matter more than any single operation's latency.
- Options by scale: unsorted list/array only for small sets (<50–100 items; linear scan kills you beyond that); self-organizing lists (move-to-front) exploit real-world skewed/clustered access; sorted arrays only pay off with few insertions/deletions; hash tables are the default good choice for 100–10,000,000 keys; binary search trees (red-black now more popular than AVL/2-3; splay trees self-organize by moving accessed keys to the root); B-trees once data doesn't fit in memory (>~1,000,000 items — collapse several BST levels into one node to cut disk accesses); skip lists as an easier-to-implement/analyze alternative to balanced trees.
- Hash table tuning: pick bucket count $m$ near expected item count (open addressing: ~30% larger); prefer $m$ prime; always print the actual bucket-occupancy distribution to check your hash function — the first one you try is rarely best.
- [[12.1 Dictionaries|Dictionaries]] are explicitly contrasted with [[12.5 Set Data Structures|sets]] (unordered, but typically kept in canonical/sorted order for efficient union/intersection) — a dictionary's keys are not drawn from one fixed finite universe.
**Related problems**: Sorting, searching (both Part I topics, not in this chapter).
**Implementation pointers**: C++ STL containers; LEDA (most complete C++ dictionary collection — hashing, perfect hashing, B-trees, red-black, random search trees, skip lists); Java Collections (`java.util`); JDSL (Java Data Structures Library).

### 12.2 Priority Queues
**Definition**: A structure giving quick access to the smallest (or largest) key in a dynamic set — distinct from stacks/queues (ordered by insertion time) and dictionaries (ordered by key match).
**Input/Output**: Input — a set of records with numerically or totally-ordered keys. Output — a structure for quick access to the min or max key.
**Key facts / practical notes**:
- If there are no insertions after the initial load (e.g., Kruskal's MST, a fully scripted event simulation), you don't need a real priority queue — just presort once.
- Decision questions: do you need arbitrary-key search/deletion or just repeated extract-min; do you know the max size in advance; will priorities of in-queue elements change (decrease-key) — this last one is the deciding factor for Fibonacci/pairing heaps.
- Options: sorted array/list (fast min + delete, slow insert — only for few insertions); binary heaps (the default — $O(\lg n)$ insert and extract-min, implicit array-backed binary tree); bounded-height priority queues (array of $n$ buckets when keys are small integers in $[1,n]$ — constant-time insert/extract-min, underused but great for e.g. sorting graph vertices by degree); binary search trees (min/max = leftmost/rightmost leaf; useful if you also need general dictionary ops); Fibonacci/pairing heaps (built for fast decrease-key, as in Dijkstra/Prim — complex to implement, large constants; pairing heaps get similar bounds with less overhead and beat Fibonacci heaps in practice).
- Experimental finding cited: plain binary heaps are "quite competitive" in most applications; pairing heaps beat Fibonacci heaps head-to-head.
**Related problems**: [[12.1 Dictionaries|Dictionaries]], sorting, shortest path (Part I).
**Implementation pointers**: C++ STL `priority_queue`; LEDA (Fibonacci heaps, pairing heaps, van Emde Boas trees, bounded-height queues); Java `PriorityQueue`/JDSL; Sanders' "sequence heap" (k-way merging, ~2x faster than a well-implemented binary heap).

### 12.3 Suffix Trees and Arrays
**Definition**: A suffix tree is a compressed trie of all proper suffixes of a string $S$; a suffix array is the sorted array of all suffix start-positions of $S$. Both support fast substring search.
**Input/Output**: Input — a reference string $S$. Output — a structure to quickly find all occurrences of an arbitrary query string $q$ in $S$.
**Key facts / practical notes**:
- A naive trie-based suffix tree can take $O(n^2)$ time/space; collapsing simple paths into single edges (storing start/end indices into the original string) brings this to $O(n)$ space, and linear-time construction algorithms exist (nontrivial — use an existing implementation).
- Search for $q$ in a collapsed suffix tree takes $O(|q| + k)$ to report all $k$ occurrences.
- Named applications: longest substring common to a set of strings (build one tree over all strings' suffixes, DFS-label nodes); longest palindrome in $S$ (build a tree over suffixes of $S$ and reverse($S$) together).
- Suffix arrays do most of what suffix trees do using ~4x less memory, are easier to implement, and are typically as fast or faster to search in practice — binary search gives $O(\lg n)$ string comparisons, improvable to $\lg n + |q|$ character comparisons with common-prefix-length annotations.
- Least-common-ancestor (LCA) queries on a suffix tree, answerable in $O(1)$ after linear preprocessing, give the longest common prefix of any two suffixes/strings — a powerful building block.
**Related problems**: String matching, text compression, longest common substring (all Part I/other catalog chapters).
**Implementation pointers**: Schürmann & Stoye's C suffix-array implementation; Pizza&Chili corpus (8+ compressed text index implementations); BioJava `SuffixTree` class; Libstree (C, Ukkonen's algorithm); Nelson's C++ suffix tree code; Strmat (C pattern-matching suite).

### 12.4 Graph Data Structures
**Definition**: Representing a graph $G$ with a flexible, efficient data structure — the two baseline options being adjacency matrices and adjacency lists.
**Input/Output**: Input — a graph $G$. Output — a representation of $G$ supporting the needed graph operations.
**Key facts / practical notes**:
- Default recommendation: **adjacency lists**, "for most things." Adjacency matrices only make sense for small or dense graphs (you're stuck paying $\Theta(n^2)$ space anyway once dense, and matrices are more concise there).
- Decision questions: expected/worst-case size (graphs near 1,000,000 vertices blow out an adjacency matrix); density; which algorithms you'll run (matrices favor repeated "is $(i,j) \in G$?" queries and all-pairs shortest path; lists favor DFS-based algorithms); will the topology change (vertex/edge attribute changes — size, weight, label, color — are better handled as extra fields on the list records than as topology changes).
- Converting between adjacency matrix and list representations costs only time linear in the larger structure — rarely the bottleneck, so using both simultaneously is a legitimate option if space allows.
- Planar graphs (drawable with no edge crossings, e.g. maps) are always sparse ($\le 3n-6$ edges) — use adjacency lists, or a geometric representation if the embedding itself matters.
- Hypergraphs (edges may link >2 vertices, e.g. "which congressmen sit on which committee") need their own structures: incidence matrices ($n \times m$, analogous to adjacency matrices) or bipartite incidence structures (analogous to adjacency lists, better for sparse hypergraphs).
- For very large graphs: pack adjacency matrices into bit vectors, strip unnecessary pointers from adjacency lists (replace edge lists with packed arrays when the graph is static — can halve space), or move to a hierarchical representation (cluster into subgraphs compressed to single vertices) — prefer a natural/application-specific decomposition (e.g., roads → districts/towns/counties/states) over a generic graph-partitioning heuristic.
**Related problems**: [[12.5 Set Data Structures|Set data structures]], graph partition (Part I).
**Implementation pointers**: LEDA (best C++ graph type, commercial); C++ Boost Graph Library (adjacency lists/matrices/edge lists + basic algorithms, STL-like generic interface); JUNG and JGraphT (Java); JDSL; Stanford GraphBase (Knuth, CWEB); Skiena's own library from *Programming Challenges*; Combinatorica (Mathematica).

### 12.5 Set Data Structures
**Definition**: Representing arbitrary subsets of a fixed universal set $U$ so membership, union/intersection, and insert/delete can be computed efficiently.
**Input/Output**: Input — a universe $U = \{u_1,\dots,u_n\}$ and a collection of subsets $S = \{S_1,\dots,S_m\}$. Output — a representation supporting (1) membership test $u_i \in S_j$, (2) union/intersection of $S_i, S_j$, and (3) insertion/deletion of members.
**Key facts / practical notes**:
- Keeping each set in a canonical (sorted) order turns union/intersection into a linear-time sweep and enables sublinear membership search.
- Distinguished from [[12.1 Dictionaries|dictionaries]] (not drawn from a fixed-size universe) and from strings (where element order is semantically meaningful).
- Representation options: **bit vectors** (one bit per universe element — very space-efficient, O(1) insert/delete/union/intersection via AND/OR, but $O(n)$ to enumerate a sparse subset); **containers/dictionaries** (linked list/array/dictionary of just the members — better for sparse subsets, no fixed-universe requirement needed, keep sorted for fast union/intersection); **Bloom filters** (hash each element into $k$ hash functions' worth of bits in an $n$-bit vector; false positives possible but tunable to arbitrarily low probability by increasing $k$ and table size — much more space-efficient than dictionaries when a small error rate is tolerable, e.g. a spell-checker).
- Multisets extend any of the above by adding a count field or duplicate-entry list per element.
- **Set partitions** (pairwise-disjoint subsets, e.g. graph connected components or political party membership) have their own best structure: **union-find** — a rooted, parent-pointer tree per subset. Union = point one root at the other; find = walk up to the root. Union by size/height + path compression gives near-constant-height trees ("every programmer should know this"). Doesn't support splitting a set back up, but that's rarely needed.
- A 2-element subset is just a graph edge — many set problems have a graph-theoretic analogy (connected components, shortest path) worth checking for.
**Related problems**: Generating subsets, generating partitions, set cover, minimum spanning tree (Kruskal's algorithm is built directly on union-find).
**Implementation pointers**: C++ STL `set`/`multiset`; Java `HashSet`/`TreeSet`; LEDA (dictionaries, sparse arrays, union-find); REDUCE's `SETS` package (symbolic set operations); union-find underlies essentially every graph library's Kruskal's-MST implementation.

### 12.6 Kd-Trees
**Definition**: A tree that hierarchically partitions $k$-dimensional space by half-planes (cutting planes) so that each point/object ends up in its own box-shaped cell.
**Input/Output**: Input — a set $S$ of $n$ points or geometric objects in $k$ dimensions. Output — a tree partitioning space into box-shaped regions, one object per leaf cell.
**Key facts / practical notes**:
- Construction: recursively split the point set with an axis-aligned cutting plane (ideally bisecting the points), alternating/cycling dimensions; stops after $\lg n$ levels with one point per leaf. Each region is the intersection of $2k$ half-spaces.
- Splitting-plane variants: cycle through dimensions in order; cut along the dimension of largest spread (aims for square/cube-like cells); quadtrees/octtrees (split on *all* axes at once at a point — 4 children in 2D, 8 in 3D; popular for image data where leaves can represent uniform-color regions); BSP-trees (general, not just axis-parallel, cuts — handles cases axis-parallel cuts can't, at the cost of more complex polyhedral cells); R-trees (partition into possibly-overlapping boxes — needed when objects can't be cleanly split into axis-oriented boxes without cutting them).
- Core applications: **point location** (descend by testing which side of each splitting plane the query is on); **nearest-neighbor search** (point-locate to the containing cell, but then must also check neighboring cells within the found distance, since the true nearest neighbor can lie just across a cell boundary); **range search** (prune any subtree whose box doesn't intersect the query region); **partial key search** (some of the query point's coordinates unknown — must descend both children whenever the splitting dimension is one you don't know).
- Curse of dimensionality: kd-trees work well from 2 up to ~20 dimensions; beyond that, the volume of a unit sphere shrinks exponentially relative to the unit cube, so near-neighbor search degrades toward exhaustive. Mitigate by projecting away unimportant dimensions (random projection to a lower-dimensional hyperplane provably preserves distances reasonably well) rather than fighting high dimensionality directly.
**Related problems**: Nearest-neighbor search, point location, range search (all Part I geometry topics).
**Implementation pointers**: KDTREE2 (C++/Fortran-95, high-dimensional nearest-neighbor search); Samet's spatial-index Java applet demos; Terralib (open-source GIS, C++).

---

## Cross-reference map

```mermaid
graph TD
    D[12.1 Dictionaries] -->|basis for| S[12.5 Set Data Structures]
    D -->|basis for| PQ[12.2 Priority Queues]
    D -->|BST/hash variants feed| ST[12.3 Suffix Trees and Arrays]
    G[12.4 Graph Data Structures] -->|bit-vector packing from| S
    S -->|union-find powers| MST[Part I: Minimum Spanning Tree]
    PQ -->|heaps power| DIJ[Part I: Shortest Path / Dijkstra]
    ST -->|feeds| STRMATCH[Part I: String Matching]
    KD[12.6 Kd-Trees] -->|generalizes to| G
    KD -->|supports| NN[Part I: Nearest-Neighbor Search]
```

| Catalog entry | Primary Part I link | Shares a structure with |
|---|---|---|
| 12.1 Dictionaries | Searching, sorting (Ch. 4) | 12.2, 12.5 (hash tables, trees, bit vectors recur throughout) |
| 12.2 Priority Queues | Shortest path, MST (Ch. 6) | 12.1 (BSTs double as both) |
| 12.3 Suffix Trees/Arrays | String matching (Ch. 18 catalog) | 12.1 (tries are a dictionary variant) |
| 12.4 Graph Data Structures | Graph traversal (Ch. 5), weighted graphs (Ch. 6) | 12.5 (bit-vector packing, hypergraphs) |
| 12.5 Set Data Structures | MST / Kruskal's (Ch. 6) | 12.1, 12.4 |
| 12.6 Kd-Trees | Nearest-neighbor, range search, point location (Ch. 17 catalog) | 12.4 (both are spatial/graph-like hierarchical decompositions) |

## Claude's pick
For a working engineer, the three most immediately useful entries here are:
1. **12.1 Dictionaries** — the decision checklist (size, access pattern, insert/delete/search mix) is something you'll reapply every time you reach for a `HashMap` vs. a sorted structure vs. a tree, and the advice to isolate the implementation behind an interface is good engineering regardless of algorithms.
2. **12.2 Priority Queues** — bounded-height priority queues are a genuinely underused trick (O(1) ops when your key range is a small integer domain, e.g. vertex degrees), and the decrease-key distinction explains why Dijkstra implementations differ so much in practice.
3. **12.6 Kd-Trees** — directly actionable for anyone doing nearest-neighbor/spatial-query work (geospatial apps, ML feature lookups, game engines), plus the curse-of-dimensionality warning saves you from reaching for a kd-tree on 200-dimensional embeddings when you should be using an approximate/hashing-based method instead.

## Related
- [[The Algorithm Design Manual - MOC]]
- [[Chapter 13 - Catalog - Numerical Problems]]
