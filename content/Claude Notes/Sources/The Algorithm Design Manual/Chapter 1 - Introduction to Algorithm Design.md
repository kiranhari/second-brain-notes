---
title: "Chapter 1 — Introduction to Algorithm Design"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 1
tags: [book-notes, algorithms, algorithm-design-manual, trial-unit]
status: done
---

# Chapter 1 — Introduction to Algorithm Design

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 1, "Introduction to Algorithm Design," pp. 3–30 (Part I, "Practical Algorithm Design"). Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> An algorithm is a procedure, proven correct over *every* input instance (not just the ones that "look right"), and the only reliable way to kill a wrong-looking-right heuristic is to hunt for a small, verifiable counter-example — a discipline this chapter builds through three running examples (robot tour optimization, movie/interval scheduling, and a real lottery-ticket consulting story) before teaching induction/recursion and "modeling" as the two core tools for turning a messy real-world problem into one you already know how to solve.

## Why this matters
Every later chapter in this book assumes you've internalized this chapter's central discipline: don't trust an algorithm just because it "seems obviously right" or works on the one example you tried. This chapter is where Skiena establishes *why* correctness needs active demonstration (counter-examples), introduces induction/recursion as the formal tool for proving it, and introduces "modeling" — translating your real problem into standard combinatorial objects (permutations, subsets, graphs, trees, points, polygons, strings) — as the single most important skill for actually using the rest of the book (which is organized, in Part II, as a catalog of 75 such standard problems). Skipping this chapter means missing the mental checklist every subsequent algorithm in the book is implicitly held to.

## Direct quotes from the source
> [!quote] On what makes a problem interesting
> "To be interesting, an algorithm must solve a general, well-specified problem. An algorithmic problem is specified by describing the complete set of instances it must work on and of its output after running on one of these instances."

> [!quote] On heuristics vs. algorithms
> "There is a fundamental difference between algorithms, which always produce a correct result, and heuristics, which may usually do a good job but without providing any guarantee."

> [!quote] On "it's obvious"
> "...before we go further we demonstrate why 'it's obvious' never suffices as a proof of correctness, and is usually flat-out wrong."

> [!quote] On counter-examples
> "The best way to prove that an algorithm is incorrect is to produce an instance in which it yields an incorrect answer. Such instances are called counter-examples. No rational person will ever leap to the defense of an algorithm after a counter-example has been identified."

> [!quote] On recursion and induction being the same idea
> "The reason both seemed like magic is because recursion is mathematical induction. In both, we have general and boundary conditions, with the general condition breaking the problem into smaller and smaller pieces."

> [!quote] On modeling
> "Modeling is the art of formulating your application in terms of precisely described, well-understood problems. Proper modeling is the key to applying algorithmic design techniques to real-world problems."

> [!quote] On pseudocode's purpose
> "Pseudocode is perhaps the most mysterious of the bunch, but it is best defined as a programming language that never complains about syntax errors... A common mistake my students make is to use pseudocode to dress up an ill-defined idea so that it looks more formal. Clarity should be the goal."

## The chapter in full (so you never need to go back to the source)

### 1. What is an algorithm, and what is a problem?
An **algorithm** is "a procedure to accomplish a specific task" — "the idea behind any reasonable computer program." Crucially, an algorithm must solve a *general* problem, not one specific input. A **problem** is specified by (1) the complete set of allowed input **instances**, and (2) the required properties of the output for any instance. The **problem vs. instance** distinction is "fundamental": *sorting* is the problem ("given a sequence of n keys, output the permutation that orders them"); a specific array like `{Mike, Bob, Sally, Jill, Jan}` is one instance of it.

The chapter's worked example is **insertion sort**: start with a single element (trivially sorted), then repeatedly insert each next element into its correct position among the already-sorted ones, shifting larger elements back to make room. The book gives this in C:
```c
insertion_sort(item s[], int n)
{
    int i,j; /* counters */
    for (i=1; i<n; i++) {
        j=i;
        while ((j>0) && (s[j] < s[j-1])) {
            swap(&s[j],&s[j-1]);
            j = j-1;
        }
    }
}
```
This algorithm's generality is the point: it works identically on names or numbers, given the right comparison operator — the *procedure* is independent of what you plug in.

Three desirable properties of a good algorithm are named up front, and flagged as not always simultaneously achievable: **correctness**, **efficiency**, and **ease of implementation**. In industry, "good enough" that doesn't visibly slow the application down is often accepted over provably optimal — maximum efficiency tends to get real attention only "after serious performance or legal troubles." This chapter focuses on *correctness*; efficiency is deferred to Chapter 2.

### 2. Robot Tour Optimization — why "obviously good" heuristics can be dead wrong
**Problem**: given n points in the plane (contact points a robot arm must solder), find the shortest closed tour (cycle) visiting all of them — this is literally the **Traveling Salesman Problem (TSP)**, though the book doesn't name it that until the end of the section.

Two "obviously reasonable" heuristics are proposed and both are proven **wrong** via counter-example:

