---
title: "Chapter 4.3 — Minimum Spanning Trees"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 4.3
tags: [book-notes, algorithms, graphs, java]
status: done
---

# Chapter 4.3 — Minimum Spanning Trees

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 4 "Graphs," Section 4.3 "Minimum Spanning Trees," pp. 604–630. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Every correct MST algorithm — Prim's, Kruskal's, or otherwise — is secretly just repeated application of one simple fact (the cut property: the cheapest edge crossing any cut must be in the MST); the two classic algorithms differ only in *how* they efficiently find that cheapest crossing edge at each step.

## Why this matters
MSTs solve the "cheapest way to connect everything" problem that shows up constantly in network design (power, telecom, roads), clustering, and approximation algorithms for harder problems, and this section's cut property is one of the cleanest examples in the whole book of a simple proof-by-contradiction insight generating an entire family of correct algorithms almost for free.

## Direct quotes from the source
> [!quote] On the cut property's generative power
> "The cut property... is the basis for the algorithms that we consider for the MST problem. Specifically, they are special cases of the following [greedy algorithm]: apply the cut property to accept an edge as an MST edge, continuing until finding all of the MST edges."

> [!quote] On the field's maturity
> "The existence of such a simple, efficient, and useful algorithm for such a challenging task is quite remarkable."

> [!quote] On the still-open linear-time question
> "On the one hand, no theoretical results have been developed that deny the existence of an MST algorithm that is guaranteed to run in linear time for all graphs. On the other hand, the goal of developing algorithms for computing the MST of sparse graphs in linear time remains elusive."

> [!quote] On practical status
> "In summary, we can consider the MST problem to be 'solved' for practical purposes. For most graphs, the cost of finding the MST is only slightly higher than the cost of extracting the graph's edges."

## The chapter in full (so you never need to go back to the source)

### 1. Setup: edge-weighted graphs
An **edge-weighted graph** associates a weight (cost) with every edge — distances on a flight-route map, wire length/cost in a circuit, etc. A **spanning tree** of a graph is a connected, acyclic subgraph that includes every vertex. A **minimum spanning tree (MST)** is a spanning tree whose total edge weight is no larger than any other spanning tree's.

**Standing assumptions** the book adopts to streamline the presentation (each is a real anomaly that *can* occur but is "generally easy to handle"):
- **The graph is connected** — otherwise no spanning tree (hence no MST) exists at all; disconnected graphs are handled by computing an MST per component, collectively a **minimum spanning forest**.
- **Weights need not be distances** — may be cost, time, or anything else; the book uses Euclidean-distance examples for visual intuition only.
- **Weights may be zero or negative** — doesn't break anything; just means "minimum total weight spanning subgraph" rather than any real-world distance intuition.
- **Weights are all distinct** — this is a genuine simplifying assumption (not automatically true) adopted purely to make the correctness proofs clean; the book notes the algorithms work unmodified even with equal weights, but then the MST may not be unique.

### 2. The cut property — the single idea everything rests on
A **cut** of a graph is a partition of its vertices into two nonempty, disjoint sets. A **crossing edge** connects a vertex in one set to a vertex in the other.

**Proposition J (cut property)**: for any cut, the crossing edge of minimum weight is in the MST.

*Proof (by contradiction)*: let `e` be the minimum-weight crossing edge and suppose the MST `T` does *not* contain it. Adding `e` to `T` creates exactly one cycle (since `T` is a tree — adding any edge to a tree creates exactly one cycle, a basic tree property). That cycle must cross the cut at least one more time via some other edge `f` (since a cycle visits both sides of any cut an even number of times, and it already crosses once via `e`). Since `e` is minimal and weights are distinct, `f` has strictly higher weight than `e`. Swapping `f` out and `e` in yields a spanning tree of strictly lower total weight — contradicting `T`'s assumed minimality. ∎

This single proof, resting on two basic tree facts (adding an edge to a tree creates one cycle; removing a tree edge splits it into two subtrees), is the entire engine behind both algorithms in this section.

