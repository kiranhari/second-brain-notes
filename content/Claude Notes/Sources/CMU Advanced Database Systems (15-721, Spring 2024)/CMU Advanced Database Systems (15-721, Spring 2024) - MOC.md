---
title: "CMU Advanced Database Systems (15-721, Spring 2024) - MOC"
tags: [moc, book-notes, databases, course-notes]
---

# CMU Advanced Database Systems (15-721, Spring 2024) — Map of Content

*CMU 15-721, Spring 2024* — Andy Pavlo's graduate course on building modern OLAP database systems, taught as a literature tour backing a semester-long five-component Rust database project. Status: **complete** — all 22 lectures the public playlist actually contains (Lecture 0 through Lecture 22; **Lecture 16 does not exist in the public playlist** and is skipped throughout this vault, not lost).

## Why this matters (one course, eight arcs)
The course is not a flat list of 22 independent talks — it is a dependency chain. Logistics frame the project → one overview lecture sets the shared architecture vocabulary → formats/encoding decide what bytes look like on disk → execution-acceleration lectures (4-8) decide how fast a single node can chew through those bytes → joins (9-10) and UDFs/networking (11-12) are specific hard sub-problems inside execution → the optimizer arc (13-15) decides which plan even gets executed → the real-systems arc (17-22) is six case studies of real companies combining all of the above under real economic constraints.

## How the lectures build on each other

```mermaid
flowchart TD
    L0[L0: Course Logistics] --> L1[L1: Modern OLAP Overview]
    L1 --> L2[L2: Formats & Encoding Pt.1]
    L2 --> L3[L3: Formats & Encoding Pt.2]
    L1 --> L4[L4: Query Execution Pt.1]
    L4 --> L5[L5: Query Execution Pt.2]
    L5 --> L6[L6: SIMD Vectorization]
    L5 --> L7[L7: JIT Compilation]
    L6 -.Amdahl's-Law caveat shared.-> L7
    L4 --> L8[L8: Scheduling & Coordination]
    L8 --> L9[L9: Parallel Hash Join]
    L9 --> L10[L10: Multi-Way / WCO Joins]
    L5 --> L11[L11: UDF Optimizations]
    L11 --> L12[L12: Networking Protocols]
    L1 --> L13[L13: Optimizer Impl. 1]
    L13 --> L14[L14: Optimizer Impl. 2]
    L14 --> L15[L15: Optimizer Impl. 3]

    subgraph REAL["Real production systems — each applies the arcs above"]
        L17[L17: BigQuery / Dremel]
        L18[L18: Databricks Photon]
        L19[L19: Snowflake]
        L20[L20: DuckDB]
        L21[L21: Yellowbrick]
        L22[L22: Redshift]
    end

    L2 -.format choices.-> REAL
    L3 -.format choices.-> REAL
    L6 -.vectorization.-> L18
    L6 -.vectorization.-> L20
    L7 -.compilation.-> L18
    L7 -.compilation.-> L22
    L8 -.scheduling/shuffle.-> L17
    L8 -.scheduling/shuffle.-> L19
    L13 -.optimizer design.-> L19
    L14 -.optimizer design.-> L19
    L12 -.networking/kernel-bypass.-> L21
    L9 -.hash join.-> REAL
    L17 -.Dremel's disaggregation precedes.-> L19
    L17 -.Dremel's disaggregation precedes.-> L20
    L19 -.commercial proof point precedes.-> L22
```

## By arc

### (a) Course logistics
| Lecture | One-line summary | Note |
|---|---|---|
| 0 | Project-driven course framing: five-component Rust OLAP system built atop this semester's research literature | [[Lecture 0 - Course Overview and Logistics]] |

### (b) OLAP systems overview
| Lecture | One-line summary | Note |
|---|---|---|
| 1 | Shared-disk won for engineering/operational flexibility, not raw speed; canonical six-part system architecture introduced | [[Lecture 1 - Modern OLAP Database Systems]] |

### (c) Data formats & encoding
| Lecture | One-line summary | Note |
|---|---|---|
| 2 | PAX columnar layout (Parquet/ORC) plus lightweight encodings (dictionary encoding above all) beat heavyweight compression because CPU decode time, not I/O, is the bottleneck | [[Lecture 2 - Data Formats and Encoding, Part 1]] |
| 3 | Newer, CPU-bound-era encodings (BtrBlocks adaptive cascades, FastLanes SIMD-first reordering, bit-slicing) plus deeper Dremel-style record shredding | [[Lecture 3 - Data Formats and Encoding, Part 2]] |

