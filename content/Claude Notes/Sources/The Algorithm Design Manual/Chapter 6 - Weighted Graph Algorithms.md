---
title: "Chapter 6 — Weighted Graph Algorithms"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 6
tags: [book-notes, algorithms, algorithm-design-manual]
status: done
---

# Chapter 6 — Weighted Graph Algorithms

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 6, "Weighted Graph Algorithms," pp. 191–230 (Part I, "Practical Algorithm Design"). Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> Once edges carry numeric weight, the unweighted-graph machinery of Chapter 5 stops being enough — but three greedy-plus-the-right-data-structure algorithms (Prim's/Kruskal's for minimum spanning trees, Dijkstra's for shortest paths, augmenting-path flow for matching) solve the entire weighted-graph catalog efficiently, and the chapter's real payoff is realizing how often a messy real problem (clustering circuit-board nets, decoding a mistyped phone keypad, matching file names, finding video-game paths) is secretly one of these three problems in disguise if you design the right graph.

## Why this matters
Chapter 5 built BFS/DFS as the two traversal engines for unweighted graphs and taught you to classify a graph's "flavor" before picking a tool. This chapter is where "weighted" stops being an afterthought: BFS's shortest-path guarantee (Section 5.6.2) *only* holds when every edge costs the same, and the instant real edges carry construction cost, distance, or travel time, you need genuinely different algorithms. Skiena is explicit that this is a rare case where multiple greedy algorithms (Prim's, Kruskal's) are both *provably* optimal — reinforcing Chapter 1's lesson that greedy needs a real correctness proof, not just confidence — and that network flow, while narrow-looking, is the hidden engine behind bipartite matching and a huge swath of the catalog. The chapter's closing section, "Design Graphs, Not Algorithms," is arguably the single most practically transferable sentence in the whole book: almost everything here is about recognizing which of ~3 already-solved problems you're facing, not inventing a new one.

## Direct quotes from the source
> [!quote] On why weighted graphs are a different universe
> "There is an alternate universe of problems for weighted graphs. The edges of road networks are naturally bound to numerical values such as construction cost, traversal time, length, or speed limit."

> [!quote] On Prim's algorithm's correctness, by contradiction
> "Suppose that there existed a graph G for which Prim's algorithm did not return a minimum spanning tree... This edge (v1,v2) must have weight at least that of (x,y), or Prim's algorithm would have selected it before (x,y) when it had the chance... Therefore, by contradiction, Prim's algorithm must construct a minimum spanning tree."

> [!quote] On the kinship between Prim's and Dijkstra's
> "The pseudocode actually obscures how similar the two algorithms are. In fact, the change is very minor... we give an implementation of Dijkstra's algorithm based on changing exactly three lines from our Prim's implementation—one of which is simply the name of the function!"

> [!quote] On why Dijkstra's breaks with negative weights
> "The most cost-effective way to get from your house to your next-door neighbor would be repeatedly through the lobby of any bank offering you enough money to make the detour worthwhile."

> [!quote] On the max-flow-min-cut duality
> "The maximum flow from s to t always equals the weight of the minimum s-t cut. Thus, flow algorithms can be used to solve general edge and vertex connectivity problems in graphs."

> [!quote] On the chapter's central discipline
> "Designing novel graph algorithms is very hard, so don't do it. Instead, try to design graphs that enable you to use classical algorithms to model your problem."

## The chapter in full (so you never need to go back to the source)

### Setup: making the weighted adjacency list explicit
Chapter 5's adjacency-list `graph` type "quietly supported" edge weights all along; this chapter makes it explicit by naming the `weight` field of each `edgenode` (alongside the neighbor `y` and the `next` pointer) as something algorithms will now actually read. All of this chapter's algorithms build on that one small, previously-inert field.

### 6.1 Minimum Spanning Trees
A **spanning tree** of `G=(V,E)` is a subset of edges forming a tree connecting all vertices; a **minimum spanning tree (MST)** is the spanning tree whose edge-weight sum is smallest. MSTs answer "connect these points as cheaply as possible" (roads, wire, pipe) — a geometric point set defines a complete graph with edge weight = distance between points. On an unweighted (or equally-weighted) graph, *every* spanning tree is an MST (all have exactly `n-1` equal-weight edges), found trivially via BFS/DFS; the MST problem only gets hard once weights vary, which is why this chapter needs two dedicated algorithms. An MST is unique if all edge weights are distinct; otherwise the tie-breaking order of Prim's/Kruskal's determines which particular MST comes out.

**6.1.1 Prim's Algorithm.** Grows the tree from one arbitrary starting vertex, repeatedly adding the cheapest edge linking a tree vertex to a non-tree vertex:
```
Prim-MST(G)
    Select an arbitrary vertex s to start the tree from.
    While (there are still nontree vertices)
        Select the edge of minimum weight between a tree and nontree vertex
        Add the selected edge and vertex to the tree T_prim
```
This clearly produces *a* spanning tree (no cycle can form by only ever connecting tree-to-nontree). **Correctness proof (by contradiction):** suppose some graph `G` makes Prim's fail. There's a first instant it goes wrong — right before inserting edge `(x,y)`, the partial tree `T_prim` was still a subtree of some true MST `T_min`, but adding `(x,y)` fatally diverged from every MST. But `T_min` must contain some path from `x` to `y`, and that path must cross from the tree side to the non-tree side via some edge `(v1,v2)`. Since Prim's picked `(x,y)` instead of `(v1,v2)` when it had the chance, `w(v1,v2) ≥ w(x,y)`. Swapping `(x,y)` in for `(v1,v2)` in `T_min` therefore yields a tree no larger than before — so Prim's never actually made a mistake, a contradiction. This is the same proof-by-contradiction, "show the first failure couldn't actually have been a failure" structure that recurs for Kruskal's below.

**C implementation** (`prim()`), tracking `intree[]`, a `distance[]` (cheapest known edge cost into the tree) and `parent[]` per vertex:
```c
prim(graph *g, int start)
{
    int i; edgenode *p; bool intree[MAXV+1]; int distance[MAXV+1];
    int v, w, weight, dist;
    for (i=1; i<=g->nvertices; i++) {
        intree[i] = FALSE; distance[i] = MAXINT; parent[i] = -1;
    }
    distance[start] = 0;
    v = start;
    while (intree[v] == FALSE) {
        intree[v] = TRUE;
        p = g->edges[v];
        while (p != NULL) {
            w = p->y; weight = p->weight;
            if ((distance[w] > weight) && (intree[w] == FALSE)) {
                distance[w] = weight;
                parent[w] = v;
            }
            p = p->next;
        }
        v = 1; dist = MAXINT;
        for (i=1; i<=g->nvertices; i++)
            if ((intree[i] == FALSE) && (dist > distance[i])) { dist = distance[i]; v = i; }
    }
}
```
**Analysis:** the naive pseudocode sweeps all `m` edges per iteration over `n` iterations → `O(mn)`. This C implementation instead tracks only the ≤n cheapest known fringe edges, giving `O(n²)` — "a good illustration of the power of data structures to speed up algorithms." A priority queue pushes this further, to `O(m + n lg n)`.

**6.1.2 Kruskal's Algorithm.** More efficient on sparse graphs; doesn't start from a particular vertex. Builds up connected components, repeatedly taking the globally lightest remaining edge and merging its two components if they differ (discarding it, since it would create a cycle, if they're already the same component):
```
Kruskal-MST(G)
    Put the edges in a priority queue ordered by weight.
    count = 0
    while (count < n-1) do
        get next edge (v,w)
        if (component(v) != component(w))
            add to T_kruskal
            merge component(v) and component(w)
```
**Correctness proof** mirrors Prim's: suppose some edge `(x,y)` is the first one Kruskal's adds that takes it away from any true MST `T_min`. Inserting `(x,y)` into `T_min` creates a cycle along the `x`-to-`y` path already in `T_min`; since `x,y` were in different components when `(x,y)` was chosen, some edge `(v1,v2)` on that path must be evaluated *later* by Kruskal's (lower priority) — meaning `w(v1,v2) ≥ w(x,y)`. Swapping yields a tree no heavier than `T_min`, so no fatal mistake was made — contradiction.
**Analysis:** sorting `m` edges costs `O(m lg m)`; the naive component test (BFS/DFS per edge) gives `O(mn)` overall. With the union-find structure below, component tests drop to `O(lg n)`, giving `O(m lg m)` total — faster than Prim's on sparse graphs.

**C implementation** (`kruskal()`):
```c
kruskal(graph *g)
{
    int i; set_union s; edge_pair e[MAXV+1]; bool weight_compare();
    set_union_init(&s, g->nvertices);
    to_edge_array(g, e);
    qsort(&e, g->nedges, sizeof(edge_pair), weight_compare);
    for (i=0; i<(g->nedges); i++) {
        if (!same_component(s, e[i].x, e[i].y)) {
            printf("edge (%d,%d) in MST\n", e[i].x, e[i].y);
            union_sets(&s, e[i].x, e[i].y);
        }
    }
}
```

**6.1.3 The Union-Find Data Structure.** A **set partition** divides elements into disjoint subsets (each element in exactly one). Kruskal's needs two operations fast: `same_component(v1,v2)` and `merge_components`. Neither of the two "obvious" data structures (explicit per-element component labels, or a literal graph of merges) supports *both* operations efficiently at once. The fix: represent each subset as a **backwards tree** (parent pointers up to a root; the root's label names the set), tracking subtree `size` at each node:
```c
typedef struct {
    int p[SET_SIZE+1]; int size[SET_SIZE+1]; int n;
} set_union;
```
Two primitives: `find(i)` walks parent pointers to the root; `union(i,j)` links one root under the other. **Key trick for keeping trees short:** always make the *smaller* tree the child of the bigger one on a union — this leaves the big tree's node heights unchanged and only increments the small tree's node heights by one.
```c
int find(set_union *s, int x) {
    if (s->p[x] == x) return(x);
    else return(find(s, s->p[x]));
}
int union_sets(set_union *s, int s1, int s2) {
    int r1 = find(s,s1), r2 = find(s,s2);
    if (r1 == r2) return;
    if (s->size[r1] >= s->size[r2]) { s->size[r1] += s->size[r2]; s->p[r2] = r1; }
    else { s->size[r2] += s->size[r1]; s->p[r1] = r2; }
}
```
**Why `O(log n)`:** a height-`h` tree needs at least a *doubling* of node count to reach height `h+1` (height-2 needs 2 nodes; height-3 needs two height-2 trees merged, i.e. 4 nodes; and so on) — so at most `lg n` doublings are possible before `n` nodes run out, bounding both `union` and `find` at `O(log n)`. (Even faster — effectively constant — with path compression added on top; see Community perspective below.)

**6.1.4 Variations on MST.** Several related problems reuse Prim's/Kruskal's directly:
- **Maximum spanning tree**: negate all edge weights, run Prim's/Kruskal's; the most-negative tree in the negated graph is the heaviest in the original. (Shortest-path algorithms do *not* adapt this way to get longest paths — negation breaks them.)
- **Minimum product spanning tree**: since `lg(a·b) = lg(a) + lg(b)`, running MST on log-transformed weights gives the minimum-product tree on the original.
- **Minimum bottleneck spanning tree** (minimizes the single largest edge weight used): *every* MST already has this property "for free" — a direct corollary of Kruskal's correctness proof.
- **Not solvable this way**: **Steiner tree** (extra junction vertices allowed, catalog Section 16.10) and **low-degree spanning tree** / **Hamiltonian path** (catalog Section 16.5) — both need fundamentally different techniques.

### 6.2 War Story: Nothing but Nets
A printed-circuit-board testing company's two-armed robot checks that every pair of points in a **net** (a set of points meant to be electrically connected by hidden metal traces) is actually connected, by anchoring one probe and sweeping the other across all other points in the net, left-to-right by default. Skiena immediately recognizes this sweep order as an (unnamed, unoptimized) instance of **TSP** — but the president's real complaint is that the *right* arm sometimes has to run the full width of the board on one net while the left arm sits idle, suggesting nets should be split into smaller pieces. Skiena's insight: since current flows through any shared point, two sub-nets only need **one point in common** to certify the whole net is connected — turning "split a net into small, provably-sufficient overlapping pieces" into a **clustering** problem, solved by building the net's **minimum spanning tree** on the complete graph over its points (edge weight = distance) and cutting it into pieces wherever a spanning-tree edge is "too long." Each resulting cluster shares exactly one point with its neighbor, preserving connectivity by construction (Figure 6.6). A further refinement: the edge weight shouldn't be raw Euclidean distance, but the actual robot-arm travel time — which Skiena nails down by asking about the robot's motors ("does it move left-right as fast as up-down?") and discovering the correct weighting is the **L∞ metric** (max of the x- and y-displacement, since both motors move simultaneously), not Euclidean distance; acceleration/deceleration could be folded in too, without changing the underlying MST model at all. Result: ~30% less travel distance, at negligible added compute cost against a $200,000 machine. **Take-Home Lesson**: "Most applications of graphs can be reduced to standard graph properties where well-known algorithms can be used. These include minimum spanning trees, shortest paths, and other problems presented in the catalog."

### 6.3 Shortest Paths
A **path** is a sequence of connecting edges. On an **unweighted** graph, BFS already solves shortest path (Section 5.6.2) — but weighted shortest paths need genuinely more care, since the cheapest route may use far more edges than the fewest-hops route (just as the fastest drive home might use several extra backroad turns).

**6.3.1 Dijkstra's Algorithm.** Finds the shortest path from a start vertex `s` to *every* other vertex at once. **Key insight**: if the shortest `s`-to-`t` path passes through intermediate vertex `x`, it *must* contain the shortest `s`-to-`x` path as a prefix (otherwise you could splice in a shorter `s`-to-`x` prefix and beat the supposed shortest path) — so shortest paths must be computed to nearer vertices before farther ones, a dynamic-programming-flavored strategy:
```
ShortestPath-Dijkstra(G,s,t)
    known = {s}
    for i=1 to n, dist[i] = ∞
    for each edge (s,v), dist[v] = w(s,v)
    last = s
    while (last != t)
        select v_next, the unknown vertex minimizing dist[v]
        for each edge (v_next,x), dist[x] = min[dist[x], dist[v_next]+w(v_next,x)]
        last = v_next
        known = known ∪ {v_next}
```
**The punchline: Dijkstra's is Prim's with one line changed.** Both grow a tree one vertex at a time, tracking the best "cost to join" for each fringe vertex — Prim's rates a fringe vertex purely by the next edge's weight; Dijkstra's rates it by `distance[v] + weight`, i.e. total path cost from `s`, not just the next hop.
```c
dijkstra(graph *g, int start) /* WAS prim(g,start) */
{
    int i; edgenode *p; bool intree[MAXV+1]; int distance[MAXV+1];
    int v, w, weight, dist;
    for (i=1; i<=g->nvertices; i++) { intree[i]=FALSE; distance[i]=MAXINT; parent[i]=-1; }
    distance[start] = 0;
    v = start;
    while (intree[v] == FALSE) {
        intree[v] = TRUE;
        p = g->edges[v];
        while (p != NULL) {
            w = p->y; weight = p->weight;
            /* CHANGED */ if (distance[w] > (distance[v]+weight)) {
            /* CHANGED */     distance[w] = distance[v]+weight;
            /* CHANGED */     parent[w] = v;
            }
            p = p->next;
        }
        v = 1; dist = MAXINT;
        for (i=1; i<=g->nvertices; i++)
            if ((intree[i]==FALSE) && (dist>distance[i])) { dist=distance[i]; v=i; }
    }
}
```
**Analysis**: `O(n²)` as implemented (same as the naive Prim's), improvable with a priority queue. Reconstruct the actual path by following `parent[]` pointers backward from `t` to `start` (identical technique to `find_path()` in Section 5.6.2). **Critical limitation: Dijkstra's requires non-negative edge weights.** A sufficiently negative edge midway through execution could retroactively cheapen a path to an already-"known" vertex — Skiena's image: "the most cost-effective way to get from your house to your next-door neighbor would be repeatedly through the lobby of any bank offering you enough money to make the detour worthwhile." Floyd's algorithm (below) tolerates negative edges, just not negative *cycles* — an unbounded negative cycle would let you loop forever shrinking the "shortest" path toward `-∞`.

*Stop and Think: Shortest Path with Node Costs.* If vertices (not edges) carry weight, Skiena's preferred fix isn't to modify Dijkstra's internals — it's to re-encode the problem: set each directed edge `(i,j)`'s weight to vertex `j`'s cost, and run unmodified Dijkstra's. A clean illustration of "redesign the graph, not the algorithm" a full section before 6.6 makes that the chapter's explicit thesis.

**6.3.2 All-Pairs Shortest Path.** Needed for "center of graph" or **diameter** (longest shortest-path over all pairs) questions. Running Dijkstra's from every vertex works, but the **Floyd-Warshall algorithm** is a slicker direct construction of the full `n×n` distance matrix from the weight matrix, and is one of the few graph algorithms that prefers an **adjacency matrix** (no extravagance here — you need all `n²` pairwise distances anyway; non-edges must be initialized to `MAXINT`, not `0`, or they'd look like free teleportation). Define `W[i,j]ᵏ` = shortest `i`-to-`j` path using only vertices `1..k` as allowed intermediates. At `k=0` only real edges are allowed; each iteration `k` asks whether routing through vertex `k` ever helps:
```
W[i,j]^k = min(W[i,j]^(k-1), W[i,k]^(k-1) + W[k,j]^(k-1))
```
```c
floyd(adjacency_matrix *g)
{
    int i,j,k,through_k;
    for (k=1; k<=g->nvertices; k++)
        for (i=1; i<=g->nvertices; i++)
            for (j=1; j<=g->nvertices; j++) {
                through_k = g->weight[i][k] + g->weight[k][j];
                if (through_k < g->weight[i][j]) g->weight[i][j] = through_k;
            }
}
```
Runs in `O(n³)` — asymptotically no better than `n` calls to Dijkstra's, but "the loops are so tight and the program so short that it runs better in practice." Reconstructing actual paths (not just distances) needs an auxiliary parent matrix; most all-pairs applications only need the distance matrix anyway.

**6.3.3 Transitive Closure.** A direct Floyd's application: in a directed "blackmail graph" `(i,j)` = "`i` can coerce `j`," the most powerful person isn't necessarily highest-degree, but whoever has the longest *reachability chain*. Running Floyd's and checking which `[i,j]` entries stay `MAXINT` (unreachable) vs. drop below it (reachable) computes this **transitive closure** for the whole graph at once — covered further in catalog Section 15.5.

### 6.4 War Story: Dialing for Documents
At a tour of Periphonics (telephone voice-response systems), Skiena is annoyed that telephone keypad text entry requires two keystrokes per letter (disambiguating the 3 letters per key) and bets he can reconstruct English typed at **one keystroke per letter** using context alone (adopting the convention that Q, Z, and space all share the `*` key). **First attempt — pure trigram statistics** (letter-frequency context from windows of 3 characters): produces barely-readable, Greek-looking garbage on the Gettysburg Address (e.g. "enurraore ane reten yeasr ain our ectherr..."). **Second attempt — add a dictionary**: report unambiguous characters directly, use trigrams only to fill gaps between competing dictionary words that hash to the same digit-code (the code `"22737"` alone collides with eleven real words: *cases, cares, cards, capes, caper, bases*, etc.) — much closer, but still riddled with wrong word choices where multiple dictionary words shared a code. **The actual fix — reformulate as a shortest-path graph problem**, co-developed with Harald Rau: treat each typed word-position as a "token," with every dictionary word matching that digit-code as a candidate vertex at that position; add a directed edge from every candidate at position `i` to every candidate at position `i+1`; weight each edge by word-pair co-occurrence frequency (from the Brown Corpus, including part-of-speech grammatical likelihood) and/or per-vertex cost by word frequency. **The cheapest path across this DAG-shaped graph is the system's best full-sentence interpretation** — a direct real-world instance of the "Shortest Path with Node Costs" Stop-and-Think from Section 6.3.1 (the weighting even combines vertex costs and edge costs in exactly that generalized way). Result: ~99% character accuracy reconstructing a megabyte of Clinton speeches, fast enough to run faster than a human could even type the digits. Skiena notes the underlying technique generalizes to the **Viterbi algorithm** used in speech/handwriting recognition — "despite the fancy name," itself just shortest-path on a DAG. **Take-home**: "Hunting for a graph formulation to solve any given problem is often a good idea."

### 6.5 Network Flows and Bipartite Matching
Edge-weighted graphs can model pipe networks, where edge weight = pipe capacity. The **network flow problem**: find the maximum flow sendable from `s` to `t` without exceeding any edge's capacity.

**6.5.1 Bipartite Matching.** A **matching** is an edge subset where no two edges share a vertex. A graph is **bipartite** if its vertices split into two sets `L, R` with every edge crossing between them (e.g. jobs vs. people who can do them, or compatible boy/girl pairs). **Reduction to network flow**: add a source `s` connected to every vertex in `L` by weight-1 edges, a sink `t` connected from every vertex in `R` by weight-1 edges, and set every original bipartite edge's weight to 1. The maximum `s`-`t` flow then *equals* the largest matching size — you can't push more than 1 flow unit through any single vertex, so flow capacity and matching size are the same quantity viewed two ways (Figure 6.12).

**6.5.2 Computing Network Flows.** Classic approach: repeatedly find an **augmenting path** (a path of positive remaining capacity from `s` to `t`) and push flow along it; a flow is provably optimal exactly when no augmenting path remains. The key structure is the **residual flow graph** `R(G,f)`: for original edge `(i,j)` with capacity `c(i,j)` and current flow `f(i,j)`, `R(G,f)` may contain (i) a forward edge `(i,j)` weighted `c(i,j)-f(i,j)` if positive (room to push more flow), and (ii) a backward edge `(j,i)` weighted `f(i,j)` if positive (room to "undo" flow already sent). An `s`-`t` path in `R(G,f)` means more flow is pushable, by the minimum edge weight on that path. An **s-t cut** is an edge set whose removal disconnects `s` from `t`; max flow can never exceed the lightest such cut's weight — and (the chapter's flow take-home) a flow *equal* to the minimum cut is always achievable.
```c
netflow(flow_graph *g, int source, int sink)
{
    int volume;
    add_residual_edges(g);
    initialize_search(g); bfs(g,source);
    volume = path_volume(g, source, sink, parent);
    while (volume > 0) {
        augment_path(g,source,sink,parent,volume);
        initialize_search(g); bfs(g,source);
        volume = path_volume(g, source, sink, parent);
    }
}
```
`bfs()` (from Chapter 5!) finds the next augmenting path, restricted via `valid_edge()` to edges with positive residual capacity; `path_volume()` recursively finds the bottleneck (minimum-residual-capacity) edge along the discovered path; `augment_path()` pushes that volume through, decrementing each forward residual and incrementing each matching backward residual. **Analysis**: naive augmenting-path selection could in principle take arbitrarily long to converge, but **Edmonds and Karp** proved that always choosing the *shortest* (fewest-edge) augmenting path — exactly what using BFS guarantees — bounds the algorithm to `O(n³)` augmentations total. The code above *is* the Edmonds-Karp algorithm.

