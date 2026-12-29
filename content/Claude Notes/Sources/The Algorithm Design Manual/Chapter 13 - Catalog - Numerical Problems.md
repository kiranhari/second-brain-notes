---
title: "Part II Catalog — Numerical Problems"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 13
tags: [book-notes, algorithms, algorithm-design-manual, catalog-reference]
status: done
---

# Chapter 13 — Catalog: Numerical Problems

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Part II, "The Hitchhiker's Guide to Algorithms," Chapter 13, "Numerical Problems," problems 13.1–13.11, pp. 393–432.

> [!info] Why this note looks different from the Part I chapter notes
> Part II is Skiena's catalog of ~75 standard algorithmic problems, each given a short, formulaic write-up (input/output, discussion, implementation pointers, related problems) rather than a narrative teaching chapter. Giving each of the ~75 entries a full Part-I-style "recipe" note (quotes, ELI5, exercises, flashcards per entry) would produce enormous redundancy for little benefit — the catalog's value is as a *reference*, not a story. This project therefore treats each top-level catalog chapter as **one** reference note, capturing each entry's one-line definition, input/output, the book's key practical discussion points, its own cross-references, and implementation pointers. Chapter 13 covers eleven numerical-problem catalog entries, spanning linear algebra, optimization, number theory, and signal processing.

> [!quote] Opening framing of the chapter
> "If most problems you encounter are numerical in nature, there is an excellent chance that you are reading the wrong book." — Skiena points readers of genuinely numerical problems toward *Numerical Recipes* and notes two things that make numerical algorithms different from combinatorial ones: (1) floating-point round-off error accumulates and can silently wreck results (his example: the Vancouver Stock Exchange index drifting from 1098.982 to 574.081 over 22 months of unfixed round-off), and (2) mature, high-quality numerical libraries have existed since the 1960s — so for nearly everything in this chapter, **use an existing library rather than writing your own**.

---

