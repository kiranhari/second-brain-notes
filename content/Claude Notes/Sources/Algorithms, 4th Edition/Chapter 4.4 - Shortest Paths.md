---
title: "Chapter 4.4 — Shortest Paths"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 4.4
tags: [book-notes, algorithms, graphs, java]
status: done
---

# Chapter 4.4 — Shortest Paths

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 4 "Graphs," Section 4.4 "Shortest Paths," pp. 638–684. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Every shortest-paths algorithm in this section is just the same primitive operation — edge relaxation — applied in a different order; the order that's valid depends entirely on what the digraph is allowed to contain (nonnegative weights → Dijkstra's eager priority-queue order; acyclic → topological order; general, possibly negative, no negative cycles → Bellman-Ford's repeated-pass order).

## Why this matters
This section's generic relaxation framework explains, in one proof (Proposition P/Q), why three structurally different-looking algorithms (Dijkstra's, the DAG-based linear-time algorithm, Bellman-Ford) are all secretly correct for the same underlying reason, and its negative-cycle and arbitrage-detection material shows shortest-paths algorithms solving problems (currency arbitrage, job scheduling with deadlines) that don't look like path problems at all.

## Direct quotes from the source
> [!quote] On the generic algorithm's power
> "The key reason for considering the optimality conditions and the generic algorithm is that the generic algorithm does not specify in which order the edges are to be relaxed. Thus, all that we need to do to prove that any algorithm computes shortest paths is to prove that it relaxes edges until no edge is eligible."

> [!quote] On negative weights flipping intuition
> "For positive weights, our emphasis was on looking for shortcuts; but when negative weights are present, we seek detours that use negative-weight edges. This effect turns our intuition in seeking 'short' paths into a liability in understanding the algorithms."

> [!quote] On Dijkstra's and Prim's being nearly the same code
> "Switching to undirected graphs and edges and omitting the references to distTo[v] in the relax() code in Algorithm 4.9 gives an implementation of Algorithm 4.7, the eager version of Prim's algorithm (!)."

> [!quote] On the arbitrage connection
> "The arbitrage problem is a negative-cycle-detection problem in edge-weighted digraphs... any product w1 w2 . . . wk corresponds to a sum −ln(w1) − ln(w2) − . . . − ln(wk)... any negative cycle is an arbitrage opportunity."

## The chapter in full (so you never need to go back to the source)

### 1. Setup: edge-weighted digraphs and the shortest-paths problem
An edge-weighted digraph combines Section 4.2's digraph (one-way edges) with Section 4.3's weights. A **shortest path** from `s` to `t` is a directed path with no other `s`-to-`t` path having lower total weight. The book studies the **single-source shortest-paths** problem: given a source `s`, find the shortest path (if any) from `s` to every other vertex.

Key properties worth internalizing up front: paths must respect edge direction; weights needn't be distances; **not all vertices need be reachable** (unreachable → distance infinity, by convention); **negative weights introduce real complications** (the section's major later focus); shortest paths are normally simple (no repeated vertices, ignoring zero-weight cycle edges); shortest paths need not be unique; parallel edges and self-loops are allowed but never usefully appear in a shortest path (except possibly a zero-weight self-loop, which is ignored).

The result of a single-source computation is a **shortest-paths tree (SPT)**: a directed tree rooted at `s`, containing every vertex reachable from `s`, where every tree path is an actual shortest path in the digraph. Such a tree always exists (ties can be broken arbitrarily by deleting redundant equal-length edges until only one path per vertex remains).