- **Nearest-neighbor heuristic**: start anywhere, always walk to the nearest unvisited point, return to start at the end.
  ```
  NearestNeighbor(P)
      Pick and visit an initial point p0 from P
      p = p0 ; i = 0
      While there are still unvisited points
          i = i+1
          Select p_i to be the closest unvisited point to p_{i-1}
          Visit p_i
      Return to p0 from p_{n-1}
  ```
  It *looks* efficient (examines each pair of points at most twice) and works on the "nice" example in Figure 1.2. But on points spaced along a line with distances `-21, -5, -1, 0, 1, 3, 11` (Figure 1.3), starting from `0` makes it hopscotch left-right-left-right across zero, when the actual optimal tour is simply "walk from the leftmost point straight to the rightmost point." Trying to patch it by always starting from the leftmost point fails too: rotate the same example 90°, and the heuristic hopscotches up-down-up-down instead — "no matter what you do to pick the first point, the nearest-neighbor rule is doomed to work incorrectly on certain point sets."

- **Closest-pair heuristic**: repeatedly connect whichever two chain endpoints are closest, as long as doing so doesn't prematurely close the cycle, until only one chain remains, then close it.
  ```
  ClosestPair(P)
      Let n be the number of points in set P.
      For i = 1 to n-1 do
          d = ∞
          For each pair of endpoints (s,t) from distinct vertex chains
              if dist(s,t) ≤ d then s_m = s, t_m = t, d = dist(s,t)
          Connect (s_m, t_m) by an edge
      Connect the two remaining endpoints by an edge
  ```
  This *does* fix the Figure 1.3 counter-example (it alternates left-right correctly). But it fails on a new instance (Figure 1.4): two rows of points, spaced `1+e` apart within each row but only `1-e` apart across the gap between rows. The closest pairs all cross the gap first, so the final tour zig-zags across the gap repeatedly instead of going around each row's boundary — producing a tour over 20% longer than optimal as `e → 0`, and the penalty can be arbitrarily worse on other instances.

Both heuristics are flagged as **wrong**, not merely "sometimes suboptimal" — this chapter's recurring point is that "you can't tell just by looking at them" which of two flawed heuristics is better, since "both heuristics can end up with very bad tours on very innocent-looking input."

A brute-force alternative *is* correct: enumerate literally all `n!` orderings and keep the best.
```
OptimalTSP(P)
    d = ∞
    For each of the n! permutations P_i of point set P
        If (cost(P_i) ≤ d) then d = cost(P_i) and P_min = P_i
    Return P_min
```
But it is catastrophically slow: `20!` ≈ 2.4 × 10¹⁸, uncountable within a day even on the fastest computer; for realistic circuit boards (n ≈ 1,000) "all of the world's computers working full time wouldn't come close to finishing the problem before the end of the universe." This is the book's first real demonstration that **correct and efficient are two separate, both-necessary goals** — and it sets up TSP as a thread that "will take us through much of this book" (with its full catalog treatment in Section 16.4).

### 3. Selecting the Right Jobs — movie scheduling, and the chapter's first genuinely correct + efficient algorithm
**Problem** (the "Movie Scheduling Problem"): given n intervals (film shoot date ranges) on a line, find the largest subset of mutually non-overlapping intervals — this is the classic **interval scheduling / weighted (here unweighted) independent set on an interval graph** problem.

Two more "obvious" greedy heuristics are proposed and both fail:

- **Earliest job first**: accept the earliest-starting job that doesn't conflict with anything already accepted, repeat.
  ```
  EarliestJobFirst(I)
      Accept the earliest starting job j from I which does not overlap
      any previously accepted job, and repeat until no more such jobs remain.
  ```
  Fails when the earliest-starting job is also extremely long (Figure 1.6(l): "War and Peace" blocks every other film, when picking several shorter films would have beaten it).

- **Shortest job first**: repeatedly accept whichever remaining job is shortest, discarding anything it conflicts with.
  ```
  ShortestJobFirst(I)
      While (I ≠ ∅) do
          Accept the shortest possible job j from I.
          Delete j, and any interval which intersects j, from I.
  ```
  Fails too (Figure 1.6(r)): grabbing the shortest job can block exactly two other jobs that together beat it — "it can readily limit us to half the optimal payoff."

An exhaustive-search algorithm is again correct but slow — it must enumerate all `2ⁿ` subsets of n intervals:
```
ExhaustiveScheduling(I)
    j = 0 ; S_max = ∅
    For each of the 2^n subsets S_i of intervals I
        If (S_i is mutually non-overlapping) and (size(S_i) > j)
            then j = size(S_i) and S_max = S_i
    Return S_max
```
`2ⁿ` is far better than `n!` (only ~1 million subsets at n=20, checkable in seconds) but still explodes badly by n=100 — "much much greater than the 20! which made our robot cry 'uncle'."

**The key insight that finally works**: look at whichever job terminates (finishes) *first* among all of them. Call it `x`. Any job that overlaps `x` must itself start before `x` finishes, so at most one job from that overlapping group can ever be chosen anyway — and `x` is the one of them that frees up the earliest "runway" for everything after it. "Clearly we can never lose by picking x." This gives a correct **and** efficient greedy algorithm — accept by earliest finish time, repeat:
```
OptimalScheduling(I)
    While (I ≠ ∅) do
        Accept the job j from I with the earliest completion date.
        Delete j, and any interval which intersects j, from I.
```
This is the chapter's first fully worked example of a provably-correct efficient algorithm, and it's the direct ancestor of the general **interval scheduling / weighted job scheduling** family covered later in the book's catalog (independent set on interval graphs, Section 16.2).

### 4. Reasoning about correctness
Having now built the "correctness matters, and isn't obvious" intuition through two problems, the chapter turns to the *tools* for reasoning about correctness.

