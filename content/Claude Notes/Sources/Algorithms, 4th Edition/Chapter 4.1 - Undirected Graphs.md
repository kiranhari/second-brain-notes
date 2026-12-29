---
title: "Chapter 4.1 — Undirected Graphs"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 4.1
tags: [book-notes, algorithms, graphs, java]
status: done
---

# Chapter 4.1 — Undirected Graphs

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 4 "Graphs," Section 4.1 "Undirected Graphs," pp. 518–565. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A graph is just vertices plus edges, best stored as an adjacency list for sparse graphs, and nearly every graph-processing task — connectivity, paths, shortest paths, cycle detection, bipartiteness — is solved by one of two simple traversal strategies, depth-first search (DFS) or breadth-first search (BFS), wrapped in a "preprocess in the constructor, query via instance methods" design pattern.

## Why this matters
This section establishes the vocabulary, data structure, and the single design pattern ("preprocess in constructor, answer queries via instance methods") that every remaining graph algorithm in the book — directed graphs, MSTs, shortest paths — reuses without re-explaining it.

## Direct quotes from the source
> [!quote] On the definition of a graph
> "A graph is a set of vertices and a collection of edges that each connect a pair of vertices."

> [!quote] On DFS vs. BFS
> "DFS wends its way through the graph, storing on the stack the points where other paths branch off; BFS sweeps through the graph, using a queue to remember the frontier of visited places... DFS paths tend to be long and winding; BFS paths are short and direct."

> [!quote] On why not put all algorithms directly in `Graph`
> "There are many more graph-processing operations to implement than we can accurately define in a single API... APIs of this kind have come to be known as wide interfaces."

> [!quote] On the economic argument for adjacency lists
> "Typical applications process huge sparse graphs, so we use the adjacency-lists representation throughout."

## The chapter in full (so you never need to go back to the source)

