---
title: "Chapter 4.2 — Directed Graphs"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 4.2
tags: [book-notes, algorithms, graphs, java]
status: done
---

# Chapter 4.2 — Directed Graphs

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 4 "Graphs," Section 4.2 "Directed Graphs," pp. 566–602. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Digraphs use the same adjacency-list representation and DFS/BFS machinery as undirected graphs, but the one-way nature of edges creates real structural complications that undirected graphs don't have — reachability is no longer symmetric, cycles matter enormously (precedence scheduling demands acyclicity), and "connectivity" splits into the much subtler notion of strong connectivity (computed by the deceptively simple Kosaraju's algorithm).

## Why this matters
This section's three payoff algorithms — directed cycle detection, topological sort, and Kosaraju's strong-components algorithm — are the foundation for every later scheduling, build-dependency, and "which things are mutually entangled" problem, and set up the edge-weighted digraph algorithms (MST, shortest paths) in the next two sections.

## Direct quotes from the source
> [!quote] On reachability's asymmetry
> "Except for this case [a vertex reachable from itself], the fact that w is reachable from v in a digraph indicates nothing about whether v is reachable from w. This distinction is obvious, but critical."

> [!quote] On topological sort's surprising simplicity
> "Remarkably, it turns out that we have already seen an algorithm for topological sort: a one-line addition to our standard recursive DFS does the job!"

> [!quote] On Kosaraju's algorithm
> "Kosaraju's algorithm is an extreme example of a method that is easy to code but difficult to understand... That we can solve this problem in digraphs as efficiently as the corresponding connectivity problem in undirected graphs was an open research problem for some time (resolved by R. E. Tarjan in the late 1970s)."

> [!quote] On the unsolved transitive-closure problem
> "A general solution that achieves constant-time [reachability] queries with substantially less than quadratic space is an unsolved research problem, with important practical implications: for example, until it is solved, we cannot hope to have a practical solution to the all-pairs reachability problem for a giant digraph such as the web graph."

## The chapter in full (so you never need to go back to the source)

### 1. Definitions
A **digraph** = vertices + directed edges, each an ordered pair. An edge `v->w` **points from** `v` and **points to** `w`; `v` is the edge's **head**, `w` its **tail** (terminology the book notes is occasionally confusing since "head/tail" conventions vary). **Outdegree** = edges leaving a vertex; **indegree** = edges entering it. A **directed path** follows edge directions; a **directed cycle** is a directed path whose first and last vertices coincide. `w` is **reachable** from `v` if a directed path leads from `v` to `w`; every vertex is reachable from itself by convention. Critically: reachability is **not symmetric** — `w` reachable from `v` says nothing about whether `v` is reachable from `w`. The book likens digraph processing to navigating a city of one-way streets with no uniform pattern — much harder to reason about at a glance than undirected connectivity, even though (counterintuitively) the digraph *data structure* is actually simpler (each edge stored once, not twice).

Typical digraph applications (vertex / edge): food web (species / predator-prey), web (page / hyperlink), program (module / external reference), phone network (phone / call), citation graph (paper / citation), financial network (stock / transaction).

### 2. The `Digraph` API and representation
```
public class Digraph
    Digraph(int V)                 create V-vertex digraph, no edges
    Digraph(In in)                 read digraph from input stream
    int V(), int E()
    void addEdge(int v, int w)     add edge v->w
    Iterable<Integer> adj(int v)   vertices pointed to by edges from v
    Digraph reverse()              a copy with every edge reversed
    String toString()
```
Nearly identical to `Graph`, except `addEdge` calls `add()` only *once* (edge stored only from `v`'s list, since it's one-way) — making the representation even simpler than the undirected case. The crucial structural difference: in an undirected graph's adjacency lists, "if v is on w's list, then w is on v's list" always holds; **digraphs have no such symmetry**, which is the root of nearly every extra complication in this section. `reverse()` builds a new `Digraph` with every edge flipped — useful because `adj(v)` only exposes edges pointing *from* v; finding edges pointing *to* v requires the reverse digraph (this is exactly what Kosaraju's algorithm exploits, see below). A `SymbolDigraph` (string-named vertices) is built identically to `SymbolGraph` from 4.1, substituting `Digraph` for `Graph`.

