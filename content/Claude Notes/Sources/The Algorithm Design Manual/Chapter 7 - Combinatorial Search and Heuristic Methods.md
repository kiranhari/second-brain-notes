---
title: "Chapter 7 — Combinatorial Search and Heuristic Methods"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 7
tags: [book-notes, algorithms, algorithm-design-manual]
status: done
---

# Chapter 7 — Combinatorial Search and Heuristic Methods

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 7, "Combinatorial Search and Heuristic Methods," pp. 230–271 (Part I, "Practical Algorithm Design"). Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> When brute-force enumeration is too slow and no polynomial algorithm exists, you have exactly two honest options — **backtracking** (a pruned, depth-first walk over every configuration, still exact, feasible for maybe 15–50 items) or **heuristic search** (random sampling / local search / simulated annealing, which trades the correctness guarantee for the ability to tackle problems of any size) — and the chapter's real lesson, driven home across four war stories, is that *pruning strategy* and *cooling-schedule tuning* matter far more to real running time than which of these two families you pick.

## Why this matters
Chapters 1–6 built correct, efficient, polynomial-time algorithms for problems with enough structure (sorting, scheduling, graph traversal, shortest paths, MSTs). This chapter is where Skiena admits that structure runs out: many real problems (TSP, Sudoku, VLSI placement, chessboard covering) have no known polynomial algorithm, and you must choose between exhaustive-but-exact search and fast-but-approximate heuristics. The backtracking template here (`is_a_solution`, `construct_candidates`, `process_solution`, `make_move`/`unmake_move`) is the one piece of machinery that reappears, unchanged, every time you need to enumerate permutations, subsets, paths, or constraint-satisfaction assignments (Sudoku, N-Queens) for the rest of your career — and simulated annealing is, in Skiena's own stated opinion, the single heuristic search method most worth actually knowing. The chapter's four war stories (chessboard covering, two "not-radio"/DNA-array annealing stories, and a parallel-computing cautionary tale) are deliberately chosen to show these techniques solving real, previously-unsolved problems — not toy exercises.

## Direct quotes from the source
> [!quote] On the scale of what's searchable
> "One million permutations means all arrangements of roughly 10 or 11 objects, but not more. One million subsets means all combinations of roughly 20 items, but not more. Solving significantly larger problems requires carefully pruning the search space to ensure we look at only the elements that really matter."

> [!quote] On what backtracking guarantees
> "Backtracking ensures correctness by enumerating all possibilities. It ensures efficiency by never visiting a state more than once."

> [!quote] On pruning's actual value
> "Take-Home Lesson: Combinatorial searches, when augmented with tree pruning techniques, can be used to find the optimal solution of small optimization problems. How small depends upon the specific problem, but typical size limits are somewhere between 15 ≤ n ≤ 50 items."

> [!quote] On why look-ahead pruning crushed the Sudoku search
> "Successful pruning requires looking ahead to see when a solution is doomed to go nowhere, and backing off as soon as possible." — and, on the measured effect: arbitrary-square/local-count search "never finished" the hardest instance, while most-constrained-square/look-ahead solved it in 10,374 steps.

> [!quote] On simulated annealing's real mechanism
> "Take-Home Lesson: Forget about this molten metal business. Simulated annealing is effective because it spends much more of its time working on good elements of the solution space than on bad ones, and because it avoids getting trapped repeatedly in the same local optima."

> [!quote] On genetic algorithms — Skiena's unusually blunt verdict
> "Take-Home Lesson: I have never encountered any problem where genetic algorithms seemed to me the right way to attack it. Further, I have never seen any computational results reported using genetic algorithms that have favorably impressed me. Stick to simulated annealing for your heuristic search voodoo needs."

> [!quote] On parallelism's seduction and its traps
> "Speedup means nothing ... a carefully designed sequential algorithm can often beat an easily-parallelized code running on a typical parallel machine." and "I recommend considering parallel processing only after attempts at solving a problem sequentially prove too slow."

## The chapter in full (so you never need to go back to the source)

### 1. Why combinatorial search exists at all
Modern CPUs can search millions of configurations per second, but combinatorial spaces dwarf this instantly: **1 million permutations ≈ 10–11 objects**; **1 million subsets ≈ 20 items**. Beyond that, brute enumeration is hopeless — you must prune the search space to only the elements that matter, or abandon exactness for heuristics. This chapter teaches **backtracking** (systematic, prunable, exact enumeration) first, then **heuristic search methods** (random sampling, local search, simulated annealing) for when even pruned backtracking can't finish in time.

### 2. 7.1 Backtracking — the general engine
Backtracking enumerates every configuration of a search space exactly once, modeled as a vector `a = (a1, ..., an)` where each `ai` is drawn from a finite ordered candidate set `Si`. This vector might represent a permutation, a subset (`ai` = true/false), a sequence of game moves, or a path in a graph. The configurations form a **tree of partial solutions** — an edge from `x` to `y` exists if `y` was created by extending `x` — and constructing solutions is exactly a **depth-first traversal of this implicit tree**:
```
Backtrack-DFS(A, k)
    if A = (a1,...,ak) is a solution, report it.
    else
        k = k + 1
        compute Sk
        while Sk != empty do
            ak = an element in Sk
            Sk = Sk - ak
            Backtrack-DFS(A, k)
```
DFS beats BFS here because its space is proportional to the *height* of the tree (the current path from root to current node), while BFS's frontier queue is proportional to the tree's *width*, which "grows exponentially in its height" for interesting problems.

The real, reusable C implementation:
```c
bool finished = FALSE; /* found all solutions yet? */
backtrack(int a[], int k, data input)
{
    int c[MAXCANDIDATES]; /* candidates for next position */
    int ncandidates;      /* next position candidate count */
    int i;                /* counter */
    if (is_a_solution(a,k,input))
        process_solution(a,k,input);
    else {
        k = k+1;
        construct_candidates(a,k,input,c,&ncandidates);
        for (i=0; i<ncandidates; i++) {
            a[k] = c[i];
            make_move(a,k,input);
            backtrack(a,k,input);
            unmake_move(a,k,input);
            if (finished) return; /* terminate early */
        }
    }
}
```
Five application-specific hooks make this generic engine solve *any* backtracking problem: `is_a_solution` (is the first `k` elements a complete solution?), `construct_candidates` (what are the legal next values for position `k`, given `a[1..k-1]`?), `process_solution` (print/count/record a complete solution), and `make_move`/`unmake_move` (incrementally update an auxiliary data structure as a move is tried/undone — these are null stubs until Sudoku, Section 7.3). Because a *fresh* candidates array `c` is allocated on each recursive call, sibling branches never interfere with each other — correctness falls straight out of the recursion's call-stack discipline.

