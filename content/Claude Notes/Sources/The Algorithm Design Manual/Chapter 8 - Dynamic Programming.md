---
title: "Chapter 8 — Dynamic Programming"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 8
tags: [book-notes, algorithms, algorithm-design-manual]
status: done
---

# Chapter 8 — Dynamic Programming

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 8, "Dynamic Programming," pp. 273–328 (Part I, "Practical Algorithm Design"). Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> Dynamic programming is exhaustive search's correctness plus caching's speed: formulate a correct recurrence over subproblems that have an inherent left-to-right order (strings, sequences, trees, polygons), show the number of distinct subproblems is polynomial, then evaluate them in an order that guarantees every dependency is ready — a three-step recipe Skiena demonstrates on Fibonacci, binomial coefficients, edit distance, longest increasing subsequence, partitioning, parsing, and polygon triangulation, and whose limits (no left-to-right order, or no principle of optimality) are made concrete by TSP's exponential blow-up.

## Why this matters
Chapter 7 showed that exhaustive search and backtracking guarantee correctness but are often too slow, and that greedy heuristics are fast but need proof or a counter-example (Chapter 1's lesson, cashed in again here). Dynamic programming is the technique that routinely resolves this tension: it is "probably the easiest algorithm design technique to apply in practice" once the trick clicks, and it becomes the default first move for any optimization problem over a *left-to-right* combinatorial object. Three war stories (image morphing, Prolog trie minimization, bar-code text compression) show the same recurrence-and-table idea solving unrelated real engineering problems, while Section 8.7's TSP discussion is this chapter's own counter-example-style caution: DP is not magic, and understanding exactly when its two preconditions (the principle of optimality, and a polynomial-size state space) hold or fail is as important as knowing the technique itself.

## Direct quotes from the source
> [!quote] On what DP actually is
> Dynamic programming "combines the best of both worlds. It gives us a way to design custom algorithms that systematically search all possibilities... while storing results to avoid recomputing."

> [!quote] On the learning curve
> "Until you understand dynamic programming, it seems like magic. You must figure out the trick before you can use it."

> [!quote] On what kind of problem it suits
> Dynamic programming "is generally the right method for optimization problems on combinatorial objects that have an inherent left to right order among components" — strings, rooted trees, polygons, and integer sequences.

> [!quote] On caching vs. full DP
> "Explicit caching of the results of recursive calls provides most of the benefits of dynamic programming, including usually the same running time as the more elegant full solution. If you prefer doing extra programming to more subtle thinking, you can stop here."

> [!quote] On why caching only sometimes helps
> "Storing partial results would have done absolutely no good for such recursive algorithms as quicksort, backtracking, and depth-first search because all the recursive calls made in these algorithms have distinct parameter values. It doesn't pay to store something you will never refer to again."

> [!quote] On the three-step recipe
> "There are three steps involved in solving a problem by dynamic programming: (1) Formulate the answer as a recurrence relation... (2) Show that the number of different parameter values... is bounded by a (hopefully small) polynomial. (3) Specify an order of evaluation... so the partial results you need are always available when you need them."

> [!quote] On DP's real limitation
> "Without an inherent left-to-right ordering on the objects, dynamic programming is usually doomed to require exponential space and time."

## The chapter in full (so you never need to go back to the source)

### 8.1 Caching vs. Computation
DP trades space for time: recomputing a value is harmless until it becomes a performance drag, at which point storing and reusing it wins.

**8.1.1 Fibonacci by Recursion.** `Fn = Fn-1 + Fn-2`, `F0=0`, `F1=1`. The direct recursive translation:
```c
long fib_r(int n)
{
    if (n == 0) return(0);
    if (n == 1) return(1);
    return(fib_r(n-1) + fib_r(n-2));
}
```
Its recursion tree (Figure 8.1) recomputes the same values repeatedly — `F(2)` is computed five separate times even for `F(6)`. Since `Fn+1/Fn → φ ≈ 1.618`, `Fn > 1.6^n`, so the tree needs at least `1.6^n` leaves: **exponential time**. Skiena reports his own naive program took "more than 7 minutes" to compute the first 45 Fibonacci numbers.

**8.1.2 Fibonacci by Caching.** Store each computed `F(k)` in an array indexed by `k`, and check the cache before recursing:
```c
long fib_c(int n)
{
    if (f[n] == UNKNOWN)
        f[n] = fib_c(n-1) + fib_c(n-2);
    return(f[n]);
}
```
The new recursion tree (Figure 8.2) has no meaningful branching — only the "left-side" calls ever compute; the rest hit the cache. Each distinct `n` is computed once, each call to `fib_c(k)` happens exactly twice per `k`: **O(n) time, O(n) space**. Caching only pays off when the space of distinct parameter values is modest — it would do nothing for quicksort, backtracking, or DFS, whose recursive calls never repeat parameters.

**8.1.3 Fibonacci by Dynamic Programming.** Remove recursion entirely by fixing an explicit evaluation order, smallest to largest:
```c
long fib_dp(int n)
{
    int i;
    long f[MAXN+1];
    f[0] = 0; f[1] = 1;
    for (i=2; i<=n; i++) f[i] = f[i-1]+f[i-2];
    return(f[n]);
}
```
Since the recurrence only ever needs the *last two* values, this can be reduced further to **O(1) space**:
```c
long fib_ultimate(int n)
{
    int i;
    long back2=0, back1=1, next;
    if (n == 0) return (0);
    for (i=2; i<n; i++) { next = back1+back2; back2 = back1; back1 = next; }
    return(back1+back2);
}
```

**8.1.4 Binomial Coefficients.** `C(n,k)` counts the ways to choose `k` of `n` items. Computing it directly from factorials risks overflow even when the final answer fits comfortably in an integer. The stable route is Pascal's triangle recurrence — `C(n,k) = C(n-1,k-1) + C(n-1,k)` — justified combinatorially: either the `n`th element is in the chosen subset (pick `k-1` more from the remaining `n-1`) or it isn't (pick all `k` from the remaining `n-1`); these cases are disjoint and exhaustive. Basis cases: `C(n,0)=1` (one way to choose nothing — the empty set) and `C(k,k)=1` (one way to choose everything). Evaluated as a table filled row by row (Figure 8.3):
```c
long binomial_coefficient(n,k)
{
    int i,j;
    long bc[MAXN][MAXN];
    for (i=0; i<=n; i++) bc[i][0] = 1;
    for (j=0; j<=n; j++) bc[j][j] = 1;
    for (i=1; i<=n; i++)
        for (j=1; j<i; j++)
            bc[i][j] = bc[i-1][j-1] + bc[i-1][j];
    return( bc[n][k] );
}
```

### 8.2 Approximate String Matching
Exact substring search (Section 3.7.2) assumes no typos; real text has them. Edit distance quantifies "how far apart" two strings are via three operation types, each costing 1 under the standard definition: **substitution** (change one character), **insertion** (add a character to the pattern), **deletion** (remove a character from the pattern).

**8.2.1 Edit Distance by Recursion.** The last character of each string must be matched/substituted, inserted, or deleted. Chopping off that last operation leaves a smaller pair of strings. Let `D[i,j]` be the min edit distance between `P[1..i]` and the prefix of `T` ending at `j`:
- Match/substitute: `D[i-1,j-1]` if `Pi=Tj`, else `D[i-1,j-1]+1`.
- Insert (extra pattern character): `D[i,j-1]+1`.
- Delete (extra text character): `D[i-1,j]+1`.

The direct recursive translation branches three ways at every position, giving at least `3^n` time — Skiena reports it taking "several seconds" for two 11-character strings and disappearing "into Never-Never Land" beyond that.

**8.2.2 Edit Distance by Dynamic Programming.** Only `|P|·|T|` distinct `(i,j)` pairs exist, so a table eliminates the exponential blow-up:
```c
int string_compare(char *s, char *t)
{
    int i,j,k;
    int opt[3];
    for (i=1; i<strlen(s); i++)
        for (j=1; j<strlen(t); j++) {
            opt[MATCH]  = m[i-1][j-1].cost + match(s[i],t[j]);
            opt[INSERT] = m[i][j-1].cost   + indel(t[j]);
            opt[DELETE] = m[i-1][j].cost   + indel(s[i]);
            m[i][j].cost = opt[MATCH]; m[i][j].parent = MATCH;
            for (k=INSERT; k<=DELETE; k++)
                if (opt[k] < m[i][j].cost) { m[i][j].cost = opt[k]; m[i][j].parent = k; }
        }
    goal_cell(s,t,&i,&j);
    return( m[i][j].cost );
}
```
Each cell needs only its upper-left, upper, and left neighbors, so row-major fill order (or any topological order on the implied DAG) works. This is `O(|P|·|T|)` time and space. The book's own worked example turns "thou shalt not" into "you should not" in 5 moves (Figure 8.4).

**8.2.3 Reconstructing the Path.** The cost alone doesn't say *which* edits to make. Each cell's `parent` field (MATCH/INSERT/DELETE) records how it was reached; walking backward from the goal cell to `(0,0)` and reversing (or using recursion, which reverses automatically) reconstructs the edit sequence:
```c
reconstruct_path(char *s, char *t, int i, int j)
{
    if (m[i][j].parent == -1) return;
    if (m[i][j].parent == MATCH)  { reconstruct_path(s,t,i-1,j-1); match_out(s,t,i,j); return; }
    if (m[i][j].parent == INSERT) { reconstruct_path(s,t,i,j-1);   insert_out(t,j);    return; }
    if (m[i][j].parent == DELETE) { reconstruct_path(s,t,i-1,j);   delete_out(s,i);    return; }
}
```
Tracing "thou-shalt-not" → "you-should-not" yields the edit sequence `DSMMMMMISMSMMMM`: delete the first "t", substitute "h"→"y", match five characters, insert "o", substitute "a"→"u", substitute "t"→"d".

**8.2.4 Varieties of Edit Distance.** Four kinds of stub functions parameterize the whole machine — **table initialization** (`row_init`/`column_init`, defining boundary costs), **penalty costs** (`match`/`indel`, letting you weight substitutions/insertions differently — e.g. cheaper for keyboard-adjacent typos), **goal-cell identification** (`goal_cell`, not always the bottom-right corner), and **traceback actions**. Changing only these stubs turns the same DP core into:
- **Substring matching** — find pattern `P` anywhere inside long text `T` (e.g. "Skiena" however misspelled) by zeroing the boundary cost of starting anywhere in `T` and letting `goal_cell` scan the last row for the cheapest ending column, instead of forcing the match to consume the whole text.
- **Longest common subsequence (LCS)** — e.g. the LCS of "democrat" and "republican" is "eca". Forbidding substitution (making it prohibitively expensive) forces the DP to use only insertions/deletions, and the minimum-cost alignment then preserves the longest run of identical-character matches.
- **Maximum monotone (increasing) subsequence** — just LCS between the original sequence and its sorted copy, since any common subsequence of those two is both in original order and non-decreasing.

The chapter notes that evaluating the recurrence needs only two columns of the table at a time (`O(m)` space), though reconstructing the actual alignment needs the full matrix unless you use the divide-and-conquer trick referenced in Section 18.4.

### 8.3 Longest Increasing Sequence
This formalizes the chapter's **three-step DP recipe**: (1) formulate a recurrence, (2) bound the number of distinct subproblem parameters by a polynomial, (3) fix a safe evaluation order. Worked from scratch (deliberately, even though it's a special case of edit distance/LCS from 8.2.4) on `S = {2,4,3,5,1,7,6,9,8}`: the longest increasing *subsequence* (scattered, order-preserving) has length 5 (e.g. `{2,3,5,6,8}`), distinct from the longest increasing *run* (physically contiguous), which has length 2.