### 6.6 Design Graphs, Not Algorithms
The chapter's explicit thesis, stated after already demonstrating it twice (negate weights for max spanning tree; build a special flow graph for bipartite matching): **"Designing novel graph algorithms is very hard, so don't do it. Instead, try to design graphs that enable you to use classical algorithms to model your problem."** Five "Stop and Think" real-world prompts drill this:
- **Video-game pathing** ("natural routes through an obstacle room") → lay a grid of valid-standing-position vertices, edge between nearby ones weighted by distance → **shortest path**.
- **DNA fragment ordering** (some fragments forced left/right of others) → directed edge `l→f` and `f→r` per constraint → **topological sort** of the resulting DAG (must be acyclic, or no valid ordering exists).
- **Bucketing non-overlapping rectangles** → vertex per rectangle, edge if two intersect → **graph vertex coloring** (each color class = one non-overlapping bucket).
- **Shortening file names without collisions** (porting UNIX→DOS 8-char names) → bipartite graph, original names vs. acceptable 8-char shortenings, edge per valid shortening → **bipartite matching** again.
- **OCR line segmentation** (find text-line boundaries in noisy/tilted scans) → pixel-grid graph, edge weight ∝ pixel darkness, segmentation = a left-to-right path avoiding ink → **shortest path** again.