**4a. Expressing algorithms (1.3.1)** — three notations: English (natural, imprecise), pseudocode (a "happy medium," informally a "programming language that never complains about syntax errors"), and real code (precise, harder to read). The warning that matters most here: don't use pseudocode to *dress up* a vague idea so it merely *looks* rigorous — "the heart of any algorithm is an idea. If your idea is not clearly revealed when you express an algorithm, then you are using too low-level a notation to describe it."

**4b. Problems and properties (1.3.2)** — a problem specification needs both (1) the allowed input instances and (2) the required output properties, precisely stated; a fuzzy problem can never have a provably correct algorithm. Two traps: an **ill-defined question** (e.g. "find the best route" without defining "best" — shortest distance? fastest time? fewest turns?), and a **compound goal** (e.g. "shortest path that doesn't use more than twice as many turns as necessary" — well-defined but needlessly hard to reason about). A legitimate, "honorable" technique is to deliberately **narrow the allowed instances** (e.g. restrict a graph problem to trees, or a geometry problem to one dimension) until a correct, efficient algorithm becomes possible — illustrated by noting that allowing movie "shoots" to have internal gaps (filming Sept and Nov, hiatus in Oct) breaks the earliest-finish-time algorithm entirely, and no efficient algorithm is known for that generalized version.