### 1. Definitions and glossary
A **graph** = a set of vertices + a collection of edges connecting pairs of vertices. By convention vertices are named `0` to `V-1` (enabling array indexing); a symbol table can map arbitrary names to these indices (Section 4.1's own "symbol graph" topic, covered later in this note). Edge `v-w` ≡ `w-v` (undirected). A graph is defined by its vertex/edge sets alone — two very different-looking *drawings* can be the same graph.

Anomalies allowed by the definition: a **self-loop** (edge from a vertex to itself) and **parallel edges** (two edges connecting the same pair). Graphs with parallel edges are **multigraphs**; graphs with neither are **simple graphs**. The book's implementations tolerate both but never use them in examples.

Glossary: two vertices are **adjacent** if an edge connects them; an edge is **incident** to both its vertices. **Degree** of a vertex = number of incident edges. A **subgraph** is a subset of a graph's edges (and their vertices). A **path** is a vertex sequence connected by edges; a **simple path** repeats no vertex. A **cycle** is a path whose first and last vertices coincide; a **simple cycle** repeats no edges/vertices except that closing repetition. Two vertices are **connected** if a path exists between them. A graph is **connected** if every vertex has a path to every other; otherwise it splits into **connected components** (maximal connected subgraphs).

An **acyclic** graph has no cycles. A **tree** is an acyclic connected graph; a **forest** is a disjoint set of trees. A **spanning tree** of a connected graph is a subgraph containing all its vertices as a single tree; a **spanning forest** is the union of per-component spanning trees. Five equivalent conditions for a graph `G` with `V` vertices to be a tree (stated without proof, since the mathematics is well established elsewhere): `V-1` edges and no cycles; `V-1` edges and connected; connected but removing any edge disconnects it; acyclic but adding any edge creates a cycle; exactly one simple path between every vertex pair.

**Density**: proportion of possible vertex pairs actually connected. A **sparse** graph has relatively few of the possible edges (rule of thumb: edge count within a small constant factor of `V`); a **dense** graph has relatively few missing. This book's applications are nearly always sparse — this single fact drives the adjacency-list representation choice below.

A **bipartite graph**'s vertices split into two sets such that every edge connects one set to the other (no edges within a set) — this recurs later as the "two-colorability" problem and the "symbol graph" application (movies/performers).

### 2. The `Graph` API and representation choice
```
public class Graph
    Graph(int V)                 create a V-vertex graph with no edges
    Graph(In in)                 read a graph from input stream in
    int V()                      number of vertices
    int E()                      number of edges
    void addEdge(int v, int w)   add edge v-w
    Iterable<Integer> adj(int v) vertices adjacent to v
    String toString()            string representation
```
"Remarkably, we can build all of the algorithms that we consider in this section on the basic abstraction embodied in `adj()`." The second constructor reads `V`, then `E`, then `E` pairs of vertex indices — the book's `tinyG.txt` (13 vertices, 13 edges) and `mediumG.txt` (250 vertices, 1273 edges) are the running test files.

Three candidate representations, compared by cost:

| Representation | space | add edge | is v-w an edge? | iterate adj(v) |
|---|---|---|---|---|
| list of edges | `E` | `1` | `E` | `E` |
| adjacency matrix | `V²` | `1` | `1` | `V` |
| adjacency lists | `E + V` | `1` | `degree(v)` | `degree(v)` |
| adjacency sets | `E + V` | `log V` | `log V` | `log V + degree(v)` |

An adjacency matrix fails outright for huge sparse graphs (space is `V²` regardless of how few edges exist, and it cannot even represent parallel edges). A flat edge list makes `adj()` — needed by nearly every algorithm — cost `O(E)`. **Adjacency lists** (a vertex-indexed array of lists of adjacent vertices, implemented with the book's own `Bag` ADT from Section 1.3) hit the sweet spot for sparse graphs: `O(V+E)` space, `O(1)` edge insertion, and iterating a vertex's neighbors costs time proportional only to its own degree. The book deliberately skips adjacency **sets** (which would additionally support O(log V) "does edge v-w exist?" and edge deletion) because its clients never need those operations, and the added complexity (and `log V` performance penalty) would distract from the algorithms being taught.

`Graph`'s actual implementation: a `private final int V`, `private int E`, and `private Bag<Integer>[] adj` (one `Bag` per vertex). `addEdge(v, w)` appends `w` to `adj[v]` and `v` to `adj[w]` — **every edge is stored twice**. A subtlety flagged explicitly: the *order* vertices appear in each adjacency list depends entirely on the order edges were added (or appear in the input file) — this doesn't affect correctness (algorithms process `adj()` without caring about order) but matters when tracing/debugging by hand, since different insertion orders produce different (but equally valid) traces.

### 3. The graph-processing design pattern
Rather than cramming every possible query into `Graph` itself (which the book's Q&A explicitly argues against — see Q&A section below), each algorithm gets its **own task-specific class**: the constructor preprocesses the graph (building whatever internal data structures it needs), and instance methods answer client queries cheaply afterward. The chapter's warmup API:
```
public class Search
    Search(Graph G, int s)      find vertices connected to source s
    boolean marked(int v)       is v connected to s?
    int count()                 how many vertices connected to s?
```
("Source" distinguishes the query-anchor vertex from the rest.) The book notes this could be implemented with Chapter 1's union-find (`union()` each edge, `marked(v)` = `connected(s,v)`) — simple and efficient, but DFS (next) is *even simpler and more efficient*, and generalizes to problems union-find cannot solve at all (like actually recovering a path).

### 4. Depth-first search (DFS)
Motivated by the "Tremaux exploration" maze-solving trick (unroll string behind you, mark intersections/passages when first visited, retrace via the string when hitting a marked intersection or a dead end) — DFS is the graph version: *to visit a vertex, mark it visited, then recursively visit every unmarked adjacent vertex.*

```java
public class DepthFirstSearch {
    private boolean[] marked;
    private int count;
    public DepthFirstSearch(Graph G, int s) {
        marked = new boolean[G.V()];
        dfs(G, s);
    }
    private void dfs(Graph G, int v) {
        marked[v] = true;
        count++;
        for (int w : G.adj(v))
            if (!marked[w]) dfs(G, w);
    }
    public boolean marked(int w) { return marked[w]; }
    public int count() { return count; }
}
```
**Proposition A**: DFS marks all vertices connected to a source in time proportional to the sum of their degrees. *Proof sketch*: every marked vertex is reachable from `s` because marking only happens by following edges; if some unmarked `w` were connected to `s`, the path from `s` to `w` must cross from the marked set to the unmarked set at some edge `v-x` — but the algorithm would then have discovered and marked `x` right after marking `v`, a contradiction. Time bound follows because each vertex's adjacency list is scanned exactly once.

Important subtlety: because each undirected edge appears twice in the adjacency-list structure (once per endpoint), **DFS examines every edge twice** — once "productively" (leading to a new recursive call) and once "redundantly" (finding the other endpoint already marked). Tracing DFS by hand therefore takes about twice as many steps as the edge count suggests.

**Finding paths** extends this with an `edgeTo[]` array (a parent-link tree rooted at `s`, playing the role of the string in Tremaux exploration): `edgeTo[w] = v` records that `v-w` was the edge that *first* reached `w`.
```
public class DepthFirstPaths
    DepthFirstPaths(Graph G, int s)   find paths from s
    boolean hasPathTo(int v)
    Iterable<Integer> pathTo(int v)   null if no path
```
`pathTo(v)` walks backward from `v` via `edgeTo[x] = ... ` pushing each vertex onto a `Stack`, ending at `s`, then returns the stack (so iterating it yields `s` first) — this mirrors exactly how the book's union-find `find()` walked parent links in Section 1.5. **Proposition A (continued)**: this supports a path query in time proportional to the path's own length, by induction on the tree structure `edgeTo[]` represents.

### 5. Breadth-first search (BFS)
DFS finds *a* path but gives no control over its length — solving the **single-source shortest paths** problem (fewest edges) needs a different exploration order: check all vertices one edge away, then two edges away, then three, etc. The mechanism: swap DFS's implicit LIFO stack (via recursion) for an explicit FIFO **queue**.
```java
private void bfs(Graph G, int s) {
    Queue<Integer> queue = new Queue<Integer>();
    marked[s] = true;
    queue.enqueue(s);
    while (!queue.isEmpty()) {
        int v = queue.dequeue();
        for (int w : G.adj(v))
            if (!marked[w]) {
                edgeTo[w] = v;
                marked[w] = true;
                queue.enqueue(w);
            }
    }
}
```
**Proposition B**: BFS computes a shortest path to every reachable vertex. *Proof sketch*: by induction, the queue at any moment holds vertices of distance `k` from `s` followed by vertices of distance `k+1`, for some `k` starting at 0 — so vertices leave the queue in non-decreasing order of distance, and once `v` is dequeued no shorter path to it can later be discovered. **Proposition B (continued)**: BFS runs in `O(V+E)` worst case, by the same degree-summing argument as Proposition A.

DFS is "one explorer wandering, long and winding paths, taking closer vertices only at dead ends"; BFS is "a wave of explorers fanning out together, short direct paths, covering everything nearby before going further." Both examine every vertex/edge connected to the source regardless of exploration order — they differ only in *which order* that happens, which is exactly the distinction that makes one suited to "any path" tasks and the other to "shortest path" tasks.

### 6. Connected components (`CC`)
```
public class CC
    CC(Graph G)                      preprocessing constructor
    boolean connected(int v, int w)  are v and w connected?
    int count()                      number of connected components
    int id(int v)                    component id of v, in [0, count()-1]
```
Implementation: loop over all vertices `0..V-1`; whenever an unmarked vertex `s` is found, run DFS from it (marking + assigning the current `count` as every visited vertex's `id[]`), then increment `count`. `connected(v,w)` is just `id[v] == id[w]`. **Proposition C**: preprocessing costs `O(V+E)`, after which `connected`/`id`/`count` queries are `O(1)`.

**Union-find vs. DFS for connectivity** — the book's own direct comparison: union-find is theoretically slower (no constant-time worst-case guarantee) but in practice often faster since it never has to materialize the whole graph; more importantly union-find is **online** (handles connectivity queries interleaved with edge insertions in near-constant time), while DFS/`CC` needs the *entire* graph upfront before answering any query. Preference: union-find when connectivity is the only task or when queries interleave with edge insertions; DFS-based `CC` when you're already building a richer graph ADT and want to reuse that infrastructure.

### 7. Cycle detection and two-colorability
Two further one-page DFS variants, both following the same `marked[]`-driven recursive scan:
- **`Cycle`**: tracks the parent vertex `u` passed into each `dfs(G, v, u)` call. Any edge to an *already-marked* vertex that is **not** the immediate parent `u` signals a cycle (this trick correctly ignores the edge back to where you just came from, which would otherwise look like a false cycle, given every undirected edge is stored/walked twice). Assumes no self-loops or parallel edges.
- **`TwoColor`**: assigns each vertex a `boolean` `color[]`, flipping color on every recursive descent; if an edge connects two same-colored vertices, the graph is **not** two-colorable (`isTwoColorable = false`). Two-colorable ≡ bipartite ≡ "is the graph free of odd-length cycles" (stated, proof left as an exercise).

### 8. Symbol graphs — string-named vertices
Real applications (web pages, movie databases) name vertices with **strings**, not integers. `SymbolGraph` bridges this with three internal data structures: a symbol table `st` (name → index), an inverted array `keys[]` (index → name), and the underlying integer-indexed `Graph G`.
```
public class SymbolGraph
    SymbolGraph(String filename, String delim)
    boolean contains(String key)
    int index(String key)
    String name(int v)
    Graph G()
```
Input format: each line lists a vertex name followed by all names it connects to, separated by a chosen delimiter (`routes.txt` uses `" "`; the IMDB-style `movies.txt` uses `"/"`, listing a movie followed by its cast — producing a naturally **bipartite** movie↔performer graph, reused from Section 3.5's "inverted index" discussion). Construction needs **two passes** over the file: the first builds the name→index symbol table (so `V` is known before `Graph` can be constructed); the second actually adds edges. (The book's Q&A notes this two-pass requirement could be avoided — at the cost of an extra `log V` factor per operation — by representing adjacency directly as a symbol table instead of a `Bag`; a version doing exactly that exists in the authors' companion intro book.)

### 9. Degrees of separation (the "Kevin Bacon game")
The flagship application, built on `SymbolGraph` + `BreadthFirstPaths`: given a performer's name as source, BFS finds the shortest movie↔performer alternating path back to Kevin Bacon (or anyone else named as the anchor). Because the underlying graph is bipartite, every such path alternates movie/performer, which doubles as a human-checkable "proof" the path is valid — though not *proof* it's the shortest one (Proposition B supplies that guarantee instead). The same program, pointed at `routes.txt`, answers "fewest connecting flights between two airports" — a reminder that shortest-path-in-unweighted-graph is one general tool with many unrelated-looking applications (co-authorship distance to Paul Erdős in mathematics; social-network "degrees of separation" generally).

### 10. Summary table
| Problem | Solution class |
|---|---|
| single-source connectivity | `DepthFirstSearch` |
| single-source paths | `DepthFirstPaths` |
| single-source shortest paths | `BreadthFirstPaths` |
| connectivity (all components) | `CC` |
| cycle detection | `Cycle` |
| two-colorability (bipartiteness) | `TwoColor` |

### 11. Q&A highlights
- **Why not put every query method directly on `Graph`?** Because the space of graph-processing operations is far larger than any one API could define well; a "wide interface" forces simple tasks to carry the weight of complex ones and breaks encapsulation (one method could reach into fields meant for another). Hence: one small, focused task-specific class per algorithm, all built atop the same minimal `Graph` API.
- **Does `SymbolGraph` really need two passes?** No — a one-pass version is possible by representing `adj()` directly via a symbol table instead of a `Bag`, at the cost of an extra `log V` factor on graph operations.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Graph | vertices + edges; defined independently of any drawing |
| Adjacency list | `O(V+E)` space, `O(1)` edge add, `O(degree(v))` to iterate neighbors — the book's choice for sparse graphs |
| DFS | mark + recurse into unmarked neighbors; `O(V+E)`; finds *a* path |
| BFS | mark + queue (FIFO) unmarked neighbors; `O(V+E)`; finds the *shortest* path |
| `CC` | DFS from every unmarked vertex; `O(1)` connectivity queries after `O(V+E)` preprocessing |
| `Cycle` | DFS, flag non-parent edge to an already-marked vertex |
| `TwoColor` | DFS, flip color each level, flag same-color edge |
| `SymbolGraph` | name↔index translation layer over `Graph`, two-pass construction |
| Union-find vs. DFS | union-find is online (handles interleaved edge-adds); DFS needs the whole graph upfront but offers `O(1)` queries and also recovers actual paths |

## Explain it simply (the Feynman test)
A graph is just a social network diagram: circles are people (vertices), lines are friendships (edges). **DFS** is like exploring a crowd by always following the newest person you just met deeper and deeper — you keep going down one friend-of-a-friend chain as far as it goes before backtracking. **BFS** is like a rumor spreading in rounds: first everyone who knows you directly hears it, then everyone *they* know hears it next, and so on in waves — which is exactly why BFS finds the "shortest path" (fewest hops) and DFS doesn't particularly care.

"Connected components" just means: if you only ever keep pressing "show me everyone reachable from this person," how many separate friend-groups are there in the whole room, with nobody from one group ever able to reach anyone in another?

The "Kevin Bacon number" is literally BFS in disguise: it's asking "fewest movie-hops from me to Kevin Bacon," treating the movie/performer world as one giant bipartite graph.

## First-principles breakdown
**Claim: DFS and BFS both visit exactly the same vertices/edges, differing only in order, yet produce very different results (arbitrary path vs. shortest path).**
1. *Plain statement*: the only difference between the two algorithms is which "next item" rule you use when more than one unexplored edge is available — most-recently-seen (stack/DFS) vs. least-recently-seen (queue/BFS).
2. *Assumption*: both algorithms assume unweighted edges — "distance" only means "number of edges," never a cost value. If edges carried different costs, neither plain DFS nor plain BFS would compute a *cheapest* path (that needs Dijkstra, covered in Section 4.4).
3. *Ground truth*: a FIFO queue naturally processes items in the order they were *discovered*, and because adjacent vertices are discovered immediately upon visiting their shared neighbor, items discovered at the same "distance tier" from the source get queued together and dequeued together — this is the mechanical reason BFS's frontier expands outward in sync, like ripples.
4. *Rebuild*: the exact same traversal "skeleton" (mark + process the unmarked neighbors of whatever you pull from a data structure) produces entirely different path geometries purely from swapping the one rule governing retrieval order — nothing else in the algorithm changes.
5. *Boundary*: both algorithms still visit every reachable vertex and edge exactly once in terms of total work (`O(V+E)`), regardless of the retrieval rule — the retrieval rule changes *which specific path* you get to a given vertex, not *whether* you reach it or *how much total work* it costs to reach everything.

## Visual representation

```mermaid
flowchart TD
    A["dfs(v): mark v"] --> B{"for each w adjacent to v"}
    B -- "w unmarked" --> C["dfs(w) — recurse (stack)"]
    C --> B
    B -- "w already marked" --> D["skip (edge already seen from other side)"]
    B -- "no more neighbors" --> E["return (backtrack)"]
```

```mermaid
flowchart TD
    S(("source s")) -->|"1 edge"| A1["tier 1 vertices"]
    A1 -->|"1 edge"| A2["tier 2 vertices"]
    A2 -->|"1 edge"| A3["tier 3 vertices"]
```

```mermaid
flowchart LR
    subgraph SG["SymbolGraph"]
        ST["st: name \u2192 index"] --- KEYS["keys[]: index \u2192 name"] --- G["G: Graph (int-indexed)"]
    end
    Client["Client code"] -->|"index(name)"| ST
    Client -->|"name(v)"| KEYS
    Client -->|"adj(), etc."| G
```

## Worked example — built directly in your vault
Built and verified in `Examples/`:
- `Graph.java` — the book's adjacency-list `Graph` (using the vault's existing `Bag`-equivalent via `java.util.ArrayList<Integer>` per vertex — functionally identical API, substituting the standard library's list for the book's own `Bag` ADT already implemented in Chapter 1's examples).
- `DepthFirstSearch.java`, `DepthFirstPaths.java`, `BreadthFirstPaths.java`, `CC.java`, `Cycle.java`, `TwoColor.java` — faithful reproductions of the book's own code.
- `GraphDemo.java` — builds the book's own `tinyG.txt` graph, runs `CC` (confirming 3 components matching the book's own output), runs `DepthFirstPaths`/`BreadthFirstPaths` from source 0 (confirming BFS's path lengths are never longer than DFS's for the same target), and `Cycle`/`TwoColor` (confirming `tinyG.txt` has a cycle and is not two-colorable, consistent with it containing a triangle-free-but-cyclic component).
- `tinyG.txt` — the book's own 13-vertex, 13-edge test graph, reconstructed from the page-534 figure.

To run: `javac *.java && java GraphDemo` from `Examples/`.

## Real-world implementation guide
1. Identify whether your problem is really about *reachability* (use DFS-based `CC`/`DepthFirstSearch`), *any path* (DFS-based `DepthFirstPaths`), or *fewest hops* (BFS-based `BreadthFirstPaths`) — picking the wrong one of these three is the most common graph-algorithm mistake, since all three "look the same" (a traversal) but answer different questions.
2. If your "vertices" are naturally named by strings (usernames, URLs, product IDs), use the `SymbolGraph` pattern rather than inventing your own ad hoc name→index mapping.
3. For a genuinely huge or dynamically-growing graph with connectivity queries interleaved with edge insertions, prefer Chapter 1's union-find over `CC` — don't default to DFS/BFS just because it's the more general-purpose tool if your actual need is narrower and online.
4. When modeling a many-to-many relationship (tags↔posts, users↔groups, ingredients↔recipes), recognize it as a **bipartite graph** — this unlocks both directions of lookup (and the "inverted index" trick) for free, exactly as `movies.txt` unlocks "cast of this movie" *and* "filmography of this performer" from one data structure.

Checklist for this week:
- [ ] Identify one many-to-many relationship in your own data that could be modeled as a bipartite graph instead of two separate lookup tables.
- [ ] Practice distinguishing "any path" vs. "shortest path" needs before reaching for a graph library function.
- [ ] Run the `GraphDemo` example above and manually trace one `dfs()` call by hand against the printed output, to build intuition for the "twice-examined edge" subtlety.

## What the source doesn't tell you — community perspective (2024–2025)
- **In real Java, prefer `java.util.ArrayDeque` as a queue (not `java.util.LinkedList`) for BFS implementations** — `ArrayDeque` is documented by the JDK itself as faster than `LinkedList` when used as a queue, due to better cache locality and no per-node allocation overhead; this book's own `Queue` ADT (from Chapter 1.3) is pedagogical, not what production Java code reaches for.
- **Most real-world graph libraries (NetworkX in Python, JGraphT in Java) implement DFS iteratively with an explicit stack, not via plain recursion** — for graphs with long path chains (millions of vertices in a line), naive recursive DFS as shown in this book can overflow the call stack; this is a known, commonly-discussed gotcha on Stack Overflow and in competitive-programming communities when porting textbook pseudocode to production-scale graphs.
- **The "degrees of separation" / small-world phenomenon** this section's Kevin Bacon example illustrates is empirically well studied beyond Erdős numbers and Bacon numbers — the "six degrees of separation" finding traces to Stanley Milgram's 1960s small-world experiments, and modern large-scale analyses of social networks (e.g., Facebook's own 2016 "three and a half degrees" research) have found even smaller average separation at planetary scale, a finding this book (written before those specific studies) doesn't reference.
- **Bipartite-graph two-colorability check** generalizes directly to graph coloring problems used in real scheduling/register-allocation systems, but general k-colorability (k > 2) is NP-complete — worth knowing that the clean, efficient `TwoColor` algorithm here is a special case that does *not* extend efficiently to more than two colors.

## Deeper commentary — how this applies to your setup specifically
If you're building anything with a many-to-many relational structure (notes linking to notes, in an Obsidian vault, for instance — fittingly), the graph vocabulary here (connected components, bipartite structure, shortest-path/degrees-of-separation) applies directly: an Obsidian vault's link graph is exactly the kind of sparse, symbol-named graph `SymbolGraph` was built for, and "how many hops from note A to note B" is a direct BFS application.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Default to adjacency lists for any graph you expect to be sparse; reserve adjacency matrices for genuinely dense graphs or when O(1) edge-existence checks dominate.
- [ ] Choose DFS vs. BFS based on whether you need *a* path or the *shortest* path — never assume they're interchangeable.
- [ ] Use the "preprocess in constructor, query via instance methods" design pattern for any from-scratch graph algorithm you write, rather than a single monolithic function.
- [ ] Reach for a `SymbolGraph`-style name↔index layer whenever vertices are naturally named by something other than small integers.

## Questions / things to decide for your own vault
- Do you want a dedicated "graph algorithms cheat sheet" entry comparing DFS/BFS/union-find/Dijkstra side by side once Section 4.4 is built, since this section already previews that comparison for DFS/BFS/union-find?

## Practice
- Exercises: [[Chapter 4.1 - Exercises]] · Answers: [[Chapter 4.1 - Exercises - Answers]]
- Quiz: [[Chapter 4.1 - Quiz]] · Answers: [[Chapter 4.1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 4.1 - First-Principles Assignments]] · Answers: [[Chapter 4.1 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch4-1`

## Sources (external, beyond the original material)
- [ArrayDeque (Java SE 17 & JDK 17)](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/ArrayDeque.html) — JDK documentation noting ArrayDeque is likely faster than LinkedList as a queue/stack.
- [Three and a half degrees of separation (Facebook Research, 2016)](https://research.facebook.com/blog/2016/2/three-and-a-half-degrees-of-separation/) — modern large-scale successor finding to the "degrees of separation" phenomenon this section's Kevin Bacon example illustrates.

## Footnotes
No numbered endnotes in the book's own back-matter "Notes" apply specifically to this introductory graph-definitions section.

## Claude's pick — what I'd flag as most important
- The **DFS-vs-BFS retrieval-rule distinction** (stack vs. queue, otherwise identical skeleton) is the single cleanest illustration in the whole book of how one small mechanical choice changes an algorithm's entire character.
- The **"preprocess in constructor, query via instance methods"** design pattern, introduced here, is reused unchanged through MSTs and shortest paths — recognizing it here pays off for the rest of the chapter.
- **`SymbolGraph`'s bipartite "free inverted index"** insight (one data structure naturally supports lookup in both directions) is a genuinely reusable modeling trick well beyond graphs specifically.

## Related
- Previous: [[Chapter 3.5 - Applications]]
- Next: [[Chapter 4.2 - Directed Graphs]]
- MOC: [[Algorithms, 4th Edition - MOC]]