The key recurrence insight: knowing only the *length* of the longest increasing sequence in `s1..s(n-1)` isn't enough — you also need to know, for every possible value `sn` might take, what the longest sequence ending in a smaller value is. Define `li` = length of the longest increasing sequence ending exactly at `si`:
```
li = max(0<j<i, sj<si) { lj + 1 },   l0 = 0
```
The answer is `max(1≤i≤n) li`. To reconstruct the actual sequence, store a `predecessor` pointer `pi` alongside each `li`, then follow pointers backward from the best-ending index. Each `li` compares `si` against up to `i-1` earlier values: **O(n²)** time total (improvable to `O(n log n)` with a dictionary structure, but the simple quadratic version is "a good place to start").

### 8.4 War Story: Evolution of the Lobster
Two graphics PhD students wanted to morph one image into another (e.g. turning Skiena into Humphrey Bogart) by constructing realistic in-between frames. Their approach morphed image *rows independently*: given two rows of dark/light pixels (object A's row, object B's row), find the best correspondence between A's dark regions and B's dark regions — matching big regions to big regions, without shifting things too far left/right, and critically, **without letting matched intervals cross** (a crossing match would be like "switching your left and right eyes").

Skiena recognized this instantly as approximate string matching in disguise: transforming one array of pixel-runs into another with minimum cost is literally edit distance (Sections 8.2 and 18.4). The non-crossing constraint is what makes DP apply cleanly — whenever a run from A matches a run from B, the problem splits into two independent, strictly smaller subproblems (pixels to the left of the match, pixels to the right), and there are only `O(n²)` possible such left-subproblems (one top pixel index × one bottom pixel index). The proposed state: the cheapest match between the leftmost `i` runs of A and the leftmost `j` runs of B, for all `i,j`, with three edit-style operations generalized to runs instead of single pixels:
- **Full run match** — match top run `i` to bottom run `j`, cost a function of their length difference and position.
- **Merging** — match several consecutive top runs to one bottom run.
- **Splitting** — the converse: one top run to several consecutive bottom runs.
`c[i,j]` takes the cheapest of all applicable cases, added to the already-computed cost to the left of that edit. The actual numeric cost functions were left to the students' own aesthetic judgment ("that is your business... pick the setting that seems to do what you want"), with DP only optimizing *given* those costs. The students implemented it and successfully morphed a lobster into a human head (Figure 8.7) — though, the chapter notes wryly, "they never got around to turning me into Humphrey Bogart."

