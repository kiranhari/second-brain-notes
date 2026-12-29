---
title: "Chapter 1.5 — Case Study: Union-Find"
source: "Algorithms, 4th Edition"
authors: ["Robert Sedgewick", "Kevin Wayne"]
tags: ["algorithms", "java", "computer-science", "union-find", "data-structures"]
---

> [!cite] Source
> Sedgewick, R. and Wayne, K. *Algorithms, 4th Edition*. Addison-Wesley, 2011. Section 1.5, "Case Study: Union-Find," pages 216–240.

> [!summary] In one paragraph
> This case study walks through three successive algorithms for the **dynamic connectivity** problem (given pairs `p q`, determine whether they are already connected, and union them if not), each an improvement on the last: **quick-find** (O(1) find, O(N) union — unusable at scale because union is linear), **quick-union** (uses a parent-link forest representation; find/union cost is proportional to tree height, which can be O(N) in the worst case), and **weighted quick-union** (always attaches the smaller tree under the root of the larger; guarantees O(log N) height, hence O(log N) find/union). The section closes by mentioning **path compression** as a near-free further optimization, and uses the whole progression as a template for how the book approaches algorithm design throughout: specify precisely, implement simply, measure, and refine only when measurement shows you must.

## Why this matters

This is the book's first fully worked example of **iterative algorithmic refinement**: the same problem, same API, three implementations, each driven by a concrete performance failure discovered in the previous one. It demonstrates that "the obvious data structure" (a flat `id[]` array with quick-find) can make a huge practical problem outright infeasible, while a small, principled change (weighting by tree size) turns the identical problem from "would take years" into "finishes in a reasonable amount of time" — without fundamentally restructuring the code. This case study is also the direct prerequisite for Kruskal's MST algorithm (Chapter 4) and percolation-style problems, so the API and the weighted quick-union implementation recur throughout the book.

## Direct quotes

> "An efficient algorithm can be as simple to code as an inefficient one." (p. 216)

> "For the price of a few extra lines of code, we get a program that can be millions of times faster than the simpler algorithms for the huge dynamic connectivity problems that we might encounter in practical applications." (p. 230)

> "Weighted quick-union with path compression is optimal but not quite constant-time per operation... there exists no algorithm that can guarantee to perform each union-find operation in amortized constant time (under the very general 'cell probe' model of computation)." (p. 231)

## The chapter in full

### The problem: dynamic connectivity

Input is a sequence of integer pairs `p q`, meaning "p is connected to q." "Is connected to" is assumed to be an **equivalence relation** (reflexive, symmetric, transitive), which partitions the sites into equivalence classes called **connected components**. The goal: process the pairs, printing only those that are *not* already implied to be connected by previously seen pairs (i.e., filter out redundant connections). Example applications: network connectivity (computers, circuits, social graphs), variable-name equivalence (the historical FORTRAN motivation), and abstract set-membership ("are p and q in the same mathematical set?").

### The API

```java
public class UF
{
    UF(int N)                 // initialize N sites (0 to N-1), each its own component
    void union(int p, int q)  // add a connection between p and q
    int find(int p)           // component identifier for p
    boolean connected(int p, int q)  // are p and q in the same component?
    int count()                // number of components
}
```

`connected(p, q)` is always implemented as `find(p) == find(q)`, for every variant in this section. Every implementation needs: (1) a data structure to represent the known connections, (2) efficient `union()`/`find()` built on that structure.

### Cost model

All three algorithms use a site-indexed array `id[]` as their basic structure, interpreted differently by each variant. To compare them, the book counts **array accesses** (reads or writes to `id[]` or `sz[]`) as the cost model — a hypothesis that running time is within a constant factor of this count, validated empirically.

### Algorithm 1: Quick-find

Invariant: `id[p] == id[q]` if and only if p and q are connected (every site in a component shares the same `id[]` value).

```java
public int find(int p)
{ return id[p]; }

public void union(int p, int q)
{
    int pID = find(p);
    int qID = find(q);
    if (pID == qID) return;
    for (int i = 0; i < id.length; i++)
        if (id[i] == pID) id[i] = qID;
    count--;
}
```

**Proposition F**: quick-find's `find()` uses exactly 1 array access; `union()` that actually merges two components uses between N+3 and 2N+1 array accesses (it must scan the *entire* array). For a sequence ending in a single component, at least N−1 union() calls are needed, giving ~N² total array accesses. **Quick-find is quadratic for typical dynamic-connectivity workloads and is infeasible for large N** (e.g., a million-site, 2-million-connection input is out of reach).

### Algorithm 2: Quick-union

Reinterprets `id[]` as a **parent-link forest**: `id[i]` is the name of another site in the same tree (possibly itself, if `i` is a root). `find()` follows links until reaching a root (`p == id[p]`); `union()` links one root to the other.