### 3. The greedy MST algorithm — the general template
**Proposition K (greedy MST algorithm)**: starting with all edges colored gray, repeatedly find a cut with no black edges, color its minimum-weight crossing edge black, and stop once `V-1` edges are black — this colors exactly the MST black.

*Proof*: every edge colored black is in the MST, by the cut property (Proposition J), applied fresh at each step. Once fewer than `V-1` edges are black, some cut still has no black edges (since the graph is connected and not yet fully spanned), so the process can always continue until exactly `V-1` black edges form a spanning tree.

Prim's and Kruskal's algorithms are both literally **instances of this one template** — they differ only in *which* cuts they examine and how they efficiently find the minimum crossing edge each time.

### 4. The `Edge` and `EdgeWeightedGraph` data types
```java
public class Edge implements Comparable<Edge> {
    private final int v, w;       // the edge's two vertices
    private final double weight;
    public Edge(int v, int w, double weight) { this.v = v; this.w = w; this.weight = weight; }
    public double weight() { return weight; }
    public int either() { return v; }                  // either endpoint
    public int other(int vertex) {                      // the other endpoint, given one
        if (vertex == v) return w;
        else if (vertex == w) return v;
        else throw new RuntimeException("Inconsistent edge");
    }
    public int compareTo(Edge that) {                   // natural order: by weight
        if (this.weight() < that.weight()) return -1;
        else if (this.weight() > that.weight()) return +1;
        else return 0;
    }
}
```
The `either()`/`other()` pairing is the idiomatic way to walk an edge's two vertices without caring which one is "first": `int v = e.either(), w = e.other(v);`. `EdgeWeightedGraph` is `Graph` with `Bag<Edge>[]` adjacency lists instead of `Bag<Integer>[]` — each edge still appears in *both* endpoints' lists (same as undirected `Graph`), but now there's genuinely only *one* `Edge` object per edge, referenced twice (once from each endpoint's list) — not two separate copies of the weight.

### 5. Prim's algorithm — grow one tree
**Core idea**: start with any single vertex as a trivial one-vertex tree; repeatedly add the cheapest edge connecting a tree vertex to a non-tree vertex, until `V-1` edges have been added.

**Proposition L**: Prim's algorithm correctly computes the MST — immediate from Proposition K, since the growing tree's vertex set always defines a cut with no black edges yet, and the algorithm always takes that cut's minimum crossing edge.

**Lazy version** (`LazyPrimMST`) — uses a plain `MinPQ<Edge>` holding *all* edges seen so far from tree vertices (including many that later become ineligible — connecting two vertices *already both* on the tree):
```java
public class LazyPrimMST {
    private boolean[] marked;      // MST vertices
    private Queue<Edge> mst;       // MST edges
    private MinPQ<Edge> pq;        // crossing (and ineligible) edges
    public LazyPrimMST(EdgeWeightedGraph G) {
        pq = new MinPQ<Edge>();
        marked = new boolean[G.V()];
        mst = new Queue<Edge>();
        visit(G, 0);
        while (!pq.isEmpty()) {
            Edge e = pq.delMin();
            int v = e.either(), w = e.other(v);
            if (marked[v] && marked[w]) continue;   // ineligible — both already on tree
            mst.enqueue(e);
            if (!marked[v]) visit(G, v);
            if (!marked[w]) visit(G, w);
        }
    }
    private void visit(EdgeWeightedGraph G, int v) {
        marked[v] = true;
        for (Edge e : G.adj(v))
            if (!marked[e.other(v)]) pq.insert(e);
    }
}
```
**Proposition M**: lazy Prim uses space proportional to `E` and time proportional to `E log E` (each of up to `E` edges is inserted and removed once, each priority-queue operation costing `O(log E)`).