### (d) Query execution acceleration
| Lecture | One-line summary | Note |
|---|---|---|
| 4 | Iterator vs. materialization vs. vectorized data movement, and pull vs. push control flow, determine whether the CPU can run a plan efficiently at all | [[Lecture 4 - Query Execution and Processing, Part 1]] |
| 5 | Parallelism via cloned operators + exchange operators; late materialization of Arrow-shaped batches; expression evaluation as precompiled calls, not tree-walks | [[Lecture 5 - Query Execution and Processing, Part 2]] |
| 6 | SIMD applies one instruction to many tuples at once, but Amdahl's Law and AVX-512 downclocking bound the real-world win | [[Lecture 6 - Vectorized Query Execution Using SIMD]] |
| 7 | JIT/transpiled code generation removes interpretation overhead, at the cost of paying compile time somewhere and losing human-readable generated code | [[Lecture 7 - JIT Query Compilation and Code Generation]] |
| 8 | Every scheduler (HyPer morsels, Umbra's stride scheduler, SAP HANA) answers the same tension: simple static assignment vs. straggler-resistant dynamic assignment | [[Lecture 8 - Query Scheduling and Coordination]] |

### (e) Joins
| Lecture | One-line summary | Note |
|---|---|---|
| 9 | Parallel hash join (partition/build/probe) trades engineering complexity for cache/NUMA locality — but hash join is rarely more than 10-15% of total query time anyway | [[Lecture 9 - Parallel Hash Join Algorithms]] |
| 10 | Worst-case-optimal joins (Leapfrog Triejoin, Umbra's hash-trie) avoid binary-join intermediate-result blowup, but lose to ordinary binary joins on data that doesn't blow up | [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]] |

### (f) UDFs & networking
| Lecture | One-line summary | Note |
|---|---|---|
| 11 | Scalar UDFs are opaque to the optimizer; Froid/SSA-CTE inlining and CMU's state-table batching convert row-at-a-time logic into something the cost-based optimizer can reason about | [[Lecture 11 - User-Defined Function Optimizations]] |
| 12 | Getting results out of the database is often costlier than running the query; fix is sending Arrow batches directly instead of forcing columnar data through row-oriented ODBC/JDBC wire formats | [[Lecture 12 - Database Networking Protocols]] |

### (g) Query optimizer implementation
| Lecture | One-line summary | Note |
|---|---|---|
| 13 | Join ordering is NP-hard, so every real optimizer is a search problem under a time budget: heuristics → System R dynamic programming → Cascades-style optimizer generators | [[Lecture 13 - Query Optimizer Implementation 1]] |
| 14 | Cascades groups/multi-expressions plus a memo-backed branch-and-bound search avoid re-costing sub-plans; Neumann's dependent join turns correlated subqueries into ordinary joins | [[Lecture 14 - Query Optimizer Implementation 2]] |
| 15 | Adaptive query optimization (reversion, plan stitching, replanning, parametric optimization) is every technique's different answer to "my cardinality estimate was wrong — now what" | [[Lecture 15 - Query Optimizer Implementation 3]] |

### (h) Real production systems taxonomy
| Lecture | One-line summary | Note |
|---|---|---|
| 17 | BigQuery/Dremel's custom in-memory shuffle service is what lets it do fine-grained mid-query adaptive optimization classic parallel databases never could | [[Lecture 17 - Google BigQuery and Dremel]] |
| 18 | Photon is a narrow, JNI-bridged vectorized C++ library surgically injected into Spark SQL — precompiled primitives chosen over JIT specifically to dodge debugging/hiring costs | [[Lecture 18 - Databricks Photon and Spark SQL]] |
| 19 | Snowflake proved shared-disk could dominate commercially: aggressive worker-side caching, PAX micro-partitions, a Cascades optimizer that assumes stale statistics, kill-and-restart over fault tolerance | [[Lecture 19 - Snowflake Data Warehouse Internals]] |
| 20 | DuckDB packages the same modern-OLAP techniques into a single-process embedded library, trading horizontal scale-out for zero network hops and radical ease of adoption | [[Lecture 20 - DuckDB Embedded Database System]] |
| 21 | Yellowbrick rewrote its own allocator, scheduler, drivers, and network protocol from scratch to re-earn the hardware performance its cloud shared-disk migration gave up | [[Lecture 21 - Yellowbrick Data Warehouse System]] |
| 22 | Redshift re-engineered a licensed Postgres fork for a decade using nearly every technique this course named elsewhere, while Pavlo's closing argument is that OLAP internals are now commoditized | [[Lecture 22 - Amazon Redshift Data Warehouse System]] |

## Vault structure built

```
Claude Notes/Sources/CMU Advanced Database Systems (15-721, Spring 2024)/
  Lecture 0-22 - <Title>.md            22 unit notes (no Lecture 16 — not in the public playlist)
  CMU ... - MOC.md                      (this file)
  CMU ... - Cheat Sheet.md              one-page-per-lecture quick reference (parallel build)
  CMU ... - Links.md                    every external source cited, by lecture
  CMU ... - Canvas.canvas               skimmable visual board, chapter gists (parallel build)
  Flashcards/
    CMU ... - Flashcards.md             shared spaced-repetition deck, all 22 lectures
  Practice/
    Lecture N - Exercises.md / - Answers.md                        126 files total:
    Lecture N - Quiz.md / - Answers.md                             6 per lecture x 21 lectures
    Lecture N - First-Principles Assignments.md / - Answers.md     (Lecture 0 has fewer — logistics-only)
  Examples/
    LectureN-<demo-name>.py             21 worked demo scripts (no Examples/ for Lecture 0 — no technical content to demo)
```

Per lecture 1-22: **6 Practice files** (Exercises + Answers, Quiz + Answers, First-Principles Assignments + Answers) and **1 worked demo script** in `Examples/`. Lecture 0 is logistics-only, so it has Practice files but no `Examples/` demo.

## Flashcards, Links, Cheat Sheet, Canvas
- [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards|CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]] — the shared spaced-repetition deck, all 22 lectures.
- [[CMU Advanced Database Systems (15-721, Spring 2024) - Links]] — every external source cited, organized by lecture.
- [[CMU Advanced Database Systems (15-721, Spring 2024) - Cheat Sheet]] — one-page-per-lecture quick reference (built in parallel; linked here by its expected filename).
- `CMU Advanced Database Systems (15-721, Spring 2024) - Canvas.canvas` — curated visual skim board with chapter gists (built in parallel; linked here by its expected filename).