```java
private int find(int p)
{
    while (p != id[p]) p = id[p];
    return p;
}

public void union(int p, int q)
{
    int pRoot = find(p);
    int qRoot = find(q);
    if (pRoot == qRoot) return;
    id[pRoot] = qRoot;
    count--;
}
```

**Proposition G**: the cost of `find()` is `1 + 2 × depth(node)` array accesses. A pathological input (connect 0-1, 0-2, 0-3, ... in order) builds a tree of height N−1 — a straight chain — giving ~N² total array accesses in the worst case, no better asymptotically than quick-find, even though *typical* inputs are much cheaper. Quick-union removes quick-find's *guaranteed* linear-time union, but offers no worst-case improvement.

### Algorithm 3: Weighted quick-union

The key fix: when merging, **always attach the root of the smaller tree under the root of the larger tree** (tracked via a parallel `sz[]` array), instead of arbitrarily picking one.

```java
public class WeightedQuickUnionUF
{
    private int[] id;
    private int[] sz;
    private int count;

    public WeightedQuickUnionUF(int N)
    {
        count = N;
        id = new int[N];
        for (int i = 0; i < N; i++) id[i] = i;
        sz = new int[N];
        for (int i = 0; i < N; i++) sz[i] = 1;
    }

    public int count() { return count; }

    public boolean connected(int p, int q) { return find(p) == find(q); }

    private int find(int p)
    {
        while (p != id[p]) p = id[p];
        return p;
    }

    public void union(int p, int q)
    {
        int i = find(p);
        int j = find(q);
        if (i == j) return;
        if (sz[i] < sz[j]) { id[i] = j; sz[j] += sz[i]; }
        else { id[j] = i; sz[i] += sz[j]; }
        count--;
    }
}
```