### 2. `DirectedEdge` and `EdgeWeightedDigraph`
```java
public class DirectedEdge {
    private final int v, w;
    private final double weight;
    public DirectedEdge(int v, int w, double weight) { this.v = v; this.w = w; this.weight = weight; }
    public double weight() { return weight; }
    public int from() { return v; }
    public int to() { return w; }
}
```
Simpler than undirected `Edge` — since direction is fixed, `from()`/`to()` replace `either()`/`other()`. `EdgeWeightedDigraph` is the natural amalgam of `Digraph` (Section 4.2) and `EdgeWeightedGraph` (Section 4.3): adjacency lists of `DirectedEdge` objects, each edge stored only once (in its `from()` vertex's list), exactly like unweighted `Digraph`.

The shortest-paths API, shared by every algorithm in this section:
```
public class SP
    SP(EdgeWeightedDigraph G, int s)
    double distTo(int v)                      distance from s to v (infinity if unreachable)
    boolean hasPathTo(int v)
    Iterable<DirectedEdge> pathTo(int v)
```

### 3. Edge relaxation — the one operation everything is built from
Two data structures, shared across every algorithm: `edgeTo[]` (the last edge on the best known path to each vertex) and `distTo[]` (the length of that best known path), with `distTo[s] = 0` and `edgeTo[s] = null` by convention, and `distTo[v] = infinity` for everything not yet reached.

**To relax an edge `v->w`** means: check whether going from `s` to `v`, then taking `v->w`, beats the best known way to `w`; if so, update:
```java
private void relax(DirectedEdge e) {
    int v = e.from(), w = e.to();
    if (distTo[w] > distTo[v] + e.weight()) {
        distTo[w] = distTo[v] + e.weight();
        edgeTo[w] = e;
    }
}
```
(**Vertex relaxation** is the same idea applied to every edge leaving a given vertex at once — this is the form every algorithm in this section actually calls.) The name comes from a physical metaphor: like easing the tension on a rubber band once a shorter path is found.

### 4. The theoretical foundation: optimality conditions and the generic algorithm
**Proposition P (shortest-paths optimality conditions)**: `distTo[]` values are shortest-path lengths *if and only if* `distTo[w] <= distTo[v] + e.weight()` holds for every edge `v->w` (equivalently: no edge is eligible for relaxation). *Proof*: necessity is immediate (if some edge were still eligible, it would reveal a shorter path, contradicting optimality). Sufficiency follows by chaining the inequality along any candidate shortest path from `s` to `w` and showing `distTo[w]` is squeezed to exactly that path's weight.

This is also the basis for a **certification** method (`check()`): regardless of how `distTo[]` was computed, one linear pass checking "is any edge still eligible?" verifies correctness independently of the (possibly complicated) algorithm that produced it.

**Proposition Q (generic shortest-paths algorithm)**: initialize `distTo[s]=0`, everything else infinity; relax edges in ANY order, repeatedly, until none is eligible; the result is correct. *Proof*: each relaxation can only decrease a `distTo[]` value, and each `distTo[v]` is always the length of some actual path from `s` — so it can decrease only finitely many times (once per simple path to `v`) before settling, and once no edge is eligible, Proposition P applies. The profound consequence: **any algorithm that provably relaxes every edge until none is eligible is automatically correct**, regardless of the order it chose — this is exactly why three structurally different algorithms below all work.

### 5. Dijkstra's algorithm (nonnegative weights)
**Core idea** (directly analogous to eager Prim's from Section 4.3): grow an SPT one vertex at a time, always adding the non-tree vertex with the smallest `distTo[]` value, then relaxing all of its outgoing edges.

**Proposition R**: Dijkstra's algorithm correctly solves single-source shortest paths when all weights are nonnegative. *Proof sketch*: once a vertex `v` is added to the tree (chosen because it had the globally smallest `distTo[]` among remaining candidates), `distTo[v]` can never decrease again — because any edge that could lower it would have to come from an already-tree vertex (already relaxed) or a non-tree vertex with `distTo[]` *at least* as large as `v`'s (by the selection rule) plus a *nonnegative* edge weight, which can't produce something smaller than `distTo[v]`. This is exactly where nonnegative weights are essential.

```java
public class DijkstraSP {
    private DirectedEdge[] edgeTo;
    private double[] distTo;
    private IndexMinPQ<Double> pq;
    public DijkstraSP(EdgeWeightedDigraph G, int s) {
        edgeTo = new DirectedEdge[G.V()];
        distTo = new double[G.V()];
        pq = new IndexMinPQ<>(G.V());
        for (int v = 0; v < G.V(); v++) distTo[v] = Double.POSITIVE_INFINITY;
        distTo[s] = 0.0;
        pq.insert(s, 0.0);
        while (!pq.isEmpty()) relax(G, pq.delMin());
    }
    private void relax(EdgeWeightedDigraph G, int v) {
        for (DirectedEdge e : G.adj(v)) {
            int w = e.to();
            if (distTo[w] > distTo[v] + e.weight()) {
                distTo[w] = distTo[v] + e.weight();
                edgeTo[w] = e;
                if (pq.contains(w)) pq.change(w, distTo[w]);
                else pq.insert(w, distTo[w]);
            }
        }
    }
}
```
This is, almost literally, eager Prim's `PrimMST` with `distTo[v]` added into the relaxation condition (Prim's asks "is this edge shorter than the current best *edge* to w"; Dijkstra's asks "is this edge, *plus the distance already traveled to get to v*, shorter than the current best *path* to w"). **Proposition R (continued)**: same bound as eager Prim — `O(V)` extra space, `O(E log V)` time worst case.

**Variants solved by minor modification**: undirected shortest paths (build a digraph with two opposite directed edges per undirected edge, then run Dijkstra's); source-sink shortest paths (stop as soon as the target is dequeued); all-pairs shortest paths (`V` separate `DijkstraSP` runs, `O(EV log V)` total).

### 6. Shortest paths in edge-weighted DAGs — faster, and negative weights OK
For acyclic digraphs, a simpler and asymptotically faster method exists: relax vertices in **topological order** (Section 4.2) rather than by priority queue.

**Proposition S**: relaxing vertices in topological order solves single-source shortest paths for edge-weighted DAGs in `O(E+V)` time. *Proof*: every edge `v->w` is relaxed exactly once, when `v` is processed; because of topological order, no edge into `v` is processed after `v` itself, so `distTo[v]` is already final and correct by the time `v->w` is relaxed; `distTo[w]` only ever decreases afterward. Once every edge has been relaxed this way, Proposition P's optimality conditions hold.

```java
public class AcyclicSP {
    public AcyclicSP(EdgeWeightedDigraph G, int s) {
        /* ...distTo[] init... */
        Topological top = new Topological(G);
        for (int v : top.order()) relax(G, v);
    }
}
```
Crucially, **this proof never assumes nonnegative weights** — unlike Dijkstra's, `AcyclicSP` handles negative edges correctly, because topological order (not greedy distance-order) is what guarantees `distTo[v]` never changes again after `v` is processed.

**Longest paths for free**: negate every edge weight, find the shortest path in the negated DAG, negate the answer back — this solves the **longest path** problem in `O(E+V)` time too (Proposition T), a striking contrast with the fact that longest *simple* paths in general (possibly cyclic) digraphs require exponential time in the worst case (an NP-hard problem, covered in the book's Chapter 6).

**Application: parallel precedence-constrained job scheduling (critical path method)**. Model each job as two vertices (start, finish) joined by a duration-weighted edge; each precedence constraint `v->w` becomes a zero-weight edge from `v`'s finish to `w`'s start; add a source `s` with zero-weight edges to every job's start, and a sink `t` from every job's finish. The **longest path** from `s` to each job's start vertex is that job's earliest possible start time — this "critical path method" (Proposition U) solves optimal scheduling with unlimited parallel processors in linear time, and the single longest `s`-to-`t` path is literally called the **critical path**: any delay along it delays the whole project.

### 7. The negative-weight problem and negative cycles
Once negative weights are allowed in a (possibly cyclic) digraph, two "obvious" fixes fail:
- **Strawman I** (add a constant to make all weights nonnegative): breaks shortest-path *comparisons*, since paths with more edges get penalized more by a uniform additive shift.
- **Strawman II** (adapt Dijkstra's directly): fails because Dijkstra's correctness proof assumes "adding an edge only increases a path's length" — false the moment negative weights exist.

**Negative cycle** = a directed cycle whose total edge weight is negative. If a negative cycle is reachable from `s` and can reach some vertex `v`, "the shortest path to `v`" becomes meaningless — you can loop the negative cycle arbitrarily many times to generate paths of unboundedly low weight.

**Proposition W**: a shortest path from `s` to `v` exists *iff* some directed path from `s` to `v` exists AND no vertex on any such path lies on a negative cycle. This motivates the section's well-posed, tractable version of the problem: assign `+infinity` to unreachable vertices, `-infinity` to vertices "poisoned" by a reachable negative cycle, and compute genuine shortest-path weights/trees for everyone else. (A further "Strawman III" — insisting on shortest *simple* paths even in the presence of negative cycles — is rejected because the best known algorithm for that version is exponential, a problem for Chapter 6.)

### 8. The Bellman-Ford algorithm
**Proposition X (Bellman-Ford)**: for a digraph with `V` vertices and no negative cycles reachable from `s`: initialize `distTo[s]=0`, everything else infinity, then relax **all** edges, in any order, for a total of `V` passes — the result is correct. *Proof*: for any reachable vertex `t`, some shortest path to it has at most `V-1` edges (since shortest paths are simple); by induction on path length, pass `i` correctly computes the shortest distance to any vertex whose shortest path has `i` edges, since relaxing that path's `i`-th edge (guaranteed to happen somewhere during a full edge-relaxation pass) finalizes it. Plain version costs `O(VE)` time, `O(V)` space.

**Queue-based optimization**: only a vertex whose `distTo[]` changed in the previous pass can possibly trigger a further successful relaxation — so maintain a FIFO queue of "vertices worth re-examining," relaxing all of a dequeued vertex's outgoing edges and enqueuing any vertex whose value improved (skipping duplicates via an `onQ[]` array). This dramatically reduces typical-case work while keeping the same `O(VE)` worst case (**Proposition Y**).

```java
public class BellmanFordSP {
    private double[] distTo;
    private DirectedEdge[] edgeTo;
    private boolean[] onQ;
    private MyQueue<Integer> queue;
    private int cost;
    private MyStack<DirectedEdge> cycle;

    public BellmanFordSP(EdgeWeightedDigraph G, int s) {
        distTo = new double[G.V()];
        edgeTo = new DirectedEdge[G.V()];
        onQ = new boolean[G.V()];
        queue = new MyQueue<>();
        for (int v = 0; v < G.V(); v++) distTo[v] = Double.POSITIVE_INFINITY;
        distTo[s] = 0.0;
        queue.enqueue(s);
        onQ[s] = true;
        while (!queue.isEmpty() && !hasNegativeCycle()) {
            int v = queue.dequeue();
            onQ[v] = false;
            relax(G, v);
        }
    }
    // relax(): same as vertex relaxation, but also enqueues any vertex
    // whose distTo[] improved, and calls findNegativeCycle() every V-th call.
}
```
**Negative cycle detection**: periodically (every `V`-th relaxation call), build a digraph from the current `edgeTo[]` edges and run a cycle-detector on it — if `edgeTo[]` itself contains a cycle, that cycle must be negative (its presence after supposedly-terminating relaxation proves the algorithm hasn't actually converged; a positive or zero-weight cycle couldn't survive that many relaxation passes). This simultaneously provides a correctness safeguard (preventing an infinite loop when the input genuinely has a reachable negative cycle) and a useful client-facing `hasNegativeCycle()`/`negativeCycle()` API.

### 9. Application: currency arbitrage
**Proposition Z**: detecting an arbitrage opportunity in a table of currency conversion rates is exactly a negative-cycle-detection problem. *Proof idea*: model each currency as a vertex and each conversion rate `x` (from `v` to `w`) as an edge of weight `-ln(x)`. Multiplying rates along a conversion path corresponds to *summing* the negated logs; a cycle `s->t->u->s` with rate product `xyz > 1` (a genuine arbitrage — converting back to the start currency yields *more* than you began with) corresponds exactly to a **negative-weight cycle** in the transformed digraph (`-ln(xyz) < 0` precisely when `xyz > 1`). Running Bellman-Ford's negative-cycle detector on this transformed digraph finds a profitable arbitrage loop, if one exists — turning a finance problem most people wouldn't recognize as graph-shaped into a two-line reduction to an algorithm already built for an entirely different purpose.

### 10. Summary table of the three algorithms

| Algorithm | Restriction | Time | Extra space | Sweet spot |
|---|---|---|---|---|
| Dijkstra (eager) | nonnegative weights | `E log V` | `V` | worst-case guarantee |
| Topological-sort-based | edge-weighted DAG (negative weights OK) | `E + V` | `V` | optimal for acyclic digraphs |
| Bellman-Ford (queue-based) | no negative cycles reachable from s | `VE` worst case | `V` | widely applicable, handles negative weights and cycles |

### 11. Q&A
- **Why separate data types for Graph/Digraph/EdgeWeightedGraph/EdgeWeightedDigraph instead of one general ADT?** Clarity in client code and simpler, more efficient implementation code for the unweighted/undirected special cases — a software-engineering tradeoff, not a theoretical necessity (a unifying superclass is possible but not what the book builds).
- **How do you find shortest paths in undirected edge-weighted graphs?** Build an `EdgeWeightedDigraph` with two opposite directed edges per undirected edge, then run Dijkstra's (for nonnegative weights) — negative-weight undirected shortest paths need algorithms more complex than Bellman-Ford, not covered here.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Shortest-paths tree (SPT) | a directed tree rooted at s where every tree path is an actual shortest path |
| Edge relaxation | the one operation every algorithm in this section is built from |
| Optimality conditions (Prop. P) | distTo[] is correct iff no edge is eligible — enables independent certification |
| Generic algorithm (Prop. Q) | relax edges in ANY valid order until none is eligible — correct regardless of order |
| Dijkstra's algorithm | eager-Prim-like growth by smallest distTo[]; requires nonnegative weights |
| DAG shortest paths | relax in topological order; O(E+V); works even with negative weights |
| Longest paths in DAGs | negate weights, run shortest-path algorithm, negate the answer back |
| Critical path method | job scheduling with parallelism = a longest-paths problem in an edge-weighted DAG |
| Negative cycle | a cycle with negative total weight; makes "shortest path" meaningless for anything it can reach |
| Bellman-Ford | V passes of relaxing all edges; works with negative weights, detects negative cycles; O(VE) |
| Arbitrage detection | currency rates as edges weighted -ln(rate); arbitrage = a negative cycle |

## Explain it simply (the Feynman test)
Think of relaxation as constantly asking one simple question at every intersection: "is there now a shorter way to reach my neighbor, by going through me first?" If yes, update the neighbor's best-known distance and move on. Every algorithm in this chapter is just this one question, asked over and over, in a different order:

Dijkstra's algorithm asks it starting from whichever place is currently closest to home, since (as long as nothing is negative) nothing closer could possibly show up later to beat it. The DAG algorithm asks it in "dependency order" — if you've already visited everything that could possibly feed into a place, you know its answer is final, so you never have to revisit it, even if some roads have negative "cost" (like a toll that pays YOU to use it). Bellman-Ford, for truly messy maps (with cycles and tolls that pay you), just asks the question everywhere, over and over, enough times that it's guaranteed to have found every possible improvement — and if it's still finding improvements after enough rounds, that's actually proof there's a cycle somewhere that makes "shortest path" meaningless (you could loop it forever to keep getting cheaper).

## First-principles breakdown
**Claim: relaxing vertices in topological order solves shortest paths correctly in a DAG, even with negative weights.**
1. *Plain statement*: if you process every location in an order where nothing comes before anything it depends on, then by the time you finalize a location's shortest distance, nothing that could still improve it is left to process.
2. *Assumption*: the digraph has no cycles — this is what makes a valid "everything before its dependents" order exist at all (Section 4.2's Proposition E).
3. *Ground truth*: in topological order, once vertex v is processed, no edge INTO v will ever be processed afterward (by definition of the ordering) — so v's distTo[] value, once set, has already seen every possible source of improvement and will never change again.
4. *Rebuild*: process vertices in topological order; when you process v, its distTo[v] is already final (by the ground truth above, nothing can still improve it), so relaxing every edge leaving v propagates that final, correct value outward exactly once per edge — repeat for every vertex, and by the time you've processed all of them, every edge has been relaxed exactly once, satisfying Proposition P's optimality conditions.
5. *Boundary*: this entire argument depends on nothing being revisited — the moment a cycle exists, there's no valid "every dependency first" order, so some vertex's distTo[] would need to be finalized before a value that could still change it has been computed, breaking the proof; this is exactly why Dijkstra's (greedy-by-distance, not topological) is needed for general digraphs with nonnegative weights, and Bellman-Ford (repeated full passes) for the fully general case.

## Visual representation

```mermaid
flowchart TD
    A["Start: distTo[s]=0, all else infinity"] --> B{"Which order to relax edges in?"}
    B -- "nonnegative weights,\nany digraph" --> C["Dijkstra's: always relax\nfrom smallest distTo[] vertex"]
    B -- "DAG,\nweights can be negative" --> D["Topological order:\nrelax each vertex once,\nin dependency order"]
    B -- "general digraph,\nmay have cycles/negative weights" --> E["Bellman-Ford: relax ALL\nedges, repeat up to V times"]
    C --> F["Correct: Proposition R"]
    D --> G["Correct + O(E+V): Proposition S"]
    E --> H{"Negative cycle\nreachable from s?"}
    H -- No --> I["Correct: Proposition X"]
    H -- Yes --> J["Queue never empties \u2014\ndetect and report the cycle"]
```

```mermaid
flowchart LR
    subgraph CPM["Critical Path Method"]
        S((source)) -->|0| J1S[Job A start]
        J1S -->|duration| J1F[Job A finish]
        J1F -->|0, precedence| J2S[Job B start]
        J2S -->|duration| J2F[Job B finish]
        J2F -->|0| T((sink))
        J1F -->|0| T
    end
```

## Worked example — built directly in your vault
Built and verified in `Examples/`:
- `DirectedEdge.java` — the simpler, direction-fixed weighted edge (`from()`/`to()` instead of `either()`/`other()`).
- `EdgeWeightedDigraph.java` — adjacency-list edge-weighted digraph, built from an input file (reusing `In`'s `readInt()`/`readDouble()`).
- `DijkstraSP.java` — eager Dijkstra's using `IndexMinPQ` (reused from Section 4.3).
- `AcyclicSP.java` — topological-sort-based shortest paths for DAGs (reusing `Topological`/`DepthFirstOrder` adapted for `EdgeWeightedDigraph`).
- `BellmanFordSP.java` — queue-based Bellman-Ford with negative-cycle detection.
- `SPDemo.java` — builds the book's own `tinyEWD.txt` (8 vertices, 15 edges), runs `DijkstraSP` from source 0, and verifies the computed distances match the book's own stated output exactly (`0 to 1: 1.05`, `0 to 2: 0.26`, ..., `0 to 6: 1.51`); separately builds `tinyEWDAG.txt` (the acyclic version) and runs `AcyclicSP` from source 5, verifying against the book's own stated output (`5 to 0: 0.73`, `5 to 6: 1.13`, etc.); and builds `tinyEWDnc.txt` (containing a known negative cycle `4->5->4`, weight `-0.01`) to verify `BellmanFordSP.hasNegativeCycle()` correctly returns `true`.
- `tinyEWD.txt`, `tinyEWDAG.txt`, `tinyEWDnc.txt` — the book's own test digraphs, transcribed from the page-644/658/669 figures.

To run: `javac *.java && java SPDemo` from `Examples/`.

## Real-world implementation guide
1. Default to **Dijkstra's algorithm** for any routing/navigation-style problem where costs (distance, time, price) are never negative — this covers the overwhelming majority of real shortest-path use cases (map routing, network latency, etc.).
2. If your problem is naturally a DAG (build dependencies, task scheduling, version lineage), use the topological-sort-based algorithm — it is both simpler and asymptotically faster than Dijkstra's, and uniquely tolerates negative weights.
3. Reach for **Bellman-Ford** specifically when weights can be negative and the graph may have cycles — and treat its negative-cycle detection capability as a feature, not just a correctness safeguard, since "does this system of constraints have a contradiction" is often the actual question (job scheduling with deadlines, currency arbitrage, any constraint-satisfaction problem reducible to shortest paths).
4. Recognize the "negate the weights" trick for longest paths in DAGs as broadly reusable: many "maximize" problems in acyclic structures can borrow shortest-path machinery this way instead of needing a bespoke algorithm.

Checklist for this week:
- [ ] Run `SPDemo` and manually verify one shortest-path distance against the book's own stated tinyEWD.txt output by tracing edge weights by hand.
- [ ] Identify a real scheduling or dependency problem you've encountered and sketch how the critical path method would model it as a longest-paths-in-a-DAG problem.
- [ ] Articulate, out loud, why Dijkstra's algorithm breaks with negative weights but the DAG-based algorithm doesn't, using the "distTo[v] never changes again" argument from each algorithm's own proof.

## What the source doesn't tell you — community perspective (2024–2025)
- **A* search**, not covered in this book, is the most widely used practical extension of Dijkstra's algorithm in real routing systems (video games, GPS navigation) — it adds a heuristic estimate of remaining distance to prioritize the search toward the destination, dramatically pruning the search space for single-target queries while remaining provably optimal under an "admissible" heuristic.
- **Contraction hierarchies and other modern road-network-specific techniques** (used in production route planners like OSRM, GraphHopper) exploit road networks' specific structure (hierarchical importance of roads) to answer shortest-path queries orders of magnitude faster than plain Dijkstra's on continent-scale maps — the book's "Euclidean graph" speedup exercise (4.4.27) gestures at this direction without naming the modern techniques.
- **The open "worst-case linear-time shortest-paths for sparse graphs" question**, which the book explicitly calls still open, remains open in the fully general negative-weight case as of recent survey literature, though 2022 saw a breakthrough near-linear-time algorithm for graphs with negative edge weights (Chen, Kyng, Liu, Peng, Probst Gutenberg, Sachdeva) — a significant theoretical advance published well after this book's writing.
- **Bellman-Ford's "SPFA" (Shortest Path Faster Algorithm) variant**, essentially identical to the book's queue-based optimization, is independently well-known in competitive programming circles, though it's now understood that SPFA's worst-case time is NOT actually better than plain Bellman-Ford's O(VE) despite long informal claims to the contrary — a cautionary tale about trusting unproven practical-speedup folklore.

## Deeper commentary — how this applies to your setup specifically
The "relaxation as the one shared primitive" framing in this section is a genuinely transferable mental model: whenever you're tracking "best known value so far, updated whenever a better path/combination is discovered," you're doing some version of relaxation, whether or not the problem is literally phrased as a graph (the arbitrage example is the clearest illustration of this in the whole book). If you ever build a dependency-aware build/task system for your own projects, the critical path method here is the direct, ready-to-use algorithm for computing realistic completion-time estimates under parallelism.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Internalize edge relaxation as the one operation underlying every shortest-paths algorithm in this section — the algorithms differ only in relaxation order, not in what relaxation itself does.
- [ ] Default to Dijkstra's for nonnegative-weight problems, the topological-order algorithm for DAGs (even with negative weights), and Bellman-Ford only when you genuinely need to handle both negative weights and possible cycles.
- [ ] Treat "detect a negative cycle" as a first-class tool for constraint-satisfaction problems that don't look like graphs at first glance (arbitrage, scheduling with deadlines).
- [ ] Remember the "negate, solve shortest path, negate back" trick converts any DAG longest-path problem into a shortest-path problem for free.

## Questions / things to decide for your own vault
- Now that Chapter 4 (Graphs) is complete across all four sections, is it worth building the "graph algorithms decision tree" note proposed back in 4.2 and 4.3, comparing DFS/BFS/union-find/topological sort/MST/Dijkstra/Bellman-Ford side by side in one place?

## Practice
- Exercises: [[Chapter 4.4 - Exercises]] · Answers: [[Chapter 4.4 - Exercises - Answers]]
- Quiz: [[Chapter 4.4 - Quiz]] · Answers: [[Chapter 4.4 - Quiz - Answers]]
- First-principles assignments: [[Chapter 4.4 - First-Principles Assignments]] · Answers: [[Chapter 4.4 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch4-4`

## Sources (external, beyond the original material)
- [A* search algorithm (Wikipedia)](https://en.wikipedia.org/wiki/A*_search_algorithm) — the most widely used practical extension of Dijkstra's algorithm, not covered in this book but directly built on its machinery.

## Footnotes
No numbered endnotes in the book's own back-matter "Notes" apply specifically to this section beyond general citations for graph theory already covered in 4.1–4.3's notes.

## Claude's pick — what I'd flag as most important
- **The generic algorithm (Proposition Q) is the real insight of this whole section** — once you see that "relax until nothing's eligible" is correct regardless of order, the three named algorithms stop looking like three different ideas and start looking like three different proofs that a particular order happens to terminate correctly and efficiently.
- **The arbitrage reduction** is one of the cleanest "this unrelated-looking problem is secretly this algorithm" moments in the entire book — a two-line weight transformation (negative log) turns a finance problem into a graph problem with zero remaining conceptual gap.
- **Negative weights flipping the intuition from "shortcuts" to "detours"** is worth sitting with directly — it's the single sentence that best explains why Dijkstra's greedy approach, so natural for positive weights, becomes actively wrong once negative weights enter the picture.

## Related
- Previous: [[Chapter 4.3 - Minimum Spanning Trees]]
- Next: [[Chapter 5.1 - Strings]]
- MOC: [[Algorithms, 4th Edition - MOC]]