### 13.1 Solving Linear Equations
**Definition**: Find the vector $x$ solving the linear system $A \cdot x = b$ for an $m \times n$ matrix $A$ and $m \times 1$ vector $b$.
**Input/Output**: Input — an $m \times n$ matrix $A$ and $m \times 1$ vector $b$. Output — the vector $x$ such that $A \cdot x = b$.
**Key facts / practical notes**:
- Arises in ~75% of scientific computing problems (circuit analysis via Kirchhoff's laws, truss force analysis, line-intersection, etc.).
- Systems can be unsolvable or have infinitely many solutions (**singular** systems — detectable by a zero determinant, see [[13.4 Determinants and Permanents|13.4]]).
- Standard algorithm: **Gaussian elimination**, $O(n^3)$ — exploits that solutions are invariant under scaling and adding equations. Partial reduction + backsubstitution cuts floating-point ops by 50% vs. the naive version.
- Round-off error is the central practical concern: it accumulates with each row operation, especially dangerous for near-singular matrices. Mitigate via correct pivoting/scaling choices (an "art" — defer to a library) and by substituting the solution back into the original equations to sanity-check.
- If your matrix is **sparse** and the nonzeros cluster near the diagonal (**banded**, bandwidth $b$), Gaussian elimination drops to $O(nb^2)$ — see [[13.2 Bandwidth Reduction|13.2]].
- If solving $Ax=b$ repeatedly for many different $b$ with the same $A$, precompute the **LU-decomposition** ($A = L \cdot U$) once in $O(n^3)$, then solve each new system in two $O(n^2)$ triangular back-substitutions.
- Matrix inversion is equivalent to solving linear systems but ~3x slower than Gaussian elimination — avoid it as a means to solve a system.
**Related problems**: [[13.3 Matrix Multiplication|Matrix multiplication]], [[13.4 Determinants and Permanents|determinants/permanents]].
**Implementation pointers**: LAPACK (descendant of LINPACK, the library of choice), CLAPACK, LAPACK++, Template Numerical Toolkit (C++); JScience, JAMA (Java); Numerical Recipes.

### 13.2 Bandwidth Reduction
**Definition**: Find the vertex permutation $p$ of a graph $G$ (equivalently, a row/column permutation of a sparse matrix) minimizing the longest edge length $\max_{(i,j)\in E}|p(i)-p(j)|$.
**Input/Output**: Input — a graph $G=(V,E)$ representing an $n \times n$ matrix $M$ of zero/nonzero entries. Output — the permutation minimizing the bandwidth.
**Key facts / practical notes**:
- Why it matters: reducing a matrix's bandwidth $b$ speeds up [[13.1 Solving Linear Equations|Gaussian elimination]] from $O(n^3)$ to $O(nb^2)$.
- Also arises directly on graphs: circuit layout (minimize longest wire / time delay) and sequential storage problems (e.g., placing linked hypertext images near each other on tape).
- Variants: minimize the longest edge (bandwidth), minimize the sum of edge lengths (**linear arrangement**), minimize the sum of one-way/leftward distances (**profile minimization**).
- **NP-complete** — and stays NP-complete even restricted to trees of max degree 3, "about as strong a condition as I have seen on any problem." So: heuristics or brute force only.
- Standard heuristic approach: BFS from a start vertex, placing vertices left-to-right by BFS distance, breaking ties by favoring low-degree vertices to the left. The two named production-quality heuristics are **Cuthill-McKee** and **Gibbs-Poole-Stockmeyer** (worst case $O(n^3)$ but near-linear in practice; GPS is the consistent empirical winner).
- Exact brute-force search is possible via backtracking over the $n!$ permutations, pruned by starting from a good heuristic solution.
**Related problems**: [[13.1 Solving Linear Equations|Solving linear equations]], topological sorting (Part I).
**Implementation pointers**: Del Corso & Manzini's exact-solution code; Caprara & Salazar-González's integer-programming branch-and-bound code; Netlib Fortran implementations of Cuthill-McKee and Gibbs-Poole-Stockmeyer; Petit's minimum-linear-arrangement heuristics and data.

### 13.3 Matrix Multiplication
**Definition**: Compute the product $A \times B$ of an $x \times y$ matrix $A$ and $y \times z$ matrix $B$.
**Input/Output**: Input — an $x \times y$ matrix $A$ and a $y \times z$ matrix $B$. Output — the $x \times z$ matrix $A \times B$.
**Key facts / practical notes**:
- Significance beyond itself: equivalent in complexity to transitive closure/reduction, parsing, [[13.1 Solving Linear Equations|solving linear systems]], and matrix inversion — a faster matrix-multiply algorithm would speed up all of these.
- Naive triple-nested-loop algorithm is $O(xyz)$; the three loops can be permuted without changing the answer but changing cache behavior — expect a 10–20% runtime variation across the six loop orderings (commonly `ikj` wins, but test on your own machine/matrices).
- Banded matrices (bandwidth $b$, as in [[13.2 Bandwidth Reduction|13.2]]) multiply in $O(xbz)$ since zero regions contribute nothing.
- **Strassen's algorithm**, $O(n^{2.81})$, is the famous asymptotically-faster approach via divide-and-conquer, but is hard to program, numerically less stable, and only beats the cubic algorithm for very large matrices (crossover around $n \approx 100$–128 in cited experiments). Best current theoretical bound: Coppersmith-Winograd's $O(n^{2.376})$ — but purely theoretical interest; conjecture is $\Theta(n^2)$ is achievable.
- **Chain multiplication**: since matrix multiplication is associative (not commutative), the order of parenthesizing a chain of matrix products matters a lot for cost — solved optimally by a standard dynamic-programming algorithm (a classic DP textbook example), worthwhile only if dimensions are irregular enough and the chain reused often.
- Elegant graph interpretation: if $A$ is a graph's adjacency matrix, $A^k[i,j]$ counts the number of (possibly nonsimple) length-$k$ walks from $i$ to $j$.
**Related problems**: [[13.1 Solving Linear Equations|Solving linear equations]], shortest path (Part I).
**Implementation pointers**: D'Alberto & Nicolau's code (switches Strassen's↔cubic at the optimal crossover); LAPACK/LINPACK (Fortran, via Netlib); ACM Algorithm 601 (sparse matrix multiply, Fortran).

### 13.4 Determinants and Permanents
**Definition**: Compute the determinant $|M|$ or permanent $\text{perm}(M)$ of an $n \times n$ matrix $M$ — the permanent is defined identically to the determinant but with all terms taken positive (no sign alternation).
**Input/Output**: Input — an $n \times n$ matrix $M$. Output — $|M|$ or $\text{perm}(M)$.
**Key facts / practical notes**:
- Determinant use cases: testing singularity ($|M|=0$, see [[13.1 Solving Linear Equations|13.1]]); testing whether $d$ points lie on a lower-dimensional plane; testing which side of a line/plane a point is on (sign of a determinant); computing areas/volumes of simplices.
- Determinant is efficiently computable: $O(n^3)$ via **LU-decomposition** (determinant = product of the diagonal of the decomposed matrices) — far better than the naive $O(n!)$ permutation-sum definition or high-school cofactor expansion. Sub-cubic $o(n^3)$ is possible using fast [[13.3 Matrix Multiplication|matrix multiplication]].
- Permanent is surprisingly different: it's **#P-complete** (Valiant) even though it looks structurally identical to the determinant — the key asymmetry is $\det(AB)=\det(A)\det(B)$ but $\text{perm}(AB) \ne \text{perm}(A)\,\text{perm}(B)$. Exact algorithms run in $O(n^2 2^n)$ (feasible up to ~20×20); approximation algorithms exist for larger matrices (estimates for 200×200 in seconds).
- Real-world meaning: the permanent of a graph's adjacency matrix counts its perfect matchings — explains why it's hard (counting Hamiltonian cycles is a sibling #P-complete problem, trivially NP-hard since any nonzero count proves Hamiltonicity).
**Related problems**: [[13.1 Solving Linear Equations|Solving linear systems]], matching (Part I), geometric primitives (Part I).
**Implementation pointers**: LINPACK (Fortran, via Netlib); JScience/JAMA (Java); Nijenhuis & Wilf's Fortran permanent routine; Cash's C permanent routine; Barvinok's permanent/Hafnian approximation codes.

### 13.5 Constrained and Unconstrained Optimization
**Definition**: Find the point $p=(p_1,\dots,p_n)$ that maximizes (or minimizes) a general function $f(x_1,\dots,x_n)$, used when no problem-specific algorithm applies.
**Input/Output**: Input — a function $f(x_1,\dots,x_n)$ (as a formula or as a callable subroutine). Output — the maximizing/minimizing point $p$.
**Key facts / practical notes**:
- Applies whenever you need to tune an objective/evaluation function's weighted coefficients (e.g., a stock-scoring formula, a chess board-evaluation function) or minimize a physical "energy"/potential function.
- Key decision questions: constrained vs. unconstrained (constrained problems generally need mathematical-programming approaches like [[13.6 Linear Programming|linear programming]]); is $f$ given as a closed-form formula (take the derivative analytically, or let a CAS like Mathematica/Maple do it) or only as an expensive-to-evaluate black-box subroutine (then you're limited by how many evaluations you can afford); how many dimensions (fewer is much easier — resist the urge to include every variable; optimize the 3–5 most important ones well instead); how smooth is $f$ (smoothness is what lets local search reliably climb to a local optimum at all).
- The central difficulty of global optimization is **getting trapped in local optima** ("false summits").
- Gradient-based methods (**steepest descent**, **conjugate gradient**) are the most efficient when derivatives are available or estimable.
- For constrained optimization: one approach is unconstrained optimization plus a penalty term for constraint violations (increase the penalty as optimization proceeds, very high by the end); **simulated annealing** is called out as "fairly robust and simple," especially good for combinatorial structures (permutations, graphs, subsets). Skiena is explicitly skeptical of genetic algorithms ("I am highly skeptical... but other people seem to find them irresistible") despite covering implementations.
**Related problems**: [[13.6 Linear Programming|Linear programming]], satisfiability (Part I).
**Implementation pointers**: Mittlemann's optimization-software decision tree (plato.asu.edu/guide.html); NIST GAMS guide; NEOS remote-solve service; ACM Algorithms 566/702/734/744 (Fortran/Lisp unconstrained optimization); Adaptive Simulated Annealing (ASA, C); JGAP, GAUL (genetic algorithm libraries).

### 13.6 Linear Programming
**Definition**: Maximize a linear objective function $f(X) = \sum c_j x_j$ subject to a system of linear inequality constraints $\sum c_{ij} x_j \ge b_i$.
**Input/Output**: Input — $n$ linear inequalities on $m$ variables plus a linear objective function. Output — the variable assignment $X'$ maximizing $f$ while satisfying all constraints.
**Key facts / practical notes**:
- "The most important problem in mathematical optimization and operations research." Applications: resource allocation (investment, airline scheduling), fitting overdetermined/inconsistent systems of equations (minimize total error), and as a generalization underlying many graph problems — shortest path, bipartite matching, network flow are special cases of LP; TSP, set cover, knapsack are solvable via **integer linear programming**.
- The geometric picture: each constraint "carves away" a region; the feasible region (simplex) is convex, so the **simplex method** walks from vertex to higher neighboring vertex until none is higher.
- Practical advice is blunt: "you are much better off using an existing LP code than writing your own... you are probably better off paying money than surfing the Web" — commercial solvers are meaningfully better than free ones for LP at scale.
- Integer/mixed-integer constraints (you can't send 6.54 airplanes) make the problem **NP-complete** to solve exactly, but cutting-plane techniques (solve as LP, add integrality-enforcing constraints, repeat) work reasonably well in practice.
- **Duality**: an LP with $m$ variables and $n$ constraints has an equivalent dual LP with $n$ variables and $m$ constraints — pick whichever formulation has fewer variables than constraints, or use the dual simplex method, since solver speed differs a lot between primal and dual.
- Nonlinear objectives/constraints: best option is remodeling as something else (e.g. least-squares); next best is finding a specialized quadratic-programming code (general QP is NP-complete); fallback is modeling as [[13.5 Constrained and Unconstrained Optimization|constrained/unconstrained optimization]] instead.
- Historical note: Klee & Minty proved simplex is exponential worst-case, yet it's extremely efficient in practice — later explained via smoothed analysis (Spielman & Teng). Karmarkar's interior-point method and Khachian's ellipsoid method both run in provable polynomial time.
**Related problems**: [[13.5 Constrained and Unconstrained Optimization|Constrained/unconstrained optimization]], network flow (Part I).
**Implementation pointers**: lp_solve (free, C, handles integer/mixed-integer); CLP (Computational Infrastructure for Operations Research); GNU Linear Programming Kit (GLPK); NEOS remote solver; ACM Algorithms 551/552 (Fortran, simplex-based).

### 13.7 Random Number Generation
**Definition**: Generate a sequence of random (in practice, pseudorandom) integers from nothing or a seed.
**Input/Output**: Input — nothing, or perhaps a seed. Output — a sequence of random integers.
**Key facts / practical notes**:
- "It is fundamentally impossible to produce truly random numbers on any deterministic device" (von Neumann: anyone trying is "in a state of sin") — the real goal is **pseudorandomness** good enough for the application.
- Stakes are real: a famous browser encryption break traced to too few random seed bits; bad RNGs silently invalidate simulation results.
- Seeding choice: clock-based seeds are fine for games (want different results each run) but bad for serious simulations — you lose reproducibility for debugging. Compromise: deterministic PRNG, but persist the seed between runs so you *can* reproduce a crash during debugging.
- For most applications: just use your compiler/language's built-in generator, but choose the starting seed carefully per its documentation. If betting real results on it, actually test the generator statistically (don't eyeball it — humans are bad at spotting non-randomness, in both directions).
- Roll-your-own generator: the standard is the **linear congruential generator**, $R_n = (aR_{n-1}+c) \bmod m$ — fast and simple if tuned with good constants, but any 32-bit LCG risks cycling given how fast modern CPUs can call it ($2^{32}$ calls in minutes).
- Non-uniform distributions: use **acceptance-rejection** sampling (bound the target region with a box, sample uniformly in the box, reject points outside the region). Warns explicitly against inventing your own transform — the book's example of naively sampling a disk via uniform angle+radius is subtly wrong (concentrates points too close to center).
- Simulation length: run many shorter runs with different seeds rather than one very long run, both to see the variance of your result and because results beyond the generator's period length add no information.
**Related problems**: [[13.5 Constrained and Unconstrained Optimization|Constrained/unconstrained optimization]] (simulated annealing), generating permutations/subsets/partitions (Part I).
**Implementation pointers**: random.mat.sbg.ac.at (survey + implementations); L'Ecuyer et al.'s object-oriented generators (period ~2^191, for parallel independent streams); SPRNG (Scalable Parallel RNG Library); Mersenne Twister (period $2^{19937}-1$); NIST statistical test suite for validating RNGs; random.org (atmospheric-noise true randomness).

### 13.8 Factoring and Primality Testing
**Definition**: Determine whether an integer $n$ is prime, and if not, find its factors.
**Input/Output**: Input — an integer $n$. Output — whether $n$ is prime, and its factors if not.
**Key facts / practical notes**:
- High-stakes application: RSA public-key cryptography's security rests entirely on the intractability of factoring large integers. More mundane use: picking a prime hash-table size.
- Factoring and primality testing are algorithmically quite different despite being related — you can prove *compositeness* (without finding factors) much more easily than you can factor.
- Brute-force trial division factors in $O(\sqrt{n})$ time but this is exponential in the *input size* (since $n$ only takes $\lg n$ bits to represent) — speed it up with a precomputed small-prime table, itself compactly stored as a bit vector (see [[12.5 Set Data Structures|12.5]]).
- Fastest known factoring algorithm: the **number field sieve** (randomized, via systems of congruences) — has factored 200-digit (663-bit) integers at enormous computational cost (RSA-200 took ~55 CPU-years equivalent).
- Primality testing is comparatively easy via randomization: **Fermat's little theorem** ($a^{n-1} \equiv 1 \pmod n$ for prime $n$) gives a fast probabilistic test — PGP finds 300+ digit primes in minutes using hundreds of such trials. (Miller-Rabin, noted separately, patches Fermat testing's blind spot against Carmichael numbers.)
- The **prime number theorem** ($\pi(n) \approx n/\ln n$) explains why primes aren't too sparse — expect to examine about $\ln n$ integers to find the next prime after $n$.
- Historical/theoretical note: a 2002 breakthrough (Agrawal-Kayal-Saxena) gave the first polynomial-time *deterministic* compositeness test, closing a long-standing open question.
**Related problems**: Cryptography (Part I/other catalog chapters), [[13.9 Arbitrary-Precision Arithmetic|arbitrary-precision arithmetic]].
**Implementation pointers**: PARI (C, arbitrary-precision number theory, calculator mode); LiDIA (C++); NTL (C++, arbitrary-length integers/vectors/matrices/polynomials); MIRACL (6 factoring algorithms including quadratic sieve).

### 13.9 Arbitrary-Precision Arithmetic
**Definition**: Compute $x+y$, $x-y$, $x \times y$, $x/y$ on integers too large for native machine word sizes.
**Input/Output**: Input — two very large integers $x$ and $y$. Output — $x+y$, $x-y$, $x\times y$, $x/y$.
**Key facts / practical notes**:
- Motivating scale: representing the US national debt in pennies needs ~15 decimal digits (beyond a 32-bit int); RSA keys want 1000+ digit integers; Skiena cites solving a minor open problem via an exact computation on a number $\approx 9.93 \times 10^{1775}$.
- First question: one-off computation vs. embedded application? One-off → just use a computer algebra system (Maple/Mathematica) and get arbitrary precision for free, often in a 5–10 line program. Embedded → use an arbitrary-precision math library (and get GCD, modular arithmetic, etc. as a bonus).
- Second question: bounded high-precision vs. truly unbounded arbitrary-precision — determines fixed-length array vs. linked structure for digit storage.
- Base choice: higher bases need fewer "digits" per number and hardware addition is typically constant-time regardless of digit value, so the best base is close to $\sqrt{\text{max native int}}$ (limited to avoid overflow when multiplying two "digits").
- Per-operation algorithm choices: addition/subtraction are the schoolhouse carry/borrow methods, linear time; multiplication should avoid repeated addition (exponential) — schoolhouse digit-by-digit is fine for moderate sizes, **Karatsuba's** $O(n^{1.59})$ divide-and-conquer wins for large integers (crossover found at well under 100 digits in Mathematica's implementation), and FFT-based multiplication ([[13.11 Discrete Fourier Transform|13.11]]) is faster still for very large integers; division reduces (nontrivially) to multiplication, so a fast multiply pays off twice; exponentiation via repeated squaring takes $O(\lg n)$ multiplications instead of $n-1$.
- The **Chinese remainder theorem** supports addition/subtraction/multiplication (not division) via modular residue systems without needing complex big-integer data structures — useful for *high* (bounded) rather than *arbitrary* precision.
- Horner's rule extends the same ideas to polynomial evaluation: evaluates an $n$-degree polynomial in linear time instead of the $O(n^2)$ naive term-by-term approach.
**Related problems**: [[13.8 Factoring and Primality Testing|Factoring integers]], cryptography (Part I).
**Implementation pointers**: GNU Multiple Precision library (GMP, C/C++, the premier choice); Java `BigInteger`; PARI/LiDIA/NTL/MIRACL (same as [[13.8 Factoring and Primality Testing|13.8]]); ARPREC and MPFUN90 (C++/Fortran-90).

### 13.10 Knapsack Problem
**Definition**: Given items each with a size and value, and a capacity $C$, choose the subset of items that fits within $C$ and maximizes total value (classic 0/1 formulation: each item taken whole or not at all).
**Input/Output**: Input — items $1,\dots,n$ with sizes $s_i$ and values $v_i$, and capacity $C$. Output — the subset $S' \subset S$ maximizing $\sum_{i \in S'} v_i$ subject to $\sum_{i \in S'} s_i \le C$.
**Key facts / practical notes**:
- The 0/1 constraint (can't split items) is exactly what makes this hard — the fractional version (take any fraction of an item) is solved optimally by a simple greedy "price-per-pound" algorithm.
- Easy special cases: all items the same value (just take as many as fit, sorted by size) or same size (sort by cost, take cheapest-per-unit first).
- Constant price-per-pound is still **NP-complete** (equivalent to minimizing wasted capacity) — this restricted case is also called **subset sum**. A closely related special case, **integer partition** (split $S$ into two sets with equal, or as-close-as-possible, sums), is equivalent to bin-packing into two bins — also NP-complete.
- When sizes/capacity are small integers, a **dynamic programming** algorithm solves knapsack exactly in $O(nC)$ time and $O(C)$ space — "great for $C \le 1{,}000$, not so great for $C \ge 10{,}000{,}000$." (DP table: $C[i,S']$ = true iff some subset of $S'$ sums exactly to $i$; extend with stored values to recover the best-valued subset, backtracking through stored item choices.)
- Multiple knapsacks → reframe as **bin packing**/cutting-stock (separate catalog entry; implementations for multi-knapsack variants exist too).
- Exact solutions at large capacity: integer programming or backtracking (0/1 integer variables $x_i$, same objective/constraint structure as linear programming — see [[13.6 Linear Programming|13.6]]).
- Heuristics when exact is too slow: greedy price-per-pound (can be arbitrarily bad in the worst case, but often near-optimal, and useful to prune "cheap but heavy" items even inside exact search); **scaling** (shrink all sizes/capacity by a constant factor to bring $C$ into DP-feasible range, round down, solve the scaled problem — works well when item sizes don't vary too wildly).
**Related problems**: Bin packing (Part I), [[13.6 Linear Programming|integer programming]].
**Implementation pointers**: Martello & Toth's Fortran knapsack-variant codes; David Pisinger's C codes (knapsack, bin packing, container loading — the DP-based code is noted as strongest); ACM Algorithm 632 (Fortran, multi-knapsack 0/1).

### 13.11 Discrete Fourier Transform
**Definition**: Transform $n$ samples of a time-series $h_0,\dots,h_{n-1}$ into the frequency domain, $H_m = \sum_{k=0}^{n-1} h_k e^{-2\pi i k m/n}$ for $0 \le m \le n-1$.
**Input/Output**: Input — a sequence of $n$ real or complex values $h_i$ sampled at uniform intervals. Output — $n$ complex values $H_m$, each describing a sine-function component of a given frequency.
**Key facts / practical notes**:
- Called "arguably the most important algorithm known" when computed via the fast version — the **FFT** computes the DFT in $O(n \lg n)$ instead of the naive $O(n^2)$, and "opened the door to modern signal processing."
- Named applications: **filtering** (drop high/low-frequency sine components, then inverse-transform back — e.g. denoising); **image compression** (drop coefficients contributing little to the image); **convolution/deconvolution** (efficient pairwise products of two sequences — polynomial multiplication, string comparison — reduces $O(n^2)$ direct convolution to $O(n \lg n)$ via FFT; also used to deconvolve a scanner's inherent blur from scanned images); **correlation of two functions** (detect shift offsets between similarly-shaped signals — e.g. finding periodicities/bias in a random-number generator's output by Fourier-transforming its time series and looking for spikes).
- The inverse DFT, $h_m = \frac{1}{n}\sum_{k=0}^{n-1} H_k e^{2\pi i k m /n}$, moves back from frequency domain to time domain.
- FFT algorithms are divide-and-conquer in nature; this is also the mechanism behind the fastest known algorithms for multiplying very large integers (see [[13.9 Arbitrary-Precision Arithmetic|13.9]]) — the extraction of the source text cuts off before the implementation-pointer/library listing for this entry, so no named FFT library could be confirmed from this pass.
**Related problems**: [[13.9 Arbitrary-Precision Arithmetic|Arbitrary-precision arithmetic]] (fast multiplication via FFT), signal/image processing topics (Part I/other catalog chapters).
**Implementation pointers**: Not confirmed from the available extraction (see Issues below) — the book's broader convention for this chapter (Netlib, LAPACK-adjacent Fortran libraries, and language-specific numeric libraries such as those listed under 13.1/13.3) likely applies; FFTW is the standard real-world implementation though not confirmed as cited in this specific section.

---

## Cross-reference map

```mermaid
graph TD
    LE[13.1 Linear Equations] --> BR[13.2 Bandwidth Reduction]
    LE --> MM[13.3 Matrix Multiplication]
    LE --> DP[13.4 Determinants/Permanents]
    MM --> DP
    CO[13.5 Constrained/Unconstrained Optimization] --> LP[13.6 Linear Programming]
    LP --> KS[13.10 Knapsack Problem]
    CO --> RNG[13.7 Random Number Generation]
    FP[13.8 Factoring/Primality] --> AP[13.9 Arbitrary-Precision Arithmetic]
    AP --> DFT[13.11 Discrete Fourier Transform]
    DFT -->|fast multiply| AP
    KS -->|special case: integer partition| BP[Part I: Bin Packing]
    LE -->|Part I link| GE[Part I: Gaussian Elimination, Ch. 3]
    RNG -->|Part I link| SA[Part I: Simulated Annealing, Ch. 7]
```

| Catalog entry | Primary Part I link | Pairs tightly with |
|---|---|---|
| 13.1 Linear Equations | Numerical methods groundwork | 13.2, 13.3, 13.4 |
| 13.2 Bandwidth Reduction | Graph algorithms (Ch. 5–6) | 13.1 (speeds up Gaussian elimination) |
| 13.3 Matrix Multiplication | — | 13.1, 13.4 (shared complexity class) |
| 13.4 Determinants/Permanents | Matching (Ch. 6) | 13.1, 13.3 |
| 13.5 Constrained/Unconstrained Optimization | Combinatorial search (Ch. 7, simulated annealing) | 13.6, 13.7 |
| 13.6 Linear Programming | Network flow (Ch. 6) | 13.5, 13.10 |
| 13.7 Random Number Generation | Heuristic methods (Ch. 7) | 13.5 |
| 13.8 Factoring/Primality | Cryptography | 13.9 |
| 13.9 Arbitrary-Precision Arithmetic | — | 13.8, 13.11 |
| 13.10 Knapsack Problem | Dynamic programming (Ch. 8), bin packing | 13.6 |
| 13.11 Discrete Fourier Transform | Divide and conquer (Ch. 2/4) | 13.9 |

## Claude's pick
For a working engineer, the three most immediately useful entries here are:
1. **13.6 Linear Programming** — once you recognize a resource-allocation or scheduling problem as an LP (or ILP), you get access to extremely mature, battle-tested solvers (lp_solve, GLPK, commercial CPLEX/Gurobi-class tools) instead of hand-rolling a heuristic; the duality insight (fewer constraints than variables → solve the dual) is a genuinely practical performance lever.
2. **13.10 Knapsack Problem** — the 0/1 knapsack DP pattern ($O(nC)$ time/space) is one of the most reusable dynamic-programming templates in practice, showing up in budget allocation, resource scheduling, and portfolio-selection problems well beyond the literal "backpack" framing.
3. **13.9 Arbitrary-Precision Arithmetic** — the one-off-vs-embedded decision tree, and the "just use GMP / BigInteger" default, is exactly the practical guidance most engineers need the one time a problem silently overflows machine integers (currency in minor units, cryptographic key material, exact scientific computation).

## Issues / uncertainties
- The pypdf extraction of `/tmp/adm_extract/part2_13.txt` cuts off mid-sentence at the very end (line 1342, mid-discussion of 13.11's divide-and-conquer FFT structure), before reaching the Implementations/Notes/Related-Problems subsections for 13.11. No library names could be confirmed for that entry from the extracted text — flagged above rather than guessed.
- Scattered extraction artifacts (ligature mangling like "ﬂexible"→"ﬂexible", stray line-wrap mid-word splits, reordered sentence fragments around figure captions) were resolved by cross-referencing the well-known structure/content of this edition rather than trusting raw character sequences; no substantive content was invented beyond what the garbled text clearly conveyed.

## Related
- [[The Algorithm Design Manual - MOC]]
- [[Chapter 12 - Catalog - Data Structures]]