**Proposition H**: the depth of any node in a forest built by weighted quick-union with N sites is **at most lg N**, proved by strong induction on tree size (combining a tree of size i with one of size j ≤ i increases the smaller tree's node depths by 1, but `1 + lg i ≤ lg(i+j)` when `i ≤ j`, so the bound is preserved). **Corollary**: `find()`, `connected()`, and `union()` all have worst-case order of growth **O(log N)**. This is the algorithm the book recommends for huge practical problems.

### Performance summary table

| Algorithm | constructor | union | find |
|---|---|---|---|
| quick-find | N | N | 1 |
| quick-union | N | tree height | tree height |
| weighted quick-union | N | log N | log N |
| weighted QU + path compression | N | very nearly, but not quite, 1 (amortized) | very nearly, but not quite, 1 (amortized) |
| (theoretical ideal, impossible) | N | 1 | 1 |

### Path compression

A near-free further optimization: while `find()` walks up to the root, make every node it passes through link **directly** to the root, flattening the tree. This approximates quick-find's O(1) lookups without quick-find's O(N) union cost. Theoretical result (stated, not proved, in the book): weighted quick-union with path compression has amortized cost per operation bounded by the **inverse Ackermann function** — effectively constant for any N that could ever arise in practice (less than 5), but provably **not** truly constant-time in the worst case; moreover, no algorithm under the general "cell-probe" model of computation can guarantee amortized constant time for this problem. Weighted quick-union with path compression is about as good as it is theoretically possible to get.

### Amortized cost plots

For a 625-site test input, plotting per-operation cost (gray dots) and cumulative average cost (red dots, the amortized cost) against operation number visually confirms the mathematical predictions: quick-find's average cost stays near 625 (every union scans nearly the whole array); quick-union starts cheap but the amortized cost grows noticeably as trees grow tall; weighted quick-union's amortized cost stays low throughout, with no individual operation ever becoming expensive.

### Perspective — the book's general design methodology

The section closes by distilling its own process into a reusable checklist for the rest of the book: specify a precise problem statement and API; implement a straightforward first algorithm with a realistic development client; recognize when an implementation cannot scale and must be improved or abandoned; refine through validated (empirical and/or mathematical) steps; find high-level abstract representations (like the forest-of-trees picture) that make better designs visible; prefer worst-case guarantees but accept good typical-case performance when guarantees aren't available; and know when to stop and move on, leaving further research-level improvement to specialists.

## Core concepts

| Concept | Definition | Example from chapter |
|---|---|---|
| Dynamic connectivity | Processing a stream of pairs, determining/maintaining which are already connected | union-find's defining problem |
| Equivalence relation | Reflexive, symmetric, transitive relation | "is connected to" |
| Connected component | An equivalence class under "is connected to" | a tree in the union-find forest |
| Quick-find | `id[]` invariant: same component ⇔ same `id[]` value | O(1) find, O(N) union |
| Quick-union | `id[]` as parent links forming a forest | find/union cost ∝ tree height |
| Weighted quick-union | Always attach smaller tree under larger tree's root | guarantees O(log N) height |
| Path compression | Flatten tree during find() by relinking visited nodes to root | near-constant amortized cost |
| Cell-probe model | Count only memory accesses; all else is free | used to prove no algorithm beats amortized-near-constant |

## Explain it simply

Imagine a classroom where students keep forming friend groups, and you need to instantly answer "are these two in the same group?" Quick-find is like giving every student a sticky note with their group's name, and whenever two groups merge, walking around and relabeling every sticky note in one group to match the other — fast to check, painfully slow to merge. Quick-union is like having each student just remember who their "boss" is, with bosses of bosses eventually leading to one top boss per group — fast to merge (just make one boss report to another), but checking "same group?" means walking up a chain of bosses that could, in a bad case, be as long as the whole class. Weighted quick-union is the fix: when two groups merge, always make the *smaller* group's boss report to the *larger* group's boss, never the other way around — this keeps every chain of bosses mathematically guaranteed to be short (at most log N links), so both checking and merging stay fast even for huge classes.

## First-principles breakdown

- **Ground truth**: any valid `union-find` solution must correctly answer `connected(p,q)` for an arbitrary stream of pairs, which fundamentally requires tracking which sites are transitively linked.
- **Ground truth**: a tree/forest structure can represent equivalence classes using exactly one `id[]` entry per site, with no inherent limit on how tall or flat that tree can be — tallness is a *consequence of the merge policy chosen*, not of the problem itself.
- **Derived idea (quick-find's flaw)**: if you choose to make `find()` trivially O(1) by storing the "final answer" directly, you are forced to pay for that choice every time two components merge, because every member's stored answer must be updated — there is no way around this trade-off within the flat-array representation.
- **Derived idea (quick-union's flaw)**: if you instead store only "my parent," merges become O(1), but *nothing* in that representation prevents degenerate, chain-like trees from forming — the representation alone does not guarantee good behavior; the *policy* for choosing which root becomes whose parent is what determines worst-case tree height.
- **Derived idea (weighted quick-union's fix)**: constraining the merge policy (`always attach the smaller tree beneath the larger`) is sufficient, by itself, to mathematically bound tree height at O(log N), regardless of the order or adversarial nature of the input stream — this is the single insight that eliminates the unbounded-chain failure mode without changing the underlying data structure at all.
- **Boundary/assumption**: the entire approach assumes `N` (the total universe of sites) is known upfront, so that integer site-identifiers 0..N-1 can be preallocated as array indices — Chapter 3's symbol-table algorithms are what remove this assumption for arbitrary, non-integer names.

## Visual representation

```mermaid
flowchart TD
    A["Quick-find:<br/>id[p]==id[q] means connected"] -->|"union() must rescan<br/>whole array: O(N)"| B["Infeasible for<br/>large N (~N² total)"]
    C["Quick-union:<br/>id[] as parent links (forest)"] -->|"find()/union() cost =<br/>tree height, unbounded"| D["Worst case still O(N²)<br/>(e.g. chain input)"]
    E["Weighted quick-union:<br/>always attach smaller tree<br/>under larger tree's root"] -->|"Proposition H:<br/>height ≤ lg N, guaranteed"| F["find()/union() = O(log N)<br/>worst case — feasible at scale"]
    F -->|"+ path compression"| G["Amortized ~ inverse-Ackermann<br/>(effectively constant in practice)"]
```

```mermaid
graph TD
    subgraph "Weighted quick-union merge rule"
    direction LR
    P["root p<br/>(smaller tree, size 3)"] -->|"linked under"| Q["root q<br/>(larger tree, size 7)"]
    end
```

## Worked example

See `Examples/QuickFindUF.java`, `Examples/QuickUnionUF.java`, `Examples/WeightedQuickUnionUF.java`, and `Examples/UFClient.java` — faithful reimplementations of all three algorithms from the chapter, run against the book's `tinyUF.txt` test data and cross-checked for identical `connected()` answers and final component counts, with height/array-access instrumentation to confirm the weighted version's trees stay shallow.

## Real-world implementation guide

- Default to weighted quick-union (with path compression, if your language/library has it — Java's own `java.util.stream`-adjacent code rarely needs to write union-find by hand, but many graph libraries expose a `DisjointSet`/`UnionFind` class built this way) whenever you need "are these two items ultimately linked" queries over a large, growing set of pairwise relations: Kruskal's MST, image-segmentation connected-component labeling, percolation simulations, and offline dynamic-connectivity queries in general.
- Never use plain quick-find in production code processing more than a few hundred sites if union() will be called more than a handful of times — the quadratic blowup is not a theoretical concern, it is immediately observable even at moderate N.
- If you must support union-find over non-integer or growing-universe identifiers, pair it with a symbol-table (hash map from name to integer index) rather than trying to redesign the forest structure itself.
- Remember that `find()` in quick-union/weighted quick-union is itself a hot path — if your language allows it cheaply, add path compression; the code change is small (one extra pass relinking visited nodes to the root) for a large constant-factor speedup in long-running systems.

## What the source doesn't tell you — community perspective

The book deliberately stops short of proving the inverse-Ackermann-function bound for weighted quick-union with path compression (citing it as a "theoretical result... extremely complicated"); this result, due to Robert Tarjan (1975), is one of the most famous tight analyses in algorithms, and the inverse Ackermann function α(N) grows so slowly that it is less than 5 for any N representable in the observable universe, which is why practitioners universally treat it as "constant" despite it not being formally constant. Separately, modern competitive-programming and systems practice almost always implements **both** optimizations together — "union by rank/size" plus path compression — as a single idiom often just called "DSU" (disjoint set union), and many implementations use "union by rank" (an upper bound on height) rather than "union by size" (exact node count) as in this book; both give the same O(log N) / near-constant-amortized guarantees, but rank-based implementations are sometimes marginally simpler to reason about after path compression is added, since path compression changes actual heights but a separately-tracked "rank" need not be kept perfectly accurate to preserve the bound.

## Deeper commentary

The union-find case study is small enough to fully understand in one sitting, yet it contains, in miniature, the entire research arc of a mature algorithms subfield: a naive solution, a representation change that trades one cost for another, a policy refinement that achieves a provable asymptotic guarantee, and finally a theoretical result establishing how close to optimal that guarantee already is. The fact that research on union-find spanned decades (quick-union style ideas go back to the 1960s; Tarjan's tight amortized bound is from 1975; even tighter "cell probe" lower bounds came later) is itself an instructive data point: even a problem this conceptually simple ("are these two things connected") can resist a fully "solved, done, no further improvement possible" status for a very long time, and the book's choice to present this case study early is a deliberate signal that algorithmic thinking rewards patient, incremental refinement far more often than a single flash of brilliant insight.

## In your own words

>

## Practical takeaways

- Choosing which operation to make "quick" (find vs. union) is a real design trade-off — you cannot make both trivially O(1) with a simple array-based representation; weighted quick-union's insight is to accept a small O(log N) cost on both sides in exchange for eliminating the quadratic worst case entirely.
- A merge *policy* (always attach smaller under larger) can provide a mathematically provable worst-case guarantee even when the underlying data structure (a parent-link forest) by itself offers no such guarantee.
- Amortized cost plots (per-operation cost + running average) are a simple, general technique for visually validating a performance hypothesis on real data, independent of formal proof.
- "As good as theoretically possible" is itself provable in some cases (the cell-probe lower bound here) — worth knowing when to stop optimizing because the literature has already shown you cannot do meaningfully better.

## Questions to decide

- Where in your own codebase do you have an implicit "are these connected / are these the same group" query that is currently answered by a slower structure (e.g., repeated BFS/DFS) that a union-find structure could replace?
- For a system you maintain, is the current data structure's worst case merely "unlikely" (like quick-union on random input) or is it "mathematically guaranteed impossible" (like weighted quick-union)? Which guarantee does your system actually need?

## Practice

- [[Chapter 1.5 - Exercises]] / [[Chapter 1.5 - Answers|Answers]]
- [[Chapter 1.5 - Quiz]] / [[Chapter 1.5 - Quiz - Answers|Answers]]
- [[Chapter 1.5 - First-Principles Assignments]] / [[Chapter 1.5 - First-Principles Assignments - Answers|Answers]]

## Sources

- Sedgewick, R. and Wayne, K. *Algorithms, 4th Edition*, Section 1.5, pp. 216–240.
- Tarjan, R.E. "Efficiency of a Good But Not Linear Set Union Algorithm," *Journal of the ACM*, 1975 (background for the inverse-Ackermann amortized bound referenced in community perspective).

## Footnotes

- Page references in this note are to the printed 4th edition (2011).

## Claude's pick

Proposition H's proof — that weighted quick-union guarantees tree depth at most lg N — is the standout idea in this section: it is a four-line inductive argument that converts an unbounded-worst-case data structure into a provably logarithmic one, using nothing more than "always attach the smaller side." It is a small, complete, self-contained demonstration of how a single well-chosen policy constraint can be worth more than a far more complicated data structure.

## Related

- [[Chapter 1.3 - Bags, Queues, and Stacks]]
- [[Chapter 1.4 - Analysis of Algorithms]] (amortized analysis, worst-case guarantees, and the doubling-test methodology are applied directly here)
