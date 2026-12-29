---
title: "Part II Catalog — Set and String Problems"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 18
tags: [book-notes, algorithms, algorithm-design-manual, catalog-reference]
status: done
---

# Part II Catalog — Set and String Problems

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 18, "Set and String Problems," pp. 621–656 (Part II, "The Hitchhiker's Guide to Algorithms"). Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

## Scoping note — why this note looks different from Part I chapters
Part II of the book is a **catalog**, not a narrative — 75 named problems, each given a compact, self-contained reference entry (Input/Output, Discussion, Implementations, Notes, Related Problems) rather than a worked chapter. Reproducing the "full recipe" treatment (quizzes, ELI5, exercises) per problem would blow up scope with diminishing returns, since the book itself is already written as a lookup table. This note follows that same catalog logic: **one reference note per top-level catalog chapter**, with one compact subsection per problem capturing its **definition, input/output, key facts, related problems, and implementation pointers** — enough to recognize a real-world problem as "oh, that's Set Cover" and know where to go next, without re-deriving the whole chapter's prose. Chapter 18 covers sets (unordered, order-insensitive) and strings (ordered, position-sensitive) — the book's own framing is that fixing an order is exactly what lets string algorithms be so much faster than set algorithms (suffix trees, dynamic programming) for what look like similar problems.

---

### 18.1 Set Cover
**Definition**: Given subsets $S = \{S_1,...,S_m\}$ of a universal set $U=\{1,...,n\}$, find the smallest sub-collection $T \subseteq S$ whose union is all of $U$.

**Input/Output**: Input — a collection of subsets of $U$. Output — the smallest sub-collection covering $U$.