## Study Plan
[[CMU Advanced Database Systems (15-721, Spring 2024) - Study Plan]] — a 28-week, 3-5 hour/week, full-stack-review plan for general mastery, organized by the 8 arcs above rather than a flat lecture march, with per-arc consolidation weeks and a final mastery checkpoint.

## Open decisions carried across lectures
Consolidated from each lecture's own "Questions / things to decide for your own vault" section — not new, just gathered in one place:

- **Cross-reference / index notes repeatedly proposed but not yet built**, each gated on more of the arc existing:
  - A running index of which named production systems (Snowflake, Redshift, BigQuery, Databricks, Yellowbrick) get a dedicated later lecture (flagged from L1 on).
  - An Apache Arrow cross-lecture note, given how often it recurs as "the answer" (flagged in L12).
  - A side-by-side comparison table across the real-systems arc (L17-22) on shared axes — shuffle or no shuffle, statistics philosophy, failure-recovery granularity (flagged in L19, L21).
  - A search/pruning-under-combinatorial-explosion cross-reference tying L13-15's join-ordering search together (flagged in L13).
  - A kernel-bypass/unikernel cross-reference between L12 and L21 (flagged in L21).
  - A "quietly retired vendor feature" tracker (AQUA in L22, S3 Select in L1) (flagged in L22).
  - A Photon-vs-Snowflake "inject into legacy runtime vs. build from scratch" comparison (flagged in L18).
  - A DuckDB-vs-BigQuery/Snowflake "table stakes" checklist placement (flagged in L20).
- **`Examples/` follow-up extensions proposed but not built**, mostly gated on a later lecture or toolchain existing: a real sorted-list leapfrog join demo (L10), a UDF-inlining SQL rewrite demo (L11), a socket-level networking benchmark (L12), a dependent-join worked trace (L14), a frame-of-reference encoder demo (L2), a real-AVX-intrinsics FastLanes demo (L3), SIMD-aware extensions to the L4/L5 execution demos (L4, L5), a NUMA-cost-model extension to the scheduling demo (L8), and an open-addressing hash table for the join demo (L9).
- **Standing-convention questions** (your call, not yet decided): whether to keep flagging post-lecture technique adoption status (L2, L3); whether to keep citing current practitioner discussion in "community perspective" sections (L17, L18); whether to track benchmark-transparency across the real-systems arc (L21).
- **Backlink housekeeping**: annotate L1's brief Redshift mention with a backlink now that L22 exists (flagged in L22).

## The recurring theme
**"Theoretically better" keeps losing to "what actually ships" under real engineering and economic constraints — and by the end of the course, the resulting techniques have become commoditized.** This surfaces explicitly and repeatedly: shared-disk beats shared-nothing despite being slower, because of operational flexibility (L1); Photon chose precompiled vectorized primitives over JIT specifically to avoid debugging/hiring costs, not because JIT is worse (L18); Yellowbrick's 100x/500x component-level wins only bought a ~20% end-to-end result (L21); Snowflake's kill-and-restart approach only makes sense once you accept fault-tolerance infrastructure has a real cost that must be justified by an actual failure rate (L19); and the course's own closing argument in L22 is that every technique catalogued this semester — vectorization, compilation, caching, hardware acceleration — is now table stakes, with the real differentiator having shifted to front-end experience and optimizer quality.

## A recurring first-principles insight
**A component-level speedup rarely translates proportionally into an end-to-end win — Amdahl's Law keeps reappearing as the thing vendor benchmarks obscure.** SIMD's 2.3x hashing win doesn't scale to full-query speedups (L6); hash join optimization targets a stage that's only 10-15% of total query time (L9); Yellowbrick's headline multipliers (100x allocator, 500x scheduler, 3x S3 client) compress into a modest ~20% network win end-to-end (L21). The lesson repeated across lectures: read any vendor's component-level number as a ceiling on a slice of the problem, never as the expected system-wide result.

## Related
[[CMU Advanced Database Systems (15-721, Spring 2024) - Links]] · [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards|CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]]
