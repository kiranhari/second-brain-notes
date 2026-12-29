---
tags: [practice, quiz, answers, cmu-adb, lecture10]
---

# Lecture 10 — Quiz — Answers

Related note: [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]] · Quiz: [[Lecture 10 - Quiz]]

## Medium

**M1. B** — The lecture is explicit that binary joins are preferred "when we know that the output of the join operator is going to be smaller than its inputs." (A) is about pre-sorting, which matters for Leapfrog Triejoin, not for choosing binary vs. multi-way in general. (C) and (D) aren't the stated criterion.

**M2. B** — The core reframing (§1) is to "think in terms of attributes" rather than whole tables — compare a single attribute across all participating tables at once rather than joining two whole tables, then a third, etc. (A) describes distributed parallelism, a different axis entirely. (C) is false — Leapfrog Triejoin relies on sorted/indexed structures. (D) describes a binary join heuristic, not the multi-way reframe.

**M3. B** — This is the "leapfrog" mechanic itself (§3): an iterator behind the pack jumps forward to the next value ≥ the current max, rather than scanning linearly. (A) and (C) don't match the described behavior; (D) describes nothing in the algorithm.

**M4. C** — Each trie level corresponds to one attribute in the join key (§4), unlike a radix/string trie where levels are digit/character positions. (A), (B), (D) are not what trie levels represent here.

**M5. A** — Umbra's hash trie (§7) stores 64-bit hashes rather than raw attribute values, enabling a cheap first comparison before falling back to full equality checks on collision. (B) is false — a global attribute order is still required. (C) and (D) are not described.

**M6. B** — Per §2, LogicBlox was acquired, key people left, and founded RelationalAI (a Julia-based system). (A), (C), (D) contradict the lecture's account.

**M7. B** — SQL/PGQ (Property Graph Queries), added to the SQL standard, is cited explicitly (§2) as the practical reason WCOJs matter going forward. (A), (C), (D) are real SQL features but not the one discussed here.

## Hard

**H1. B** — Pavlo's own alternative definition (§2): "a worst-case optimal join is one where the run time of the join algorithm is better than all other join algorithms where the query and data represent the worst possible scenario." It is explicitly *not* claimed to be O(log n) (A) or to never materialize anything under any circumstance (C) — it's a worst-case guarantee relative to binary joins, not an absolute, universal-case superiority claim (D).

**H2. B** — The Umbra authors' argument (§6) is about CPU cache thrashing from random jumps across many separate nested hash tables, plus collision-handling overhead per lookup, compared to the greater locality of one binary join's hash table. (A) is factually wrong (hash tables handle integer keys fine — in fact more easily than strings). (C) and (D) are not claims made in the lecture.

**H3. B** — The singleton bit (§8-9) flags a trie level with exactly one entry, letting traversal use a fast-path pointer directly to the bottom rather than building/traversing a full intermediate node. (A), (C), (D) are invented distractors not in the source.

**H4. B** — Lazy expansion (§10) exists because fully materializing nested hash-table/trie structures for every table simultaneously, under a multi-way join over very large tables, would create prohibitive memory pressure — explicitly raised by a student's question and answered this way. (C) correctly describes the *tagged pointer* 48-bit detail (§8) but is not the reason for lazy expansion specifically. (A) and (D) are not stated reasons.

**H5. C** — §11 states explicitly that a real system needs both algorithms available and an optimizer that decides per-join which to use, based on collected statistics/heuristics — directly analogous to choosing among hash/sort-merge/nested-loop binary join algorithms. (A) contradicts the TPC-H benchmark result showing WCOJ losing on ordinary joins. (B) contradicts the lecture's whole premise that WCOJs are valuable for some queries. (D) is not proposed anywhere in the lecture.

**H6. B** — §13's benchmark explicitly shows Neo4j "crushed" (on a log scale) by both Umbra-with-hash-trie and an extended DuckDB with SQL/PGQ + WCOJ support, despite Neo4j's much larger funding/brand recognition — attributed to the relational engines bringing decades of orthogonal optimizations (vectorization, compression, better join algorithms) that Neo4j's dedicated-but-less-optimized vertex/edge structures lack. (A) is the opposite of what the benchmark shows. (C) and (D) are not stated.

**H7. B** — Factorization (§12) stores unique values plus a counter recording how many times a tuple would have appeared, instead of materializing every duplicate. (A), (C), (D) misdescribe the mechanism — nothing about factorization involves hashing away original values or keeping only first/last occurrences.

## Very Hard

**V1. B** — The lecture's heuristic reasoning (§11) treats a PK/FK join as a *local* safety signal for *that specific join step* — it tells you that one particular join won't expand its own intermediate beyond the fact-table side's cardinality. It says nothing about the other three edges in a 4-cycle, each of which could independently still be a non-key, low-selectivity join capable of causing blowup through the cycle as a whole. Treating the presence of *any* PK/FK edge as blanket protection for the entire cyclic query (A) misapplies a per-join heuristic to the whole query; (C) and (D) are not supported by anything in the lecture — WCOJs handle arbitrary join graphs, and performance is not "guaranteed identical" between algorithms.

**V2. B** — Combining §8 (tagged pointers enabling cheap deferred allocation) and §10 (lazy expansion tying allocation to what's actually touched): the eager approaches (EmptyHeaded, original Leapfrog Triejoin) must allocate and populate their complete nested data structure regardless of which parts of it the join will ultimately need, which on a highly connected graph like Twitter means an enormous, mostly-unnecessary up-front cost — enough to time out. Umbra's lazy hash trie only expands a path when a traversal actually reaches it, so its allocation cost scales with what's actually used, not the full graph's connectivity. (A) overstates the claim — this is a practical, implementation-level memory-pressure effect demonstrated on one benchmark, not a universal Big-O proof covering every input. (C) and (D) are not supported by the lecture's description.

**V3. C** — The lecture is explicit (§2) that attribute order should put the most selective attributes first specifically to prune/throw away non-matching candidates as early as possible, avoiding wasted comparison work on attributes further down the chosen order. Leaving a highly selective attribute last means the algorithm does extra, ultimately wasted work on the non-selective attributes before ever getting the chance to prune using the selective one — a performance problem, not a correctness one. (A) is false — order affects performance, which is the whole point of needing an optimizer decision here. (B) invents a rule not in the lecture (there's no "must rank least-selective first" requirement — quite the opposite). (D) is wrong — a suboptimal attribute order affects speed, not correctness; the final result set is still correct, just slower to compute.

**V4. C** — A rule keyed only on "is this a self-join" misses the broader, more general cause of blowup the lecture actually identifies (§11): low-selectivity joins on non-key attributes, which can occur between *different* tables, not only within a self-join on one edge table. Such a cross-table, non-key, low-selectivity join would be misclassified as "safe for binary" by a self-join-only rule even though it carries the same blowup risk the lecture warns about. (A) and (B) overstate the rule's correctness/incorrectness in ways not supported — self-joins on edge tables genuinely are one real trigger case the lecture names, so the rule isn't *always* wrong, just incomplete. (D) is an unsupported blanket claim about overall system performance.
