---
title: "Chapter 9 — Intractable Problems and Approximation Algorithms"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 9
tags: [book-notes, algorithms, algorithm-design-manual]
status: done
---

# Chapter 9 — Intractable Problems and Approximation Algorithms

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 9, "Intractable Problems and Approximation Algorithms," pp. 315–354 (Part I, "Practical Algorithm Design"). Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> A **reduction** — translating every instance of a known-hard problem into an instance of your problem so that the answers correspond — is simultaneously the tool that gives you free efficient algorithms (Section 9.2) and the tool that proves no efficient algorithm can exist at all (Sections 9.3–9.5), because it shows two problems are "really" the same problem; satisfiability anchors an entire tree of such proofs (via 3-SAT, vertex cover, independent set, clique, Hamiltonian cycle...) down to the open \$1,000,000 question of whether **P = NP**, and once you accept a problem is NP-complete, the practical path forward is approximation algorithms that trade a *provable* bound (never worse than, say, 2x optimal) for tractability.

## Why this matters
Chapters 1–8 taught you to design correct, efficient algorithms for problem after problem. This chapter teaches you what to do when that search is *doomed* — and, more importantly, how to know it's doomed rather than wasting months looking for something provably impossible to find. Skiena's own framing is blunt: "the theory of NP-completeness enables the algorithm designer to focus her efforts more productively, by revealing that the search for an efficient algorithm for this particular problem is doomed to failure." The chapter's two war stories (9.7, 9.8) exist specifically to prove that hardness proofs, despite looking intimidating, are "surprisingly simple once you look at them the right way" — a learnable craft, not black magic — while Section 9.10's approximation algorithms show that "NP-complete" is a start of a new conversation about your problem, not the end of one.

## Direct quotes from the source
> [!quote] On why proving something impossible is useful
> "The theory of NP-completeness enables the algorithm designer to focus her efforts more productively, by revealing that the search for an efficient algorithm for this particular problem is doomed to failure."

> [!quote] On what a reduction is
> "Reductions are a way to show that two problems are essentially identical. A fast algorithm (or the lack of one) for one of the problems implies a fast algorithm (or the lack of one) for the other."

> [!quote] On the schoolyard allegory of hardness
> "A bunch of kids take turns fighting each other in the schoolyard to prove how 'tough' they are. Adam beats up Bill, who then beats up Chuck. So who if any among them is 'tough?' The truth is that there is no way to know without an external standard."