**Take-Home Lesson**: "Designing novel graph algorithms is very hard, so don't do it. Instead, try to design graphs that enable you to use classical algorithms to model your problem."

### 6.7 Chapter notes and exercises
The book's own Chapter Notes point to Cook & Cunningham and Ahuja/Magnanti/Orlin for deeper network-flow theory; credit Ford & Fulkerson [FF62] for the original augmenting-path method and Edmonds & Karp [EK72] for the `O(n³)`-augmentation shortest-augmenting-path bound; and cite [RS96] for a fuller technical writeup of the Dialing for Documents phone-code reconstruction system. The exercise set (6-1 through 6-30-plus, plus programming-contest problems) is organized by skill: *Simulating Graph Algorithms* (hand-trace Kruskal's/Prim's spanning forests, shortest-path trees, max flow), *Minimum Spanning Trees* (MST-path-is-shortest-path counterexamples, negative weights, incremental MST update in `O(n)` when one edge is added, feedback-edge sets), *Union-Find* (merge/locate/retrieve-min-edge structures, `O(m+n)` offline union-then-find sequences), *Shortest Paths* (single-destination shortest path, vertex-weighted and both-weighted cheapest paths, minimum-weight directed cycle, DAG shortest path with negative weights in linear time, currency-arbitrage-as-all-pairs-shortest-path), and *Network Flow and Matching* (linear-time tree matching, edge covers).

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Weighted vs. unweighted | BFS's shortest-path guarantee (Ch. 5) only holds unweighted; weighted graphs need Dijkstra's/Floyd's |
| Minimum spanning tree (MST) | Spanning tree of smallest total edge weight; unique iff all weights distinct |
| Prim's algorithm | Grows tree from one vertex, always adding the cheapest tree↔nontree edge; `O(n²)` naive, `O(m+n lg n)` with a heap |
| Kruskal's algorithm | Globally sorts edges, adds lightest edge whose endpoints are in different components; `O(m lg m)` with union-find |
| Union-find | Backwards-tree set-partition structure; `find`/`union` in `O(log n)` via union-by-size (near-`O(1)` with path compression) |
| MST correctness proofs | Both Prim's and Kruskal's proven by contradiction: a "fatal" edge choice can always be swapped for an equal-or-cheaper one |
| MST variations | Max spanning tree (negate weights), min-product tree (log weights), min-bottleneck tree (free with any MST) |
| Not MST-solvable | Steiner tree (extra junctions allowed), low-degree/Hamiltonian-path spanning tree |
| Nothing but Nets war story | Clustering via MST-edge-cutting; correct distance metric (L∞, not Euclidean) mattered as much as the algorithm |
| Dijkstra's algorithm | Prim's with one line changed: rate fringe vertices by total path cost from `s`, not just next-edge weight; fails with negative edges |
| Floyd-Warshall | All-pairs shortest path via `W[i,j]^k = min(W[i,j]^(k-1), W[i,k]^(k-1)+W[k,j]^(k-1))`; `O(n³)`, works on negative edges (not negative cycles) |
| Transitive closure | A Floyd's byproduct: which vertex pairs are reachable at all |
| Dialing for Documents war story | Telephone keypad decoding reduced to shortest path on a word-candidate DAG, weighted by language statistics |
| Network flow | Max flow `s→t` respecting edge capacities; max flow = min s-t cut (duality) |
| Bipartite matching via flow | Add source→L and R→sink unit-weight edges; max flow = max matching size |
| Augmenting path / residual graph | `R(G,f)` has forward edge (room to add flow) and backward edge (room to undo flow); optimal flow ⟺ no augmenting path remains |
| Edmonds-Karp | Always pick the *shortest* (BFS) augmenting path → `O(n³)` augmentations guaranteed |
| "Design graphs, not algorithms" | The chapter's thesis: reformulate your problem as shortest-path / MST / matching / topological-sort / coloring rather than inventing new machinery |

