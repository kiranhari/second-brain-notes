---
title: "Part II Catalog — Combinatorial Problems"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 14
tags: [book-notes, algorithms, algorithm-design-manual, catalog-reference]
status: done
---

# Chapter 14 — Catalog: Combinatorial Problems

> [!info] What this note is
> This is a **Part II catalog reference note**, not a full chapter-equivalent unit. Part II of *The Algorithm Design Manual* ("The Hitchhiker's Guide to Algorithms") catalogs roughly 75 standard algorithmic problem types across Chapters 14-19. Rather than giving each of those ~75 problems the full quotes/diagrams/ELI5/quiz/flashcard treatment used for Part I chapters, this project treats each top-level catalog chapter as **one compact reference note**: a one-line definition, input/output, the book's key practical discussion points, its own cross-references, and implementation pointers — for every problem in the chapter. Use this as a "which algorithm do I need" lookup, the way Skiena intends the catalog to be used.

Combinatorial problems are the purely structural building blocks — sorting, searching, and the generation of permutations/subsets/partitions/graphs — that underlie nearly every other algorithm in the book. Skiena's organizing idea for this chapter is **rank/unrank**: define a bijection between a class of objects and the integers 0..N-1, and generation, randomization, and sequencing all fall out for free.

---

### 14.1 Sorting
**Definition:** Arrange a set of items into increasing or decreasing order.
**Input/Output:** Input — a set of n items. Output — the items in sorted order.
**Key facts / practical notes:**
- "When in doubt, sort" — sorting is the first step in solving many other problems.
- n ≤ 100: use insertion sort (simpler, faster than bubblesort). n > 100: use an O(n lg n) algorithm (heapsort/quicksort/mergesort). n > ~5,000,000: think about external-memory (disk-based) sorting.
- Stability matters when ties must preserve original order; most quadratic sorts are stable, most O(n lg n) sorts are not — safer to add position as an explicit secondary key.
- Exploit structure: partially-sorted data favors insertion sort; known key distribution favors bucket/distribution sort; long/expensive-to-compare keys favor prefix-based or radix sort; small integer key ranges favor bit-vector sorting.
- Quicksort tuning heuristics: randomize input, use median-of-three pivot, fall back to insertion sort on small subarrays (~20 elements), recurse on the smaller partition first.
- Never hand-roll a production sort — use the library's `qsort`/STL `sort`/Java `SortedMap`/`SortedSet`.
**Related problems:** [[#14.2 Searching|Searching]], [[#15.2 Topological Sorting|Topological sorting]]; Dictionaries (Ch 12).
**Implementation pointers:** GNU sort (coreutils); C `qsort`; C++ STL `sort`/`stable_sort`; Java `SortedMap`/`SortedSet`; funnelsort (cache-oblivious).

### 14.2 Searching
**Definition:** Locate a query key within a set of keys.
**Input/Output:** Input — a set of n keys S and a query key q. Output — the position of q in S (if present).
**Key facts / practical notes:**
- Two basic approaches: sequential search (best under ~20 elements, or with self-organization) and binary search (⌈lg n⌉ comparisons on sorted data — much better beyond ~100 elements).
- Nonuniform access (Zipf's law) can be exploited: move popular keys to the front (move-to-front self-organizing lists), or build an optimal binary search tree via dynamic programming when access frequencies are known in advance.
- Splay trees are self-organizing BSTs with excellent amortized guarantees when the access pattern changes over time.
- One-sided (galloping) binary search is faster than binary search when the target is known to be near a given position.
- External-memory searching needs B-trees or van Emde Boas layouts, not plain binary search, to minimize disk/page accesses.
- Interpolation search is a tempting idea but rarely worth the engineering effort or the loss of robustness.
**Related problems:** Dictionaries (Ch 12); [[#14.1 Sorting|Sorting]].
**Implementation pointers:** C `bsearch`; C++ STL `find`/`binary_search`; Java `Collections.binarySearch`.

### 14.3 Median and Selection
**Definition:** Find the key that would be smaller than exactly k of the n keys (median is the special case k = n/2).
**Input/Output:** Input — n numbers/keys and integer k. Output — the kth smallest key.
**Key facts / practical notes:**
- Practical uses: filtering outliers (trim top/bottom 10%), picking top candidates to study further, computing deciles for income-distribution-style reporting, order statistics (min, max, median).
- Sort-then-index is simplest (O(n lg n)) and gives every rank at once; the quickselect-style algorithm finds a single kth element in O(n) expected time by recursing only into the relevant partition.
- Worst-case linear-time selection algorithms exist but the expected-time (quickselect) algorithm wins in practice — just randomize the pivot.
- In streaming settings exact median finding is often infeasible; use random sampling or retained decile summaries instead.
- Computing the mode (most frequent value) needs Θ(n lg n) in the worst case — it reduces to element uniqueness, which has a matching lower bound.
**Related problems:** Priority queues (Ch 12); [[#14.1 Sorting|Sorting]].
**Implementation pointers:** C++ STL `nth_element` (linear expected-time selection).

### 14.4 Generating Permutations
**Definition:** Generate all, a random, or the next permutation of n items.
**Input/Output:** Input — integer n. Output — permutation(s) of length n.
**Key facts / practical notes:**
- n! grows explosively — exhaustive generation is impractical past n ≈ 12 (12! ≈ 479 million).
- Two paradigms: rank/unrank (flexible — supports "next", "previous", random access, membership bit-vectors — but limited to small n due to integer overflow) vs. incremental-change (swap-based, O(1) amortized per step, independent of n, but less flexible).
- Correct random-permutation generation is a two-line algorithm (Fisher-Yates style: for i=1..n-1 swap a[i] with a[Random[i,n]]) — a subtly different-looking variant (swapping with `Random[1,n]` instead of `Random[i,n]`) is NOT uniform. Always test empirically before trusting a random generator.
- Multisets (duplicate elements) have far fewer distinct permutations than n! — use backtracking in lexicographic order to avoid generating duplicates.
- Any exact TSP/bandwidth/graph-isomorphism algorithm implicitly constructs permutations along the way.
**Related problems:** Random-number generation (Ch 13); [[#14.5 Generating Subsets|Generating subsets]]; [[#14.6 Generating Partitions|Generating partitions]].
**Implementation pointers:** C++ STL `next_permutation`/`prev_permutation`; Combinatorial Object Server; Combinatorica (Mathematica).

### 14.5 Generating Subsets
**Definition:** Generate all, a random, or the next subset of {1,...,n}.
**Input/Output:** Input — integer n. Output — subset(s) of {1,...,n}.
**Key facts / practical notes:**
- 2^n subsets — exponential but much slower-growing than n! permutations; brute force over all subsets of 20 elements (~1M) is fine, 30 elements (~1 billion) starts to hurt.
- Three generation orders: lexicographic (natural but awkward to generate), Gray code (minimum-change — only one element flips between successive subsets, ideal for incremental algorithms like set cover), and binary counting (simplest — treat each subset as an n-bit integer).
- Binary-counting representation underlies ranking/unranking for all subset problems.
- To generate a truly random subset, flip a fair coin per element rather than unranking a random integer (rounding can bias certain subsets to never occur).
- k-subsets (exactly k elements) are best generated in lexicographic order directly, since there are only C(n,k) of them, far fewer than 2^n.
**Related problems:** [[#14.4 Generating Permutations|Generating permutations]], [[#14.6 Generating Partitions|Generating partitions]].
**Implementation pointers:** Kreher & Stinson C routines; Combinatorial Object Server; Combinatorica (Mathematica).

### 14.6 Generating Partitions
**Definition:** Generate all, a random, or the next integer partition or set partition of n.
**Input/Output:** Input — integer n. Output — integer partition(s) or set partition(s).
**Key facts / practical notes:**
- Two distinct meanings: **integer partitions** (multisets of positive integers summing to n, e.g. 5 = 4+1 = 3+2 = ...) vs. **set partitions** (ways to divide {1,...,n} into nonempty blocks).
- Integer partitions grow much more slowly than permutations/subsets: only 627 partitions of 20, ~190 million of 100 — fully enumerable.
- Easiest generation order for integer partitions is lexicographically decreasing, via a "subtract 1 from the smallest part >1, repack the 1's" rule.
- Set partitions are encoded via restricted growth functions, which also give a natural lexicographic order; counted by the Stirling numbers of the second kind.
- Random integer-partition generation is trickier than random permutations/subsets because the first (largest) part skews the probability distribution — needs a counting recurrence (Pn,k) to sample correctly.
- Real application example: simulating nuclear fission, where integer partitions of a nucleus's particle count model all possible ways it can fragment.
**Related problems:** [[#14.4 Generating Permutations|Generating permutations]], [[#14.5 Generating Subsets|Generating subsets]]; vertex/edge coloring and connected components (Ch 15/16) return set partitions as results.
**Implementation pointers:** Kreher & Stinson C routines (lexicographic, with rank/unrank); Combinatorica (Mathematica, also Young tableaux/compositions).

### 14.7 Generating Graphs
**Definition:** Generate all, a random, or the next graph satisfying given parameters (n vertices, m edges or edge probability p).
**Input/Output:** Input — parameters describing the desired graph class. Output — graph(s) meeting those parameters.
**Key facts / practical notes:**
- Used for test-data generation (cross-checking two programs), experimental graph theory, and network-design search.
- Key design questions: labeled vs. unlabeled graphs (labeled is much easier to generate but produces many isomorphic duplicates), directed vs. undirected.
- Three random-graph models: random edge generation (coin flip per vertex pair, parameterized by p), random edge selection (pick m distinct edges), and preferential attachment (rich-get-richer, produces realistic power-law degree distributions).
- Random graphs have very little structure; "organic" graphs drawn from real-world relationship data (web links, transit networks, the Stanford GraphBase) are often more representative of real applications.
- Labeled trees have a clean bijection to strings via Prüfer codes, making tree ranking/unranking/random-generation easy.
- A degree sequence is realizable as a simple graph iff it satisfies the Erdős–Gallai condition; a constructive recursive algorithm builds a realizing graph when one exists.
**Related problems:** [[#14.4 Generating Permutations|Generating permutations]]; graph isomorphism (Ch 16).
**Implementation pointers:** Stanford GraphBase (organic test graphs); Combinatorica (Mathematica); Nauty (nonisomorphic graph generators); Combinatorial Object Server (free/rooted trees).

### 14.8 Calendrical Calculations
**Definition:** Determine the day of the week (or convert between calendar systems) for a given date.
**Input/Output:** Input — a calendar date (month, day, year) in some system. Output — the day of the week, or the equivalent date in another calendar system.
**Key facts / practical notes:**
- Calendars are historical artifacts, not mathematical objects — the challenge is implementing idiosyncratic rules correctly, not algorithmic cleverness.
- Core technique: pick an epoch (reference date), implement a date→day-count function and its inverse — directly analogous to rank/unrank for permutations.
- The irrational length of the solar year (365d 5h 49m 12s) is the root cause of all leap-year complexity (Julian → Gregorian reform, 10 lost days in 1582).
- "Impress your friends" mental day-of-week tricks are unreliable outside a narrow century range — never use them in code.
- Don't write your own calendar code — lift it from a trusted library; the rules are "complicated and pointless" to reinvent.
**Related problems:** Arbitrary-precision arithmetic (Ch 13); [[#14.4 Generating Permutations|Generating permutations]] (same rank/unrank pattern).
**Implementation pointers:** Boost date_time (C++); `java.util.Calendar`; Dershowitz & Reingold's "Calendrical" library (Lisp/Java/Mathematica, covers 25+ calendar systems).

### 14.9 Job Scheduling
**Definition:** Given a precedence DAG over tasks, find a schedule (assignment of tasks to time/processors) that completes the job optimally.
**Input/Output:** Input — a DAG G=(V,E) where edge (u,v) means task u must precede task v. Output — a schedule minimizing total time or processor count.
**Key facts / practical notes:**
- Critical path (longest path start→finish) determines the minimum completion time — only shortening a task on every critical path can speed up the schedule; computable in O(n+m) via DP (same machinery as shortest path).
- Minimum completion time with unlimited workers = length of the critical path; computed by processing tasks in topological order and starting each on a new processor as soon as its last prerequisite finishes.
- Scheduling with a *fixed* number of workers is NP-complete in general.
- Job-shop scheduling (no precedence constraints, fixed number of machines) reduces to bin packing.
- Related catalog problems solve different scheduling flavors: topological sorting (precedence-consistent order), bipartite matching (assigning skilled workers to jobs), vertex/edge coloring (assigning conflicting jobs to distinct time slots), TSP (routing), Eulerian cycle (sweep routes).
- Practical advice: start with the simplest applicable model, solve it, then hand-patch for odd extra constraints; escalate to integer linear programming only if needed.
**Related problems:** [[#15.2 Topological Sorting|Topological sorting]], [[#15.6 Matching|Matching]]; vertex/edge coloring, bin packing (Ch 16/17).
**Implementation pointers:** JOBSHOP (Applegate & Cook, C); Tablix (open-source timetabling); LEKIN (educational job-shop scheduler); ILOG CP (commercial).

### 14.10 Satisfiability
**Definition:** Given a Boolean formula in conjunctive normal form (CNF), decide if there is a truth assignment satisfying every clause.
**Input/Output:** Input — a set of CNF clauses over Boolean variables. Output — yes/no, plus a satisfying assignment if one exists.
**Key facts / practical notes:**
- SAT is *the* original NP-complete problem (Cook's theorem) — the root from which all other NP-completeness proofs descend, and still the recommended starting point if you must prove your own problem NP-complete (via 3-SAT, vertex cover, independent set, clique, Hamiltonian cycle).
- CNF-SAT is NP-complete; DNF-SAT is trivial — even though De Morgan's laws interconvert the two forms, the conversion itself can blow up exponentially.
- k-SAT with k=1 is trivial, k=2 is solvable in linear time, k≥3 is NP-complete.
- Modern industrial SAT solvers are extremely well engineered and are often the practical choice for exactly solving an NP-complete problem rather than a bespoke exponential algorithm.
- When exact satisfaction isn't required, relax to "satisfy as many clauses as possible" and apply heuristics like simulated annealing — any random assignment already satisfies each k-SAT clause with probability 1 − (1/2)^k.
**Related problems:** Constrained optimization (Ch 13); traveling salesman problem (Ch 16).
**Implementation pointers:** MiniSAT, PicoSAT, Rsat (top SAT-competition solvers); Chaff; SATLive! (community portal).

---

## Cross-reference map

```mermaid
graph LR
  Sort["14.1 Sorting"] --> Search["14.2 Searching"]
  Sort --> Median["14.3 Median/Selection"]
  Sort --> TopoSort["15.2 Topological Sorting"]
  Perm["14.4 Gen. Permutations"] --> Subset["14.5 Gen. Subsets"]
  Subset --> Partition["14.6 Gen. Partitions"]
  Perm --> GenGraph["14.7 Gen. Graphs"]
  Perm --> Calendar["14.8 Calendrical Calc."]
  TopoSort --> Job["14.9 Job Scheduling"]
  Match["15.6 Matching"] --> Job
  SAT["14.10 Satisfiability"] -.NP-complete root.-> Job
```

## Claude's pick

For a working engineer, the three most practically useful entries here are:
1. **14.1 Sorting** — not because you'll implement one, but because its decision checklist (data size, duplicates, known distribution, disk constraints) is the template for choosing *any* algorithm, and "when in doubt, sort" quietly resolves a surprising number of other problems first.
2. **14.3 Median and Selection** — the quickselect pattern (partition, recurse into the relevant half only) reappears constantly for percentile/outlier-filtering tasks, and knowing you don't need a full sort for it saves real time on large datasets.
3. **14.5 Generating Subsets** (Gray codes specifically) — the minimum-change property is the key enabler for efficient incremental search/enumeration code (set cover, feature-subset search, bitmask DP), and it's the kind of technique easy to reinvent badly if you don't know the name.

## Related
- [[The Algorithm Design Manual - MOC]]
- [[Chapter 15 - Catalog - Graph Problems Polynomial-Time]]