### 3. Reachability — `DirectedDFS`
The undirected `DepthFirstSearch`, with `Graph` swapped for `Digraph`, solves **single-source reachability**. The book adds a second constructor accepting multiple source vertices, solving **multiple-source reachability** — needed later for a string-processing application in Section 5.4, and for the single most important real-world application of this idea:

**Mark-and-sweep garbage collection**: model each object as a vertex, each reference as an edge; "directly accessible" objects (e.g. stack/static roots) are the source set. Running `DirectedDFS` from that set marks everything still reachable (potentially accessible); everything *unmarked* after the sweep can be reclaimed. This is a real strategy used in actual JVM garbage collectors, not a toy example.

**Proposition D**: DFS marks all vertices reachable from a source set in time proportional to the sum of their outdegrees (same proof as Proposition A for undirected graphs, just restricted to following edges in their one-way direction).

`DepthFirstPaths` and `BreadthFirstPaths`, likewise ported unchanged (renamed `DepthFirstDirectedPaths`/`BreadthFirstDirectedPaths` in the book's own exercises/booksite), solve **single-source directed paths** and **single-source shortest directed paths** respectively — identical code, digraph semantics.

### 4. Cycles and DAGs
A **directed acyclic graph (DAG)** has no directed cycles. The motivating application is **precedence-constrained scheduling**: given jobs with "must happen before" constraints (e.g. college course prerequisites), model jobs as vertices and constraints as edges; a feasible schedule exists *iff* the digraph is a DAG, and the schedule order itself is a **topological sort**: an ordering of vertices such that every edge points from an earlier vertex to a later one.

**`DirectedCycle`** detects a cycle using the simple but powerful observation that *the recursive call stack during DFS represents the current directed path under exploration* — exactly like the string in Tremaux maze exploration, but directional this time. An `onStack[]` array tracks which vertices are currently "in progress" (their `dfs()` call hasn't returned yet). If `dfs(v)` finds an edge `v->w` where `w` is **already on the stack**, that's proof of a path from `w` back to `v` (via the call stack) *plus* the edge `v->w`, i.e., a cycle — recovered by walking `edgeTo[]` backward from `v` to `w`.
```
public class DirectedCycle
    DirectedCycle(Digraph G)
    boolean hasCycle()
    Iterable<Integer> cycle()
```
Note: a graph can have an exponential number of distinct cycles, so the API deliberately only promises *one*, not all of them.

### 5. Depth-first vertex orderings and `Topological`
`DepthFirstOrder` captures three orderings a DFS naturally produces, depending on *when* a vertex is recorded relative to its recursive calls:
- **Preorder**: enqueue the vertex *before* its recursive calls (= order `dfs()` is first invoked on each vertex).
- **Postorder**: enqueue it *after* its recursive calls (= order `dfs()` calls finish/return).
- **Reverse postorder**: push it onto a *stack* after its recursive calls (= postorder, reversed).

**Proposition F / Algorithm 4.5**: *reverse postorder of a DAG is a topological sort.* Proof sketch: for any edge `v->w`, when `dfs(v)` is called, exactly one of three cases holds — `dfs(w)` already finished (so `w`'s postorder position precedes `v`'s); `dfs(w)` hasn't started yet (so `v->w` will trigger it, and it will finish before `dfs(v)` does); or `dfs(w)` started but hasn't finished (impossible in a DAG — this would mean a path from `w` back to `v` already exists, and `v->w` would close a cycle, contradicting DAG-ness). In both possible cases, `w` finishes before `v`, so `w` precedes `v` in postorder and therefore **follows** `v` in reverse postorder — exactly the topological-sort property, for every edge.

```java
public class Topological {
    private Iterable<Integer> order;
    public Topological(Digraph G) {
        DirectedCycle cyclefinder = new DirectedCycle(G);
        if (!cyclefinder.hasCycle()) {
            DepthFirstOrder dfs = new DepthFirstOrder(G);
            order = dfs.reversePost();
        }
    }
    public Iterable<Integer> order() { return order; }
    public boolean isDAG() { return order != null; }
}
```
**Proposition E**: a digraph has a topological order *iff* it's a DAG (cycle ⟹ impossible to order consistently; DAG ⟹ this very algorithm constructs one). **Proposition G**: topological sort runs in `O(V+E)` — one DFS to rule out cycles, another to compute reverse postorder, both linear.

The book flags the practical workflow this unlocks: (1) model jobs/constraints as a digraph, (2) use `DirectedCycle` as a *debugging tool* to find and fix constraint mistakes (any cycle = an unsatisfiable scheduling error, by definition — three jobs each required before the next, cyclically, can never all be satisfied), (3) once acyclic, use `Topological` to actually produce the schedule.

### 6. Strong connectivity and Kosaraju's algorithm
Two vertices are **strongly connected** if each is reachable from the other (mutual reachability) — the proper digraph analog of undirected "connected," since plain one-way reachability doesn't capture a genuine two-way relationship. Strong connectivity is an **equivalence relation** (reflexive, symmetric, transitive — the book states and briefly justifies each), partitioning vertices into **strong components**. A strongly connected digraph has exactly 1 strong component; a DAG has exactly `V` strong components (every vertex its own component, since no cycles means no mutual reachability between any distinct pair).

```
public class SCC
    SCC(Digraph G)
    boolean stronglyConnected(int v, int w)
    int count()
    int id(int v)
```

**Kosaraju's algorithm** computes this with startling economy — just a few added lines atop `CC`:
1. Compute the **reverse postorder of `G`'s reverse** (`G.reverse()`), via `DepthFirstOrder`.
2. Run a standard DFS on the *original* `G`, but visit unmarked vertices in that computed order (instead of plain numerical order `0..V-1`).
3. All vertices reached within one single top-level call to the recursive `dfs()` belong to one strong component — identified exactly as in `CC`.

```java
public class KosarajuSCC {
    private boolean[] marked;
    private int[] id;
    private int count;
    public KosarajuSCC(Digraph G) {
        marked = new boolean[G.V()];
        id = new int[G.V()];
        DepthFirstOrder order = new DepthFirstOrder(G.reverse());
        for (int s : order.reversePost())
            if (!marked[s]) { dfs(G, s); count++; }
    }
    private void dfs(Digraph G, int v) {
        marked[v] = true;
        id[v] = count;
        for (int w : G.adj(v))
            if (!marked[w]) dfs(G, w);
    }
    public boolean stronglyConnected(int v, int w) { return id[v] == id[w]; }
    public int id(int v) { return id[v]; }
    public int count() { return count; }
}
```
**Proposition H** (the correctness proof, genuinely subtle — the book calls this algorithm "easy to code but difficult to understand"): every vertex reached by one top-level `dfs(G,s)` call is strongly connected to `s`, and every vertex strongly connected to `s` *is* reached by that call. The forward direction (strongly-connected ⟹ reached together) is the harder half, resting on the fact that the reverse-postorder-of-the-reverse visiting order guarantees `dfs(G,v)` (for any `v` strongly connected to `s`) must be done before `dfs(G,s)` in the *reverse* digraph's DFS — which, worked through the two remaining cases, forces `v` and `s` into the same top-level call in the *original* digraph's DFS. (Full proof in the note's "Direct quotes"-adjacent source material; the book itself calls this "an extreme example of a method that is easy to code but difficult to understand.")

Historical note: efficiently solving strong connectivity "as cheaply as undirected connectivity" was an **open research problem for years**, resolved by Robert Tarjan in the late 1970s (Tarjan also has his own, different linear-time SCC algorithm, not covered in this section but commonly taught alongside Kosaraju's). **Proposition I**: Kosaraju's algorithm costs `O(V+E)` preprocessing (building the reverse, plus two DFS passes) for `O(1)` strong-connectivity queries afterward.

### 7. All-pairs reachability and the unsolved problem lurking underneath
Unlike undirected `connected()` (which, given connectivity, hands you a *bidirectional* path for free), knowing `v` and `w` are **not** strongly connected tells you almost nothing — there might be a path one way, the other way, or neither.

**Transitive closure**: a digraph on the same vertices where an edge `v->w` exists *iff* `w` is reachable from `v` in the original. Transitive closures are typically **dense** even when the original graph is sparse — the book's own `tinyDG.txt` example has 13 edges but a transitive closure with 102 of 169 possible edges; a simple V-vertex directed cycle (only V edges) has a *complete* transitive closure (V² edges). This asymmetry — sparse input, dense "answer" — is exactly why a cheap, general solution is hard.

```java
public class TransitiveClosure {
    private DirectedDFS[] all;
    TransitiveClosure(Digraph G) {
        all = new DirectedDFS[G.V()];
        for (int v = 0; v < G.V(); v++) all[v] = new DirectedDFS(G, v);
    }
    boolean reachable(int v, int w) { return all[v].marked(w); }
}
```
This is correct but expensive: `O(V²)` space and `O(V·(V+E))` preprocessing time (one full `DirectedDFS`, costing `O(V+E)`, per vertex). Fine for small/dense digraphs, infeasible for huge sparse ones (like the web graph). The book is explicit that **achieving constant-time all-pairs reachability queries with substantially sub-quadratic space is an unsolved research problem** with direct practical stakes — this is presented not as a historical curiosity but as a genuinely open question as of the book's writing.

### 8. Summary table
| Problem | Solution class |
|---|---|
| single-/multiple-source reachability | `DirectedDFS` |
| single-source directed paths | `DepthFirstDirectedPaths` |
| single-source shortest directed paths | `BreadthFirstDirectedPaths` |
| directed cycle detection | `DirectedCycle` |
| depth-first vertex orders | `DepthFirstOrder` |
| precedence-constrained scheduling / topological sort | `Topological` |
| strong connectivity | `KosarajuSCC` |
| all-pairs reachability | `TransitiveClosure` |

### 9. Q&A
- **Is a self-loop a cycle?** Yes — but no self-loop is *needed* for a vertex to be reachable from itself (that's true by convention regardless).

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Digraph edge | one-way; stored once (not twice like undirected) |
| Reachability | NOT symmetric — `w` reachable from `v` says nothing about the reverse |
| `DirectedDFS` | multi-source reachability; underlies mark-sweep garbage collection |
| DAG | digraph with no directed cycle |
| `DirectedCycle` | `onStack[]` tracks the current call-stack path; edge to an on-stack vertex = cycle |
| Reverse postorder of a DAG | a valid topological sort (Proposition F) |
| `Topological` | `DirectedCycle` check, then `DepthFirstOrder.reversePost()` |
| Strong connectivity | mutual reachability; equivalence relation; partitions into strong components |
| Kosaraju's algorithm | DFS order from `G.reverse()`'s reverse-postorder, then DFS on `G` in that order |
| Transitive closure | dense even when the graph is sparse; `O(V²)` space, no known sub-quadratic general solution |

## Explain it simply (the Feynman test)
Think of a digraph as a city with only one-way streets. Just because you can drive from your house to the grocery store doesn't mean you can drive straight back the same way — you might need a completely different route, or there might be no way back at all. That's "reachability" — it only tells you about one direction.

A **DAG** is a city with no way to drive in a circle back to where you started — no gridlock loops. **Topological sort** is like finding a valid order to run errands when some errands depend on others finishing first (you can't deposit a check before earning the paycheck) — and remarkably, you get this order almost for free just by noting the order in which a thorough one-way exploration of the city finishes visiting each spot, then reading that list backward.

**Strong connectivity** is the two-way version: two spots are "strongly connected" only if you can drive from one to the other *and* back, possibly via totally different streets each way. **Kosaraju's trick** is strange-sounding but works like this: first figure out a good order to explore the *reversed* city (as if every one-way sign were flipped), then explore the *real* city in that exact order — and whichever group of places you discover together in one sweep of that second exploration turns out to always be a genuine "can get to each other both ways" cluster. It's a bit like a magic trick whose mechanism is hard to see even once you know it works.

## First-principles breakdown
**Claim: reverse postorder of a DAG is a valid topological sort.**
1. *Plain statement*: if you note the order in which a thorough one-way search *finishes* visiting each location, and then read that list backward, every "must happen before" arrow will point from something earlier in your list to something later.
2. *Assumption*: this only works because the graph has **no cycles** — the whole argument hinges on one case (an edge closing a loop back to something still "in progress") being structurally impossible.
3. *Ground truth*: in any depth-first exploration, if exploring A eventually leads (directly or through several steps) to exploring B, then B will always *finish* before A does — finishing happens in a strict last-in-first-out order relative to when exploration started, which is simply how nested function calls / recursion always behave, independent of graphs.
4. *Rebuild*: for any directed edge A→B, either B was already fully explored before A started (so B finishes first, trivially), or A's exploration triggers B's exploration (so B, being "nested inside" A's call, necessarily finishes before A does, by the LIFO nature of recursion) — the only way this could fail is if B had started but not yet finished when A→B was followed, which would mean there's already an in-progress path from B back to A, and the edge A→B would complete a cycle back to B, which a DAG by definition cannot have.
5. *Boundary*: this guarantee completely breaks on a digraph *with* a cycle — there, the "impossible third case" in the proof becomes possible, and no consistent reverse-postorder-based ordering can exist at all (which is exactly why `Topological` first runs `DirectedCycle` and refuses to produce an `order()` if one exists, rather than silently returning a meaningless ordering).

## Visual representation

```mermaid
flowchart LR
    Calculus --> LinearAlgebra["Linear Algebra"]
    LinearAlgebra --> TheoreticalCS["Theoretical CS"]
    IntroCS["Intro to CS"] --> AdvProg["Advanced Programming"]
    AdvProg --> Algorithms
    TheoreticalCS --> Algorithms
    Algorithms --> Databases
    TheoreticalCS --> AI["Artificial Intelligence"]
    AI --> Robotics
    AI --> ML["Machine Learning"]
    ML --> NN["Neural Networks"]
    AdvProg --> SciComp["Scientific Computing"]
    SciComp --> CompBio["Computational Biology"]
    TheoreticalCS --> CompBio
```

```mermaid
flowchart TD
    A["dfs(v): onStack[v] = true"] --> B{"for each w in adj(v)"}
    B -- "w unmarked" --> C["dfs(w)"]
    C --> B
    B -- "w marked AND onStack[w]" --> D["CYCLE FOUND: path on call stack from w to v, plus edge v\u2192w"]
    B -- "w marked, not onStack" --> E["already fully explored elsewhere \u2014 skip"]
    B -- "done" --> F["onStack[v] = false (backtrack)"]
```

```mermaid
flowchart LR
    subgraph Kosaraju
        A["1. Reverse G \u2192 G^R"] --> B["2. DepthFirstOrder(G^R).reversePost()"]
        B --> C["3. DFS on original G,\nvisiting unmarked vertices\nin that computed order"]
        C --> D["Each top-level dfs() call's\nreached vertices = one strong component"]
    end
```

## Worked example — built directly in your vault
Built and verified in `Examples/`:
- `Digraph.java` — adjacency-list digraph (same `List<Integer>[]` approach as `Graph.java`), with `reverse()`.
- `DirectedDFS.java`, `DirectedCycle.java`, `DepthFirstOrder.java`, `Topological.java`, `KosarajuSCC.java` — faithful reproductions of the book's algorithms.
- `DigraphDemo.java` — builds the book's own `tinyDG.txt` (13 vertices, 22 edges), runs `DirectedCycle` (confirming it has a cycle, matching the book — `tinyDG.txt` is not a DAG), runs `KosarajuSCC` (confirming 5 strong components, matching the book's own stated output exactly), and separately builds the book's acyclic `jobs.txt`-equivalent course-prerequisite DAG to run `Topological` on and confirm a valid topological order (every edge points from an earlier to a later position in the returned order).
- `tinyDG.txt` — the book's own test digraph, reconstructed from the page-581 figure.

To run: `javac *.java && java DigraphDemo` from `Examples/`.

## Real-world implementation guide
1. Before modeling any "X depends on Y" or "X must happen before Y" system, check for cycles with a `DirectedCycle`-equivalent *before* attempting to schedule anything — a cycle there is a genuine logical contradiction in your constraints, not a bug in the scheduling algorithm.
2. Use topological sort for any build system, task runner, or dependency resolver you write by hand — this is literally how tools like `make`, dependency-aware package installers, and CI pipeline stage ordering work under the hood.
3. If you need to know "are these two things mutually dependent / mutually reachable," reach for strong components (Kosaraju's or Tarjan's) rather than running reachability checks in both directions separately and intersecting the results by hand.
4. Be deliberate about whether you actually need **reachability** (does a route exist, in this direction) or **strong connectivity** (can you get there and back) — conflating the two in a digraph context is the single most common conceptual bug this section's distinctions guard against.

Checklist for this week:
- [ ] Identify one system you work with that's secretly a DAG (build dependencies, import graphs, task runners) and consider whether it's ever been checked for accidental cycles.
- [ ] Run the `DigraphDemo` example and manually verify one edge of the returned topological order by hand.
- [ ] Practice articulating, out loud, the difference between "reachable" and "strongly connected" using a one-way-streets city analogy.

## What the source doesn't tell you — community perspective (2024–2025)
- **Tarjan's strong-connected-components algorithm** (a single-DFS-pass alternative to Kosaraju's two-pass approach, also from the 1970s) is widely taught alongside Kosaraju's in modern algorithms courses and is often preferred in practice for being a single pass rather than two, though asymptotically both are `O(V+E)`; this book covers only Kosaraju's, likely for its instructive "almost free addition to `CC`" pedagogical value rather than Tarjan's comparative efficiency.
- **Real build systems and CI/CD pipeline tools** (e.g. Make, Bazel, GitHub Actions job dependencies) implement exactly this chapter's cycle-detection-then-topological-sort workflow, and "circular dependency detected" error messages in these tools are direct, literal applications of `DirectedCycle`.
- **The "unsolved research problem" framing for sub-quadratic all-pairs reachability** remains broadly true in the general case as of recent survey literature, though specialized techniques (2-hop labeling schemes, hierarchical/landmark-based reachability indexes) have made substantial *practical* progress for specific graph classes (like road networks and certain web-graph structures) since the book's writing, even though no general sub-quadratic-space, constant-time solution for all digraphs is known.
- **Mark-and-sweep garbage collection**, this section's flagship application of multi-source reachability, is a real, still-widely-used strategy (e.g., in the JVM's various garbage collector implementations), though modern production collectors (G1, ZGC, Shenandoah) layer substantial additional sophistication (generational collection, concurrent/incremental marking) on top of the basic mark-and-sweep reachability idea presented here.

## Deeper commentary — how this applies to your setup specifically
If you ever write a task runner, build pipeline, or dependency-ordering logic for your own projects, this section's `DirectedCycle` → `Topological` two-step is directly the pattern to reach for, rather than hand-rolling ad hoc ordering logic. For an Obsidian vault specifically, note links generally form a cyclic digraph (A links to B links to A is common and fine), so most vault-link analysis wants plain `DirectedDFS` reachability or Kosaraju's strong components (to find tightly cross-linked note clusters), not topological sort (which only makes sense on acyclic structures).

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Never conflate "reachable" with "strongly connected" — they answer genuinely different questions in a digraph.
- [ ] Always run cycle detection before attempting topological sort on a dependency structure you didn't build yourself.
- [ ] Recognize topological sort as "reverse postorder of a DFS" — a one-line addition to standard DFS, not a separate complex algorithm.
- [ ] Reach for Kosaraju's (or Tarjan's) algorithm, not manual bidirectional reachability checks, when you need strong components.

## Questions / things to decide for your own vault
- Once Section 4.4 (shortest paths) is built, do you want a consolidated "graph algorithms decision tree" note comparing when to use DFS/BFS/union-find/topological sort/Dijkstra/Bellman-Ford, since each section has been building toward exactly this kind of unified comparison?

## Practice
- Exercises: [[Chapter 4.2 - Exercises]] · Answers: [[Chapter 4.2 - Exercises - Answers]]
- Quiz: [[Chapter 4.2 - Quiz]] · Answers: [[Chapter 4.2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 4.2 - First-Principles Assignments]] · Answers: [[Chapter 4.2 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch4-2`

## Sources (external, beyond the original material)
- [Tarjan's strongly connected components algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Tarjan%27s_strongly_connected_components_algorithm) — the single-pass alternative to Kosaraju's algorithm, widely taught alongside it.

## Footnotes
No numbered endnotes in the book's own back-matter "Notes" apply specifically to this section beyond general citations for graph theory already covered in 4.1's note.

## Claude's pick — what I'd flag as most important
- **Reachability is not symmetric** — the single sentence that explains almost every other complication in this section, worth internalizing before anything else here.
- **Reverse postorder = topological sort** is one of the most elegant "free" results in the whole book: a one-line addition to plain DFS solves a problem that looks like it should need a whole new algorithm.
- **Kosaraju's algorithm's surprising mechanism** (explore the reverse graph first just to get a visiting order, then explore the real graph in that order) is worth sitting with even if the full correctness proof doesn't stick on a first read — the mechanical recipe is simple even when the "why" is subtle.

## Related
- Previous: [[Chapter 4.1 - Undirected Graphs]]
- Next: [[Chapter 4.3 - Minimum Spanning Trees]]
- MOC: [[Algorithms, 4th Edition - MOC]]