**Key facts / practical notes**:
- NP-complete (at least as hard as [[#18.1 Set Cover|Vertex Cover]], which it generalizes — model vertex cover by letting $U$ = graph edges, $S_i$ = edges incident to vertex $i$).
- Best known approximation is only $\Theta(\lg n)$ times optimal — strictly worse than the 2x bound available for Vertex Cover specifically, so use the specialized Vertex Cover algorithm when your problem is actually that restricted case.
- **Greedy heuristic** (repeatedly pick the subset covering the most still-uncovered elements) guarantees at most $\ln n$ times optimal, and does much better in practice; implementable in $O(S)$ time ($S$ = total size of all subsets) with linked lists + a bounded-height priority queue.
- If an element appears in only one or two subsets, grab the subset(s) covering it early — you'll need them eventually, and they carry other elements for free.
- Dual problem: **Hitting Set** (smallest $T \subseteq U$ touching every $S_i$) — solved by swapping the roles of elements and subsets, then running set cover code.
- Formulated as an integer program (0/1 variable per subset, one coverage constraint per element); the LP relaxation (allow $0 \le s_i \le 1$) gives rounding-based heuristics. Generalizes cleanly to weighted set cover.
- This is the formal basis of Skiena's own "Psychic Modeling" lottery war story (Chapter 1) and of Boolean/DNF logic minimization.

**Related problems**: [[#18.2 Set Packing|Set Packing]] (the "no double-covering" dual), Vertex Cover (Ch. 16 catalog, approximable to 2x), Matching (Ch. 15/16 catalog), and — outside this note — Chapter 1's **Psychic Modeling** war story (the lottery-ticket problem is literally a Set Cover instance, and its "wrong model" twist is this chapter's own cautionary example of over-modeling), and Chapter 9's **approximation algorithms** section (Set Cover's $\Theta(\lg n)$ greedy bound is a canonical example used there).

**Implementation pointers**: Both the greedy heuristic and the ILP formulation are simple enough you implement from scratch. SYMPHONY (mixed-integer LP solver with a set-partitioning solver) is a usable off-the-shelf option. No turnkey "set cover solver" library is standard — this is DIY territory.

---

### 18.2 Set Packing
**Definition**: Given subsets $S=\{S_1,...,S_m\}$ of universal set $U$, select a collection of **mutually disjoint** subsets whose union is $U$ (or, in the minimum-cardinality variant, as few sets as possible).

**Input/Output**: Input — a collection of subsets of $U$. Output — a disjoint sub-collection, ideally small (or exact, if every element must be covered exactly once).

**Key facts / practical notes**:
- Models **Independent Set** in graphs (each vertex → a subset of incident edges, plus one singleton set per edge to mop up uncovered edges) and crew/flight scheduling (each feasible crew-plane assignment is a subset; you need a disjoint, complete packing).
- **Exact Cover** (every element covered exactly once) is the strict, no-slack version — NP-complete in the same flavor as Hamiltonian Cycle: existence itself is hard, so brute-force search is often the only option.
- Trick to make exact cover tractable: add one singleton set per element to $S$; this always lets a packing be extended into an exact cover, reducing the problem to finding a *minimum-cardinality* set packing (attackable via heuristics).
- Greedy heuristic mirrors Set Cover's: repeatedly pick the smallest (if you want *many* sets) or largest (if you want *few*) remaining subset, delete everything it conflicts with, repeat.
- Same ILP formulation as Set Cover but with an **equality** constraint ($\sum_{x \in S_i} s_i = 1$) instead of $\ge 1$.

**Related problems**: [[#18.1 Set Cover|Set Cover]] (the "cover with overlap allowed" dual — borrow its implementations, modified for packing constraints), Independent Set (Ch. 16 catalog).

**Implementation pointers**: Set cover implementations (above) are usually easier to find and adapt than packing-specific ones. SYMPHONY again applies via its set-partitioning solver.

---

### 18.3 String Matching
**Definition**: Given text $t$ (length $n$) and pattern $p$ (length $m$), find the first (or all) occurrence(s) of $p$ in $t$.

**Input/Output**: Input — text string and pattern string. Output — position(s) of exact match(es).

**Key facts / practical notes**:
- Naive $O(mn)$ scan is fine for short patterns/texts ($m \le 5$) and infrequent queries — don't over-engineer.
- **Knuth-Morris-Pratt (KMP)**: worst-case linear time by precomputing a jump table so you never re-scan matched prefix on a mismatch.
- **Boyer-Moore**: scans right-to-left, can skip large chunks of text on mismatch; worth it in practice for $m > 5$ unless the pattern recurs very often in the text; worst case $O(n + rm)$ where $r$ = number of occurrences.
- **Suffix trees/arrays** (Ch. 12 data structures): the right tool when you'll run many queries against one fixed text (e.g., searching the Bible repeatedly).
- **Aho-Corasick**: builds one automaton to search for $k$ patterns simultaneously in linear time — beats $O(k(m+n))$ naive repetition; historically powered `fgrep`.
- Regular-expression matching reduces to building the equivalent finite automaton and simulating it (see [[#18.7 Finite State Machine Minimization|18.7]]).
- Karp-Rabin (hash-based) gives linear *expected* time but quadratic worst case; generally underperforms character-comparison methods in practice.

**Related problems**: Suffix trees (Ch. 12 catalog, p. 377), [[#18.4 Approximate String Matching|Approximate String Matching]] (the error-tolerant generalization).

**Implementation pointers**: `Strmat` (C, companion to Gusfield's textbook) for KMP/Boyer-Moore variants; `SPARE Parts` (C++) for production-quality single- and multi-pattern matchers; GNU `grep` (hybrid lazy-DFA + Boyer-Moore); Boost string algorithms library for basic C++ string search.

---

### 18.4 Approximate String Matching
**Definition**: Given text $t$ and pattern $p$, find the minimum-cost way to transform $t$ into $p$ using insertions, deletions, and substitutions (edit distance).

**Input/Output**: Input — text and pattern strings, plus a cost model. Output — minimum edit cost (and, if needed, the actual alignment/transcript).

**Key facts / practical notes**:
- Core tool: dynamic programming over an $m \times n$ grid, $D[i,j]$ = cost to edit the first $i$ pattern chars into the first $j$ text chars; recurrence combines match/substitute, delete, insert costs.
- Boundary conditions distinguish **full-string alignment** ($D[i,0]=i$, $D[0,j]=j$) from **substring search** ($D[0,j]=0$ — no penalty for where the match starts in the text).
- If substitution cost > insertion+deletion, substitutions never get used, and the problem reduces to [[#18.8 Longest Common Substring/Subsequence|Longest Common Subsequence]].
- Only $O(\min(m,n))$ space needed for the cost alone; full matrix (or Hirschberg's clever linear-space recursive trick) needed to reconstruct the actual alignment.
- **Bit-parallel algorithms** (pack comparisons into 64-bit words) are much faster than DP for short patterns — used by `agrep`.
- **Affine gap penalties** ($A$ = gap-open cost, $B$ = per-character cost) model "one deleted word is cheaper than many scattered deletions," solvable in the same $O(mn)$ time via separate $E$/$F$/$G$ recurrences.
- **Soundex**: a 1920s phonetic-hashing scheme (drop vowels, map remaining letters to digit classes) for "sounds like" matching — crude but still useful for name matching.
- Powers BLAST (DNA homology search) and OCR-accuracy evaluation; equivalent to Levenshtein distance.

**Related problems**: [[#18.3 String Matching|String Matching]] (the zero-error special case), [[#18.8 Longest Common Substring/Subsequence|Longest Common Substring/Subsequence]] (insert/delete-only special case).

**Implementation pointers**: `agrep` (Manber & Wu) for approximate regex matching; `nrgrep` (bit-parallel + filtration); `TRE` library for general approximate regex; Wikibooks has reference Levenshtein-distance code in a dozen languages.

---

### 18.5 Text Compression
**Definition**: Given text string $S$, produce a shorter string $S'$ from which $S$ can be exactly (lossless) or approximately (lossy) reconstructed.

**Input/Output**: Input — a text (or data) string. Output — a compressed representation, plus a decoder.

**Key facts / practical notes**:
- **Lossless vs. lossy** is the first fork: documents need lossless; image/audio/video tolerate lossy for much better ratios.
- **Burrows-Wheeler transform**: sorts all $n$ cyclic shifts of the input and reports the last character of each — reversible (given a unique end-of-string marker), computable in linear time, and typically 10–15% more compressible than the raw text because repeats cluster into runs.
- **Static (Huffman)** vs. **adaptive (Lempel-Ziv)**: Huffman needs two passes and an explicitly-stored code table; Lempel-Ziv (and LZW) builds its table on the fly and exploits higher-order redundancy Huffman can't see (e.g., `0101010101...`).
- Skiena's blunt recommendation: don't invent your own compressor — Lempel-Ziv variants (`gzip`) are extremely hard to beat, and `bzip2` (Burrows-Wheeler based) trades more CPU for tighter output.
- Fast **decompression** often matters more than fast compression (a video is compressed once, played many times).
- The LZW patent has expired; JPEG litigation lingered longer.

**Related problems**: [[#18.9 Shortest Common Superstring|Shortest Common Superstring]] (shares the "exploit overlap/redundancy" spirit), [[#18.6 Cryptography|Cryptography]] (often paired in secure-storage pipelines).

**Implementation pointers**: `gzip` (public-domain Lempel-Ziv) as the default choice; `bzip2` for better ratios at higher CPU cost; `http://www.maximumcompression.com/` for comparative benchmarks across many compressors.

---

### 18.6 Cryptography
**Definition**: Given plaintext $T$ (or ciphertext $E$) and key $k$, compute $E(T)$ (encode) or recover $T$ from $E$ (decode).

**Input/Output**: Input — message/ciphertext and key(s). Output — the encoded or decoded counterpart.

**Key facts / practical notes**:
- Three classes to know: **Caesar/substitution ciphers** (trivially breakable via frequency analysis — fine only for jokes, never real security), **block ciphers** (DES → Triple DES → AES; DES's 56-bit key was broken in under a day by "Deep Crack" and was federally withdrawn in 2005), and **public-key systems** (RSA — security rests on factoring vs. primality-testing asymmetry; ~100–1000x slower than DES, hence used mainly to exchange a symmetric key).
- "The most serious security holes are human, not algorithmic" — Skiena's own anecdote about using plain DES to encrypt exam files, successfully, against a non-NSA adversary.
- Never invent your own cryptosystem — use something that has survived years of public scrutiny (AES, RSA, and look at how PGP/OpenSSL handle key management as models).
- Related but distinct problems: **checksums** (detect random corruption, e.g., CRC), **cryptographic hashes** (MD5/SHA-256 — detect *deliberate* corruption, hard to invert), and **digital signatures** (encrypt a checksum with your private key to prove non-tampering).
- Symmetric keys can be much shorter than asymmetric keys for equivalent security (80-bit symmetric ≈ 1024-bit asymmetric, per NIST/RSA Labs guidance cited in the book) — this is why symmetric algorithms are so much faster.

**Related problems**: Factoring and primality testing (Ch. 13 catalog, p. 420), [[#18.5 Text Compression|Text Compression]].

**Implementation pointers**: `Nettle` (comprehensive low-level C crypto library: MD5, SHA-256, DES, AES, RSA); `Crypto++` (large C++ class library); `GnuPG`/`OpenSSL` as battle-tested, inspectable real-world implementations; Boost CRC library for checksums.

---

### 18.7 Finite State Machine Minimization
**Definition**: Given a deterministic finite automaton (DFA) $M$, construct the smallest DFA $M'$ behaving identically to $M$.

**Input/Output**: Input — a DFA (states, alphabet, transitions, accept states). Output — an equivalent, minimum-state DFA.

**Key facts / practical notes**:
- Minimization algorithm: partition states into equivalence classes (start with accept/reject), repeatedly split any class whose members transition to *different* classes on the same symbol, until stable — naive version is $O(n^2)$; Hopcroft's algorithm achieves the optimal $O(n \lg n)$.
- **NFA → DFA** conversion is always possible but can blow up state count exponentially — and this blow-up can make NFA minimization itself PSPACE-hard (worse than NP-complete).
- **Regex → automaton**: the nondeterministic construction (using $\epsilon$-moves, Thompson's construction) is easy to build ($O(m)$ states for pattern length $m$) but slower to simulate ($O(mn)$); the deterministic construction (the "derivatives" method) can itself require $O(2^m)$ states for some regexes (e.g., $(a+b)^*a(a+b)(a+b)\cdots(a+b)$) — this blow-up is unavoidable, though simulation on any DFA is always linear time regardless of its size.

**Related problems**: Satisfiability (Ch. 13 catalog, p. 472), [[#18.3 String Matching|String Matching]] — regex-based pattern matching is this problem's main real-world application.

**Implementation pointers**: `Grail+` (C++, converts between NFA/DFA/regex, minimizes); AT&T `FSM` library (handles automata with 10M+ states); `JFLAP` (graphical/educational, DFA↔NFA↔regex, Turing machines too); `FIRE Engine` (production-quality, includes Hopcroft's $O(n \lg n)$ minimizer).

---

### 18.8 Longest Common Substring/Subsequence
**Definition**: Given strings $S_1,...,S_n$, find the longest string $S'$ such that $S'$'s characters appear as a **substring** (contiguous) or **subsequence** (order-preserved, possibly scattered) of every $S_i$.

**Input/Output**: Input — a set of strings. Output — the longest common substring or subsequence (length, and optionally the string itself).

**Key facts / practical notes**:
- **Substring** version: solvable in linear time via a generalized suffix tree over all input strings — find the deepest internal node with descendant leaves from every input string.
- **Subsequence** version (LCS): a special case of edit distance with substitutions forbidden — $O(nm)$ DP, same family of recurrences as [[#18.4 Approximate String Matching|18.4]]. Edit distance relates as $n+m-2|\text{lcs}(P,T)|$.
- Faster $O((n+r)\lg n)$ algorithm exists when few character-pairs match ($r$ = number of matching position pairs) — treats matches as points in the plane and finds the longest monotone chain.
- **Permutations** (no repeated characters) are the $r=n$ special case, running in $O(n \lg n)$ — and this is exactly how you compute **longest increasing subsequence** of a numeric sequence (rank the values, then LCS the ranks against $1..n$).
- Generalizing to $k > 2$ strings costs $O(2^k n^k)$ — exponential in $k$, and the problem is NP-complete for many strings, so real multi-sequence alignment uses heuristics (progressively merge the most-similar pair of sequences/profiles).
- Key application: biological sequence consensus — conserved regions across species reveal functional importance.

**Related problems**: [[#18.4 Approximate String Matching|Approximate String Matching]] (LCS is its substitution-free special case), [[#18.9 Shortest Common Superstring|Shortest Common Superstring]], Suffix trees (Ch. 12 catalog).

**Implementation pointers**: `ClustalW` and the `MSA` package for multiple protein/DNA sequence alignment; any approximate-string-matching DP code (18.4) computes pairwise LCS directly; Combinatorica includes a Young-tableaux-based (non-DP) longest-increasing-subsequence routine.

---

### 18.9 Shortest Common Superstring
**Definition**: Given strings $S=\{S_1,...,S_m\}$, find the shortest string $S'$ that contains every $S_i$ as a substring.

**Input/Output**: Input — a set of strings. Output — the shortest superstring containing all of them.

**Key facts / practical notes**:
- NP-complete for all reasonable string classes; trivially solvable *without* the "shortest" requirement (just concatenate everything).
- Reduces to (asymmetric) **TSP**: build an overlap graph where edge weight $w(v_i,v_j)$ = length of $S_i$ minus its overlap with $S_j$; the minimum-weight Hamiltonian path gives the answer. Asymmetric TSP is harder in practice than symmetric TSP.
- **Greedy heuristic**: repeatedly merge the pair of strings with maximum overlap; implementable in linear time using suffix trees to find overlaps. Can be fooled into a 2x-optimal result (classic bad case: $c(ab)^k$, $(ba)^k$, $(ab)^kc$ merged in the wrong order) but is proven never worse than 3.5x optimal, and typically much closer (experiments show ~1.4% off optimal on realistic inputs).
- **Flagship application**: DNA shotgun sequencing — reconstruct a long molecule from many overlapping short fragment reads.
- Variant with **forbidden (negative) substrings** is NP-complete to even decide feasibility, unless an extra spacer alphabet symbol is allowed.

**Related problems**: Suffix trees (Ch. 12 catalog, p. 377), [[#18.5 Text Compression|Text Compression]], TSP (Ch. 16 catalog, p. 533) — the reduction target for exact solving.

**Implementation pointers**: `CAP3` and `PCAP` (production DNA sequence assemblers, tolerant of sequencing errors); the Celera assembler (used for the original human genome sequencing, now open source) as the gold-standard real-world system.

---

## Cross-reference map

```mermaid
flowchart LR
    subgraph Sets
        SC["18.1 Set Cover"] <--> SP["18.2 Set Packing"]
        SC -.->|generalizes| VC["Vertex Cover (Ch.16)"]
        SP -.->|models| IS["Independent Set (Ch.16)"]
    end
    subgraph Exact_String
        SM["18.3 String Matching"] --> FSM["18.7 FSM Minimization"]
        SM --> AM["18.4 Approx. String Matching"]
    end
    subgraph Approximate_and_Combine
        AM --> LCS["18.8 LCS(ubstring/subsequence)"]
        LCS --> SCS["18.9 Shortest Common Superstring"]
        SCS -.->|reduces to| TSP["TSP (Ch.16)"]
        TC["18.5 Text Compression"] <-.->|overlap/redundancy| SCS
        TC <--> CR["18.6 Cryptography"]
    end
```

| Problem | Core technique | Complexity | Typical real-world use |
|---|---|---|---|
| 18.1 Set Cover | Greedy / ILP | NP-complete, $\Theta(\lg n)$-approx | Lotto tickets, Boolean minimization |
| 18.2 Set Packing | Greedy / ILP | NP-complete | Crew scheduling, independent set |
| 18.3 String Matching | KMP / Boyer-Moore / Aho-Corasick | $O(n+m)$ or better | Search, grep, text editors |
| 18.4 Approximate String Matching | Dynamic programming | $O(mn)$ | Spell-check, BLAST, diff |
| 18.5 Text Compression | Huffman / Lempel-Ziv / BWT | varies | gzip, bzip2, general storage |
| 18.6 Cryptography | Block/public-key ciphers | varies | Security, signatures, hashing |
| 18.7 FSM Minimization | Hopcroft partition refinement | $O(n\lg n)$ | Regex engines, compilers |
| 18.8 LCS | DP / suffix trees | $O(nm)$ or $O(n\lg n)$ | Bioinformatics, diff, plagiarism |
| 18.9 Shortest Common Superstring | Greedy / TSP reduction | NP-complete, ≤3.5x-approx | DNA shotgun assembly |

## Claude's pick — most useful entries
- **18.4 Approximate String Matching** — the single dynamic-programming recurrence here underlies 18.3, 18.4, and 18.8 simultaneously; understanding it once pays off across a third of this chapter.
- **18.1 Set Cover** — the clearest bridge back to Chapter 1 (Psychic Modeling) and Chapter 9 (approximation bounds), and the most common real-world pattern-recognition win ("oh, this is just set cover") outside of strings.
- **18.3 String Matching** — the most immediately applicable in everyday engineering (grep, search, text editors), with a clean decision tree (pattern length, repeat queries, multiple patterns) for picking the right algorithm.

## Related
- [[The Algorithm Design Manual - MOC]]