**4c. Demonstrating incorrectness (1.3.3)** — the central tool is the **counter-example**: a concrete instance where the algorithm provably gives a worse answer than some other identifiable answer. A good counter-example has two properties: **verifiability** (you must be able to compute what the algorithm *would* output, and show something better) and **simplicity** (strip away every unnecessary detail — the book notes its own robot-tour counter-examples boiled down to six points or fewer, and the scheduling counter-examples to three intervals). Concrete hunting techniques offered: *think small* (amateurs draw one big messy instance and stare; pros check several tiny ones), *think exhaustively* (enumerate the few genuinely distinct small cases — e.g. only 3 ways two intervals can relate: disjoint, overlapping, or nested — and build 3-interval counter-examples systematically from there), *hunt for the weakness* (ask specifically why a "greedy — always take the biggest/closest/shortest" rule might go wrong), *go for a tie* (make everything the same size, so the heuristic's tie-breaking rule — or lack of one — gets exposed), and *seek extremes* (mix huge and tiny, near and far — e.g. two tight point clusters separated by a much larger distance d forces any correct TSP tour toward roughly `2d` regardless of how many points are in each cluster, which is easy to verify).

**4d. Induction and recursion (1.3.4)** — the chapter's single most important conceptual claim: **recursion is mathematical induction**. Both have a base/boundary case and a general case that reduces the problem to smaller pieces; understanding either should let you understand the other. Insertion sort's correctness is sketched inductively: a 1-element array is trivially sorted (base case); assuming the first n-1 elements are correctly sorted after n-1 iterations, inserting the nth element into its unique correct slot (shifting larger elements back) preserves sortedness. Two classes of inductive-proof bugs are flagged: **boundary errors** (e.g. glossing over whether "the unique spot to insert x" is well-defined when the array has only one element) and the more dangerous **cavalier extension claims** — assuming the optimal solution to a slightly bigger instance must contain the optimal solution to the smaller one, when it may not (Figure 1.7 shows a single inserted interval causing large-scale changes to which intervals are in the optimal non-overlapping set — "boldly ignoring such difficulties can lead to very convincing inductive proofs of incorrect algorithms").

A full worked example, **"Stop and Think: Incremental Correctness,"** proves correctness of a deliberately unintuitive recursive increment function:
```
Increment(y)
    if y = 0 then return(1) else
    if (y mod 2) = 1 then return(2 · Increment(⌊y/2⌋))
    else return(y+1)
```
The basis case `y=0` is trivial. The naive inductive hypothesis ("assume it works for `y=n-1`") turns out to be **too weak**, because the recursive call for odd `y` lands on roughly `y/2`, not `y-1` — so the hypothesis must be *strengthened* to "works for all `y ≤ n-1`" (this costs nothing, but is necessary). With the stronger hypothesis, odd `y = 2m+1` resolves cleanly: `2·Increment(⌊(2m+1)/2⌋) = 2·Increment(m) = 2(m+1) = 2m+2 = y+1`. This is a genuinely useful, non-obvious lesson: **your first inductive hypothesis might be too weak to actually use**, and strengthening it is a legitimate, common fix — not cheating.

**4e. Summations (1.3.5)** — a short toolkit for closed-form sums, since algorithm analysis (Chapter 2) leans on these constantly. Two families to recognize:
- **Arithmetic-type progressions**: `S(n,p) = Σ i^p = Θ(n^(p+1))` for `p ≥ 1` — e.g. the familiar `Σi = n(n+1)/2`, sum of squares is cubic, sum of cubes is quartic. (For `p < -1` the sum converges to a constant even as `n → ∞`.)
- **Geometric progressions**: `G(n,a) = Σ a^i = (a^(n+1)-1)/(a-1)`. If `a < 1`, this converges to a constant no matter how large n gets — "the great 'free lunch' of algorithm analysis": e.g. `1 + 1/2 + 1/4 + 1/8 + ... ≤ 2` forever. If `a > 1`, `G(n,a) = Θ(a^(n+1))` — explosive growth.

A second worked proof, **"Stop and Think: Factorial Formulae,"** proves `Σ i·i! = (n+1)! - 1` by induction, demonstrating the recurring trick of **peeling off the largest term** of the sum to expose the inductive hypothesis buried inside it, then substituting.

### 5. Modeling the problem
**Modeling** = translating a messy real-world application into a precisely-described, well-understood abstract problem. The book argues this is often *more* valuable than designing a new algorithm from scratch, because it lets you reuse everything already known (and cataloged in Part II) about the abstract version.

**5a. Combinatorial objects (1.4.1)** — seven fundamental structures to recognize your problem as, each with a verbal tell for when it's the right fit:
| Object | Represents | Tell-tale words |
|---|---|---|
| Permutations | arrangements/orderings of items | "arrangement," "tour," "ordering," "sequence" |
| Subsets | selections from a set (order doesn't matter) | "cluster," "collection," "committee," "group," "selection" |
| Trees | hierarchical relationships | "hierarchy," "dominance," "ancestor/descendant," "taxonomy" |
| Graphs | relationships between arbitrary pairs | "network," "circuit," "web," "relationship" |
| Points | locations in geometric space | "sites," "positions," "data records," "locations" |
| Polygons | regions in geometric space | "shapes," "regions," "configurations," "boundaries" |
| Strings | sequences of characters/patterns | "text," "characters," "patterns," "labels" |

The warning attached: modeling is "inherently constraining" — some application details won't fit the target structure cleanly, and the same problem can sometimes be modeled multiple ways (some much better than others). The advice is to temporarily set aside details that don't fit, rather than immediately declaring your problem "unique and special," since that's often the only way to discover those details weren't fundamental after all.

**5b. Recursive objects (1.4.2)** — every one of the seven structures above is itself recursively decomposable, and recognizing this recursive structure (not just the static shape) is what actually lets you design algorithms over them:
- **Permutations**: delete the first element → a permutation of the rest.
- **Subsets**: every subset of `{1..n}` contains a subset of `{1..n-1}` (delete element `n` if present).
- **Trees**: delete the root → a forest of smaller trees; delete a leaf → a slightly smaller tree.
- **Graphs**: delete any vertex → a smaller graph. Partition vertices into two groups and cut all crossing edges → two smaller graphs.
- **Points**: split a point cloud with a line → two smaller point clouds.
- **Polygons**: an internal chord between two non-adjacent vertices cuts a simple polygon into two smaller polygons.
- **Strings**: delete the first character → a shorter string.

Each decomposition needs a **basis case** where it stops: the empty permutation/subset `{}`, a single vertex/point, the smallest genuine simple polygon (a triangle — polygons are "a little trickier"), and the empty string. Whether the basis case has zero or one element is "more a question of taste and convenience than any fundamental principle."

### 6. About the war stories, and the Psychic Modeling war story
Section 1.5 frames the book's recurring "war story" format: real (if dramatized for readability) first-person accounts of applying algorithm design to actual client/industry problems, meant to model the *process* of going from a raw problem to a solution, each referencing the relevant catalog entry in Part II.

**War Story: Psychic Modeling (1.6)** — a company ("Lotto Systems Group") sells software claiming to train customers' "psychic ability" to narrow a lottery's winning numbers down to a smaller candidate set `S`, and wants the smallest set of tickets guaranteed to win a prize (match at least `l` numbers) *assuming* at least `j` of the true winning numbers really are in `S`. Four parameters fully specify the instance: `n` = size of candidate set `S` (≈15), `k` = numbers per ticket (≈6), `j` = promised-correct numbers from `S` (e.g. 4), `l` = matches needed to win a prize (e.g. 3).

Skiena's **first model**: this is an instance of **Set Cover** (NP-complete, catalog Section 18.1) — treat each ticket as "covering" whichever `l`-element subsets of `S` it contains, and find the smallest set of tickets covering *all* `C(n,l)` possible winning `l`-subsets. The bookkeeping pseudocode:
```
LottoTicketSet(n,k,l)
    Initialize the C(n,l)-element bit-vector V to all false
    While there exists a false entry in V
        Select a k-subset T of {1,...,n} as the next ticket to buy
        For each of the l-subsets T_i of T, V[rank(T_i)] = true
    Report the set of tickets bought
```
An undergraduate (Fayyaz Younas) implemented brute-force search for small `n` and a randomized search (akin to simulated annealing) for larger `n`. For `n=15, k=6, j=6, l=3`, the program found an optimal 28-ticket cover. The client immediately pushed back with a 5-ticket solution that (he claimed) covered everything "twice over" — and he was right. **The model itself was wrong**: covering every possible `l`-subset of `S` was *stronger* than what's actually needed, because the extra structure from the "at least `j` of these `n` numbers are really correct" guarantee means many `l`-subsets never need independent coverage — a 2-ticket solution for the toy `n=5, j=k=3, l=2` example (tickets `{1,2,3}` and `{1,4,5}`) already suffices where 4 tickets had seemed necessary (Figure 1.11). The fix preserved the whole search-based framework; only the definition of "what a given set of tickets actually covers" needed correcting. **The explicit moral**: validate your model against a small hand-worked example *before* investing in the algorithm — "our misinterpretation would have become obvious had we worked out a small example by hand and bounced it off our sponsor before beginning work."

### 7. Chapter notes and exercises (1.7)
The book's own "Chapter Notes" point to further reading: Cormen/Leiserson/Rivest/Stein (CLRS) and Kleinberg/Tardos for alternative, more formal presentations; Gries for formal program verification; Golumbic for interval graphs (the formal structure underlying the movie scheduling problem); Bentley's *Programming Pearls* and Brooks's *The Mythical Man-Month* as other classic "war story" collections; and Younas & Skiena's own paper on the lotto ticket problem. (Full citations are under Sources below.)

The exercise set (1-1 through 1-34, plus 3 programming-contest problems) is organized by skill: *Finding Counterexamples* (e.g. show `a+b` can be less than `min(a,b)`; counter-example the three greedy knapsack variants), *Proofs of Correctness* (recursive multiplication, Horner's rule for polynomial evaluation, bubble sort), *Induction* (classic sum-of-squares/cubes identities, divisibility, tree edge-count), *Estimation* ("Fermi problems" — how many pages in your library, how many gas stations in the US), *Implementation Projects* (implement and race the two TSP heuristics; solve a real lotto-coverage instance), and *Interview Problems* (integer division without `/` or `*`; the classic "find the top-3 of 25 horses with races of 5" puzzle).

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Algorithm vs. heuristic | Algorithm always produces a correct result; heuristic usually does a good job with no guarantee |
| Problem vs. instance | A problem = all allowed inputs + required output properties; an instance is one specific input |
| Nearest-neighbor TSP heuristic | Wrong — fails on points spaced along a line (Figure 1.3), no matter the starting point |
| Closest-pair TSP heuristic | Also wrong — fails on two parallel rows of points (Figure 1.4), >20% worse than optimal |
| Brute-force TSP (`OptimalTSP`) | Correct but `O(n!)` — infeasible past ~20 points |
| Earliest-job-first scheduling | Wrong — a long early job can block everything else |
| Shortest-job-first scheduling | Wrong — can block two jobs that together beat it |
| `OptimalScheduling` | Correct **and** efficient: always accept earliest-finishing remaining job |
| Counter-example properties | Verifiability (you can compute the algorithm's answer and a better one) + simplicity |
| Counter-example hunting tactics | Think small, think exhaustively, hunt for the weakness, go for a tie, seek extremes |
| Recursion ≡ induction | Both: base/boundary case + general case reducing to smaller instances |
| Inductive hypothesis strengthening | A naive hypothesis ("works for n-1") can be too weak; strengthening to "works for all ≤ n-1" costs nothing |
| Arithmetic sum | `Σ i^p = Θ(n^(p+1))` for `p ≥ 1` |
| Geometric sum (a<1) | Converges to a constant regardless of n — the "free lunch" of analysis |
| Geometric sum (a>1) | `Θ(a^(n+1))` — explosive |
| 7 combinatorial objects | Permutations, subsets, trees, graphs, points, polygons, strings |
| Modeling | Translate your real problem into one of those 7 objects to reuse known algorithms |
| Psychic Modeling war story | Validate a model against a small hand-worked example before building the algorithm |

## Explain it simply (the Feynman test)
Imagine you're told "just do the obvious thing" to solve a puzzle, and the obvious thing works great on the one example you tried — so you ship it. This chapter is about why that's not good enough. An **algorithm** isn't a trick that works on your example; it's a recipe guaranteed to work on *every* example of that kind of puzzle, including the weird ones you didn't think to try. A **heuristic** is the "obvious thing" — often good, sometimes secretly terrible, and you can't tell which just by eyeballing it.

The robot-arm story is the clearest version of this: "always walk to the nearest unvisited spot" sounds unarguably sensible. But line up some dots on a ruler and watch the robot zig-zag back and forth across the middle, burning tons of extra travel time, when the obviously better plan was "just walk straight across." The lesson isn't "that one rule is bad" — it's that *no* simple "always pick the closest/shortest/biggest thing" rule can be trusted without checking it against a deliberately nasty, small example first.

**Counter-examples** are how you check. It's like finding a receipt that proves someone's alibi is false — you don't need to re-litigate the whole case, you just need one concrete, verifiable fact that contradicts the claim. The book's advice for hunting them boils down to: don't stare at one big messy picture — draw the smallest, weirdest, most tie-filled little example you can, because that's where cheap tricks usually break first.

**Recursion and induction being "the same idea"** is the chapter's best "aha": a recursive program solves a big case by calling itself on a smaller case, down to a base case it can answer directly. A proof by induction proves a big case is true by assuming a smaller case is true, down to a base case you can check directly. They're the identical shape wearing two different hats — one builds an answer, the other builds a proof.

**Modeling** is like being handed a weird, specific complaint ("my knee hurts when I run downhill on wet grass") and a doctor translating it into a known, well-studied category ("ah, that's patellofemoral pain syndrome") so decades of existing treatment knowledge immediately becomes usable — instead of inventing a brand-new diagnosis from scratch for your exact situation.

## First-principles breakdown

**Claim 1: a heuristic that "looks obviously right" and passes your one test case can still be unconditionally wrong.**
1. *Plain statement*: an algorithm that seems to make the locally sensible choice at every step (closest point, shortest job, earliest start) doesn't automatically make the globally best set of choices.
2. *Fundamentals it depends on*: "correctness" is defined over the *entire* space of valid instances, not over the instance you happened to check — and a greedy rule's local decision can, on some instance, foreclose a better global outcome without any warning sign visible in that one decision.
3. *Empirical vs. asserted*: this isn't a one-off gotcha — the book demonstrates it independently for two *different* greedy families (nearest-neighbor/closest-pair for TSP, earliest/shortest-job-first for scheduling), and in each family, more than one plausible-sounding greedy rule fails, showing it's a structural risk of "local-choice" algorithms in general, not a quirk of one rule.
4. *Rebuild*: if a rule only ever looks at "what's best right now" without any guarantee that today's best choice can't block a better future, there is no reason — other than luck on your test cases — that it converges to the overall-best answer; the only way to know is either a real proof (as the chapter does for `OptimalScheduling`'s earliest-finish-time rule) or a demonstrated counter-example.
5. *Hidden assumption / boundary*: the boundary is exactly where a *correctness proof exists*. `OptimalScheduling`'s earliest-finish greedy rule is also "locally-choice-based" — but it comes with an actual argument (the earliest-finishing job can never be excluded from *some* optimal solution without loss), which is the real reason it's trustworthy and nearest-neighbor isn't. Greedy per se isn't the problem; an *unproven* greedy rule is.

**Claim 2: recursion and mathematical induction are literally the same reasoning pattern.**
1. *Plain statement*: a recursive algorithm computes a big answer by computing smaller answers of the identical shape, down to a base case; an inductive proof establishes a big truth by assuming a smaller truth of the identical shape, down to a base case.
2. *Fundamentals*: both require (a) a base/boundary condition that's independently and trivially true/computable, and (b) a "shrinking" step that reduces the general case to one or more strictly smaller cases of the exact same kind of problem.
3. *This is structural, not just an analogy*: the book's own "Increment" example shows the correspondence is load-bearing, not decorative — the fix needed to make the induction proof go through (strengthening "works for n-1" to "works for all y ≤ n-1") exactly mirrors the fact that the recursive call doesn't land on a case "one smaller," it lands on a case "about half as large."
4. *Rebuild*: once you see a recursive program's call structure, you already know the shape your inductive proof needs: the base case is wherever the recursion bottoms out, and the inductive step is exactly "assume the recursive call(s) return correct results, and show the combining step then produces a correct result for the current case" — which is precisely what the insertion-sort correctness sketch and the Increment proof both do.
5. *Boundary*: the correspondence can mislead you if the recursive call doesn't reduce to "the immediately preceding case" (size `n-1`) but to something else (size `n/2`, or multiple pieces) — your inductive hypothesis has to match what the recursion actually shrinks to, or (as in Increment) the "obvious" induction attempt silently fails even though the algorithm itself is fine.

## Visual representation

```mermaid
flowchart TD
    A["Robot Tour Optimization problem<br/>(n points, shortest cycle)"] --> B["Nearest-Neighbor heuristic"]
    A --> C["Closest-Pair heuristic"]
    A --> D["OptimalTSP (brute force, n!)"]
    B -->|"counter-example:<br/>points on a line"| B2["WRONG"]
    C -->|"counter-example:<br/>two close parallel rows"| C2["WRONG"]
    D -->|"correct, but infeasible<br/>past n≈20"| D2["CORRECT but SLOW"]
```

```mermaid
flowchart TD
    S["Movie Scheduling problem<br/>(n intervals, max non-overlapping subset)"] --> E["EarliestJobFirst"]
    S --> F["ShortestJobFirst"]
    S --> G["ExhaustiveScheduling (2^n)"]
    S --> H["OptimalScheduling<br/>(accept earliest finish time)"]
    E -->|"counter-example:<br/>'War and Peace' blocks all"| E2["WRONG"]
    F -->|"counter-example:<br/>shortest blocks 2 better jobs"| F2["WRONG"]
    G -->|"correct, but slow"| G2["CORRECT but SLOW"]
    H -->|"provably optimal,<br/>and fast"| H2["CORRECT and FAST"]
```

```mermaid
flowchart LR
    R1["Recursion<br/>(program)"] -.->|"same underlying shape"| R2["Induction<br/>(proof)"]
    R1 --> B1["Base case:<br/>trivial input, direct answer"]
    R1 --> G1["General case:<br/>reduce to smaller sub-call(s),<br/>combine results"]
    R2 --> B2["Basis case:<br/>smallest instance, verified directly"]
    R2 --> G2["Inductive step:<br/>assume truth for smaller case(s),<br/>derive truth for this case"]
```

## Worked example — built directly in your vault
The two central, book-code examples from this chapter are reproduced as real, runnable programs under `Examples/` in this source's folder:
- `Examples/insertion_sort.c` — the exact `insertion_sort()` routine from page 4 (translated from the book's pseudo-C into compilable ANSI C with a small `main()` driver). Compile and run with `gcc -std=c99 -o insertion_sort insertion_sort.c && ./insertion_sort` — verified output: `Before: 5 3 1 4 2 9 0 6` → `After: 0 1 2 3 4 5 6 9`.
- `Examples/interval_scheduling.py` — all three movie-scheduling algorithms from Section 1.2 (`earliest_job_first`, `shortest_job_first`, `optimal_scheduling`), run against reconstructions of the book's own Figure 1.6(l) and 1.6(r) counter-example instances. Run with `python3 interval_scheduling.py`. Verified output shows `earliest_job_first` picking only `['War and Peace']` (1 job) on Figure 1.6(l) while `optimal_scheduling` correctly picks all 4 shorter jobs, and `shortest_job_first` picking only `['Shortest']` (1 job) on Figure 1.6(r) while `optimal_scheduling` correctly picks the 2 better jobs `['Left', 'Right']` — reproducing both of the book's counter-examples exactly, plus an embedded self-check (shortcut: fixed instances only, not a randomized fuzz test — upgrade if you want confidence beyond these two hand-picked cases) that asserts `optimal_scheduling` never returns overlapping jobs and strictly beats `earliest_job_first` on Figure 1.6(l).

## Real-world implementation guide
The chapter's real transferable skill isn't any specific algorithm — it's the *discipline* of distrusting an untested greedy rule and knowing how to model a messy problem. Concrete steps to apply this outside the book:
1. Before trusting any "always pick the X-est option" rule (closest, shortest, cheapest, biggest) in your own code or system design, ask: can I construct a small, deliberately adversarial instance (tie-heavy, extreme-mixed, or structured like the book's counter-examples) where this rule's local choice provably blocks a better global outcome?
2. If you can't immediately find a counter-example, that's *not* a proof of correctness — go look for an actual argument (as the chapter does for `OptimalScheduling`'s earliest-finish rule) before trusting it in anything that matters.
3. When facing a new, messy real-world problem, actively try to phrase it using the chapter's 7 object vocabulary (permutation / subset / tree / graph / points / polygon / string) before inventing custom machinery — the phrasing itself often reveals you're facing a well-studied problem.
4. Validate any such model against a small, fully hand-worked example *before* writing real code against it — exactly the step the Psychic Modeling team skipped and had to backtrack from.
5. When you do need a correctness argument for your own incremental/recursive logic, check explicitly whether your inductive hypothesis needs strengthening (don't just assume "works for n-1" is enough — check what size case your recursion/induction step actually reduces to).

Checklist for this week:
- [ ] Pick one greedy rule you currently trust in your own code or a tool you use daily ("pick the cheapest option," "process the oldest item first," etc.) and try to construct a small adversarial instance where it would provably lose to a different ordering.
- [ ] Run `Examples/interval_scheduling.py` and confirm your own trace of `earliest_job_first` vs. `optimal_scheduling` on Figure 1.6(l) matches the book's stated reasoning about why "War and Peace" is a bad first pick.
- [ ] Take one vague problem description you've encountered recently (at work or otherwise) and try to force it into one of the 7 combinatorial-object categories — notice what details you had to set aside to make it fit, and whether those details actually mattered.

## What the source doesn't tell you — community perspective (2024–2025)
- **The book is explicitly and intentionally light on formal proofs**, compared to the more rigorous Cormen/Leiserson/Rivest/Stein ("CLRS"). A widely-cited independent review states the book "contains few proofs, few detailed time analyses, in short little mathematical rigour; but it has a wealth of practical and heuristic advice," comparing it to *Numerical Recipes* for its informal-but-occasionally-imprecise style. ([Gareth McCaughan's review](https://www.mccaughan.org.uk/g/books/alg-design.html))
- **This tradeoff is a long-running, genuinely two-sided debate**, not a settled flaw. On Hacker News, readers who worked through both books describe CLRS's rigor as sometimes *obscuring* the simple idea behind an algorithm ("behind all the rigor of mathematics lies very simple and powerful ideas. [CLRS] did nothing to emphasize those simple ideas"), while others argue Skiena's book is better as a first pass precisely *because* it foregrounds the idea, with CLRS better for later rigor. ([Hacker News discussion, 2012](https://news.ycombinator.com/item?id=3784460); [2011 discussion](https://news.ycombinator.com/item?id=2914455))
- **The chapter's own flagship "war story" has a documented, still-live correctness subtlety.** A 2025 Computer Science Stack Exchange question asks specifically why the parameter `j` (promised-correct numbers) appears in Skiena's informal setup of the Psychic Modeling lottery problem but never operationally in the formal covering definition he gives — i.e., readers today are still working through exactly the kind of model-vs-reality gap the chapter's own moral warns about, on this exact example. ([CS Stack Exchange, Dec 2025](https://cs.stackexchange.com/questions/175933/in-skiena-s-psychic-modeling-example-why-is-included-in-the-initial-model-wh))
- **Both counter-example heuristics in Section 1.1 are real, named, still-studied TSP heuristics** (nearest-neighbor and a greedy-edge/closest-pair variant) — this chapter's point isn't that they're useless (they're common real-world TSP approximation starting points), only that neither carries a correctness *guarantee*, which the book deliberately uses to motivate correctness-first thinking before later chapters cover actual approximation guarantees.

## Deeper commentary — how this applies to your setup specifically
The highest-value habit from this chapter to actually carry forward is the counter-example reflex: whenever you reach for an "obviously sensible" rule-of-thumb (in code, in system design, or even outside software), explicitly ask what a small, adversarial instance against that rule would look like before trusting it. The modeling vocabulary (permutations/subsets/trees/graphs/points/polygons/strings) is also worth internalizing early, since the rest of this book (and its Part II catalog) is organized entirely around it — every later chapter essentially asks "which of these 7 shapes is my problem, and what's known about that shape?" The induction-strengthening lesson from the `Increment` proof is a subtler but genuinely useful debugging skill for your *own* recursive code: if an inductive correctness argument for your recursion doesn't quite close, check whether your hypothesis needs to cover more cases than "the one immediately smaller," not whether the code itself is wrong.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Treat "algorithm" as meaning "provably correct over every instance," and "heuristic" as "usually works, no guarantee" — and never conflate the two when describing your own code.
- [ ] Before trusting a greedy ("always pick the X-est") rule, actively hunt for a small, adversarial counter-example rather than relying on the fact that it worked on your test case.
- [ ] Use the counter-example hunting tactics (think small, think exhaustively, hunt for the weakness, go for a tie, seek extremes) as an actual checklist, not just as background knowledge.
- [ ] When writing or reviewing a recursive function, explicitly check what size sub-case the recursive call(s) reduce to — if it's not simply "one smaller," your inductive/mental correctness argument needs to match that (strengthen the hypothesis, as in the `Increment` proof).
- [ ] When facing a new real-world problem, try phrasing it using the 7 combinatorial objects (permutation, subset, tree, graph, points, polygon, string) before inventing custom machinery.
- [ ] Validate any new problem *model* against a small, fully hand-worked example before building or trusting an algorithm against it.

## Questions / things to decide for your own vault
- Do you want a running "counter-example hall of fame" note across this book, collecting every heuristic the book disproves (nearest-neighbor, closest-pair, earliest/shortest-job-first, and whatever comes in later chapters) as a single reference, given how central this pattern is to the book's whole pedagogy?
- The book's own catalog (Part II, 75 problems) is explicitly the payoff of this chapter's "modeling" section — do you want a standalone index note mapping real problems you encounter to these 7 object types as you go, rather than waiting until the whole book is captured?

## Practice
- Exercises: [[Chapter 1 - Exercises]] · Answers: [[Chapter 1 - Exercises - Answers]]
- Quiz: [[Chapter 1 - Quiz]] · Answers: [[Chapter 1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1 - First-Principles Assignments]] · Answers: [[Chapter 1 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithm-design-manual/ch1` — see [[The Algorithm Design Manual - Flashcards]]

## Video
- [Skiena's Algorithm Design / Analysis of Algorithms lecture videos (Stony Brook CSE 373, 2016 & 2020)](https://www3.cs.stonybrook.edu/~skiena/373/videos/) — Topic 1, "Introduction to Algorithm Design," has both a 2016 in-class recording and a 2020 Zoom recording, taught by the book's own author using the book's own slides.

## Sources (external, beyond the original material)
- [Review of "The Algorithm Design Manual" (Gareth McCaughan)](https://www.mccaughan.org.uk/g/books/alg-design.html) — independent assessment of the book's informal, proof-light style.
- ["I'll start out with the classic: Introduction to Algorithms a.k.a. CLRS" (Hacker News, 2012)](https://news.ycombinator.com/item?id=3784460) — community discussion contrasting Skiena's idea-first style with CLRS's rigor-first style.
- [Hacker News discussion comparing Skiena and CLRS (2011)](https://news.ycombinator.com/item?id=2914455)
- [In Skiena's Psychic Modeling example, why is j included in the initial model... (Computer Science Stack Exchange, Dec 2025)](https://cs.stackexchange.com/questions/175933/in-skiena-s-psychic-modeling-example-why-is-included-in-the-initial-model-wh) — a live, specific community question about this exact chapter's war story.
- [Skiena's Algorithm Design lecture videos (Stony Brook University)](https://www3.cs.stonybrook.edu/~skiena/373/videos/)

## Footnotes
The book's own "Chapter Notes" (p. 27) cite real external sources directly relevant to this chapter's content:
- Cormen, Leiserson, Rivest & Stein, *Introduction to Algorithms*, 2nd ed., MIT Press, 2001 [CLRS01] — recommended alternative presentation with more formal rigor.
- Kleinberg & Tardos, *Algorithm Design*, Addison Wesley, 2006 [KT06] — recommended alternative presentation.
- Manber, *Introduction to Algorithms*, Addison-Wesley, 1989 [Man89] — recommended alternative presentation.
- Gries, *The Science of Programming*, Springer-Verlag, 1989 [Gri89] — recommended for a fuller treatment of formal program verification.
- Golumbic, *Algorithmic Graph Theory and Perfect Graphs*, 2nd ed., North Holland, 2004 [Gol04] — full treatment of interval graphs, the formal structure underlying the movie scheduling problem.
- Bentley, *More Programming Pearls*, Addison-Wesley, 1990 [Ben90] and *Programming Pearls*, 2nd ed., Addison-Wesley, 1999 [Ben99] — the best-known collection of algorithmic "war stories," originally *Communications of the ACM* columns.
- Brooks, *The Mythical Man-Month*, 20th anniversary ed., Addison-Wesley, 1995 [Bro95] — classic software-engineering war stories.
- Younas & Skiena, "Randomized algorithms for identifying minimal lottery ticket sets," *Journal of Undergraduate Research*, 2-2:88–97, 1996 [YS96] — the book's own detailed writeup of the Psychic Modeling war story's actual solution.

## Claude's pick — what I'd flag as most important
- The **counter-example discipline** (verifiability + simplicity, plus the five hunting tactics) is the single most reusable skill in this chapter — it applies far beyond algorithms, to any time you're evaluating a rule-of-thumb against edge cases.
- **"Recursion is mathematical induction"** is the chapter's deepest idea, and the `Increment` proof's hypothesis-strengthening trick is the part most likely to actually matter the next time you write or debug a non-trivial recursive function.
- The **Psychic Modeling war story's moral** — validate your model against a small hand-worked example before building the algorithm — is cheap to apply and catches exactly the kind of mistake (as the still-live 2025 Stack Exchange question shows) that's easy to make even when you're careful.

## Related
- Previous: — (first chapter of the book)
- Next: Chapter 2, "Algorithm Analysis" (not yet built — this is the trial unit)
- MOC: [[The Algorithm Design Manual - MOC]] (not yet built — pending full-book go-ahead)