**Eager version** (`PrimMST`, Algorithm 4.7) — the key optimization: for each non-tree vertex, only the *single cheapest known* edge connecting it to the tree is worth keeping, not every edge seen. This is implemented with an `IndexMinPQ<Double>` plus two vertex-indexed arrays, `edgeTo[]` (shortest known tree-connecting edge for each vertex) and `distTo[]` (its weight):
```java
public class PrimMST {
    private Edge[] edgeTo;
    private double[] distTo;
    private boolean[] marked;
    private IndexMinPQ<Double> pq;
    public PrimMST(EdgeWeightedGraph G) {
        edgeTo = new Edge[G.V()];
        distTo = new double[G.V()];
        marked = new boolean[G.V()];
        for (int v = 0; v < G.V(); v++) distTo[v] = Double.POSITIVE_INFINITY;
        pq = new IndexMinPQ<Double>(G.V());
        distTo[0] = 0.0;
        pq.insert(0, 0.0);
        while (!pq.isEmpty()) visit(G, pq.delMin());
    }
    private void visit(EdgeWeightedGraph G, int v) {
        marked[v] = true;
        for (Edge e : G.adj(v)) {
            int w = e.other(v);
            if (marked[w]) continue;
            if (e.weight() < distTo[w]) {
                edgeTo[w] = e;
                distTo[w] = e.weight();
                if (pq.contains(w)) pq.change(w, distTo[w]);
                else pq.insert(w, distTo[w]);
            }
        }
    }
}
```
`marked[]` is technically redundant with `distTo[w] == infinity` but kept for clarity. **Proposition N**: eager Prim uses extra space proportional to `V` (a real improvement over lazy Prim's `O(E)`) and time proportional to `E log V` (worst case) — asymptotically about the same as lazy Prim for typical sparse graphs (`lg E ~ lg V`), but a meaningful constant-factor space win.

### 6. Kruskal's algorithm — merge a forest
**Core idea**: process all edges in increasing weight order; take an edge for the MST unless it would create a cycle with already-accepted edges, stopping after `V-1` edges are accepted. The accepted edges form a *forest* of growing trees that gradually merges into one final tree.

**Proposition O**: Kruskal's algorithm correctly computes the MST — immediate from Proposition K. If the next (sorted) edge doesn't create a cycle, it necessarily crosses a cut defined by "vertices connected to one of its endpoints by already-black edges" (and that cut's complement); since no crossing edge has been seen yet at a lower weight (sorted order) and this edge doesn't close a cycle, it is that cut's minimum crossing edge.

```java
public class KruskalMST {
    private Queue<Edge> mst;
    public KruskalMST(EdgeWeightedGraph G) {
        mst = new Queue<Edge>();
        MinPQ<Edge> pq = new MinPQ<Edge>(G.edges());
        UF uf = new UF(G.V());
        while (!pq.isEmpty() && mst.size() < G.V()-1) {
            Edge e = pq.delMin();
            int v = e.either(), w = e.other(v);
            if (uf.connected(v, w)) continue;    // would create a cycle — reject
            uf.union(v, w);
            mst.enqueue(e);
        }
    }
}
```
This is the natural home for the book's three data structures finally meeting in one algorithm: a **priority queue** (Section 2.4) to process edges by weight, **union-find** (Section 1.5) to detect cycle-forming edges in near-constant time, and a **queue** (Section 1.3) to collect results.

**Proposition N (continued)**: Kruskal's algorithm costs space proportional to `E` and time proportional to `E log E` — building the priority queue costs up to `E` compares, and each of up to `E` extractions costs `O(log E)`. Despite an asymptotically identical bound to lazy Prim, **Kruskal's is generally slower in practice** than Prim's, because it must perform a `connected()` union-find query for *every* edge examined, on top of the priority-queue work both algorithms share.

### 7. Historical notes and the open linear-time question
Prim's algorithm (1961, independently also Dijkstra soon after) was actually preceded by Jarník's 1939 presentation of essentially the same idea (hence some authors call it "Jarník's algorithm"), and even earlier, a remarkable **1926** paper by Borůvka addressed the same power-distribution problem and sketched both the Prim-style and a third approach (**Borůvka's algorithm**: repeatedly add, in one parallel pass, the cheapest edge leaving *each* current tree in the forest — rediscovered by Sollin in 1961, and notable today as a basis for parallel MST algorithms). Kruskal published his algorithm in 1956.

Comparative asymptotic bounds (`V` vertices, `E` edges):

| Algorithm | Space | Time |
|---|---|---|
| Lazy Prim | `E` | `E log E` |
| Eager Prim | `V` | `E log V` |
| Kruskal | `E` | `E log E` |
| Fredman–Tarjan (1984, Fibonacci heaps) | `V` | `E + V log V` |
| Chazelle (1997) | `V` | "very, very nearly, but not quite" `E` |
| (open) | `V` | `E`? |

No one has proven a true worst-case linear-time MST algorithm is *impossible*, but none is known either — Chazelle's 1997 algorithm gets so close to linear it's "indistinguishable from linear in any conceivable practical situation," yet is far too complicated for real use. The book's verdict: for practical purposes the MST problem is **solved** — Prim's and Kruskal's, as implemented here, find MSTs of huge real-world graphs (even millions of edges) in time barely above the cost of just reading the edges.

### 8. Q&A
- **Do Prim's and Kruskal's algorithms work on directed graphs?** No — the directed analogue (minimum cost arborescence) is a genuinely harder, different problem.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Spanning tree | connected, acyclic, includes every vertex |
| MST | minimum-total-weight spanning tree |
| Cut | a partition of vertices into two nonempty sets |
| Cut property (Prop. J) | the minimum-weight crossing edge of any cut is in the MST |
| Greedy MST algorithm (Prop. K) | repeatedly color black the min crossing edge of a cut with no black edges — generates the whole MST |
| `Edge.either()`/`other(v)` | idiomatic way to walk an edge's two vertices without caring which is "first" |
| Prim's algorithm | grows ONE tree, one crossing edge at a time |
| Lazy Prim | `MinPQ<Edge>` holding all seen edges, including ineligible ones; `O(E log E)` time, `O(E)` space |
| Eager Prim | `IndexMinPQ` holding only the single best edge per non-tree vertex; `O(E log V)` time, `O(V)` space |
| Kruskal's algorithm | processes ALL edges by increasing weight, merges a FOREST via union-find; `O(E log E)` |
| Kruskal vs. Prim | same asymptotic bound, but Kruskal is slower in practice (extra `connected()` call per edge) |
| Linear-time MST | still an open research question for the fully general case |

## Explain it simply (the Feynman test)
Imagine you're wiring up a neighborhood with the cheapest possible set of cables so every house is connected, directly or indirectly. The cut property says something almost obvious once you see it: if you split all the houses into any two groups, however you like, the single cheapest cable that could connect *some* house in group A to *some* house in group B is *guaranteed* to be worth including — because if you didn't include it, you'd have some other, pricier cable doing that same "bridge the two groups" job, and swapping the cheap one in for the expensive one only saves money.

Prim's algorithm uses this by growing one connected blob of wired houses outward, always grabbing the cheapest cable that reaches a new house. Kruskal's algorithm instead looks at every possible cable sorted cheapest-first and grabs each one *unless* it would just reconnect two houses that are already connected to each other (which would be a wasteful loop). Both strategies are secretly doing the exact same "obviously correct" cut-property move — they just scan for it in different orders.

## First-principles breakdown
**Claim: the minimum-weight crossing edge of any cut must be in the MST.**
1. *Plain statement*: split the vertices into any two nonempty groups however you like; whichever edge connecting the two groups is cheapest is guaranteed to belong to the minimum spanning tree.
2. *Assumption*: this relies on edge weights being distinct (so there's a single unambiguous cheapest crossing edge, and no tie to complicate "the" minimum); the book notes the conclusion still holds with equal weights, just with a messier proof.
3. *Ground truth*: a tree has exactly two structural guarantees used here — adding any edge to a tree creates exactly one cycle, and that cycle, since it is a closed loop through the two groups, must cross the cut an even number of times (it has to come back to where it started).
4. *Rebuild*: suppose the MST somehow skipped the cheapest crossing edge `e`. Adding `e` to the MST creates one cycle; since the cycle crosses the cut an even number of times and already uses `e` once, it must use at least one *other* crossing edge `f` to close back up — and since `e` was the cheapest crossing edge and all weights differ, `f` costs strictly more. Removing `f` and keeping `e` breaks that one cycle (restoring a tree) while strictly lowering total weight — meaning the original MST wasn't actually minimal, a contradiction.
5. *Boundary*: this argument needs a genuine cut (both sides nonempty) in a connected graph; it says nothing about which of several equally-cheap crossing edges "must" be chosen if weights tie, which is exactly why the book assumes distinct weights to keep the proof (and MST uniqueness) clean.

## Visual representation

```mermaid
flowchart LR
    subgraph CutExample["A cut: {0,1,2,3} vs {4,5,6,7}"]
        direction LR
        G0((0)) --- G1((1))
        G1 --- G2((2))
        G2 --- G3((3))
        G4((4)) --- G5((5))
        G5 --- G6((6))
        G6 --- G7((7))
        G0 -.->|"crossing edge, min weight \u2192 MUST be in MST"| G4
        G2 -.->|"crossing edge, higher weight"| G6
    end
```

```mermaid
flowchart TD
    A["Prim's: start at vertex 0, tree = {0}"] --> B["Add cheapest edge\nfrom a tree vertex\nto a non-tree vertex"]
    B --> C{"V-1 edges added?"}
    C -- No --> B
    C -- Yes --> D["MST complete"]
```

```mermaid
flowchart TD
    E["Kruskal's: sort all edges by weight"] --> F["Take next cheapest edge"]
    F --> G{"Does it connect\ntwo vertices already\nin the same tree\n(union-find connected)?"}
    G -- Yes, would cycle --> H["Reject edge"]
    H --> F
    G -- No --> I["Accept edge, union the two trees"]
    I --> J{"V-1 edges accepted?"}
    J -- No --> F
    J -- Yes --> K["MST complete"]
```

## Worked example — built directly in your vault
Built and verified in `Examples/`:
- `Edge.java` — the weighted-edge data type with `either()`/`other()`/`compareTo()`.
- `EdgeWeightedGraph.java` — adjacency-list edge-weighted graph, built from an input file, with `edges()` gathering each edge exactly once (filtering duplicate traversal via `other(v) > v`, exactly as the book's snippet does).
- `MyMinPQ.java` — a minimal binary-heap `MinPQ<Item extends Comparable<Item>>` (the book's own `MinPQ` from Chapter 2.4, reproduced here since this chapter depends on it).
- `LazyPrimMST.java`, `PrimMST.java` (eager, via a simple `IndexMinPQ<Double>`), `KruskalMST.java` — all three MST algorithms.
- `MSTDemo.java` — builds `tinyEWG.txt` (the book's own 8-vertex, 16-edge sample graph), runs all three algorithms, and verifies: (a) all three report the identical MST weight `1.81` (matching the book's own stated output exactly), (b) all three produce exactly `V-1 = 7` edges, (c) lazy Prim's and eager Prim's edge sets are identical (both grow the same single tree), confirming the eager optimization changes performance, not correctness.
- `tinyEWG.txt` — the book's own test graph, transcribed directly from the page-604 figure's edge list.

To run: `javac *.java && java MSTDemo` from `Examples/`.

## Real-world implementation guide
1. Default to **eager Prim's** for most practical sparse-graph MST work — it has the best space bound of the three and is at least as fast as Kruskal's in practice.
2. Reach for **Kruskal's** specifically when edges arrive pre-sorted or nearly sorted, or when you want MST edges to come out in increasing-weight order as a side effect (useful for incremental/threshold-based clustering).
3. When modeling a real network-design problem, double-check whether your weights can legitimately be negative or zero before assuming "shortest" and "minimum" coincide with physical distance — the algorithms don't care, but your downstream interpretation might.
4. If working with a graph that might be disconnected, explicitly compute connected components first (Section 4.1's `CC`) and run the MST algorithm within each component separately, rather than letting the algorithm silently produce a nonsensical partial result.

Checklist for this week:
- [ ] Run `MSTDemo` and manually verify at least one MST edge is indeed the cheapest crossing edge for some cut you pick by hand.
- [ ] Identify a real "connect everything as cheaply as possible" problem you've encountered (network, logistics, UI layout) and sketch how you'd model it as an edge-weighted graph.
- [ ] Trace through why Kruskal's algorithm needs union-find specifically, by considering what would go wrong if you used plain DFS-based `CC` instead and had to recompute it after every accepted edge.

## What the source doesn't tell you — community perspective (2024–2025)
- **Borůvka's algorithm**, barely more than a historical footnote in this section, is the real engine behind most *parallel* and *distributed* MST implementations used today (e.g., in big-data graph-processing frameworks), precisely because its "all trees grow simultaneously" structure parallelizes far more naturally than Prim's or Kruskal's inherently sequential growth.
- **Tarjan's and others' near-linear MST research** continued after this book's writing; as of recent survey work, the best known deterministic bound for general graphs remains just above linear (the Fredman-Tarjan / Chazelle lineage), and a randomized linear-time algorithm (Karger–Klein–Tarjan, 1995) exists but is rarely used in production due to implementation complexity versus the simplicity of Prim's/Kruskal's for practical sizes.
- **Modern graph libraries** (e.g., NetworkX, Boost Graph Library) ship both Prim's and Kruskal's and generally default to whichever has the better constant-factor performance for the library's typical use case, confirming the book's own framing that the "right" algorithm choice is a practical, not asymptotic, decision once you're past `O(E log V)`-class alternatives.
- **MST-based clustering** (cutting the `k-1` most expensive edges from an MST to get `k` clusters) is a widely used practical technique not covered in this section but directly built on it — a natural next step once you have a working MST implementation.

## Deeper commentary — how this applies to your setup specifically
This section's cut property is a genuinely transferable proof technique beyond graphs — "assume the opposite, show you could do strictly better, contradiction" is the same shape of argument used throughout the book's other greedy-algorithm correctness proofs (e.g., Huffman coding in Chapter 5). If any future vault note tackles Huffman coding, cross-link it here since the proof skeleton is nearly identical.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Internalize the cut property as the single justification underlying every correct MST algorithm — new algorithms are new ways to find cheap crossing edges, not new ideas.
- [ ] Default to eager Prim's for general sparse-graph MST work; reach for Kruskal's when you want sorted-by-weight output or near-sorted input.
- [ ] Remember Kruskal's needs union-find, not DFS-based `CC`, specifically because it must answer "would this new edge create a cycle" incrementally, one edge at a time.
- [ ] Treat the MST problem as practically solved — don't reach for exotic near-linear algorithms unless profiling actually shows Prim's/Kruskal's as the bottleneck.

## Questions / things to decide for your own vault
- Once Section 4.4 (shortest paths) is built, is it worth a short comparison note on why MST's greedy cut-property proof does NOT transfer to shortest-path correctness (foreshadowing why Dijkstra's algorithm needs a different, though related, proof)?

## Practice
- Exercises: [[Chapter 4.3 - Exercises]] · Answers: [[Chapter 4.3 - Exercises - Answers]]
- Quiz: [[Chapter 4.3 - Quiz]] · Answers: [[Chapter 4.3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 4.3 - First-Principles Assignments]] · Answers: [[Chapter 4.3 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch4-3`

## Sources (external, beyond the original material)
- [Borůvka's algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Bor%C5%AFvka%27s_algorithm) — the 1926 approach the book mentions only historically, now the basis for most parallel MST implementations.

## Footnotes
No numbered endnotes in the book's own back-matter "Notes" apply specifically to this section beyond general citations for graph theory already covered in 4.1's and 4.2's notes.

## Claude's pick — what I'd flag as most important
- **The cut property is the whole chapter** — once it clicks, both algorithms are just "different bookkeeping for finding the same kind of edge," not two unrelated ideas to memorize separately.
- **Kruskal's is asymptotically tied with Prim's but practically slower** — a good reminder that Big-O comparisons don't settle every practical question; the constant-factor `connected()` calls matter.
- **The open linear-time MST question** is a great example, like Chapter 1's binary search overflow bug, of how even extremely well-studied, "solved for practical purposes" problems can still have genuinely open theoretical edges.

## Related
- Previous: [[Chapter 4.2 - Directed Graphs]]
- Next: [[Chapter 4.4 - Shortest Paths]]
- MOC: [[Algorithms, 4th Edition - MOC]]