## Explain it simply (the Feynman test)
Chapter 5's BFS found shortest paths for free, because every edge "cost" exactly one step — like counting handshakes in "six degrees of separation." The moment real-world edges have different costs (some roads are slower, some wires are longer), that free lunch disappears, and you need smarter bookkeeping.

**Prim's algorithm** is like growing a puddle: start at one point, and the puddle always spreads toward whichever *directly adjacent* dry spot is cheapest to flood next. **Kruskal's algorithm** is the opposite strategy: ignore "adjacent to the puddle" entirely, and instead grab the single cheapest unused wire anywhere on the whole board, as long as it doesn't connect two spots that are already secretly connected (which would waste it in a loop). Both end up building the same-weight optimal network, which is itself a small miracle the book proves rigorously rather than just asserting.

**Dijkstra's algorithm** is Prim's puddle with one twist: instead of asking "what's the cheapest next *step*," it asks "what's the cheapest *total trip* from home" — because getting somewhere a long way around might still beat a short expensive hop. That's the entire difference between an MST and a shortest-path tree, and it's why the book can turn one algorithm into the other by editing three lines.

**Network flow** is literally about pipes: water (or cars, or data) tries to get from a source to a sink, and every pipe has a maximum width. The clever trick — the **residual graph** — is to remember that any flow you've already sent through a pipe can always be partially "undone," so even a bad earlier routing choice can be corrected later by effectively running some flow backward. **Bipartite matching** (pairing jobs to workers, or files to short names) turns out to secretly *be* a flow problem: picture every job-worker compatibility as a skinny pipe of capacity 1, and ask how much total water can flow from "all jobs" to "all workers" — that's your maximum number of valid pairings.