### 8.5 The Partition Problem
**Problem (Integer Partition without Rearrangement)**: given an ordered arrangement of `n` nonnegative numbers and an integer `k`, partition it into `k` or fewer contiguous ranges minimizing the *maximum* sum over all ranges — i.e., balance workload (e.g. books on a shelf, or load across `k` parallel processors) as evenly as possible without reordering anything.

A heuristic of inserting dividers near the numeric average is "doomed to fail on certain inputs because [it does] not systematically evaluate all possibilities." Instead: the last (`k`th) partition starts right after the `(k-1)`st divider, which can go between any two elements `i` and `i+1`. The total cost for a given divider position `i` is the max of (a) the sum of the final partition `Σ(j=i+1 to n) sj`, and (b) the cost of optimally partitioning `{s1..si}` into `k-1` ranges — a strictly smaller instance of the *same* problem, hence recursive. Define `M[n,k]` = minimum achievable max-partition-sum for `{s1..sn}` split into `k` ranges:
```
M[n,k] = min(1≤i≤n) max( M[i,k-1], Σ(j=i+1 to n) sj )
```
Boundary conditions: `M[1,k] = s1` for all `k>0` (can't shrink the first partition below a single element regardless of dividers), and `M[n,1] = Σ(i=1 to n) si` (no dividers at all). With `k·n` table cells and naive per-cell work of finding a min over up to `n` candidates (each itself a sum of up to `n` terms), this is `O(kn³)` — but precomputing prefix sums `p[i] = Σ(k=1 to i) sk` lets each range-sum be read off in `O(1)` as `p[j]-p[i-1]`, dropping the total to **O(kn²)**:
```c
partition(int s[], int n, int k)
{
    int m[MAXN+1][MAXK+1], d[MAXN+1][MAXK+1], p[MAXN+1], cost, i,j,x;
    p[0] = 0;
    for (i=1; i<=n; i++) p[i]=p[i-1]+s[i];
    for (i=1; i<=n; i++) m[i][1] = p[i];
    for (j=1; j<=k; j++) m[1][j] = s[1];
    for (i=2; i<=n; i++)
        for (j=2; j<=k; j++) {
            m[i][j] = MAXINT;
            for (x=1; x<=(i-1); x++) {
                cost = max(m[x][j-1], p[i]-p[x]);
                if (m[i][j] > cost) { m[i][j] = cost; d[i][j] = x; }
            }
        }
    reconstruct_partition(s,d,n,k);
}
```
A second table `d[i][j]` records which divider position achieved each `m[i][j]`; reconstructing the actual partition walks it recursively:
```c
reconstruct_partition(int s[], int d[MAXN+1][MAXK+1], int n, int k)
{
    if (k==1) print_books(s,1,n);
    else { reconstruct_partition(s,d,d[n][k],k-1); print_books(s,d[n][k]+1,n); }
}
```

### 8.6 Parsing Context-Free Grammars
Parsing determines whether (and how) a string `S` of length `n` is generated by a context-free grammar `G` (fixed size, independent of `n`), by constructing a parse tree. Assuming the grammar is in **Chomsky normal form** (every production is either `X → YZ`, two nonterminals, or `X → α`, one terminal — any grammar converts to this form without loss of generality) makes the DP clean: the rule applied at the parse tree's root splits `S` at some position `i`, so the left part must be generated by `Y` and the right part by `Z`.

Define `M[i,j,X]` = true iff substring `S[i,j]` is generated by nonterminal `X`:
```
M[i,j,X] = OR over (X→YZ)∈G, OR over split k in [i,j] of ( M[i,k,Y] AND M[k+1,j,Z] )
```
Boundary: `M[i,i,X]` is true iff some production `X → α` has `S[i] = α`. State space is `O(n²)` substrings times a constant number of nonterminals `v` (grammar size doesn't scale with input, so this stays `O(n²)`); each cell needs `O(n)` work checking split points `k`: **O(n³)** overall — this is the classic **CKY algorithm** (Cocke–Kasami–Younger).

A natural generalization — **"Stop and Think: Parsimonious Parserization"** — asks for the minimum number of character substitutions needed to make a near-miss string `S` parseable by `G` at all (modeling trivial syntax-error typos). Define `M'[i,j,X]` = minimum substitutions needed on `S[i,j]` to make it generated by `X`:
```
M'[i,j,X] = min over (X→YZ)∈G, min over split k of ( M'[i,k,Y] + M'[k+1,j,Z] )
```
with boundary `M[i,i,X]=0` if `S[i]=α` matches some `X→α` production, `1` if a production exists but doesn't match, and `∞` if no terminal production for `X` exists at all — "parsing initially sounded hard, too, but fell to the same technique" of generalizing edit distance.

**8.6.1 Minimum Weight Triangulation.** A triangulation of polygon `P = {v1,...,vn,v1}` is a set of nonintersecting diagonals cutting it entirely into triangles; its weight is the sum of diagonal lengths, and different triangulations of the same polygon can have very different total weight (Figure 8.10). Every polygon edge belongs to exactly one triangle; identifying that triangle's third vertex `k` splits the polygon into two smaller sub-polygons, both needing optimal triangulation. Let `T[i,j]` = cost of optimally triangulating from vertex `vi` to `vj` (excluding the chord `d(i,j)` itself, to avoid double-counting):
```
T[i,j] = min(i<k<j) ( T[i,k] + T[k,j] + d(i,k) + d(k,j) )
```
Basis: `T[i,i+1] = 0` (adjacent vertices need no internal diagonal). Evaluation proceeds by increasing "gap" `j-i`:
```
Minimum-Weight-Triangulation(P)
    for i=1 to n-1 do T[i,i+1]=0
    for gap=2 to n-1
        for i=1 to n-gap do
            j=i+gap
            T[i,j] = min(i<k<j) ( T[i,k]+T[k,j]+d(Pi,Pk)+d(Pk,Pj) )
    return T[1,n]
```
`C(n,2)` cells, each `O(j-i) = O(n)`: **O(n³) time, O(n²) space** — the exact same recurrence shape as CFG parsing. If the polygon has interior points, triangulation edges no longer necessarily cut it into two cleanly separate pieces, the subregion count blows up exponentially, and the general problem becomes NP-complete.

### 8.7 Limitations of Dynamic Programming: TSP
DP doesn't always work, and understanding *why* it can fail matters as much as the technique itself. The vehicle here is **Longest Simple Path**: given a weighted graph with start/end vertices `s,t`, find the most expensive path from `s` to `t` that visits no vertex twice — essentially TSP in path form (close the tour with edge `(t,s)` to recover TSP, and "most expensive path" vs "least expensive tour" is an unimportant sign-flip).

**8.7.1 When are DP algorithms correct?** A naive recurrence `LP[i,j] = max(x,j)∈E ( LP[i,x] + c(x,j) )` has two fatal flaws: (1) it doesn't enforce **simplicity** — nothing stops `j` from having already appeared on the path from `i` to `x`, which would create a cycle, not a simple path; (2) there's no **evaluation order** — vertices in a general graph have no inherent left-to-right or smaller-to-bigger ordering, so it's unclear what to compute first. The deeper principle: DP applies only when a problem satisfies the **principle of optimality** — partial solutions must be optimally extendable based only on the *state* reached, not on the specific sequence of decisions that produced that state. Edit distance satisfies this (many different edit sequences can reach the same cost at the same `(i,j)`, and future decisions only depend on that state, not which sequence got there); Longest Simple Path does not, because whether a vertex can legally be added next depends on the *entire* history of which vertices were already visited, not just where the path currently stands.

**8.7.2 When are DP algorithms efficient?** Running time depends on (1) how many distinct partial-solution states exist, and (2) how long each takes to evaluate — and state-space size is usually the dominant concern. Every example earlier in the chapter had partial solutions fully describable by a handful of "stopping places" because the underlying objects (strings, sequences, polygons) carry a fixed, unscramble-able order. Without such an order, the state space explodes: tracking the exact path `P` taken (`LP[i,j,P]`) allows up to `(n-3)!` distinct paths — effectively backtracking in disguise. A smarter state — `LP'[i,j,S]`, the longest simple path from `i` to `j` whose intermediate vertices are *exactly* the set `S` (not the exact sequence) — cuts this to `2ⁿ` subsets, evaluated by:
```
LP'[i,j,S∪{x}] = max(x,j)∈E, x,j∉S ( LP[i,x,S] + c(x,j) )
LP[i,j] = max over S of LP'[i,j,S]
```
`2ⁿ` subsets is a real improvement over `n!` paths — enough to push exact TSP from "n≈20 feasible" to roughly "n≈30 feasible" — but still exponential. The lesson: dynamic programming is most effective on well-ordered objects; without that order it typically still requires exponential time and space, just a smaller exponential than brute force.

### 8.8 War Story: What's Past is Prolog
A colleague needed to minimize the size of a **trie** encoding the rule heads of a Prolog program (used to speed up unification — matching a goal against candidate rules). Tries can represent the same set of fixed-length strings with very different edge counts depending on which character *position* is probed at each node (Figure 8.12: reordering argument positions from `(1,2,3)` to `(2,3,1)` shrinks one example trie from 12 edges to 8) — but Prolog's rule order is semantically meaningful, so the **leaves of the trie had to stay in the original left-to-right rule order**.

The colleague's team had a greedy heuristic (probe the character position with fewest distinct values first — "minimizes the degree of the root") that "works very, very well in practice," and wanted a hardness proof to justify settling for it. Skiena instead spotted the opposite: because the rules must stay ordered, any subtree of the optimal trie must correspond to a run of *consecutive* rules — giving only `C(n,2)` possible runs to consider, not an exponential number. That ordering constraint, which seemed like it would make the problem harder to analyze, is exactly what makes an efficient DP possible. With `n` ordered rule heads of `m` arguments each, probing position `p` partitions the rules into consecutive runs `R1..Rr`; the cost of probing at `p` is the cost of finishing each run's subtree plus one edge per run to link back to the probe:
```
C[i,j] = min(1≤p≤m) Σ(k=1 to r) ( C[ik,jk] + 1 )
```
Implemented and compared against the greedy heuristic, dynamic programming matched it on many inputs but beat it by **20%** on others — "20% better than very, very well in practice." (Without the ordering constraint, Skiena notes he *was* able to prove the general version NP-complete — the ordering is precisely the structural fact the DP solution exploits.)

### 8.9 War Story: Text Compression for Bar Codes
At Symbol Technologies, Skiena encountered **PDF-417**, a 2D bar code symbology storing roughly 1,000 bytes per label using four text "modes" (e.g. uppercase-only, mixed-case+digits), each character costing 5 bits within its current mode, with an extra 5-bit cost to **shift** (switch for one character only) or **latch** (switch permanently) into a different mode. The engineer's existing encoder used a greedy, lookahead-a-few-characters heuristic — "it works fairly well," but with no way to know whether better encodings existed, and an unconfirmed guess that optimal encoding might be NP-complete.

Skiena recognized the state driving everything was just **(character position, current mode)** — at any position, you either emit the next character (if available in the current mode) or shift/latch, and your current position+mode fully summarizes everything relevant so far (principle of optimality, satisfied). Define `M[i,j]` = cheapest encoding of the first `i` characters ending in mode `j`:
```
M[i,j] = min(1≤m≤4) ( M[i-1,m] + c(Si,m,j) )
```
where `c(Si,m,j)` is the cost of encoding character `Si` while switching from mode `m` to mode `j`. The optimal encoding is found by tracing back from whichever mode minimizes `M[n,·]`. With only 4 modes, each of the `4n` cells fills in constant time: **O(n)**, linear in the string length. Implemented (by student Yaw-Ling Lin) and benchmarked by Symbol against their existing greedy encoder on 13,000 real labels, the DP encoder produced an **8% tighter encoding on average** — enough in some cases to fit a message on one label instead of two.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Dynamic programming | Exhaustive search's correctness + caching's efficiency, via a correct recurrence evaluated in dependency order |
| Caching (memoization) | Store recursive results indexed by parameter; only pays off when the parameter space is small/polynomial |
| Fibonacci (recursion vs. caching vs. DP) | `O(1.6^n)` → `O(n)` (both caching and bottom-up) → `O(1)` space with the rolling-variable trick |
| When caching helps | Only when calls repeat parameters — useless for quicksort/backtracking/DFS, whose calls are all distinct |
| Binomial coefficients | Pascal's-triangle recurrence `C(n,k)=C(n-1,k-1)+C(n-1,k)` avoids factorial overflow |
| Edit distance (string_compare) | `O(\|P\|·\|T\|)` DP table, 3 operations (match/sub, insert, delete), each cell needs only 3 neighbors |
| Path reconstruction | Store a `parent` pointer per cell; walk backward (or recurse) from the goal cell |
| Edit-distance variants | Changing init/cost/goal-cell/traceback stubs yields substring search, LCS, longest monotone subsequence |
| 3-step DP recipe | (1) recurrence, (2) bound #distinct subproblems polynomially, (3) fix a safe evaluation order |
| Longest increasing subsequence | `li = max(sj<si) lj + 1`; `O(n²)` naive, `O(n log n)` with a smarter structure |
| Lobster war story | Image-row morphing = edit distance on pixel runs, made tractable by the "no crossing matches" constraint |
| Partition problem | `M[n,k] = min_i max(M[i,k-1], suffix_sum)`; prefix sums cut it from `O(kn³)` to `O(kn²)` |
| CFG parsing (CKY) | `M[i,j,X]` boolean DP over split points, Chomsky normal form, `O(n³)` |
| Minimum weight triangulation | Same recurrence shape as CKY parsing; `O(n³)` time, `O(n²)` space; NP-complete with interior points |
| Principle of optimality | DP requires that optimal extension depend only on reached *state*, not on history — Longest Simple Path violates this |
| DP's efficiency limit | Needs a left-to-right/well-ordered object; without it, state space becomes exponential (`2^n` at best, via subset-state tricks) |
| Prolog trie war story | An ordering *constraint* (leaves must stay in rule order) is what makes an efficient DP possible, not what blocks it |
| Bar-code war story | `(position, mode)` state + principle of optimality → `O(n)` optimal text compaction, 8% better than greedy in practice |

## Explain it simply (the Feynman test)
Imagine you're solving a jigsaw puzzle by trying every possible way pieces could fit together — that's exhaustive search: always correct, but insanely slow because you keep re-trying combinations you've already ruled out. Now imagine instead you keep a notebook: every time you figure out "these two edge pieces definitely fit," you write it down, so you never re-check that pair again. That notebook is dynamic programming. You're still being exhaustive — you still consider every real possibility — but you're never redoing work you've already done.

The reason this works for Fibonacci is almost silly once you see it: computing `F(30)` the naive way recomputes `F(2)` literally thousands of times, because the recursive calls fan out like a tree and the same small questions get asked over and over down every branch. Writing the answer to "what's `F(2)`?" on an index card the first time, then just reading the card every time after, turns an exponential mess into a few dozen additions.

Edit distance is the same idea applied to "how different are these two words?" Instead of trying every possible sequence of typos that could turn one word into the other (which explodes combinatorially), you build a grid where each cell asks one small question — "what's the cheapest way to turn *this much* of word A into *this much* of word B?" — and each answer only ever needs three neighboring cells that were already filled in. Walking backward through that grid afterward (following little arrows you left behind) tells you not just the distance, but the actual sequence of edits — like checking your GPS's turn-by-turn history instead of just the total mileage.

The chapter's "limitations" section is the necessary dose of humility: this notebook trick only works cleanly when your problem has a natural left-to-right order to fill the notebook in (like characters in a string, or points around a polygon). Give it something genuinely tangled, like "find the longest path that visits each city at most once" in a general graph, and there's no natural order to fill cells in — your notebook has to remember the *entire path so far*, not just "how far I've gotten," and the number of possible paths-so-far explodes right back to exponential. The trick isn't universal magic; it's a very specific exploit of structure that strings, sequences, and polygons happen to have, and general graphs mostly don't.

## First-principles breakdown

**Claim 1: dynamic programming is just exhaustive recursive search, made efficient by exploiting the fact that many of its "different" subproblems are actually identical.**
1. *Plain statement*: a brute-force recursive algorithm and its DP counterpart solve the exact same recurrence — DP changes *how* the recurrence is evaluated (storing and reusing results), not *what* it computes.
2. *Fundamentals it depends on*: the recurrence must have **overlapping subproblems** (the same `(i,j)`-style parameters recur across different branches of the recursion tree) — this is the one structural fact that separates Fibonacci or edit distance (massive overlap) from quicksort or DFS (every call has fresh, never-repeated parameters).
3. *Empirical vs. asserted*: this isn't asserted once and left abstract — the chapter demonstrates the exact same before/after pattern three separate times at different levels of sophistication (plain caching of `fib_c`, full tabular DP in `fib_dp`, and constant-space `fib_ultimate`), and reuses the identical "three smaller DP tables" structure (cost + parent/divider pointers) across edit distance, partition, and triangulation.
4. *Rebuild*: if you can write a correct (even if slow) recursive function for a problem, and you notice (by tracing a few calls by hand, or just by reasoning about how many distinct parameter combinations exist) that it's calling itself with the same arguments repeatedly, you already have 90% of a dynamic programming solution — the remaining step is purely mechanical: store results indexed by parameters, and check the store before recursing (or unroll into an explicit loop in dependency order).
5. *Hidden assumption / boundary*: this only pays off when the number of **distinct** parameter combinations is small (polynomial) — Section 8.7.2 is exactly the boundary case where the "distinct states" count itself becomes exponential (tracking an entire path, rather than just where it ends), at which point caching buys you nothing asymptotically, even though the *logic* of "look it up before recomputing" is identical.

**Claim 2: a dynamic programming recurrence is only as trustworthy as its satisfaction of the principle of optimality — a correctness condition, not an efficiency one.**
1. *Plain statement*: DP requires that the best way to extend a partial solution can be determined from the *state* that partial solution has reached, without needing to know the specific sequence of choices that produced that state.
2. *Fundamentals*: this is a generalization of Chapter 1's "counter-example" discipline applied specifically to recurrences — a DP recurrence that silently assumes more history is "available" for free than its state variable actually encodes will produce a wrong-but-plausible-looking answer, the same way an unproven greedy rule can.
3. *This is structural, not incidental*: Section 8.7.1's naive `LP[i,j] = max (x,j)∈E (LP[i,x]+c(x,j))` recurrence for longest simple path isn't just slow — it's **actually incorrect**, because nothing in the state `(i,j)` records which vertices have already been visited, so the recurrence can silently "reuse" a vertex and construct a cycle while believing it found a legal simple path. Contrast this with edit distance, where the state `(i,j)` genuinely captures everything needed — any of the many edit sequences reaching cost `C` on the first `i`/`j` characters are equally good launching points for the next decision.
4. *Rebuild*: before trusting any DP recurrence, explicitly ask "does my state variable actually contain everything a correct next decision needs, or am I assuming extra context (like 'which vertices were visited') that the state doesn't actually carry?" — if the answer is the latter, either the state needs to be enlarged (as `LP[i,j,S]` enlarges `LP[i,j]` to explicitly track the visited-set `S`), or DP may be fundamentally the wrong tool.
5. *Hidden assumption / boundary*: enlarging the state to fix correctness (as `LP[i,j,S]` does) can blow up the *efficiency* side of the recipe even while fixing the *correctness* side — `S` ranges over `2ⁿ` subsets, which is still exponential, just a smaller exponential than the `(n-3)!` of literally enumerating paths. Correctness and efficiency are genuinely separate axes: Section 8.7.1 is about the first, Section 8.7.2 is about the second, and a real DP solution needs to clear both bars, not just one.

## Visual representation

```mermaid
flowchart LR
    A["fib_r: naive recursion<br/>O(1.6^n)"] -->|"cache each F(k)<br/>before recursing"| B["fib_c: caching<br/>O(n) time, O(n) space"]
    B -->|"fix evaluation order,<br/>drop recursion"| C["fib_dp: bottom-up DP<br/>O(n) time, O(n) space"]
    C -->|"only last 2 values<br/>ever needed"| D["fib_ultimate<br/>O(n) time, O(1) space"]
    style A fill:#f66,stroke:#333
    style D fill:#6f6,stroke:#333
```

```mermaid
flowchart TD
    S["Edit distance D[i,j]<br/>(min cost: P[1..i] vs T[1..j])"] --> M["Match/Substitute<br/>D[i-1,j-1] + cost(Pi,Tj)"]
    S --> I["Insert<br/>D[i,j-1] + 1"]
    S --> DEL["Delete<br/>D[i-1,j] + 1"]
    M --> G["take the minimum<br/>of the three,<br/>record parent pointer"]
    I --> G
    DEL --> G
    G --> T["reconstruct_path():<br/>walk parent pointers<br/>backward from goal cell"]
```

```mermaid
flowchart TD
    P["Does the problem have a<br/>left-to-right / well-ordered structure?<br/>(strings, sequences, polygons, trees)"]
    P -->|yes| Q["Does the state capture<br/>everything a correct next<br/>decision needs? (principle of optimality)"]
    P -->|no| X["State space likely exponential<br/>(e.g. Longest Simple Path: O(n!) paths,<br/>or O(2^n) with subset-state trick)"]
    Q -->|yes| OK["Efficient, correct DP<br/>(edit distance, partition, triangulation, CKY)"]
    Q -->|no, state too small| FIX["Enlarge the state<br/>(e.g. LP[i,j] -> LP[i,j,S])<br/>— may cost efficiency to regain correctness"]
```

## Worked example — built directly in your vault
Two real, runnable programs under `Examples/` in this source's folder reproduce the chapter's two central running examples:
- `Examples/fibonacci_dp.py` — `fib_r` (naive recursion), `fib_c` (caching), `fib_dp` (bottom-up DP), and `fib_ultimate` (constant-space DP), translated from the book's C into Python, with an embedded self-check asserting all four agree on known Fibonacci values up to `F(30)`. Run with `python3 -I fibonacci_dp.py`. Verified output: all four methods agree on `F(28) = 317811`; timed comparison showed `fib_dp` finishing in `0.000006s` versus `fib_r`'s `0.037854s` — roughly a **6,138x** speedup at this modest `n` alone (the gap widens enormously for larger `n`, where `fib_r` becomes completely infeasible); `fib_dp` computes `F(500)` (a 105-digit number) instantly.
- `Examples/edit_distance_dp.py` — the `string_compare` DP table and `reconstruct_path` traceback from Sections 8.2.2–8.2.3, with `MATCH`/`INSERT`/`DELETE` parent pointers exactly mirroring the book's `cell` struct, plus an embedded self-check (shortcut: fixed test pairs only, not a randomized fuzz test — upgrade if you want confidence on arbitrary strings) asserting the number of non-match operations in the reconstructed trace always equals the reported cost. Run with `python3 -I edit_distance_dp.py`. Verified output: `edit_distance("kitten", "sitting") = 3` with trace `SMMMSMI`, and the book's own example `edit_distance("thoushaltnot", "youshouldnot") = 5` with trace `DSMMMMISMSMMM` — matching the book's own claimed cost of 5 for this classic pair.

## Real-world implementation guide
1. Before reaching for DP, ask the chapter's own question first: does my problem have a **left-to-right order** on its components (string position, sequence index, polygon vertex, tree depth)? If not, DP's efficiency almost certainly collapses toward exponential — look for a different technique, or accept that you're solving something TSP-like.
2. Write the **brute-force recursive version first**, even if it's obviously too slow — this is the only way to be sure your recurrence is *correct* before you optimize it, exactly mirroring Chapter 1's "correctness before efficiency" discipline.
3. Before adding a cache, verify your recursive calls actually **repeat parameters**. Caching backtracking, quicksort, or DFS calls (all-distinct parameters) wastes memory for zero benefit.
4. Explicitly check the **principle of optimality**: can you determine the best way to extend a partial solution using only the state variables you've chosen, or do you need to secretly remember "how you got here"? If the latter, enlarge the state (expect a cost in efficiency) rather than silently assuming the smaller state is enough.
5. For production use, decide memoization (top-down, computes only reachable states, risks recursion-depth limits) vs. tabulation (bottom-up, computes every state in a chosen order, avoids recursion but requires you to find a valid fill order up front) based on whether your state space is fully dense or sparse (per the community research below).
6. Once correctness is established, look for space reductions (the `fib_ultimate` rolling-variable trick, or the "only two columns needed" edit-distance observation) — these never change asymptotic time but can be the difference between fitting in memory and not.

Checklist for this week:
- [ ] Run `Examples/fibonacci_dp.py` and confirm your own trace of the recursion tree for `fib_r(6)` matches the book's claim that `F(2)` gets recomputed multiple times.
- [ ] Run `Examples/edit_distance_dp.py`, then hand-trace the DP table for a short pair of your own 4-5 character words, and verify your traced parent pointers match the printed trace.
- [ ] Pick one optimization problem you've recently solved with a greedy heuristic or brute force, and check whether it has a left-to-right order — if so, sketch what the DP state and recurrence would look like.

## What the source doesn't tell you — community perspective (2024–2026)
- **Memoization and tabulation are genuinely different engineering tradeoffs, not just style preferences.** Recent explainers converge on the same practical distinction the book doesn't spell out explicitly: memoization (top-down) only computes states actually reachable from your specific input, but risks recursion-depth/stack-overflow limits on long chains; tabulation (bottom-up) computes every state in a chosen order with plain loops (no recursion limit) and makes space-reduction tricks like the book's `fib_ultimate` rolling-variable trick much easier to apply — "many sources claim tabulation always uses less space; that is only true once you apply the rolling-row trick." ([AlgoCademy, "Tabulation vs Memoization Explained"](https://algocademy.com/blog/dynamic-programming-mastering-tabulation-and-memoization/); [GeeksforGeeks, "Tabulation vs Memoization"](https://www.geeksforgeeks.org/dsa/tabulation-vs-memoization/))
- **Edit distance (Levenshtein distance) is a real production workhorse, not just a textbook exercise** — Wikipedia's own applications summary lists spell-checkers, OCR-output correction, approximate database lookup, record linkage/deduplication of names and addresses, dialectometry (quantifying pronunciation differences between language varieties), and biological sequence alignment as live, current uses of exactly the DP table the chapter builds. ([Wikipedia, "Levenshtein distance — Applications"](https://en.wikipedia.org/wiki/Levenshtein_distance))
- **The community's most common failure mode with DP matches the chapter's own framing, almost word for word.** A widely-read 2026 write-up argues learners fail DP "because they are trying to memorize solutions rather than learning how to recognize and construct them" — you have to notice the problem has overlapping subproblems, define a state, and derive the recurrence, which is exactly Skiena's "figure out the trick" framing of caching vs. computation, and exactly his explicit three-step recipe in Section 8.3. ([dev.to, "Why You Keep Failing Dynamic Programming Problems"](https://dev.to/skill_flow_dev/why-you-keep-failing-dynamic-programming-problems-and-how-to-actually-fix-it-265o))

## Deeper commentary — how this applies to your setup specifically
The single most transferable move from this chapter is the **state-design question**, not any individual recurrence: whenever you face an optimization or counting problem, ask "what's the smallest amount of information about 'where I am' that fully determines the best way to proceed from here?" Get that state too small and you get a wrong-but-plausible recurrence like Section 8.7.1's broken `LP[i,j]`; get it too large and you get a correct-but-exponential one like the full-path version of `LP[i,j,P]`. The chapter's own progression — plain recursion, caching, full tabulation, space-reduced tabulation — is also a genuinely good debugging ladder for your own code: when something is slow, check first whether it's recomputing identical sub-results (cache it), only then worry about re-deriving the recurrence as an explicit loop, and only after *that* worry about shrinking the table's memory footprint. The three war stories are worth re-reading individually any time you're tempted to assume "this specific domain (graphics, compilers, hardware encoding) is too specialized for a textbook technique to help" — in all three, the breakthrough was *recognizing* an already-solved structure (approximate string matching, interval DP, a position/mode automaton), not inventing anything new.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before optimizing a slow recursive function, check whether it's recomputing identical `(parameter)` calls — if yes, caching alone (no need to restructure into a table) may already fix the asymptotics.
- [ ] Treat the three-step recipe (recurrence → bound the state space polynomially → fix a safe evaluation order) as an actual checklist the next time you reach for DP, not background trivia.
- [ ] Before trusting any DP recurrence, explicitly interrogate whether its state variable satisfies the principle of optimality — does it really capture everything a correct next step needs, or is it silently assuming more context than it has?
- [ ] When facing a new optimization problem, actively check for a left-to-right/well-ordered structure (string position, sequence index, polygon vertex, tree depth) before assuming DP will be efficient.
- [ ] Reach for memoization when you suspect only a fraction of the full state space is actually reachable; reach for tabulation when you want to avoid recursion-depth limits or plan to shrink memory with a rolling-array trick.
- [ ] When a DP table only needs a sliding window of previous rows/values (as in Fibonacci or edit distance), apply the space-reduction trick once correctness is already verified against the full table.

## Questions / things to decide for your own vault
- Do you want a cross-chapter "DP recurrence catalog" note collecting every recurrence from this chapter (Fibonacci, binomial coefficients, edit distance, LIS, partition, CKY parsing, triangulation, PDF-417 encoding) side by side, given how reusable the state-design pattern is across unrelated domains?
- The book explicitly defers a faster `O(n log n)` LIS algorithm and the `O(nm)`-time/`O(m)`-space divide-and-conquer edit-distance alignment (Section 18.4/18.8) — do you want a dedicated note tracking which "catalog" chapters (Part II) these point forward to, so you can follow up once that part of the book is captured?

## Practice
- Exercises: [[Chapter 8 - Exercises]] · Answers: [[Chapter 8 - Exercises - Answers]]
- Quiz: [[Chapter 8 - Quiz]] · Answers: [[Chapter 8 - Quiz - Answers]]
- First-principles assignments: [[Chapter 8 - First-Principles Assignments]] · Answers: [[Chapter 8 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithm-design-manual/ch8` — see [[The Algorithm Design Manual - Flashcards]]

## Video
- [Skiena's Algorithm Design / Analysis of Algorithms lecture videos (Stony Brook CSE 373, 2016 & 2020)](https://www3.cs.stonybrook.edu/~skiena/373/videos/) — Topics 12 and 13 cover dynamic programming (introduction/caching, then edit distance and the general recipe), taught by the book's own author using the book's own slides.

## Sources (external, beyond the original material)
- [Tabulation vs Memoization Explained — AlgoCademy Blog](https://algocademy.com/blog/dynamic-programming-mastering-tabulation-and-memoization/) — practical engineering tradeoffs (recursion depth, space-reduction ease) the book doesn't spell out explicitly.
- [Tabulation vs Memoization — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/tabulation-vs-memoization/) — side-by-side comparison table of the two implementation styles.
- [Levenshtein distance — Applications (Wikipedia)](https://en.wikipedia.org/wiki/Levenshtein_distance) — current real-world uses of the exact DP table Section 8.2 builds.
- ["Why You Keep Failing Dynamic Programming Problems (And How to Actually Fix It)" (dev.to, 2026)](https://dev.to/skill_flow_dev/why-you-keep-failing-dynamic-programming-problems-and-how-to-actually-fix-it-265o) — community diagnosis of the most common DP learning failure mode, echoing the chapter's own framing.
- [Skiena's Algorithm Design lecture videos (Stony Brook University)](https://www3.cs.stonybrook.edu/~skiena/373/videos/)

## Footnotes
The book's own "Chapter Notes" (p. 310) cite real external sources directly relevant to this chapter's content:
- Bellman [Bel58] — credited with developing the technique of dynamic programming itself.
- Wagner & Fischer [WF74] — original source of the edit distance algorithm presented in Section 8.2.
- [KMS97] — a faster algorithm for the book partition problem of Section 8.5.
- Mulzer & Rote [MR06] — resolved the long-standing open question of minimum weight triangulation complexity for disconnected point sets (as opposed to polygons).
- Woeginger [Woe03] — survey of using DP/backtracking to build worst-case-efficient (still non-polynomial) algorithms for NP-complete problems.
- [HWK94] — the morphing system from the "Evolution of the Lobster" war story (Section 8.4).
- [DRR+95] — Skiena's own paper on the Prolog trie minimization problem, subject of the war story of Section 8.8.
- [PSW92] — Pavlidis & Wang's work on two-dimensional bar codes (PDF-417), subject of the war story of Section 8.9.
- [You67] — Younger's independent contribution to the CKY parsing algorithm (Section 8.6), alongside Cocke and Kasami.
- Aho & Peterson [AP72] — generalization of parsing to edit distance (the "Parsimonious Parserization" problem).

## Claude's pick — what I'd flag as most important
- The **three-step DP recipe** (recurrence → polynomial state-space bound → safe evaluation order) is the single most reusable checklist in this chapter — more valuable long-term than memorizing any individual recurrence.
- **Section 8.7's "principle of optimality"** is this chapter's deepest idea and the one most likely to bite you in your own code: a DP recurrence can look plausible and still be silently wrong if its state doesn't actually capture everything a correct next decision needs (exactly what breaks the naive `LP[i,j]` recurrence for longest simple path).
- The **three war stories together** make the strongest practical case in the whole chapter: in graphics (lobster morphing), compilers (Prolog tries), and embedded hardware (bar codes), the breakthrough was recognizing an already-known DP shape inside an unfamiliar domain — the actually transferable skill, more than any one formula.

## Related
- Previous: [[Chapter 7 - Combinatorial Search and Heuristic Methods]]
- Next: Chapter 9, "Intractable Problems and Approximation Algorithms" (built by a parallel agent)
- MOC: [[The Algorithm Design Manual - MOC]] (not yet built)