> [!quote] On the direction of reduction (the chapter's #1 source of confusion)
> "We must transform every instance of a known NP-complete problem into an instance of the problem we are interested in. If we perform the reduction the other way, all we get is a slow way to solve the problem of interest, by using a subroutine that takes exponential time."

> [!quote] On why satisfiability is "the mother of all NP-complete problems"
> "There exists an extraordinary super-reduction (called Cook's theorem) reducing all the problems in NP to satisfiability. Thus, if you prove that satisfiability (or equivalently any single NP-complete problem) is in P, then all other problems in NP follow and P=NP."

> [!quote] On verification vs. discovery (the heart of P vs. NP)
> "The primary question in P vs NP is whether verification is really an easier task than initial discovery... Can you verify that a given truth assignment represents a solution to a given satisfiability problem? Sure... That is easier than finding the satisfying assignment, isn't it?"

> [!quote] On approximation algorithms as a guarantee, not a gamble
> "Approximation algorithms return solutions with a guarantee attached, namely that the optimal solution can never be much better than this given solution. Thus you can never go too far wrong when using an approximation algorithm... Leaving your money in a bank savings account guarantees you 3% interest without risk. Still, you likely will do much better investing your money in stocks than leaving it in the bank, even though performance is not guaranteed."

> [!quote] On the craft of proving hardness
> "The dirty little secret of NP-completeness proofs is that they are usually easier to create than explain, in much the same way that it can be easier to rewrite old code than understand and modify it."

## The chapter in full (so you never need to go back to the source)

### 9.1 Problems and Reductions
**9.1.1 The Key Idea.** A **reduction** translates instances of one problem (call it *Bandersnatch*) into instances of another (*Bo-billy*) such that `Bandersnatch(G) = Bo-billy(Y)` for every instance — answers are preserved. Given such a reduction running in `O(P(n))` time, two consequences fall out:
- If Bo-billy has a fast algorithm (`O(P'(n))`), then Bandersnatch has one too: `O(P(n) + P'(n))` — a **free algorithm**.
- If Bandersnatch is known to have no algorithm faster than `Ω(P'(n))`, then Bo-billy can't either — a **hardness proof**.

Skiena's schoolyard allegory makes the logic vivid: Adam beats Bill, Bill beats Chuck — none of them is provably "tough" without an external yardstick. If Chuck is secretly Chuck Norris (a certified-hard problem, i.e. **satisfiability**), then both Adam and Bill inherit toughness by transitivity. This chapter builds exactly that chain, with satisfiability playing Chuck Norris.

**9.1.2 Decision Problems.** Reductions are easiest between problems whose answers are the same *type*. The simplest useful type restricts answers to **true/false** — a **decision problem**. Most optimization problems (TSP: "find the min-cost tour") can be reframed as a decision problem ("TSP Decision": *is there a tour of cost ≤ k?*) without losing the essence — a fast decision algorithm plus binary search over `k` recovers the optimum, and with more cleverness the actual tour. The rest of the chapter works almost entirely with decision problems because it's easier to translate between true/false answers.

### 9.2 Reductions for Algorithms — the "honorable" direction (free algorithms)
Skiena's boiling-water joke captures this direction exactly: asked to boil water a second time, the algorist picks up the already-hot kettle, moves it to the counter, and says "Done — I have reduced the task to a solved problem." Four worked examples:

- **9.2.1 Closest Pair → Sorting.** `CloseEnoughPair(S, t)`: sort `S`, then check whether any adjacent pair differs by `≤ t` — correct because the closest pair in any set must be neighbors after sorting. Cost: `O(n log n)` (dominated by the sort). Note the asymmetry the book flags carefully: this reduction + a sorting lower bound of `Ω(n log n)` does **not** prove closest-pair needs `Ω(n log n)` (maybe a faster closest-pair algorithm exists that doesn't go through sorting) — but the reverse direction *would* hold: if closest-pair provably needs `Ω(n log n)`, that would force sorting to need it too.
- **9.2.2 Longest Increasing Subsequence (LIS) → Edit Distance.** Reusing Chapter 8's edit-distance machinery: let `T = Sort(S)`, set `c_ins = c_del = 1`, `c_sub = ∞` (substitutions forbidden), and `LIS(S) = |S| - EditDistance(S, T) / 2`. Forbidding substitutions forces the edit-distance alignment to find the longest *common* subsequence of `S` and its own sorted version — which must be increasing. This gives a correct but **not optimal** `O(n²)` LIS algorithm (a dedicated `O(n log n)` LIS algorithm exists; edit distance itself is known to be quadratic) — a clean illustration that a reduction can be *correct* without being the *best* way to solve a problem.
- **9.2.3 Least Common Multiple → GCD (Euclid's algorithm).** `lcm(x,y) = xy / gcd(x,y)`. Both LCM and GCD are easy *after* prime-factoring `x` and `y` — but no efficient factoring algorithm is known (Section 13.8)! Euclid's algorithm sidesteps factoring entirely, using `gcd(a,b) = b` if `b|a`, and `gcd(a,b) = gcd(b,r)` if `a = bt + r` — letting LCM piggyback on Euclid's centuries-old algorithm instead.
- **9.2.4 Convex Hull(\*) → Sorting.** Map each number `x` to the point `(x, x²)` on the parabola `y = x²`. Because this parabola is convex, *every* mapped point lies on the convex hull, and neighboring hull points have neighboring `x`-values — so reading the hull left-to-right recovers the sorted order. Consequence: since sorting has an `Ω(n log n)` lower bound, convex hull must too (any faster convex-hull algorithm would yield a faster sort, a contradiction) — and conversely, any `O(n log n)` convex-hull algorithm doubles as a valid (if baroque) `O(n log n)` sorting algorithm.

### 9.3 Elementary Hardness Reductions — the other direction (hardness proofs)
Figure 9.2's reduction tree is this chapter's map: satisfiability feeds 3-SAT, which feeds vertex cover, which feeds independent set and (via complementation) clique; satisfiability also separately feeds integer programming and, via Hamiltonian cycle, TSP. "For now, trust me that Hamiltonian cycle and vertex cover are hard — the entire picture will become clear by the end of the chapter."

- **9.3.1 Hamiltonian Cycle → TSP.** Given unweighted `G = (V,E)`, build a complete weighted graph `G' = (V,E')` with `w(i,j)=1` if `(i,j)∈E`, else `w(i,j)=2`. `G` has a Hamiltonian cycle iff `G'` has a TSP tour of weight exactly `n` (any tour using a weight-2 edge costs `>n`). Translation is `O(n²)`, truth-preserving both ways — so Hamiltonian cycle's hardness makes TSP at least as hard.
- **9.3.2 Independent Set and Vertex Cover.** Vertex cover: smallest `S⊆V` touching every edge. Independent set: largest `S⊆V` with no edge inside `S`. Key fact: if `S` is a vertex cover of `G`, then `V−S` is automatically an independent set (if an edge had both endpoints in `V−S`, `S` wouldn't have covered it) — and vice versa. So `VertexCover(G,k)` reduces to `IndependentSet(G, |V|−k)` by simply changing `k`, with **no knowledge of the actual answer needed** — "we transform the input, not the solution." This reduction runs both directions, so the two problems are equally hard.
  - *Stop and Think: Hardness of General Movie Scheduling* reduces independent set to the *generalized* movie-scheduling problem (allowing gapped intervals, flagged back in Chapter 1 as having no known efficient algorithm): for each of the `m` edges `(x,y)` of `G`, create a tiny shared interval `[i, i+0.5]` in both movie `x`'s and movie `y`'s schedule. Two vertices sharing an edge now correspond to two movies sharing a time slot — so the largest conflict-free movie subset equals the largest independent set, proving generalized movie scheduling is NP-complete.
- **9.3.3 Clique.** A clique is a subset where *every* pair is connected — the densest possible subgraph (socially: friends who all know each other). Complementing the graph (`(i,j) ∉ E ⟹ (i,j) ∈ E'`) swaps the roles of edges and non-edges, turning `IndependentSet(G,k)` into `Clique(G',k)` directly. This completes a **three-link hardness chain**: vertex cover → independent set → clique.

### 9.4 Satisfiability — the foundation of the whole tree
**Satisfiability (SAT):** given Boolean variables `V` and clauses `C` over them, does some true/false assignment make every clause contain at least one true literal? Example: `C = {{v1,v2},{v̄1,v̄2}}` is satisfiable (`v1=v2=true` or both false); `C = {{v1,v2},{v̄1,v2},{v̄1}}` is **not** — `v̄1` forces `v1=false`, which forces `v2=false` to satisfy clause 2, which then breaks clause 1. SAT is accepted as hard essentially by overwhelming consensus and failed effort: "literally every top-notch algorithm expert in the world... has directly or indirectly tried to come up with a fast algorithm... All have failed."

**9.4.1 3-Satisfiability (3-SAT).** Restricting every clause to exactly 3 literals is *still* hard (proven by reducing general SAT to it), which is useful precisely because restricted problems are easier reduction *sources*. The reduction pads each clause to exactly 3 literals based on its original length `k`:
- `k=1` (`Ci={z1}`): add two new variables and four new 3-clauses — forces `z1=true` as the only way to satisfy all four.
- `k=2` (`Ci={z1,z2}`): add one new variable and two new clauses — forces at least one of `z1,z2` true.
- `k=3`: copy the clause unchanged.
- `k>3`: chain `n-3` new variables through `n-2` new clauses; if no original literal is true, the chain runs out of free variables and the last sub-clause is unsatisfiable, but a single true literal frees enough slack to satisfy the whole chain.

This takes `O(m+n)` time and preserves satisfiability exactly. The construction generalizes to any `k≥3`-SAT, but breaks for 2-SAT (no slack to "stuff into" a chain of length 2) — and indeed **2-SAT is solvable in linear time via DFS** (Section 14.10), a sharp P-vs-NP-complete cliff at exactly 3 literals per clause.

### 9.5 Creative Reductions
Both SAT and 3-SAT are now usable as hardness sources; 3-SAT is usually preferred for being simpler to manipulate. The chapter's recurring warning: **get the reduction direction right** — you must translate every instance of the *known-hard* problem into an instance of your *target* problem; reducing the other way around only gives you a slow (exponential) algorithm for the problem you started with.

- **9.5.1 Integer Programming** (linear programming restricted to integer variables) is proven hard via a reduction **from 3-SAT**: for each SAT variable `vi`, create two 0/1 integer variables `Vi, V̄i` constrained so exactly one is 1 (encoding true/false); for each 3-SAT clause `{z1,z2,z3}`, add the constraint `V1+V2+V3 ≥ 1` (at least one literal true). The objective function (`f(v)=V1, B=0`) is deliberately irrelevant — it exists only so the problem has the right *shape*, not to do any work. Any SAT-satisfying assignment yields a valid IP solution and vice versa, so IP inherits full hardness. Skiena draws out three general lessons here: the reduction *preserves structure* rather than solving anything; it only generates a narrow *subset* of all IP instances, but that's enough since some of them are hard; and it reveals what actually makes IP hard (satisfying constraints), not incidental details like large coefficients.
- **9.5.2 Vertex Cover ← 3-SAT (gadget construction).** Harder because the problem *shapes* differ (logic vs. graph structure). Build two layers: a **variable gadget** per Boolean variable `vi` — two vertices `vi, v̄i` joined by an edge (any cover needs ≥1 per edge, so ≥n vertices total); and a **clause gadget** per clause — 3 vertices in a triangle (any cover of a triangle needs ≥2 vertices, so ≥2c total). Then **cross-edges** connect each clause-triangle vertex to the matching literal vertex. The whole graph has `2n+3c` vertices and is designed so that a vertex cover of size exactly `n+2c` exists *iff* the original 3-SAT formula is satisfiable: pick the `n` "true-literal" vertices from the variable gadgets, plus the 2 non-corresponding vertices from each triangle, and every cross-edge gets covered by construction; conversely, any size-`(n+2c)` cover must distribute exactly `n` vertices to variable gadgets (defining a truth assignment) and 2 per triangle, leaving at least one true-literal cross-edge per clause necessarily covered — i.e., a satisfying assignment. This chains with 9.3.2's clique/independent-set reductions into a reusable library: **Take-Home Lesson** — "a small set of NP-complete problems (3-SAT, vertex cover, integer partition, and Hamiltonian cycle) suffice to prove the hardness of most other hard problems."

### 9.6 The Art of Proving Hardness
Hardness proofs are "usually easier to create than explain" once you build intuition — the fastest way to build it is studying the catalog, since **tiny wording changes flip polynomial ↔ NP-complete** (shortest path easy, longest path hard; Eulerian cycle — visit every *edge* once — easy; Hamiltonian cycle — visit every *vertex* once — hard). Skiena's concrete advice:
1. **Check Garey & Johnson's book first** — likely your problem (or something close) is already in their 300+-problem catalog.
2. **Make your source problem as restricted as possible** — e.g. prefer Hamiltonian *path* on directed planar graphs of degree 3 over general TSP; prefer **planar 3-SAT** over general satisfiability when proving geometric problems hard. The more restricted the source, the less work the reduction has to do.
3. **Make your target problem as general as possible first**, prove that hard, then simplify back down.
4. **Pick the right source for the right reason** — Skiena uses exactly **four** go-to sources, each suited to a different kind of hardness: **3-SAT** (the default, "old reliable"); **integer partition** (for hardness that depends on *large numbers*); **vertex cover** (for hardness that depends on *selection*, e.g. clique, independent set, chromatic number); **Hamiltonian path** (for hardness that depends on *ordering*, e.g. routing/scheduling problems).
5. **Amplify penalties** — be bold: punish deviation from the intended solution so heavily that the reduction's correctness becomes obvious ("if you select this element, you must pick up this huge set that prevents an optimal solution").
6. **Think strategically, then build gadgets** — ask "how do I force A-or-B-but-not-both?" before worrying about the literal gadget shape.
7. **When stuck, alternate between seeking an algorithm and seeking a reduction** — sometimes the reason you can't prove hardness is that an efficient algorithm (dynamic programming, matching, network flow) actually exists.

### 9.7 War Story: Hard Against the Clock
With class attention fading and twenty minutes left, Skiena has a student pick a random problem from Garey & Johnson's 400+-problem appendix, promising to prove it NP-complete live. The problem: **Inequivalence of Programs with Assignments** — given two programs built from statements `x0 ← if (x1=x2) then x3 else x4`, is there some initial variable assignment on which they output different final values? Reasoning out loud under a ticking clock: this is a *language* problem (no graph, no numbers), so the "old reliable" source is 3-SAT. The reduction direction must be 3-SAT → language. Rather than splitting clauses across two programs (no natural way to split them without risking changing satisfiability), Skiena builds **one program evaluating the whole SAT formula** and makes the second program trivial:
```
c1 = if (x1 = true) then true else false
c1 = if (x2 = false) then true else c1
c1 = if (x3 = true) then true else c1
...
sat = if (c1 = true) then true else false
sat = if (c2 = true) then sat else false
...
sat = if (cn = true) then sat else false
```
Program 2 is simply `sat = false`. The two programs are inequivalent (differ on some input) **iff** the original clauses are satisfiable — because the long program only ever outputs `true` when some variable assignment satisfies every clause. Proof finished with seconds to spare. **Take-home point**: reductions genuinely can be constructed live, on an unfamiliar problem, by systematically asking "what's my best-fit source, and how do I encode the source's structure in the target's vocabulary?"

### 9.8 War Story: And Then I Failed
Having run this live-reduction trick successfully eight times across semesters, Skiena finally hits a wall on problem **GT30: Uniconnected Subgraph** — given directed `G=(V,A)` and integer `k`, is there a subset `A'⊆A`, `|A'|≥k`, such that `G'=(V,A')` has **at most one directed path** between any vertex pair? Recognizing it as a *selection* problem, he reaches for **vertex cover** as the source — but gets stuck live: vertex cover's graph is undirected, the target is directed, and naively directing each undirected edge either requires solving a hard sub-problem (which orientation is "right"?) or, if you add both directions as two arcs, leaves no apparent way to prevent unwanted multiple paths. The class ends with the proof unfinished — a rare, deliberately included failure.

The fix arrives **at 3:00 AM** in a dream: *split the edges*. Replace each undirected edge `(x,y)` with a new **central vertex `v_xy`** that has outgoing arcs to both `x` and `y`; add a universal **sink vertex `s`** with incoming arcs from every original vertex. Now there are exactly two directed paths from each `v_xy` to `s` — one through `x`, one through `y` — and breaking the "uniconnected" requirement means deleting one of those two paths, i.e. deleting the outgoing arc from one of `{x,y}` to `s`. Minimizing deleted arcs while breaking all such double-paths is *exactly* minimum vertex cover on the original undirected graph. **Take-home point**: "NP-completeness reductions are often surprisingly simple once you look at them the right way" — including the humbling fact that even an expert can get stuck mid-proof, in front of a live audience, and still find the fix with patience (and, apparently, sleep).

### 9.9 P vs. NP
**9.9.1 Verification vs. Discovery.** The chapter's central intuition: is *checking* a proposed answer categorically easier than *finding* one from scratch? For TSP (sum the tour's edge weights, compare to `k`), SAT (check each clause has a true literal), and vertex cover (check each edge touches `S`) — all three check in linear time, while no algorithm faster than brute-force search is known to *find* such a solution. Crucially, this is an *empirical* gap, not a proven one — "perhaps there are in fact polynomial algorithms... that we have just been too blind to see yet."

**9.9.2 The Classes P and NP.** **P** ("polynomial-time") is the exclusive club of problems with a known polynomial-time algorithm (shortest path, MST, the original — ungapped — movie scheduling). **NP** ("not-necessarily polynomial-time," formally *nondeterministic polynomial-time*) is the larger, less exclusive club of problems whose *proposed solutions* can be *verified* in polynomial time — TSP, SAT, and vertex cover live here without (currently) having P membership. Every P problem automatically joins NP too (solving from scratch and checking the result is itself a valid verification). The $1,000,000 open question: does `P = NP`, or is there at least one problem that's efficiently verifiable but not efficiently solvable? "The opinion of most algorists and complexity theorists is that the classes differ... but a much stronger proof than 'I can't find a fast enough algorithm' is needed."

**9.9.3 Why is Satisfiability the Mother of All Hard Problems?** Figure 9.2's reduction tree only has value if it all traces back to one trusted root. **Cook's theorem** provides exactly that: an "extraordinary super-reduction" showing that *every* problem in NP reduces to satisfiability. Consequence: finding a polynomial algorithm for *any single* NP-complete problem (SAT, or anything reachable from it by a reduction chain, like TSP, vertex cover, 3-SAT, Hamiltonian cycle) would collapse the entire tree and prove `P=NP` — "one domino falling... knocks them all down." Conversely, our collective inability to crack even one such problem across decades of effort is substantial (if informal) evidence that `P ≠ NP`.

**9.9.4 NP-hard vs. NP-complete?** A problem is **NP-hard** if it's at least as hard as any problem in NP (i.e., everything in NP reduces to it) — it need not itself be *in* NP. A problem is **NP-complete** if it is both NP-hard *and* in NP. Because NP is so broad, nearly every NP-hard problem anyone actually encounters turns out to be NP-complete too (settled by just exhibiting a polynomial-time verification strategy) — but genuine exceptions exist: problems that are NP-hard yet provably *not* in NP, and therefore potentially even harder than NP-complete. Skiena's example: optimal **chess play** — the only obvious way to verify a claimed forced win is to exhaustively enumerate your entire reply tree, which is itself exponential, so chess (in this formal sense) isn't even a member of NP.

### 9.10 Dealing with NP-complete Problems
Proving a problem NP-complete "is never the end of the line" — the underlying application still needs solving. Three fallback strategies: algorithms **fast in the average case** (backtracking with heavy pruning), **heuristics** (no guarantee, but often good — e.g. simulated annealing), and **approximation algorithms** (a *provable* worst-case bound relating the returned solution's size to the true optimum). Skiena's banking analogy: a guaranteed-but-modest approximation is like a savings account (safe, bounded return); an unguaranteed heuristic is like stocks (likely better, but no floor) — and you can often get both by running an approximation algorithm *and* a heuristic on the same instance and keeping the better result.

**9.10.1 Approximating Vertex Cover.** The dead-simple algorithm:
```
VertexCover(G=(V,E)):
    While E != empty:
        Select an arbitrary edge (u,v) in E
        Add both u and v to the vertex cover
        Delete all edges incident to either u or v
```
This is always a valid cover (every deleted edge had an endpoint added to the cover). The **2-approximation proof**: the specific edges chosen by the loop form a **matching** (no two chosen edges share a vertex, by construction — once you pick `(u,v)`, every other edge touching `u` or `v` is deleted). Any valid vertex cover must include at least one endpoint from each of these `≤n/2` matched edges (since they're vertex-disjoint, no single cover vertex can "double count" across two of them) — so `optimal ≥ (number of matched edges chosen)`, while the algorithm's own cover is exactly `2 × (number of matched edges chosen)`. Hence `algorithm ≤ 2 × optimal`.

Four sharp lessons follow from comparing this to tempting variants:
- **"Simple but not stupid."** Selecting only *one* endpoint per edge (instead of both) sounds equally valid but is catastrophic: on a star graph (one center, `n-1` leaves), repeatedly keeping the leaf instead of the center can produce a cover of size `n-1` instead of the true optimal 1.
- **"Greedy isn't always the answer."** The seemingly smarter "always take the highest-remaining-degree vertex" heuristic can be forced, under ties, into a cover `Θ(log n)` times optimal — worse asymptotic behavior than the "stupid-looking" arbitrary-edge algorithm.
- **"Complicating a heuristic doesn't necessarily improve it."** Choosing *which* edge to pick next via some clever rule (e.g., highest-degree endpoints) doesn't improve the worst-case guarantee, just the analysis difficulty.
- **"A post-processing cleanup step can't hurt."** Deleting any now-unnecessary vertex from the final cover only helps in practice and never weakens the 2x worst-case bound.

**9.10.2 The Euclidean TSP.** When edge weights obey the **triangle inequality** (`d(u,w) ≤ d(u,v) + d(v,w)` — true of real straight-line distances, false of e.g. airfare, where a layover can be cheaper than a direct flight), a 2-approximation falls out of **minimum spanning trees**: the MST's weight is a provable lower bound on the optimal tour (deleting any one edge from an optimal tour leaves a spanning tree, which can't weigh less than the *minimum* spanning tree). A depth-first traversal of the MST visits every tree edge exactly twice (once down, once back up) — e.g., visiting order `1-2-1-3-5-8-5-9-5-3-6-3-1-4-7-10-7-11-7-4-1` on Figure 9.11's tree — giving a walk of weight exactly `2 × MST ≤ 2 × optimal`. This walk repeats vertices, but the triangle inequality guarantees that **shortcutting** straight past already-visited vertices (e.g. collapsing to `1-2-3-5-8-9-6-4-7-10-11-1`) can only shrink the total weight further, preserving the `≤ 2×` bound while producing a valid simple tour. (TSP without the triangle inequality has **no known approximation algorithm at all** — the bound depends entirely on this geometric property.)

**9.10.3 Maximum Acyclic Subgraph.** Given directed `G=(V,E)`, find the largest edge subset `E'` such that `(V,E')` is acyclic. A startlingly simple 2-approximation: pick **any permutation** of the vertices (a left-right ordering). Every edge now points either left-to-right or right-to-left; one of these two groups must contain at least half of all edges (pigeonhole), and **each group is automatically acyclic** — a cycle would require moving in one consistent direction forever, impossible under a fixed linear ordering (the same logic underlying topological sort). So the larger of the two groups is a valid acyclic subgraph with ≥ half the optimal edge count. "Simple to the point of almost being stupid," yet correct and provably bounded — practical refinements (trying many random permutations, swapping vertex pairs that move edges to the bigger side) can only improve it in practice without threatening the guarantee.

**9.10.4 Set Cover.** Generalizing vertex cover: given subsets `S = {S1,...,Sm}` of universe `U = {1,...,n}`, find the smallest sub-collection whose union is all of `U`. Set cover sits in a harder "middle ground" than vertex cover or max-acyclic-subgraph — its best known approximation ratio is `Θ(log n)`, not a constant factor. The natural **greedy** algorithm repeatedly picks the subset covering the most still-uncovered elements:
```
SetCover(S):
    While U != empty:
        Identify the subset S_i with the largest intersection with U
        Select S_i for the set cover
        U = U - S_i
```
The proof tracks **milestones**: each time the remaining uncovered count drops past a power of two (at most `⌈log n⌉` such milestones exist), define `w_i` as the number of subsets greedy used between milestones `2^(i+1)-1` and `2^i`, and `w = max(w_i)`. A counting argument shows the optimal solution needs at least `w` subsets total, while greedy uses at most `w · log n` — so greedy is never worse than `log n` times optimal. This bound is **tight, not an analysis artifact**: concrete set-cover instances exist where greedy genuinely does take `Ω(log n)` times optimal. **Take-Home Lesson**: approximation algorithms guarantee answers always close to optimal, offering a genuinely practical way to deal with NP-complete problems — but "close" can mean a constant factor (vertex cover, max acyclic subgraph, Euclidean TSP) or a slowly-growing factor like `log n` (set cover) or, for some catalog problems like maximum clique, **no meaningful approximation at all**.

### Chapter Notes and Exercises (9.11, not separately reproduced here but referenced below)
Skiena credits **Cook [Coo71]** with founding NP-completeness and **Karp [Kar72]** with the landmark paper reducing satisfiability to 20+ important problems in famously tight "three-line" reductions. **Garey & Johnson's *Computers and Intractability*** remains the field's standard reference catalog (300+ NP-complete problems) and the source of the chapter's own unidirected-subgraph war story (originally proven in [Mah76]). Two catalog problems remain in genuine limbo — neither a known polynomial algorithm nor a known NP-completeness proof: **graph isomorphism** and **integer factorization** — and the shortness of that limbo list is itself cited as a tribute to how thoroughly NP-completeness theory has mapped the hard-problem landscape. The exercise set (9-1 through 9-29, organized into Transformations/Satisfiability, Basic Reductions, Creative Reductions, Algorithms for Special Cases, P=NP?, and Approximation Algorithms) includes several landmark reduction targets practiced in this chapter's own practice files: set cover, Hamiltonian path, longest path, dominating set, knapsack (from integer partition), and bounds for max-SAT, DFS-leaf vertex cover, max-cut, and bin-packing's first-fit heuristic.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Reduction | Translation between problem instances that preserves answers; `A(G) = B(Y)` for every instance |
| Reduction direction for algorithms | Reduce your problem *to* a known-easy problem → inherit its algorithm |
| Reduction direction for hardness | Reduce a known-*hard* problem *into* your problem → inherit its hardness |
| Decision problem | Answer restricted to true/false; easiest type to reduce between |
| Closest Pair → Sorting | Sort, then check adjacent gaps; `O(n log n)` |
| LIS → Edit Distance | `LIS(S) = |S| - EditDistance(S, Sort(S))/2` with substitutions forbidden |
| LCM → GCD (Euclid) | `lcm(x,y) = xy/gcd(x,y)`; avoids needing integer factorization |
| Convex Hull → Sorting | Map `x → (x,x²)`; hull order = sorted order; both need `Ω(n log n)` |
| Vertex Cover ↔ Independent Set | `S` is a cover iff `V-S` is independent; reduces both ways with `k' = |V|-k` |
| Independent Set ↔ Clique | Complement the graph (swap edges/non-edges) |
| Hamiltonian Cycle → TSP | Weight real edges 1, non-edges 2; HC exists iff TSP tour costs exactly `n` |
| Satisfiability (SAT) | Boolean clauses; the accepted, foundational hard problem |
| 3-SAT | SAT restricted to exactly 3 literals/clause; still hard; 2-SAT is NOT (solvable via DFS) |
| Vertex Cover ← 3-SAT | Variable gadgets (edge per var) + clause gadgets (triangle per clause) + cross-edges |
| Cook's theorem | Every problem in NP reduces to SAT — SAT is "the mother of all NP-complete problems" |
| P | Problems with a known polynomial-time algorithm |
| NP | Problems whose proposed solutions verify in polynomial time (P ⊆ NP) |
| P vs. NP | Open $1,000,000 question: are P and NP the same class? Believed not, unproven |
| NP-hard vs. NP-complete | NP-hard = at least as hard as all of NP; NP-complete = NP-hard AND in NP |
| 4 go-to hardness sources | 3-SAT (default), integer partition (big numbers), vertex cover (selection), Hamiltonian path (ordering) |
| Approximating Vertex Cover | Arbitrary-edge greedy; picked edges form a matching → ≤ 2× optimal |
| Euclidean TSP approximation | DFS traversal of MST + shortcutting (needs triangle inequality) → ≤ 2× optimal |
| Max Acyclic Subgraph approximation | Random vertex permutation; larger left/right edge group → ≥ ½ optimal |
| Set Cover (greedy) approximation | `Θ(log n)` factor — worse than constant, but not arbitrarily bad; tight bound |

## Explain it simply (the Feynman test)
Imagine proving someone is tough in a schoolyard with no judges and no belts — just fights. Adam beats Bill, Bill beats Chuck. None of that tells you who's *actually* tough, until someone says "Chuck is secretly Chuck Norris." Now the whole chain means something, because it's anchored to a fighter everyone already agrees is unbeatable. **Reductions are exactly this chaining mechanism for computer problems**, and **satisfiability is Chuck Norris** — the one problem the entire field agrees, through decades of failed attempts by brilliant people, is genuinely hard. Every other "this is NP-complete" claim in this chapter (and the whole book's catalog) is really just saying "I can beat up satisfiability using this translation, so I'm at least as tough."

The sneaky direction-of-reduction rule is the single easiest thing to get backwards: you must show that solving *your new, mystery problem* would let you solve the *already-known-hard* problem — not the other way around. If you get it backwards, all you've shown is "if I already had a slow solution to the hard problem, I could solve my new one slowly too" — which proves nothing, because everyone already knew the hard problem was slow.

**P vs. NP**, stripped of jargon, is just: *is checking someone's homework always easier than doing the homework yourself?* For Sudoku, crosswords, and the problems in this chapter, checking a finished answer seems way faster than finding one from scratch — but nobody has ever *proven* this gap is real, only observed it holding for thousands of attempted algorithms across 50+ years. That gap between "strongly believed" and "proven" is worth a literal $1,000,000 prize, still unclaimed as of this writing.

**Approximation algorithms** are the chapter's answer to "now what?" once you accept a problem is hard. The 2-approximation vertex-cover trick is almost embarrassingly simple — grab both ends of any uncovered edge, repeat — and yet it comes with an ironclad promise: *never worse than double the true best answer, on any input, ever.* That's a very different kind of confidence than a heuristic that "usually works well," and this chapter's banking-vs-stocks analogy captures exactly why you might still want both: the approximation algorithm is your guaranteed floor, a cleverer heuristic might beat it in practice, and running both and keeping the better one costs almost nothing extra.

## First-principles breakdown

**Claim 1: a reduction's direction completely determines whether it proves something is hard, or proves something is easy.**
1. *Plain statement*: translating problem X into problem Y, so that solving Y solves X, tells you something only about Y's hardness *relative to* X — and which one you've learned something about depends entirely on which one you already understood going in.
2. *Fundamentals it depends on*: a reduction only establishes `cost(X) ≤ cost(translate) + cost(Y)` — an inequality, not an equality. Whether that inequality is useful as a hardness proof or an algorithm depends on which side already has a known answer (known-fast → you get a fast algorithm for the other side; known-impossible-to-speed-up → you get an impossibility proof for the other side).
3. *Empirical vs. asserted*: the chapter demonstrates this isn't a subtle theoretical nuance but the single most common practical mistake — Section 9.5 explicitly calls out that reducing "the other way" just gives "a slow way to solve the problem of interest," and both war stories (9.7, 9.8) spend real class time double-checking direction before building anything.
4. *Rebuild*: before building any reduction, identify which of your two problems already has a settled status (an algorithm, or an accepted hardness proof), then translate instances *from* the settled problem *into* the unsettled one — never the reverse, regardless of which translation feels more natural to construct.
5. *Hidden assumption / boundary*: this only works because the reduction must be *efficient* (polynomial-time) and must preserve answers exactly on *every* instance, not just typical ones — a reduction that's slow, or that only approximately preserves answers, breaks the whole argument chain (this is exactly why the book insists reductions be checked rigorously both directions, as in the vertex-cover/3-SAT proof's two-part correctness argument).

**Claim 2: NP-completeness is a statement about the *entire class* of hard problems being secretly one problem, not about any single problem being unsolvable.**
1. *Plain statement*: saying "problem Z is NP-complete" doesn't mean Z specifically can never be solved efficiently — it means Z is exactly as hard as *every other* NP-complete problem, all simultaneously, because they all reduce into each other.
2. *Fundamentals*: this rests entirely on Cook's theorem (every NP problem reduces to SAT) plus the transitivity of reductions (if A reduces to B and B reduces to C, A reduces to C) — together these two facts turn "SAT is hard" into "thousands of unrelated-looking problems are all exactly as hard as each other."
3. *This is structural, not just an analogy*: Figure 9.2's reduction tree is a literal, inspectable data structure recording which specific chains of reductions connect which problems — TSP connects to satisfiability via Hamiltonian cycle, vertex cover, and 3-SAT, not by assertion but by the explicit constructions in Sections 9.3–9.5.
4. *Rebuild*: once you've proven any single NP-complete problem polynomial-time solvable, every problem reachable from it by a reduction chain — which, via Cook's theorem, is *every* problem in NP — becomes polynomial-time solvable too; this is precisely why the discovery would be headline news rather than a narrow technical footnote.
5. *Boundary*: this equivalence is specifically about *worst-case* hardness — it says nothing about whether a particular instance, or instances with special restricted structure (e.g., planar, bounded-degree, or otherwise constrained), might still be easy; the chapter's own Section 9.4.1 shows this precisely, where 3-SAT is hard but 2-SAT — one literal fewer per clause — collapses to a linear-time DFS algorithm.

## Visual representation

```mermaid
flowchart TD
    SAT["Satisfiability<br/>(the 'Chuck Norris' root)"] -->|restrict to 3 literals/clause| TSAT["3-SAT"]
    TSAT -->|gadget: var-edge + clause-triangle| VC["Vertex Cover"]
    VC -->|S covers iff V-S independent| IS["Independent Set"]
    IS -->|complement the graph| CLQ["Clique"]
    TSAT -->|weight real/fake edges 1/2| HC["Hamiltonian Cycle"]
    HC -->|same tour, weighted graph| TSP["Traveling Salesman Problem"]
    TSAT -->|0/1 vars + clause constraints| IP["Integer Programming"]
    IS -->|tiny shared intervals per edge| GMS["Generalized Movie Scheduling"]
    VC -->|split edges + sink vertex| US["Uniconnected Subgraph"]
```

```mermaid
flowchart LR
    subgraph NPhard["NP-hard (at least as hard as all of NP)"]
        direction TB
        Chess["Chess<br/>(not in NP: verification itself is exponential)"]
    end
    subgraph NP["NP (solution verifiable in poly-time)"]
        direction TB
        subgraph NPC["NP-complete<br/>(NP-hard AND in NP)"]
            SATn["SAT, 3-SAT, Vertex Cover,<br/>Independent Set, Clique, TSP, Ham. Cycle"]
        end
        subgraph P["P (solvable in poly-time)"]
            Pn["Shortest Path, MST,<br/>ungapped Movie Scheduling, 2-SAT"]
        end
    end
    NPC -.->|believed strictly harder, unproven| Pn
```

```mermaid
flowchart TD
    A["Vertex Cover instance<br/>(arbitrary-edge greedy)"] --> B["Pick edge (u,v),<br/>add both to cover,<br/>delete all incident edges"]
    B --> C{"Edges remain?"}
    C -->|yes| B
    C -->|no| D["Return cover<br/>(size = 2 × #edges picked)"]
    D --> E["Picked edges form a MATCHING<br/>(vertex-disjoint by construction)"]
    E --> F["Any true cover needs ≥1 vertex<br/>per matched edge → optimal ≥ #picked"]
    F --> G["algorithm (2×#picked) ≤ 2 × optimal<br/>— proven, not hoped for"]
```

## Worked example — built directly in your vault
Two runnable programs under `Examples/` in this source's folder, both verified to run and self-check via `python3 -I`:

- **`Examples/ch9_reduction_demo.py`** — builds one small 8-vertex, 10-edge graph, brute-forces its true minimum vertex cover, and then demonstrates all three of Section 9.3.2–9.3.3's reductions at once on that *same* graph: the complement of the minimum vertex cover is independently verified to be (a) a valid independent set of the original graph and (b) a valid clique of the graph's complement. Verified output: minimum vertex cover `{1,2,4,6,7}` (size 5), with `V - cover = {3,5,8}` confirmed as both an independent set of the original graph and a clique of the complement graph, plus an embedded assertion cross-checking this against a from-scratch brute-force maximum independent set. All checks passed on the run used to write this note.
- **`Examples/ch9_vertex_cover_approx.py`** — implements Section 9.10.1's arbitrary-edge `VertexCover` approximation and runs it against brute-force optimal vertex cover across 6 small random graphs (6–9 vertices, varying density, fixed seeds for reproducibility). Verified output showed approximation/optimal ratios of `1.33, 1.33, 1.33, 1.50, 1.50, 2.00` across the trials — confirming the book's `≤ 2×` guarantee held in every single case, with one trial (`n=9`, sparse) landing exactly at the theoretical worst case of `2.00`. Embedded assertions (shortcut: six fixed small random graphs, not a randomized fuzz sweep across many seeds/sizes — upgrade by looping over many more seeds if you want stronger confidence) check that both the approximate and optimal covers are genuinely valid covers, that optimal never exceeds the approximation, and that the approximation never exceeds `2×` optimal on any trial.

## Real-world implementation guide
Recognizing NP-hardness (or dodging it) is a transferable engineering skill, not just a theory exercise:
1. **Before optimizing hard, check if your problem is secretly a catalog problem.** If your scheduling/routing/selection problem smells like vertex cover, set cover, Hamiltonian path, or SAT, search Garey & Johnson (or this book's own Part II catalog) before writing a from-scratch solver — someone has probably already classified it.
2. **If it's NP-complete, don't chase an exact polynomial algorithm.** Pick one of: restrict your input (fewer constraints, bounded-degree, planar, etc. — as 2-SAT shows, small restrictions can flip hardness entirely); accept an approximation algorithm with a provable bound; or accept a heuristic with no guarantee but good average performance, ideally running both and keeping the better result.
3. **When you need to prove something IS hard** (e.g., to justify to a team or stakeholder why an exact solver is infeasible), follow Skiena's recipe: pick the most-restricted version of a known-hard source problem that still captures the hardness (3-SAT, vertex cover, Hamiltonian path, or integer partition depending on whether your bottleneck is selection, ordering, or magnitude), translate the *input* only (never assume you know the answer), and verify the translation both directions.
4. **When building an approximation algorithm, prove the bound, don't just eyeball it.** The vertex-cover proof's "the picked edges form a matching" observation is the kind of structural fact that turns a plausible-looking heuristic into a provably-bounded algorithm — look for an analogous structural invariant in your own problem before shipping an unguaranteed heuristic as if it had one.
5. **Watch for wording changes that flip tractability.** "Shortest path" vs. "longest path," "visit every edge" vs. "visit every vertex," "3 literals" vs. "2 literals" — the book's own examples show how a single word can move a problem from P to NP-complete; sanity-check your own problem statement against its closest "evil twin."

Checklist for this week:
- [ ] Run `Examples/ch9_reduction_demo.py` and `Examples/ch9_vertex_cover_approx.py`, and confirm your own trace of the vertex-cover 2-approximation matches the "matching" argument for why it can never exceed 2× optimal.
- [ ] Take one "this seems impossible to optimize exactly" problem from your own work and check whether it (or something close) already has a name in the NP-complete catalog — note which of the 4 go-to source problems (3-SAT, vertex cover, Hamiltonian path, integer partition) it most resembles.
- [ ] Pick one greedy or heuristic algorithm you currently trust without a guarantee, and ask whether a structural argument (like "the selected items form a matching") could upgrade it into a provably-bounded approximation algorithm.

## What the source doesn't tell you — community perspective
- **P vs. NP remains fully unresolved as of this writing (late 2026).** The Clay Mathematics Institute's own millennium-problem page continues to list it as unsolved and the prize unclaimed, alongside the Hodge conjecture and Yang–Mills existence/mass gap as the only three of the original seven Millennium Prize Problems still open — Poincaré was resolved by Perelman, and several others have seen recent (contested) claimed progress, but P vs. NP has not. ([Clay Mathematics Institute, P vs NP](https://www.claymath.org/millennium/p-vs-np/); [Wikipedia, P versus NP problem](https://en.wikipedia.org/wiki/P_versus_NP_problem))
- **Formal verification of NP-completeness reductions is an active, current research thread**, not settled textbook territory — a late-2025 arXiv paper describes a SAT-based system for automatically specifying and *checking* the correctness of proposed reductions between NP-complete problems (exactly the kind of gadget constructions this chapter walks through by hand for vertex cover and 3-SAT), suggesting the "art" Skiena describes in Section 9.6 is being partially systematized. ([A SAT-based Approach for Specification, Analysis, and Justification of Reductions between NP-complete Problems, arXiv 2511.18639](https://arxiv.org/html/2511.18639))
- **Skiena's own course materials show the chapter's structure is stable across 25+ years of teaching it** — the original 1997/2007 audio-lecture topic list and the newer Stony Brook video lectures both dedicate consecutive sessions to "Introduction to NP-Completeness," "Satisfiability," "Reductions," and "The NP-Completeness Challenge" (his in-class live-reduction exercise, the basis of Sections 9.7–9.8), confirming this chapter's war stories are a long-running, repeated classroom ritual rather than one-off anecdotes. ([Skiena's Algorithms lecture video index, Stony Brook](https://www3.cs.stonybrook.edu/~skiena/373/videos/); [Skiena's Audio Lectures, 1997/2007 topic list](https://www3.cs.stonybrook.edu/~algorith/video-lectures/))
- **Reductions between NP-complete problems remain a live and sometimes-contested proof genre outside the classical catalog**, with 2025 arXiv work extending hardness proofs to new domains (e.g., puzzle games) using closely related "gadget" techniques to this chapter's vertex-cover-from-3-SAT construction — the same craft Skiena describes informally in Section 9.6 is still how new NP-completeness results get published today. ([ASP-Completeness Proofs of Puzzles Using the T-Metacell Framework, arXiv 2508.11570](https://arxiv.org/html/2508.11570v1))

## Deeper commentary — how this applies to your setup specifically
The single highest-leverage habit from this chapter is checking *early* whether a problem you're about to solve exactly is secretly NP-complete, because the earlier you know, the cheaper the pivot — to a restricted version, an approximation algorithm, or a heuristic-plus-approximation combo. The direction-of-reduction discipline (translate the *known-hard* thing into your thing, never the reverse) is a small, mechanical rule that's worth internalizing as a reflex, precisely because both war stories show even an expert momentarily losing track of it mid-construction. And the approximation-algorithm mindset — "what structural invariant in my problem lets me *prove* a bound, rather than just hope a heuristic behaves" — generalizes well beyond algorithms: anywhere you're accepting an imperfect-but-bounded answer because the perfect one is infeasible, ask whether you can point to a specific structural reason the gap is bounded, the way the vertex-cover proof points to "the selected edges form a matching."

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before building an exact solver for a selection/ordering/matching problem, check whether it matches a known NP-complete catalog entry (vertex cover, set cover, Hamiltonian path, SAT-family) — the wording often gives it away.
- [ ] When constructing or reading any reduction, explicitly state which direction it runs and why — "I am translating an instance of [known problem] into an instance of [target problem]" — before trusting the conclusion.
- [ ] If your problem is NP-complete, default to asking "can I prove an approximation bound?" before reaching for an unguaranteed heuristic; look for a structural invariant (like "the selected set forms a matching") that forces the bound.
- [ ] Keep Skiena's 4 go-to hardness sources (3-SAT, integer partition, vertex cover, Hamiltonian path) as an actual mental checklist when you need to prove something hard yourself, matched to whether your hardness is about satisfying constraints, large numbers, selection, or ordering.
- [ ] Treat a single-word change in a problem statement (edge vs. vertex, shortest vs. longest, 2 vs. 3 literals) as a real signal to re-check tractability, not a cosmetic detail.
- [ ] When evaluating an approximation algorithm (yours or a library's), ask for its proven worst-case ratio, not just its usual-case performance — a constant-factor guarantee (vertex cover, Euclidean TSP) is a meaningfully different promise than a `log n` one (set cover).

## Questions / things to decide for your own vault
- Do you want a running "reduction tree" index note across this book's catalog chapters (16–21), extending Figure 9.2 as you encounter more NP-complete problems later in the book, so the full hardness map lives in one place rather than fragmented per-chapter?
- Given that this chapter's practice files necessarily ask you to *construct* small reductions yourself (Exercises 9-2, 9-7 through 9-20 in the source book), do you want a dedicated "reduction gadgets" reference note collecting the gadget patterns (edge-gadget, triangle-gadget, chain-gadget, sink-gadget) used across this chapter's proofs, for reuse when you hit later catalog problems?

## Practice
- Exercises: [[Chapter 9 - Exercises]] · Answers: [[Chapter 9 - Exercises - Answers]]
- Quiz: [[Chapter 9 - Quiz]] · Answers: [[Chapter 9 - Quiz - Answers]]
- First-principles assignments: [[Chapter 9 - First-Principles Assignments]] · Answers: [[Chapter 9 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithm-design-manual/ch9` — see [[The Algorithm Design Manual - Flashcards]]

## Video
- [Skiena's Algorithm Design / Analysis of Algorithms lecture videos (Stony Brook CSE 373, 2016 & 2020)](https://www3.cs.stonybrook.edu/~skiena/373/videos/) — Topics 23 ("Introduction to NP-Completeness"), 24 ("Satisfiability"), and 26 ("The NP-Completeness Challenge," the direct basis for this chapter's Sections 9.7–9.8 war stories) each have both a 2016 in-class recording and a 2020 Zoom recording, taught by the book's own author.
- [Skiena's older audio/video lectures (1997 & 2007 offerings)](https://www3.cs.stonybrook.edu/~algorith/video-lectures/) — Topics 20–26 cover "Introduction to NP-completeness" through "Approximation Algorithms" and "Heuristic Methods" in the original course sequence.

## Sources (external, beyond the original material)
- [Clay Mathematics Institute — P vs NP](https://www.claymath.org/millennium/p-vs-np/) — the official Millennium Prize Problem page; confirms the $1,000,000 prize and unsolved status referenced in Section 9.9.
- [Wikipedia — P versus NP problem](https://en.wikipedia.org/wiki/P_versus_NP_problem) — background and current status as of this writing.
- [A SAT-based Approach for Specification, Analysis, and Justification of Reductions between NP-complete Problems (arXiv 2511.18639)](https://arxiv.org/html/2511.18639) — recent work on mechanically verifying the kind of hand-built reductions this chapter teaches.
- [ASP-Completeness Proofs of Puzzles Using the T-Metacell Framework (arXiv 2508.11570)](https://arxiv.org/html/2508.11570v1) — a 2025 example of the same gadget-based reduction craft applied to new (puzzle) domains.
- [Skiena's Algorithms lecture video index, Stony Brook University](https://www3.cs.stonybrook.edu/~skiena/373/videos/)
- [Skiena's older Audio/Video Lectures (1997 & 2007)](https://www3.cs.stonybrook.edu/~algorith/video-lectures/)

## Footnotes
The book's own "Chapter Notes" (p. 349–350) cite real external sources directly relevant to this chapter's content:
- Cook, "The complexity of theorem-proving procedures," 1971 [Coo71] — the founding paper of NP-completeness theory, including Cook's theorem (Section 9.9.3).
- Karp, "Reducibility among combinatorial problems," 1972 [Kar72] — the landmark paper providing reductions from satisfiability to 20+ major problems in famously tight, economical form.
- Garey & Johnson, *Computers and Intractability*, 1979 [GJ79] — the standard reference catalog of 300+ NP-complete problems, including an accessible proof of Cook's theorem; source of the War Stories' "pick a random problem" exercises (Sections 9.6–9.8).
- Mahadev & someone (uncredited first initial in source), cited as [Mah76] — the original hardness proof for the Uniconnected Subgraph problem used in Section 9.8's war story.
- Clay Mathematics Institute, http://www.claymath.org/ — administers the $1,000,000 Millennium Prize for resolving P vs. NP (Section 9.9.2).

## Claude's pick — what I'd flag as most important
- **The direction-of-reduction rule** is the single most operationally important fact in the chapter — get it backwards and your "proof" shows nothing, and both war stories spend real time re-confirming it live under pressure, which is a strong signal of how easy it is to get wrong even with experience.
- **The vertex-cover 2-approximation's "the picked edges form a matching" argument** is the chapter's best template for how to actually *prove* an approximation bound rather than just trust a heuristic — the pattern (find a structural lower-bound witness, like a matching, that the optimal solution must respect) generalizes far beyond this one problem.
- **Section 9.6's four go-to source problems (3-SAT, integer partition, vertex cover, Hamiltonian path), each matched to a specific flavor of hardness (constraints, magnitude, selection, ordering)** is the single most reusable piece of practical advice in the chapter for anyone who ever needs to construct their own hardness proof, rather than just read someone else's.

## Related
- Previous: [[Chapter 8 - Dynamic Programming]]
- Next: Chapter 10, "How to Design Algorithms" (built by a parallel agent)
- MOC: [[The Algorithm Design Manual - MOC]] (not yet built)