## First-principles breakdown

**Claim 1: Dijkstra's algorithm is not a new algorithm — it is Prim's algorithm with a different notion of "distance."**
1. *Plain statement*: both algorithms grow a tree from a starting vertex one edge at a time, always picking the cheapest candidate vertex to absorb next — the only thing that changes is how "cheapest" is scored.
2. *Fundamentals it depends on*: Prim's cares only about local edge weight because an MST's goal is "total tree weight," which is indifferent to how far any vertex is from any particular root; Dijkstra's cares about *cumulative* path cost from the fixed source `s`, because shortest-path's goal is explicitly rooted at `s`.
3. *Empirical/structural evidence*: the book shows the two C implementations side by side and marks the literal three changed lines — the comparison `distance[w] > weight` becomes `distance[w] > (distance[v]+weight)`, and the assignment matches. Nothing else in the loop, data structures, or termination condition differs.
4. *Rebuild*: if you understand Prim's "always extend the fringe via the cheapest available edge" loop, you already understand Dijkstra's — you just need to swap "cheapest edge" for "cheapest edge *plus whatever it took to reach the other endpoint*."
5. *Hidden assumption / boundary*: this equivalence silently assumes non-negative weights. Prim's doesn't care about weight sign at all (MST total weight is well-defined regardless), but Dijkstra's "cumulative distance so far is final once a vertex leaves the fringe" greedy assumption breaks the instant a later negative edge could retroactively undercut an already-finalized distance — exactly the boundary the chapter flags with its bank-lobby analogy.