**7.1.1 Constructing All Subsets.** There are `2^n` subsets of an `n`-element set (each new element doubles the possibilities: 2 subsets at n=1, 4 at n=2, 8 at n=3). Represent a subset as a length-`n` boolean vector where `a[i]` = true iff item `i` is included; `Sk = (true, false)` for every position, and `a` is a solution exactly when `k == n`:
```c
is_a_solution(int a[], int k, int n){ return (k == n); }
construct_candidates(int a[], int k, int n, int c[], int *ncandidates)
{
    c[0] = TRUE; c[1] = FALSE;
    *ncandidates = 2;
}
process_solution(int a[], int k)
{
    int i;
    printf("{");
    for (i=1; i<=k; i++) if (a[i] == TRUE) printf(" %d",i);
    printf(" }\n");
}
```
Because TRUE is always tried before FALSE, the all-trues subset is generated first and the empty set last: for `{1,2,3}` the exact generation order is **{123}, {12}, {13}, {1}, {23}, {2}, {3}, {}**. (Fuller treatment: Section 14.5.)

**7.1.2 Constructing All Permutations.** Counting first: `n` choices for position 1, `n-1` remaining for position 2 (no repeats allowed), ..., giving `n! = ∏ i` total permutations. Represent a partial permutation as a vector of distinct values; `Sk = {1,...,n} - a` (whatever hasn't appeared yet):
```c
construct_candidates(int a[], int k, int n, int c[], int *ncandidates)
{
    int i;
    bool in_perm[NMAX];
    for (i=1; i<NMAX; i++) in_perm[i] = FALSE;
    for (i=0; i<k; i++) in_perm[ a[i] ] = TRUE;
    *ncandidates = 0;
    for (i=1; i<=n; i++)
        if (in_perm[i] == FALSE) { c[*ncandidates] = i; *ncandidates = *ncandidates + 1; }
}
```
The book notes a real-world refinement: a bit-vector of "who's in the partial solution" gives O(1) legality checks instead of an O(k) linear scan. Because candidates are tried in increasing numeric order, permutations of `{1,2,3}` come out in **lexicographic order**: 123, 132, 213, 231, 312, 321. (Fuller treatment: Section 14.4.)

**7.1.3 Constructing All Paths in a Graph.** Harder than subsets/permutations because there's no closed-form count of solutions — it depends on graph structure. `S1 = {s}` (the path must start at `s`); for later positions, `Sk+1` = neighbors of the current last vertex that haven't already been used in the partial path:
```c
construct_candidates(int a[], int k, int n, int c[], int *ncandidates)
{
    int i; bool in_sol[NMAX]; edgenode *p; int last;
    for (i=1; i<NMAX; i++) in_sol[i] = FALSE;
    for (i=1; i<k; i++) in_sol[ a[i] ] = TRUE;
    if (k==1) { c[0] = 1; *ncandidates = 1; }
    else {
        *ncandidates = 0;
        last = a[k-1];
        p = g.edges[last];
        while (p != NULL) {
            if (!in_sol[ p->y ]) { c[*ncandidates] = p->y; *ncandidates = *ncandidates + 1; }
            p = p->next;
        }
    }
}
is_a_solution(int a[], int k, int t){ return (a[k] == t); }
```
A path is reported whenever `a[k] == t` (the target vertex). Figure 7.1 shows the resulting search tree for enumerating all simple s-t paths through an example graph.

### 3. 7.2 Search Pruning
Enumerate-then-filter wastes effort: for TSP, enumerating all `n!` permutations and checking each against graph `G` means that once you discover edge `(v1,v2)` doesn't exist in `G`, the next `(n-2)!` permutations starting with that illegal edge are pure waste. **Pruning** cuts off a branch the instant a partial solution is provably unextendable to any full solution. Two techniques:
- **Cost-bound pruning**: if a partial tour's edge-sum already exceeds the best complete tour found so far (`CA > Ct`), stop — any completion only adds more cost.
- **Symmetry pruning**: TSP tours are cycles, so a tour starting at `v2` is just a rotation of one starting at `v1`. Fixing the first tour vertex at `v1` saves a factor of `n` in search time (only `(n-1)!` distinct tours, not `n!`) "without missing any interesting solutions."

> [!quote] On the net effect of good pruning
> "Combinatorial searches, when augmented with tree pruning techniques, can be used to find the optimal solution of small optimization problems... typical size limits are somewhere between 15 ≤ n ≤ 50 items."

### 4. 7.3 Sudoku — backtracking with real make_move/unmake_move
Sudoku (9×9 grid, digits 1–9, every row/column/3×3-sector exactly once) is the chapter's first fully worked backtracking application that actually uses `make_move`/`unmake_move`. State space = the sequence of open squares to fill; candidates for square `(i,j)` are the digits 1–9 not already used in row `i`, column `j`, or `(i,j)`'s 3×3 sector.

Board data structures:
```c
#define DIMENSION 9
#define NCELLS DIMENSION*DIMENSION
typedef struct { int x, y; } point;
typedef struct {
    int m[DIMENSION+1][DIMENSION+1]; /* matrix of board contents */
    int freecount;                   /* how many open squares remain? */
    point move[NCELLS+1];            /* how did we fill the squares? */
} boardtype;
```
`construct_candidates` picks the next square (`next_square`) and enumerates its legal digits (`possible_values`); `make_move`/`unmake_move` call `fill_square`/`free_square` to actually mutate the board and its `freecount`; `is_a_solution` just checks `freecount == 0`; `process_solution` prints the board and sets the global `finished` flag (safe because official Sudoku puzzles have a unique solution — the empty grid alone has 6,670,903,752,021,072,936,960 possible fillings).

Two independent axes of pruning strategy, tested on three real puzzles (Table 7.1):
- **Next-square choice**: *Arbitrary* (first open square found) vs. **Most Constrained** (the open square with the *fewest* remaining candidates — forced moves get made immediately, and fixing any value tightens constraints on everything else).
- **Candidate generation**: *Local count* (just the row/column/sector rule) vs. **Look-ahead** (also check whether this move leaves some *other* open square with zero candidates — i.e., detect a doomed partial solution immediately instead of discovering it several moves later).

| Pruning Condition | Easy | Medium | Hard |
|---|---|---|---|
| arbitrary + local count | 1,904,832 | 863,305 | never finished |
| arbitrary + look ahead | 127 | 142 | 12,507,212 |
| most constrained + local count | 48 | 84 | 1,243,838 |
| most constrained + look ahead | 48 | 65 | **10,374** |

Look-ahead pruning is the single biggest win (turns "never finished" into a completed search); most-constrained square selection is nearly as important, since it's "tantamount to reducing the outdegree of each node in the tree." In wall-clock terms: solving Figure 7.2's 17-clue "Hard" puzzle took **48:44** with arbitrary-square selection vs. **seconds** with most-constrained — "a factor of over 1,200."

### 5. 7.4 War Story: Covering Chessboards
A 1849 open problem (Kling): can the eight main chess pieces (king, queen, 2 rooks, 2 knights, 2 opposite-colored bishops) be placed so all 64 squares are simultaneously threatened? Configurations covering 63 squares were long known (Figure 7.3); 64 remained open. Naive position count: `64!/(64-8)! ≈ 1.78×10^14` — far too large. Removing symmetry cut the queen's distinct positions to 10 (Figure 7.4), leaving `≈2.66×10^12` positions — still too large.

The key pruning insight: order piece placement by **mobility** (queen 27 squares, rook 14, bishop 13, king/knight 8 — place highest-mobility pieces first) and prune whenever *(squares still unthreatened) > (sum of maximum coverage of remaining unplaced pieces)* — e.g., if 10 squares remain unthreatened and only the king (max 8) is left to place, no placement can possibly work, so skip testing every king position entirely. This eliminated over 95% of the search space; the program reached ~1,000 positions/second, but `10^12/10^3 = 10^9` seconds ≈ 1,000 days — still infeasible.

The breakthrough: place **more than eight** pieces at once and distinguish **strong attacks** (real chess threats, respecting blocking pieces) from **weak attacks** (threats ignoring blocking). All 64 squares *can* be weakly covered with 8 pieces (Figure 7.5); since any strong-attack set is a subset of a weak-attack set, a two-pass algorithm — pass 1 lists boards where every square is weakly attacked (fast, no blocking math), pass 2 filters that list by actual blocking — prunes a vast number of positions in one stroke. This ran to completion on a 1988 IBM PC-RT in under a day. **Result**: no 8-piece configuration covers all 64 squares with bishops on opposite colors, but **7 pieces suffice** if a queen and knight are allowed to occupy the same square (Figure 7.6) — resolving the century-old question.

> [!quote] On the moral of this war story
> "Take-Home Lesson: Clever pruning can make short work of surprisingly hard combinatorial search problems. Proper pruning will have a greater impact on search time than any other factor."

### 6. 7.5 Heuristic Search Methods
When even pruned backtracking can't finish (large n, NP-complete problems), heuristics trade the correctness guarantee for the ability to find *good* (not provably best) solutions on any size instance. Every method here shares two components: a **solution-space representation** (for TSP: all `(n-1)!` circular permutations, stored as an array `S` of `n-1` vertices) and a **cost function** (for TSP: sum of tour edge weights). Skiena uses **TSP on the 48 continental US state capitals** (optimal tour cost 33,523.7) as the running benchmark across all three methods below.

**7.5.1 Random Sampling (Monte Carlo).** Repeatedly generate a *uniformly random* element of the solution space, keep the best found, stop when tired of waiting:
```c
random_sampling(tsp_instance *t, int nsamples, tsp_solution *bestsol)
{
    tsp_solution s; double best_cost, cost_now; int i;
    initialize_solution(t->n,&s);
    best_cost = solution_cost(&s,t); copy_solution(&s,bestsol);
    for (i=1; i<=nsamples; i++) {
        random_solution(&s);
        cost_now = solution_cost(&s,t);
        if (cost_now < best_cost) { best_cost = cost_now; copy_solution(&s,bestsol); }
    }
}
```
Generating *uniform* random structures is itself subtle — the "Stop and Think: Picking the Pair" box shows the naive `i = random(1,n-1); j = random(i+1,n)` scheme for unordered pairs is **biased** (pair `(1,2)` is `(n-1)×` more likely than pair `(n-1,n)`), fixed by generating ordered pairs `(i,j)` uniformly, swapping to force `i<j`, and rejecting ties (`i==j`) and retrying.

Random sampling does well when (a) acceptable solutions are a *high proportion* of the space ("finding hay in a haystack" — e.g., finding a large prime, since ~1/ln(n) integers near n are prime), or (b) the solution space has **no coherence** (no sense of "getting warmer" — e.g., finding a friend whose SSN ends in 00). TSP has *neither* property: on the 48-capitals instance, 1.5 million random samples found a best tour of only 101,712.8 — **>3× optimal**.

**7.5.2 Local Search (hill climbing).** Think of the solution space as a graph: an edge `(x,y)` whenever `y` is a "neighbor" of `x` under some small transition (e.g., for TSP, swapping two tour positions `Si`/`Sj`, which changes up to 8 edges — Figure 7.8). Start anywhere, repeatedly move to any neighbor with lower cost, stop when stuck (a local optimum — "King of the Hill," not necessarily "King of the Mountain"):
```c
hill_climbing(tsp_instance *t, tsp_solution *s)
{
    double cost, delta; int i,j; bool stuck; double transition();
    initialize_solution(t->n,s); random_solution(s); cost = solution_cost(s,t);
    do {
        stuck = TRUE;
        for (i=1; i<t->n; i++)
            for (j=i+1; j<=t->n; j++) {
                delta = transition(s,t,i,j);
                if (delta < 0) { stuck = FALSE; cost = cost + delta; }
                else transition(s,t,j,i); /* undo */
            }
    } while (!stuck);
}
```
Hill climbing works best when the solution space is **convex** (exactly one hill — e.g., binary search, or the simplex algorithm for linear programming is literally hill climbing with a correctness guarantee), or when **incremental** cost evaluation is much cheaper than full re-evaluation (TSP: Θ(n) for a full tour, O(1) for a swap's delta). On the 48-capitals instance, 1.5 million swap evaluations found a tour of 40,121.2 — only **19.6% over optimal**, much better than random sampling but still mediocre ("you would not be happy learning you're paying 19.6% more taxes than you should").

**7.5.3 Simulated Annealing.** The key idea: occasionally *accept a worse move* to escape local optima — "that poor fellow trapped on the top floor of a ski lodge would do better to break the glass and jump out the window if he really wanted to reach the top of the mountain." Physical inspiration: a cooling material's particle-energy transition probability `P(ei,ej,T) = e^((ei-ej)/(kB·T))` — small energy jumps likelier than big ones, and jumps likelier the hotter the system. Pseudocode:
```
Simulated-Annealing()
    Create initial solution S
    Initialize temperature t
    repeat
        for i = 1 to iteration-length do
            Generate a random transition from S to Si
            If (C(S) >= C(Si)) then S = Si
            else if (e^((C(S)-C(Si))/(k·t)) > random[0,1)) then S = Si
        Reduce temperature t
    until (no change in C(S))
    Return S
```
The **cooling schedule** is the new, critical component: initial temperature (typically `t1 = 1`), temperature decrement (typically geometric, `tk = α·tk-1` with `0.8 ≤ α ≤ 0.99`), iterations per temperature (typically 100–1,000), acceptance criterion (accept any improving move; accept a worsening move iff `e^(-(C(si)-C(si+1))/(k·ti)) ≥ r` for random `r ∈ [0,1)`), and a stop criterion (no change over the last cooling cycle or so). Tuning this is admittedly "somewhat of a trial-and-error process of mucking with constants."

Real C implementation (note the "restore temperature if progress was made" trick at the end of each cooling step — if `current_value - start_value < 0`, the system is still improving, so *undo* the last cooling step and keep exploring at the current temperature longer):
```c
anneal(tsp_instance *t, tsp_solution *s)
{
    int i1, i2, i, j; double temperature, current_value, start_value, delta, merit, flip, exponent;
    temperature = INITIAL_TEMPERATURE;
    initialize_solution(t->n,s); current_value = solution_cost(s,t);
    for (i=1; i<=COOLING_STEPS; i++) {
        temperature *= COOLING_FRACTION; start_value = current_value;
        for (j=1; j<=STEPS_PER_TEMP; j++) {
            i1 = random_int(1,t->n); i2 = random_int(1,t->n); flip = random_float(0,1);
            delta = transition(s,t,i1,i2);
            exponent = (-delta/current_value)/(K*temperature);
            merit = pow(E,exponent);
            if (delta < 0) current_value = current_value+delta;              /* ACCEPT-WIN */
            else { if (merit > flip) current_value = current_value+delta;    /* ACCEPT-LOSS */
                   else transition(s,t,i1,i2); }                              /* REJECT (undo) */
        }
        if ((current_value-start_value) < 0.0) temperature = temperature/COOLING_FRACTION;
    }
}
```
Results on 48-capitals TSP, same 1,500,000 total iterations as the other two methods: **36,617.4 (9.2% over optimal)** — far better than hill climbing's 19.6%. Letting it run 5,000,000 iterations: **34,254.9 (2.2% over optimal)**; no further gains past 10,000,000 iterations. Skiena: "In expert hands, the best problem-specific heuristics for TSP can slightly outperform simulated annealing. But the simulated annealing solution works admirably. It is my heuristic method of choice."

**7.5.4 Applications of Simulated Annealing** (modeling patterns, not full algorithms):
- **Maximum Cut** (NP-complete, Section 16.6): partition graph vertices into `V1`/`V2` maximizing cross-partition edge weight. Solution space: all `2^(n-1)` partitions (fix `v1` on the left to save a factor of 2), as a bit vector. Transition: flip one vertex's bit. Cost delta computable in time proportional to that vertex's degree.
- **Independent Set** (Section 16.2): subset `S` with no internal edge. Naive cost function (`0` if `S` has an edge, else `|S|`) is too strict — it keeps the search confined to a narrow region. Better: `C(S) = |S| - λ·mS/T` (`mS` = edges inside `S`, `T` = temperature) — allows temporarily "illegal" (non-independent) sets early, with the penalty growing as the system cools, driving edges out faster as `T→0`.
- **Circuit Board Placement**: position rectangular modules to minimize board area/aspect-ratio and total/longest wire length, with no-overlap constraints — "representative of the kind of messy, multicriterion optimization problems for which simulated annealing is ideally suited." Cost function combines `λarea·area(S)` with pairwise wire-length and overlap-penalty terms; `λoverlap` is made an inverse function of temperature so overlaps are tolerated early (gross placement) and eliminated late (fine adjustment).

> [!quote] On the takeaway from these three applications
> "Take-Home Lesson: Simulated annealing is a simple but effective technique for efficiently obtaining good but not optimal solutions to combinatorial search problems."

### 7. 7.6 War Story: Only it is Not a Radio
A secretive company's "not-radio" product is assembled from `n` part types, each with a pile of instances graded by a "defect" measure; a working unit needs one part per type with **total defect ≤ 50** (Figure 7.11). Skiena's first instinct — model as **graph matching** (vertices = parts, edges = pairs within tolerance, find max matching) — only works if a not-radio has exactly 2 parts. The room laughed: "Everyone knows not-radios have more than two parts." For 3+ parts this becomes **matching on hypergraphs**, NP-complete, and even building all candidate hyperedges takes exponential time.

Reframed as **bin packing** (NP-complete, Section 17.9): each not-radio = a bin with capacity `k` (max total defect); each part = an item; but it's constrained bin packing, since each bin needs exactly one part of each of the `m` types. Solved via simulated annealing: state = assignment of parts to bins (random initial assignment); transitions = swapping same-type parts between two random bins (keeps both bins "complete" not-radios throughout the search); cost function = 1 point per fully working assembly, plus a **small, exponentially-decaying bonus** for how close an unfinished assembly is to the threshold `k` (so partial progress toward fixing a broken assembly is visible and rewarded, not just binary pass/fail). On the real factory instance (`m=8` part types, the scarcest type having only 8 candidates — an absolute ceiling of 8 possible assemblies), the search climbed 1→2→3→4 quickly, 5-6 with a hiccup, 7 "triumphantly," but never reached 8 before Skiena lost interest watching — yet this still **beat the factory's own best manual result of 6**.

### 8. 7.7 War Story: Annealing Arrays
Follow-on to the Section 3.9 DNA sequencing-by-hybridization (SBH) war story: a Southern Array Maker device builds a 64×64 grid of DNA oligonucleotide strings by appending characters along rows (prefixes) and columns (suffixes) (Figure 7.12 shows a 4×4 example covering all 16 purine 4-mers). Given `n` target strings to fabricate in an `m×m` array, find the **smallest** set of prefix/suffix row-column commands that realizes every string — proven NP-complete, but still had to be solved.

Modeling with student Ricky Bradley: each string splits into a prefix+suffix pair in multiple ways (e.g. "ACC" = `''`+`ACC`, `A`+`CC`, `AC`+`C`, or `ACC`+`''`); the goal is the smallest set of prefixes/suffixes that together realize every string. State space = all subsets of prefixes/suffixes; transitions = insert/delete/swap a prefix or suffix.

The iterative refinement process is the war story's real lesson — four rounds of cost-function tweaking, each one surfacing a new pathology:
1. **First cost function**: `max(rows, columns) + (uncovered strings)`. Result: shrank fast, then stalled — "the program doesn't seem to recognize when it is making progress," since the function only rewards shrinking the *larger* dimension.
2. **Added a term for the other dimension** — arrays became lopsided "skinny rectangles" instead of squares, since now only the smaller dimension was being optimized.
3. **Added a "roughly square" bonus term** — right shape, right direction, but still slow, because random prefix/suffix picks mostly didn't affect many strings.
4. **Skewed random selection toward "useful" prefixes/suffixes, retuned the cooling schedule** — converged faster, though still occasionally got stuck.

Final move set: `swap`, `add` (random), `delete` (random), `useful add` (highest-usefulness prefix/suffix), `useful delete` (lowest-usefulness), `string add` (cover a specific uncovered string). Final cost function:
```
cost = 2×max + min + (max−min)²/4 + 4×(strtotal − strin)
```
(`max`/`min` = larger/smaller chip dimension, `strtotal` = total strings, `strin` = strings currently realized). Result on a real 5,716-string HIV-virus 7-mer array (Figure 7.13): shrank from an initial 192×192 to a final **130×132** in ~15 minutes / 5,750 iterations — but, as Skiena admits, "since simulated annealing is only a heuristic, we really don't know how close to optimal our solution is." The explicit moral: **expect tuning the cost function and cooling schedule to take longer than writing the program in the first place** — "this is dirty work, but sometimes you have to do it."

### 9. 7.8 Other Heuristic Search Methods
Brief, deliberately skeptical survey of genetic algorithms, neural networks, and ant colony optimization — "the intuition behind these methods is highly appealing, but skeptics decry them as voodoo optimization techniques." Skiena covers **genetic algorithms** only (as the most popular) specifically to warn against them: maintaining a population of candidate solutions, "reproducing" via crossover weighted by fitness, with unfit members dying off. His stated objections: (1) mapping real applications onto bit-string mutation/crossover operators is usually unnatural, adding a layer of indirection between you and your actual problem; (2) crossover/mutation ignore problem-specific structure, so most transitions are bad, and convergence is slow — "the analogy with evolution... can be quite appropriate" (i.e., glacially slow).

### 10. 7.9 Parallel Algorithms
Parallelism looks like an easy escape from hard problems, but has three real pitfalls:
- **Small upper bound on the win**: `k` processors can speed up at most `k×` — often less than what a genuinely better *sequential* algorithm would buy you, and profiling/tuning tools are more mature for sequential code.
- **"Speedup means nothing"**: linear speedup on `k` processors over the *same* algorithm's 1-processor version is a misleading metric, because the 1-processor baseline is usually a "crummy sequential algorithm" to begin with. Canonical example: brute-force minimax game-tree search parallelizes trivially (one subtree per processor) but wastes huge effort re-examining the same positions on different processors; switching to sequential **alpha-beta pruning** can save 99.99% of the work outright, dwarfing any parallel speedup — and alpha-beta itself parallelizes poorly.
- **Debugging difficulty**: nondeterministic inter-processor communication makes bugs hard to reproduce — even Deep Blue (which beat Kasparov) lost games to parallelism-related bugs over the years.

Recommendation: parallelize only *after* a good sequential algorithm proves too slow, and prefer large-grain, no-communication-until-the-end parallelism (partition the input, combine results at the end) for debuggability.

### 11. 7.10 War Story: Going Nowhere Fast
Follow-on to the Section 2.8 Waring's-conjecture-for-pyramidal-numbers program (already fast enough to finish sequentially in a few weeks). A supercomputing colleague insisted on parallelizing it on a 32-node Intel iPSC/860 hypercube by splitting the integer range `1..1,000,000,000` into 16 equal-sized intervals, one per processor — "watch, it will be easy." Reality: a stream of infrastructure failures (a dead processor, an accidental reboot, a 13-hour machine-usage policy) before the run even completed, and then — fatally — he hadn't accounted for the fact that **testing larger integers takes longer**, so equal-sized integer *ranges* are wildly unequal in *work*. Processors finished one by one, slower and slower, with the architecture forbidding him from releasing any processor until the single slowest one (handling the largest numbers) finally finished — holding half the machine and its angry users hostage. **Lesson**: parallelize with carefully *load-balanced* partitions (e.g., via back-of-the-envelope cost estimates, or the partition algorithm of Section 8.5), not naively equal-sized input chunks.

### 12. Chapter notes and exercises (7.11)
Chapter Notes point to: Skiena's own *Programming Challenges* [SR03] for the backtracking template's origin and the classic eight-queens problem; Kirkpatrick, Gelatt & Vecchi's original simulated-annealing paper [KGV83] (which applied it to VLSI module placement); Aarts & Lenstra [AL97] for broader heuristic-search coverage including **tabu search** (an SA variant that avoids recently-visited states via extra bookkeeping); [DT04] for ant colony optimization; [MF00] for a more favorable take on genetic algorithms; [RHS89] for the full chessboard-covering paper; [BS97] for the DNA-array annealing paper; and [DY94] for the pyramidal-numbers parallel-computing paper. The exercise set spans backtracking implementation (derangements, multiset permutations, graph isomorphism, anagram-finding, the turnpike reconstruction problem), combinatorial-optimization problems suited to search-or-anneal treatment (bandwidth minimization, MAX-SAT, max clique, vertex/edge coloring, feedback vertex set, set cover), and classic interview problems (string permutations, k-subsets, telephone-keypad word generation, the "2^n room-occupancy sequence" puzzle).

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Scale of brute force | 1M permutations ≈ n≤10-11; 1M subsets ≈ n≤20 |
| Backtracking | Exact, pruned DFS over a tree of partial solutions; 5 hooks: is_a_solution, construct_candidates, process_solution, make_move, unmake_move |
| Why DFS not BFS | DFS space ∝ tree height; BFS space ∝ tree width (exponential) |
| All subsets | `2^n`, boolean vector, Sk=(true,false) |
| All permutations | `n!`, vector of unused values, Sk={1..n}-a, lexicographic order |
| All s-t paths | No closed form; Sk = unvisited neighbors of last vertex |
| Pruning (7.2) | Cost-bound pruning (CA > Ct, stop) + symmetry pruning (fix TSP start vertex, save factor of n) |
| Backtracking feasible size | Roughly 15 ≤ n ≤ 50 with good pruning |
| Sudoku pruning | Most-constrained-square + look-ahead cuts "never finished" down to 10,374 steps |
| Chessboard covering | Weak-attack pruning (ignore blocking) lets 7 pieces cover all 64 squares (queen+knight superimposed) |
| TSP solution space | `(n-1)!` circular permutations |
| Random sampling | Good for high-density or incoherent spaces; bad for TSP (>3x optimal on 48 capitals) |
| Hill climbing / local search | Good when space is convex; TSP result ~19.6% over optimal |
| Simulated annealing | Accepts worse moves w.p. `e^(-delta/(k·T))`; TSP result ~9.2% (1.5M iters) to 2.2% (5M iters) over optimal |
| Cooling schedule params | Initial T≈1, geometric decay α∈[0.8,0.99], 100-1,000 iterations/temperature |
| Max Cut via SA | Bit-vector partition, flip one vertex, delta ∝ vertex degree |
| Independent Set via SA | C(S) = \|S\| − λ·mS/T allows temporary violations early, tightens as T→0 |
| Genetic algorithms | Skiena's explicit recommendation: avoid; unnatural modeling + slow convergence |
| Parallel algorithms | Bounded win, "speedup means nothing," hard to debug; parallelize only after sequential optimization fails |
| Load balancing | Equal-sized input partitions ≠ equal work (pyramidal-numbers war story) |

## Explain it simply (the Feynman test)
Imagine a maze with a million forking paths. **Backtracking** is walking it with a piece of chalk: mark your trail, walk forward, and the instant you see a dead end, erase your last mark and try the next fork instead — you never retrace a path twice, and you're guaranteed to find every working route to the exit if one exists. The catch: if the maze is big enough, "guaranteed to find every route" still takes longer than the universe has left. **Pruning** is the fast way out of that trap: before walking down a corridor, glance ahead and ask "even in the best case, can this possibly lead anywhere good?" — and if the answer is clearly no (the chess queen can't possibly cover 10 more squares when she can only ever cover 27), don't walk it at all. The chessboard war story shows this taken to its extreme: instead of checking one corridor at a time, check a bundle of corridors at once ("weak attacks") and throw out the whole bundle in one glance if it's doomed.

**Simulated annealing** is what you do when even smart pruning isn't enough. Picture rolling a ball down a bumpy hillside looking for the very lowest point. A ball that only ever rolls downhill (hill climbing) gets stuck in the first dip it finds — maybe not the deepest one. Simulated annealing is that same ball, but you're allowed to occasionally *shake the table* so it bounces uphill a little, with big violent shakes at the start (high temperature — explore widely) tapering to tiny shakes at the end (low temperature — just settle into whatever dip you're near). Shake too little and you get stuck in a shallow dip; shake forever and the ball never settles anywhere. Finding the right shaking schedule is "cooling schedule tuning," and the chapter's own DNA-array war story shows this is genuinely fiddly, trial-and-error work — not magic.

## First-principles breakdown

**Claim 1: pruning changes what's practically computable more than which search family (backtracking vs. heuristic) you choose.**
1. *Plain statement*: a smarter rule for skipping obviously-doomed branches can turn an infeasible exhaustive search into a fast one, without changing the fact that it's still exhaustive and exact.
2. *Fundamentals*: backtracking's cost is the size of the search tree it actually visits, not the size of the full solution space — pruning removes whole subtrees in one check, and the earlier (shallower) the prune, the more descendant nodes are skipped for free.
3. *Empirical evidence*: Sudoku Table 7.1 shows "most constrained + look ahead" solving the Hard puzzle in 10,374 steps versus "arbitrary + local count" never finishing at all — same backtracking algorithm, same problem, radically different pruning strategy, four-plus orders of magnitude difference. The chessboard war story shows an even starker jump: symmetry + mobility-ordering pruning cut 95% of the space but still implied ~1,000 days of runtime; switching to weak-attack bulk-pruning (checking many piece-placements' worth of consequences in one pass) is what actually made the search finish in under a day.
4. *Rebuild*: before reaching for a heuristic because exact search seems too slow, first ask whether you've exploited every available pruning signal (cost bounds, symmetry, look-ahead on auxiliary constraints, bulk/relaxed feasibility checks) — the "same" exhaustive algorithm with good pruning can be a different complexity class in practice than with none.
5. *Boundary*: pruning only helps when you can *cheaply* prove a partial solution is doomed (a cost bound you're already tracking, a symmetry you've identified, a look-ahead check reusing data you already touch). If proving infeasibility is itself as expensive as just trying the branch, pruning buys nothing — which is exactly why the chessboard story had to invent the *weak*-attack relaxation (cheap to check) rather than always computing the *strong*-attack (expensive, blocking-aware) feasibility test.

**Claim 2: simulated annealing's power comes specifically from temporarily accepting worse solutions, not from randomness in general.**
1. *Plain statement*: random sampling also uses randomness, and performs far worse than annealing on the same TSP instance (3x optimal vs. 9.2%–2.2% over optimal) — so "randomness" alone isn't the active ingredient.
2. *Fundamentals*: random sampling explores the *entire* solution space with no memory of where it's been or how good nearby solutions are — it never exploits the fact that TSP's solution space is *coherent* (similar tours tend to have similar cost). Hill climbing *does* exploit coherence (always move to a better neighbor) but gets permanently trapped the first time every neighbor is worse — it has no mechanism to ever leave a local optimum once found.
3. *What annealing adds*: a controlled, temperature-gated *escape valve* — it behaves like hill climbing most of the time (accept improving moves) but occasionally accepts a worsening move, with the probability of accepting a bad move shrinking as temperature drops. This is precisely the missing capability between the other two methods: coherence-exploitation (like hill climbing) plus an engineered ability to leave local optima (unlike hill climbing).
4. *Rebuild*: if you're designing a heuristic for a new problem and local search gets stuck in mediocre optima, the fix implied by this chapter isn't "add more randomness" (that's just regressing toward random sampling) — it's "add a *principled, decaying* tolerance for worse moves," which is exactly simulated annealing's cooling schedule.
5. *Boundary*: this only pays off if the solution space has genuine local-optimum structure worth escaping (coherent but non-convex) — on a provably convex space (where hill climbing already finds the global optimum, as in linear programming's simplex method), annealing's extra machinery and tuning cost buy nothing; and even where it does help, the degree of improvement is entirely cooling-schedule-dependent, which is why the chapter's own war story needed four rounds of hand-tuning the cost function alone.

## Visual representation

```mermaid
flowchart TD
    A["Combinatorial search problem<br/>(too big for naive n! / 2^n enumeration)"] --> B["Backtracking<br/>(exact, pruned DFS)"]
    A --> C["Heuristic search<br/>(approximate, any size)"]
    B --> B1["Good pruning:<br/>cost bound + symmetry + look-ahead"]
    B1 --> B2["Feasible for roughly<br/>15 <= n <= 50 items"]
    C --> C1["Random sampling<br/>(7.5.1)"]
    C --> C2["Local search / hill climbing<br/>(7.5.2)"]
    C --> C3["Simulated annealing<br/>(7.5.3)"]
    C1 -->|"48-capitals TSP"| R1["~101,713 (>3x optimal)"]
    C2 -->|"48-capitals TSP"| R2["~40,121 (19.6% over)"]
    C3 -->|"48-capitals TSP, 1.5M iters"| R3["~36,617 (9.2% over)"]
    C3 -->|"5M iters"| R4["~34,255 (2.2% over)"]
```

```mermaid
flowchart TD
    S0["Backtrack({1,2,3}, k=0)<br/>subset-construction"] --> S1a["a1=true"]
    S0 --> S1b["a1=false"]
    S1a --> S2a["a1=T,a2=T"]
    S1a --> S2b["a1=T,a2=F"]
    S1b --> S2c["a1=F,a2=T"]
    S1b --> S2d["a1=F,a2=F"]
    S2a --> L1["{1,2,3}"]
    S2a --> L2["{1,2}"]
    S2b --> L3["{1,3}"]
    S2b --> L4["{1}"]
    S2c --> L5["{2,3}"]
    S2c --> L6["{2}"]
    S2d --> L7["{3}"]
    S2d --> L8["{}"]
```

```mermaid
flowchart LR
    T1["High temperature<br/>(early annealing)"] -->|"accept almost any move,<br/>wide random exploration"| T2["Medium temperature"]
    T2 -->|"accept improving moves +<br/>occasional worse ones"| T3["Low temperature<br/>(late annealing)"]
    T3 -->|"behave like hill climbing,<br/>settle into local optimum"| T4["Final solution"]
    style T1 fill:#f66
    style T2 fill:#fc6
    style T3 fill:#9cf
    style T4 fill:#6c6
```

## Worked example — built directly in your vault
Two real, runnable programs reproducing this chapter's core techniques live under `Examples/` in this source's folder:

- `Examples/backtracking_subsets_permutations.py` — a direct Python port of the book's generic `backtrack()`/`is_a_solution`/`construct_candidates`/`process_solution` engine (Section 7.1), instantiated for all-subsets and all-permutations, plus a pruned subset-sum search demonstrating Section 7.2's cost-bound pruning. Run with `python3 -I backtracking_subsets_permutations.py`. **Verified output**: subsets of `{1,2,3}` generate in the exact book-claimed order `{123} {12} {13} {1} {23} {2} {3} {}`; permutations of `{1,2,3}` generate in lexicographic order `123 132 213 231 312 321`; a pruned subset-sum search over `[3,34,4,12,5,2]` targeting 9 finds `{3,4,2}` and `{4,5}` in 41 backtrack calls versus 127 for the full unpruned tree (67.7% fewer nodes visited) — plus an embedded self-check (shortcut: fixed small instances, not a randomized fuzz test — upgrade if you want confidence beyond these hand-picked cases) asserting exact order/count matches and that pruning strictly reduces node visits.
- `Examples/simulated_annealing_tsp.py` — a direct Python port of the book's `anneal()` (Section 7.5.3), plus `random_sampling` (7.5.1) and `hill_climbing` (7.5.2) on the same toy TSP instance (30 points on a circle, whose optimal tour — visiting them in angular order — is known exactly, giving ground truth to grade against). Run with `python3 -I simulated_annealing_tsp.py`. **Verified output**: random sampling landed 316.4% over optimal, hill climbing 121.6% over optimal, and simulated annealing found the **exact optimal tour (0.0% over)** — reproducing the book's qualitative ranking (random sampling worst, hill climbing better, annealing best) even more dramatically than the book's own 48-capitals numbers, because this instance's solution space is fully convex-after-sorting and annealing's temperature-gated exploration finds that structure. An embedded self-check (shortcut: a single geometric toy instance with a known-optimal tour, not a general TSP benchmark — upgrade to a real instance like the book's 48-capitals data if you want a tougher test) asserts all three methods report only non-negative-optimality-gap costs and that annealing lands within 5% of true optimal.

## Real-world implementation guide
1. Before reaching for a heuristic, ask whether your exact search can be pruned harder: do you have a running cost bound you can compare partial solutions against? A symmetry you can exploit to avoid generating equivalent states? A look-ahead check (even an approximate/relaxed one, like "weak attacks") that's cheap to compute but catches dead ends earlier than your main feasibility test would?
2. When you do write a backtracking search, keep the five-hook structure (`is_a_solution`, `construct_candidates`, `process_solution`, `make_move`, `unmake_move`) even for a "simple" problem — it's what lets you bolt on Sudoku-style `make_move`/`unmake_move` bookkeeping later without restructuring the whole search.
3. If you need a heuristic, default to simulated annealing over genetic algorithms, random sampling, or plain hill climbing — pick a transition mechanism that's cheap to evaluate incrementally (vertex swap for TSP, bit flip for subset problems), and expect the cost function and cooling schedule to need real tuning, not a one-shot guess.
4. When designing a cost function for simulated annealing, prefer one that gives *partial credit* for being close to feasible/optimal over a strict binary pass/fail — the Annealing Arrays war story shows a purely binary or single-dimension cost function stalls, while a cost function with multiple weighted terms (size, shape, coverage) that shift in relative importance as temperature drops converges much better.
5. Resist parallelizing a slow algorithm as your first move — check whether a better *sequential* algorithm (smarter pruning, a different heuristic) gets you further per engineering-hour, and if you do parallelize, make sure your partitioning is load-balanced by actual work, not by superficially equal input size.

Checklist for this week:
- [ ] Run `Examples/backtracking_subsets_permutations.py` and trace by hand why TRUE-before-FALSE candidate order produces the specific subset sequence shown, to build real intuition for how candidate ordering determines generation order.
- [ ] Run `Examples/simulated_annealing_tsp.py`, then try lowering `cooling_fraction` (faster cooling) or `steps_per_temp` (fewer iterations per temperature) and observe how much worse the result gets — this is the "cooling schedule tuning is real work" lesson, hands-on.
- [ ] Pick one optimization or search problem you've faced recently (scheduling, bin-packing-flavored assignment, anything with a "good enough" quality bar) and sketch what a cost function with partial credit (not just pass/fail) would look like for a simulated-annealing approach to it.

## What the source doesn't tell you — community perspective (2024–2026)
- **The backtracking template in this chapter is the direct ancestor of the "choose/explore/un-choose" pattern used across modern coding-interview prep.** A 2026 guide on recursion and backtracking for coding interviews explicitly frames subsets, permutations, N-Queens, and Sudoku as "the same recursion wearing different state and different pruning" — matching this chapter's own five-hook generic engine almost exactly, down to using a start-index for subsets and a used-array for permutations as the two core state-tracking idioms. ([Recursion and Backtracking for Coding Interviews, 2026](https://techscreen.app/articles/recursion-and-backtracking-interview-guide-2026))
- **Modern practical guides converge on bitmask constraint tracking as the natural upgrade to this chapter's Sudoku pruning.** Where the book tracks row/column/sector legality by scanning, community material from 2026 recommends O(1) row/column/box **bitmasks** for Sudoku and N-Queens — a direct descendant of the book's own suggestion (in the permutations section) to use a bit-vector for O(1) legality checks instead of a linear scan. ([Backtracking Interview Questions, 2026](https://prachub.com/resources/backtracking))
- **Practical simulated-annealing tuning guides from 2025-2026 independently rediscover this chapter's main cooling-schedule lesson** — that the cooling rate and iterations-per-temperature are the dominant levers, and that diagnostics (acceptance-rate tracking, multiple runs for reliability) matter because a single run tells you little about how close to optimal you are, exactly the uncertainty Skiena voices at the end of the Annealing Arrays war story. ("Implement Simulated Annealing in Python," 2026 — a worked, config-driven implementation walkthrough with an explicit diagnostics checklist.)
- **Skiena's own course materials for this exact chapter are freely available and match the book almost verbatim**, down to reusing the same `is_a_solution`/`construct_candidates` code and the 8-queens reduction-to-40,320-permutations framing — useful as a second, slide-formatted pass over the same material. ([Stony Brook CSE 373 Lecture 14: Backtracking](https://www3.cs.stonybrook.edu/~sael/teaching/cse373/slides/CSE373_Lec14.pdf), [Lecture 15: Heuristic Search](https://www3.cs.stonybrook.edu/~sael/teaching/cse373/slides/CSE373_Lec15.pdf))

## Deeper commentary — how this applies to your setup specifically
The single most transferable habit from this chapter is treating "can I prune this?" as a first-class design question before "do I need a heuristic?" — the chessboard war story's weak-attack relaxation is the archetype: a cheap, slightly-wrong-but-conservative feasibility check that prunes almost as effectively as the expensive, exact one. That pattern (cheap necessary-condition check before expensive sufficient-condition check) generalizes far beyond search problems — it's the same idea behind early-exit validation, bloom filters, and cheap pre-filters in any pipeline. The second habit worth carrying forward is Skiena's explicit, hard-won admission in the Annealing Arrays war story that heuristic tuning is real engineering labor, not a one-shot parameter guess — if you ever build a simulated-annealing or similar heuristic for your own work, budget for iterative cost-function refinement as the bulk of the effort, not the initial algorithm.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before writing any backtracking search, set up the five hooks explicitly (`is_a_solution`, `construct_candidates`, `process_solution`, `make_move`, `unmake_move`) even if some start as stubs — it keeps the door open for Sudoku-style incremental bookkeeping later.
- [ ] Always ask whether a cost-bound prune or a symmetry prune applies before accepting that exhaustive search is "too slow" — the chessboard war story's four-order-of-magnitude pruning wins came from this question, not from switching to heuristics.
- [ ] Default to simulated annealing (not genetic algorithms, not plain hill climbing) as your first heuristic-search attempt for a new combinatorial optimization problem, per Skiena's explicit recommendation.
- [ ] Design cost functions with partial credit / graduated penalties rather than binary pass-fail, especially for simulated annealing — the Annealing Arrays and "Not a Radio" war stories both independently converged on this fix.
- [ ] Treat heuristic-search cost-function and cooling-schedule tuning as a real, multi-iteration engineering task, not a single best-guess parameter set.
- [ ] Don't parallelize before exhausting sequential algorithmic improvements, and when you do parallelize, partition by actual estimated work, not equal input size (the pyramidal-numbers war story).

## Questions / things to decide for your own vault
- Do you want a running "war story index" note across this book, since Chapter 7 alone contributes 4 of the book's war stories (covering chessboards, two "not-radio"/DNA stories, and the parallel pyramidal-numbers story) — a single cross-chapter reference might be worth building once more chapters are done?
- The book explicitly recommends simulated annealing over genetic algorithms/neural nets/ant colony optimization "for your heuristic search voodoo needs" — do you want a standalone decision-tree note (backtracking vs. random sampling vs. hill climbing vs. simulated annealing vs. "go find a polynomial algorithm instead") to consult the next time you hit an optimization problem in your own work?

## Practice
- Exercises: [[Chapter 7 - Exercises]] · Answers: [[Chapter 7 - Exercises - Answers]]
- Quiz: [[Chapter 7 - Quiz]] · Answers: [[Chapter 7 - Quiz - Answers]]
- First-principles assignments: [[Chapter 7 - First-Principles Assignments]] · Answers: [[Chapter 7 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithm-design-manual/ch7` — see [[The Algorithm Design Manual - Flashcards]]

## Video
- [Skiena's Algorithm Design / Analysis of Algorithms lecture videos (Stony Brook CSE 373, 2016 & 2020)](https://www3.cs.stonybrook.edu/~skiena/373/videos/) — Topics "16 - Backtracking I" and the heuristic-search/combinatorial-search lectures cover this chapter directly, taught by the book's own author.
- [CSE 373 Lecture 14: Backtracking (slides, pp. 230-247)](https://www3.cs.stonybrook.edu/~sael/teaching/cse373/slides/CSE373_Lec14.pdf) and [Lecture 15: Heuristic Search (slides, pp. 247-)](https://www3.cs.stonybrook.edu/~sael/teaching/cse373/slides/CSE373_Lec15.pdf) — slide-formatted companion to this exact chapter.

## Sources (external, beyond the original material)
- [Recursion and Backtracking for Coding Interviews (2026 Guide)](https://techscreen.app/articles/recursion-and-backtracking-interview-guide-2026) — modern "choose/explore/un-choose" framing of this chapter's generic backtracking template.
- [Backtracking Interview Questions: Choose, Explore, Un-Choose](https://prachub.com/resources/backtracking) — community coverage of bitmask-based constraint tracking as the practical upgrade to this chapter's Sudoku pruning.
- [Stony Brook CSE 373 Lecture 14: Backtracking (slides)](https://www3.cs.stonybrook.edu/~sael/teaching/cse373/slides/CSE373_Lec14.pdf)
- [Stony Brook CSE 373 Lecture 15: Heuristic Search (slides)](https://www3.cs.stonybrook.edu/~sael/teaching/cse373/slides/CSE373_Lec15.pdf)
- [Skiena's Algorithm Design lecture videos (Stony Brook University)](https://www3.cs.stonybrook.edu/~skiena/373/videos/)

## Footnotes
The book's own "Chapter Notes" (p. 269-270) cite real external sources directly relevant to this chapter's content:
- Skiena & Revilla, *Programming Challenges*, Springer, 2003 [SR03] — origin of the backtracking template used here, and the book's solution to the classic eight-queens problem.
- Kirkpatrick, Gelatt & Vecchi, "Optimization by Simulated Annealing," *Science*, 1983 [KGV83] — the original simulated annealing paper, including a VLSI module-placement application.
- Aarts & Lenstra (eds.), *Local Search in Combinatorial Optimization*, Wiley, 1997 [AL97] — recommended broader treatment of heuristic search techniques, including tabu search.
- [DT04] — on ant colony optimization (full citation not resolvable from the extracted chapter-notes text).
- [MF00] — a more favorable treatment of genetic algorithms than Skiena's own view.
- [RHS89] — the full paper on the chessboard-covering combinatorial search.
- [BS97] — the paper reporting the DNA-array simulated-annealing compression work.
- Pugh [Pug86] and Coullard et al. [CGJ98] — further reading on selective assembly (the "Not a Radio" war story's underlying manufacturing technique).
- [DY94] — the paper reporting the parallel pyramidal-numbers computation (Going Nowhere Fast war story).
- [FJMO93] — on edge-swap vs. vertex-swap local-search neighborhoods for TSP, and the data structures needed to maintain tour order efficiently under edge-swap.

## Claude's pick — what I'd flag as most important
- The **five-hook backtracking template** (`is_a_solution`/`construct_candidates`/`process_solution`/`make_move`/`unmake_move`) is the single most reusable piece of machinery in this chapter — it's the same skeleton underlying every "generate all X" interview question and every constraint-satisfaction solver you'll ever write.
- **Pruning strategy matters more than algorithm family**: the Sudoku table and chessboard war story both show 3-4+ orders of magnitude difference from pruning choices alone, while backtracking vs. heuristic search is a one-time binary decision — get the pruning right before reaching for a heuristic.
- **Simulated annealing's "accept worse moves, with decaying probability" mechanism** is the chapter's deepest idea and the most broadly applicable outside algorithms too — any time you're stuck in a locally-good-but-not-great solution, ask whether a controlled, temporary tolerance for "worse" would let you escape it.

## Related
- Previous: [[Chapter 6 - Weighted Graph Algorithms]]
- Next: Chapter 8, "Dynamic Programming" (built by a parallel agent)
- MOC: [[The Algorithm Design Manual - MOC]] (not yet built)