**Claim 2: Max-flow / min-cut duality means "how much can flow through" and "what's the weakest link" are the same question, not two different ones.**
1. *Plain statement*: the biggest amount of stuff you can push from `s` to `t` is always exactly equal to the smallest total capacity of any set of edges whose removal would disconnect `s` from `t`.
2. *Fundamentals it depends on*: any `s`-`t` cut's total capacity is an upper bound on flow (nothing can cross without using one of those edges), and the augmenting-path algorithm's termination condition — "no augmenting path remains in the residual graph" — is exactly the condition that some specific cut's edges are all fully saturated.
3. *This is structural, not coincidental*: the chapter's own residual-graph machinery is *why* this works — when no augmenting path exists, the set of vertices still reachable from `s` in the residual graph and the set that are not defines a cut whose forward edges must all be saturated (otherwise they'd still be traversable) and whose backward edges must all carry zero flow (otherwise they'd be traversable too) — so the current flow volume already equals that cut's capacity.
4. *Rebuild*: this is why bipartite matching reduces cleanly to flow — the maximum matching size and the minimum vertex cover size (a cut-like quantity) are forced into exact correspondence by the identical duality, which is also why Section 6.5.1 can assert "no greater possible flow" purely from a vertex-degree argument (every vertex can carry at most 1 unit, so you can't beat the matching size) without a separate proof.
5. *Hidden assumption / boundary*: this duality is a clean equality only for flow networks with the standard capacity constraints; it depends on flow conservation (what goes into a non-source/sink vertex must come out) holding everywhere, which is exactly what the residual-graph bookkeeping (`flow` and `residual` updated together, in both directions, in `augment_path()`) is designed to preserve.

## Visual representation

```mermaid
flowchart TD
    A["Weighted graph G<br/>(6 vertices, 9 edges)"] --> B["Prim's algorithm<br/>grow tree from vertex 1"]
    A --> C["Kruskal's algorithm<br/>global sort + union-find"]
    B -->|"always pick cheapest<br/>tree-to-nontree edge"| B2["MST, weight 22"]
    C -->|"always pick cheapest<br/>edge across components"| C2["MST, weight 22"]
    B2 -.->|"same total weight<br/>(book's correctness proofs)"| C2
```

```mermaid
flowchart LR
    S["source s"] -->|"relax: dist[w] = dist[v] + weight"| V1["vertex v<br/>(just finalized)"]
    V1 -->|"edge weight"| V2["vertex w<br/>(fringe)"]
    V2 -.->|"Prim's would only ask:<br/>'is this edge cheap?'"| X["ignored by Dijkstra's"]
    V2 -->|"Dijkstra's asks:<br/>'is TOTAL path cheap?'"| Y["dist[w] updated if smaller"]
```

```mermaid
flowchart LR
    s((s)) -->|"cap 1"| L1[L1]
    s -->|"cap 1"| L2[L2]
    L1 -->|"cap 1"| R1[R1]
    L1 -->|"cap 1"| R2[R2]
    L2 -->|"cap 1"| R2
    R1 -->|"cap 1"| t((t))
    R2 -->|"cap 1"| t
    classDef aug stroke:#e63,stroke-width:3px;
    class L1,R2 aug
```

## Worked example — built directly in your vault
Two real, runnable programs reproducing this chapter's book-code are under `Examples/` in this source's folder:
- `Examples/mst_prim_kruskal.py` — translates `prim()` (Section 6.1.1), `kruskal()` (Section 6.1.2), and the union-find `find`/`union` pair (Section 6.1.3, with path compression added) into Python, run against the same hand-built 6-vertex, 9-edge weighted graph. Run with `python3 -I mst_prim_kruskal.py`. **Verified output**: Prim's (starting from vertex 1) finds edges `[(1,3,5), (3,5,6), (5,6,2), (6,4,4), (5,2,5)]`, total weight **22**; Kruskal's independently finds edges `[(5,6,2), (4,6,4), (2,5,5), (1,3,5), (3,5,6)]`, total weight **22** — the same weight via a different build order, exactly matching the book's claim that MST weight is invariant even when tie-breaking produces different edge sets. Embedded self-check (shortcut: one fixed hand-built graph with no tied edge weights, not a randomized fuzz test against a reference MST implementation — upgrade if broader confidence is needed) asserts both algorithms return `n-1` edges and identical total weight.
- `Examples/dijkstra_shortest_path.py` — translates `dijkstra()` (Section 6.3.1) into Python using a binary heap (the `O(m + n lg n)` improvement the book mentions over its own `O(n²)` array-scan version), on the same graph. Run with `python3 -I dijkstra_shortest_path.py`. **Verified output**: shortest distances from vertex 1 are `{1:0, 2:7, 3:5, 4:14, 5:11, 6:13}`, with reconstructed paths (e.g. to vertex 6: `[1,3,5,6]`, cost 13) via backward `parent[]` pointers exactly as Section 5.6.2's `find_path()` technique. Embedded self-check cross-verifies every vertex's Dijkstra distance against a brute-force exhaustive-path search (shortcut: brute force over all simple paths is only tractable on this small 6-vertex graph — upgrade to a randomized larger-graph fuzz test against a reference implementation like `networkx` for broader confidence).

## Real-world implementation guide
1. **Classify the weight structure before picking an algorithm.** All non-negative edge weights and need one source's distances? Dijkstra's. Need every pair's distances, or might have (non-cyclic) negative weights? Floyd-Warshall. Need to connect everything as cheaply as possible (no fixed source)? Prim's/Kruskal's.
2. **Pick Prim's vs. Kruskal's by graph density.** Prim's `O(n²)` (or `O(m+n lg n)` with a heap) wins on dense graphs; Kruskal's `O(m lg m)` wins on sparse graphs, provided you actually implement union-find rather than a naive `O(mn)` component test.
3. **Never run Dijkstra's on a graph with any negative edge** — not even one. Use Bellman-Ford (not in this chapter, but standard; see Community perspective) if you need negative-edge tolerance with a single source, or Floyd-Warshall for all-pairs with negative edges but no negative cycles.
4. **Before writing a new graph algorithm, run through the chapter's five reformulation patterns** (shortest path, topological sort, vertex coloring, bipartite matching, MST/clustering) and ask whether your real problem already fits one, exactly as Section 6.6's five "Stop and Think" prompts model.
5. **When modeling real-world costs as edge weights (the Nothing but Nets lesson), interrogate the actual cost function** — Euclidean distance is a default, not a law; the right metric (L∞, time, risk, etc.) can matter as much as which algorithm you run on top of it.
6. **For matching/assignment problems, reach for network flow by default**, not a custom combinatorial search — the source/sink unit-capacity trick generalizes far beyond the two-sided marriage/job example given here.

Checklist for this week:
- [ ] Run both `Examples/mst_prim_kruskal.py` and `Examples/dijkstra_shortest_path.py`, and hand-trace Prim's vs. Kruskal's on the same graph until you can explain why they can produce *different edge sets* with the *same total weight*.
- [ ] Take one real "connect everything cheaply" problem you've encountered (network cabling, dependency bundling, clustering similar items) and decide, using Section 6.1.4, whether it's closer to a plain MST, a maximum spanning tree, or a bottleneck spanning tree.
- [ ] Pick one of Section 6.6's five "Stop and Think" problems and, before reading the book's answer in your own notes above, try to draw the graph formulation yourself from the problem statement alone.

## What the source doesn't tell you — community perspective (2024–2026)
- **Union-find's `O(log n)` bound in this chapter is the "union by size/rank only" version — modern sources add path compression on top to get it effectively constant.** Current explainers describe adding **path compression** (every node visited during a `find` gets re-pointed directly at the root) alongside union by rank/size, dropping the amortized cost per operation to `O(α(n))` — the inverse Ackermann function, which is ≤4 for any input size that will ever exist in practice, so "effectively O(1)." This chapter's own `find()`/`union_sets()` code only implements union-by-size; our `Examples/mst_prim_kruskal.py` adds path compression as the modern standard combination. ([learngraphtheory.org — Union-Find explainer](https://learngraphtheory.org/articles/union-find.html); [GeeksforGeeks — Union By Rank and Path Compression](https://www.geeksforgeeks.org/dsa/union-by-rank-and-path-compression-in-union-find-algorithm/))
- **Dijkstra's-vs-Bellman-Ford is the standard modern framing for exactly the negative-weight boundary this chapter flags but doesn't name "Bellman-Ford."** Current comparisons converge on: use Dijkstra's by default (`O((V+E) log V)` with a binary heap), switch to Bellman-Ford only when negative edges are possible (`O(VE)`, and it can also *detect* negative cycles rather than just failing silently), and reach for Johnson's algorithm when you need all-pairs shortest paths on a large sparse graph with negative edges (combining both). This maps directly onto the real-world routing-protocol split: link-state protocols (OSPF) run Dijkstra's, distance-vector protocols (RIP) run a distributed Bellman-Ford. ([learngraphtheory.org — Dijkstra vs Bellman-Ford vs Floyd-Warshall](https://learngraphtheory.org/articles/dijkstra-vs-bellman-ford-vs-floyd-warshall.html); [Baeldung — Dijkstra's vs Bellman-Ford](https://www.baeldung.com/cs/dijkstra-vs-bellman-ford))
- **Skiena's own Stony Brook lecture slides for this chapter's material are still the primary teaching artifact**, directly covering Prim's correctness proof and the Dijkstra-as-dynamic-programming framing used in this chapter, under "Lecture 13: Minimum Spanning Trees" and "Lecture 14/18: Shortest Paths." ([Lecture 13 slides, PDF](https://www3.cs.stonybrook.edu/~skiena/373/videos/pdf/L13.pdf); [Lecture 14 slides, PDF](https://www3.cs.stonybrook.edu/~skiena/373/videos/pdf/L14.pdf))

## Deeper commentary — how this applies to your setup specifically
The single highest-leverage habit to carry forward from this chapter is the Prim's-is-Dijkstra's-with-one-line-changed observation: when you encounter a new "greedy tree-growing" algorithm anywhere else, ask explicitly what quantity it's greedily minimizing at each step, because that's usually the *entire* difference from an algorithm you already know. The "Design Graphs, Not Algorithms" discipline (Section 6.6) is this chapter's most reusable idea outside of pure algorithms — any time you're about to hand-roll bespoke logic for "assign X to Y," "find the best route through Z," or "group similar things together," it's worth spending five minutes asking whether it's secretly matching, shortest-path, or MST/clustering before writing custom code. The two war stories are also a useful pair with Chapter 5's: "Nothing but Nets" shows that *picking the right metric* (L∞, not Euclidean) can matter as much as picking the right algorithm, and "Dialing for Documents" shows that a seemingly linguistic/statistical problem (decode mistyped text) can be reformulated as a pure graph shortest-path problem once you see the DAG-of-candidate-words hiding inside it.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before reaching for Dijkstra's, confirm every edge weight is non-negative — even one negative edge invalidates its greedy guarantee.
- [ ] Choose Prim's for dense graphs and Kruskal's (backed by real union-find, not a naive component test) for sparse graphs when building an MST.
- [ ] When modeling a real "connect cheaply" or "match these two sides" problem, check Section 6.1.4's MST variations and Section 6.5's flow/matching reduction before inventing custom logic.
- [ ] When weighting edges to model a real-world cost (distance, time, risk), verify the actual cost function (e.g. L∞ vs. Euclidean) rather than defaulting to the geometrically obvious one.
- [ ] Treat "design the graph, not the algorithm" (Section 6.6) as a standing checklist item any time you catch yourself about to write bespoke combinatorial search code.
- [ ] If you need all-pairs shortest paths or reachability (transitive closure) on a reasonably small graph, prefer Floyd-Warshall's simplicity over `n` calls to Dijkstra's.

## Questions / things to decide for your own vault
- Do you want a standalone "graph algorithm decision tree" note (BFS/DFS from Ch. 5, plus Prim's/Kruskal's/Dijkstra's/Floyd's/flow from this chapter) that you can consult the next time you're modeling a real graph-shaped problem, rather than re-deriving the choice from scratch each time?
- Chapter 7, "Combinatorial Search and Heuristic Methods," is being built by a parallel agent — do you want a short cross-reference once both exist, given this chapter's TSP mentions (Nothing but Nets) point directly at Chapter 7/16.4's fuller treatment?

## Practice
- Exercises: [[Chapter 6 - Exercises]] · Answers: [[Chapter 6 - Exercises - Answers]]
- Quiz: [[Chapter 6 - Quiz]] · Answers: [[Chapter 6 - Quiz - Answers]]
- First-principles assignments: [[Chapter 6 - First-Principles Assignments]] · Answers: [[Chapter 6 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithm-design-manual/ch6` — see [[The Algorithm Design Manual - Flashcards]]

## Video
- [Skiena's Algorithm Design / Analysis of Algorithms lecture videos (Stony Brook CSE 373, 2016 & 2020)](https://www3.cs.stonybrook.edu/~skiena/373/videos/) — "12 - Topological Sort / Connectivity," "13 - Minimum Spanning Trees," and "14 - Shortest Path" cover this chapter's material directly, with both 2016 in-class and 2020 Zoom recordings taught by the book's own author.
- [Lecture 13 slides — Minimum Spanning Trees (PDF)](https://www3.cs.stonybrook.edu/~skiena/373/videos/pdf/L13.pdf) and [Lecture 14 slides — Shortest Paths (PDF)](https://www3.cs.stonybrook.edu/~skiena/373/videos/pdf/L14.pdf) — Stony Brook course slides directly covering Sections 6.1 and 6.3.

## Sources (external, beyond the original material)
- [learngraphtheory.org — Dijkstra vs Bellman-Ford vs Floyd-Warshall](https://learngraphtheory.org/articles/dijkstra-vs-bellman-ford-vs-floyd-warshall.html) — current practical comparison of the shortest-path algorithm family, directly extending this chapter's Dijkstra's/Floyd's coverage.
- [Baeldung — Dijkstra's vs Bellman-Ford Algorithm](https://www.baeldung.com/cs/dijkstra-vs-bellman-ford) — independent confirmation of the non-negative-weight boundary this chapter flags.
- [learngraphtheory.org — Union-Find (Disjoint Set) Explained](https://learngraphtheory.org/articles/union-find.html) — modern treatment adding path compression on top of this chapter's union-by-size implementation.
- [GeeksforGeeks — Union By Rank and Path Compression in Union-Find Algorithm](https://www.geeksforgeeks.org/dsa/union-by-rank-and-path-compression-in-union-find-algorithm/) — reference implementation of the modern combined optimization.
- [Skiena's Algorithm Design lecture videos and slides (Stony Brook University)](https://www3.cs.stonybrook.edu/~skiena/373/videos/)

## Footnotes
The book's own "Chapter Notes" (p. 224) cite:
- Cook & Cunningham, *Combinatorial Optimization*, Wiley, 1997 [CC97] — recommended for a more detailed treatment of network flow theory.
- Ahuja, Magnanti & Orlin, *Network Flows: Theory, Algorithms, and Applications*, Prentice Hall, 1993 [AMO93] — recommended for a more detailed treatment of network flow theory.
- Ford & Fulkerson, 1962 [FF62] — originators of the augmenting-path method for network flow.
- Edmonds & Karp, 1972 [EK72] — proved that always selecting a shortest (geodesic) augmenting path guarantees `O(n³)` augmentations suffice for optimization.
- [RS96] — fuller technical writeup of the "Dialing for Documents" telephone-code reconstruction system described in the war story.

## Claude's pick — what I'd flag as most important
- **Dijkstra's-is-Prim's-with-one-changed-comparison** is the single most illuminating structural fact in the chapter — once it clicks, both algorithms' implementations, correctness intuitions, and complexity bounds become one mental object instead of two.
- **Max-flow-min-cut duality** is the chapter's deepest idea and the reason network flow reaches so far beyond literal pipe networks — any time "how much can get through" and "where's the weakest link" feel like the same question about your system, they probably are, provably.
- **"Design graphs, not algorithms"** (Section 6.6) is the single most reusable engineering habit in the chapter, independent of graphs specifically — the five Stop-and-Think reformulations are worth re-reading any time you're about to write bespoke combinatorial logic for an assignment, ordering, grouping, or routing problem.

## Related
- Previous: [[Chapter 5 - Graph Traversal]]
- Next: Chapter 7, "Combinatorial Search and Heuristic Methods" (built by a parallel agent)
- MOC: [[The Algorithm Design Manual - MOC]] (not yet built)
