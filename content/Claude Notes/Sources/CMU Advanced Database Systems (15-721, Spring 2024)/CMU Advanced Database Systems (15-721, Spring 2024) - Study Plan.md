---
title: "CMU Advanced Database Systems (15-721, Spring 2024) - Study Plan"
tags: [book-notes, study-plan, database-systems]
---

# CMU Advanced Database Systems (15-721, Spring 2024) — Study Plan

**Goal:** general mastery / long-term retention. **Timeline:** open-ended, no deadline (~28 weeks / ~6-7 months at this pace, adjust freely). **Pace:** 3-5 hours/week. **Starting point:** mostly new material across all 22 lectures. **Review intensity:** full stack — quiz, exercises, flashcards, and first-principles assignments all get scheduled review, not just a lighter quiz-only pass.

This plan follows the course's own 8 arcs (same grouping as the [[CMU Advanced Database Systems (15-721, Spring 2024) - MOC|MOC]]) rather than a flat lecture-by-lecture march, and ends each arc with a consolidation/review week rather than piling review onto the week a new lecture lands — at 3-5 hours/week, a new ~70-90 minute lecture plus its full practice stack (exercises, quiz, first-principles assignments) already fills most of a week's budget.

```mermaid
timeline
    title CMU 15-721 — 28-week plan (3-5 hrs/week, full-stack review)
    Weeks 1-3   : L0+L1 Course overview & OLAP survey : L2-3 Data formats/encoding : Review Arc a-c
    Weeks 4-9   : L4-8 Execution models, SIMD, JIT, scheduling : Review Arc d
    Weeks 10-12 : L9-10 Joins : Review Arc e
    Weeks 13-15 : L11-12 UDFs, networking : Review Arc f
    Weeks 16-19 : L13-15 Query optimizer implementation : Review Arc g
    Weeks 20-27 : L17-22 Real systems taxonomy : Review Arc h
    Week 28     : Final mastery checkpoint
```

## Phase / calendar table

| Week | Units to read | Practice this week | Phase goal |
|---|---|---|---|
| 1 | [[Lecture 0 - Course Overview and Logistics]], [[Lecture 1 - Modern OLAP Database Systems]] | Lecture 1's Exercises + full Quiz + First-Principles Assignments (Lecture 0 has no practice — pure logistics) | Get the course's five-project frame and a survey-level map of how real OLAP systems differ (shared-nothing vs. shared-disk, Lakehouse vs. warehouse) |
| 2 | [[Lecture 2 - Data Formats and Encoding, Part 1]] | Exercises + Quiz + First-Principles Assignments for Lecture 2 | Columnar storage models (NSM/DSM/PAX) and the encoding schemes (dictionary, RLE, bit-packing) everything later builds on |
| 3 | [[Lecture 3 - Data Formats and Encoding, Part 2]] | Exercises + Quiz + First-Principles Assignments for Lecture 3; **spaced review:** re-skim Lecture 1, redo its Medium+Hard quiz tier cold | Modern lightweight-compression techniques (Dremel shredding, BtrBlocks, FSST, roaring bitmaps, FastLanes) |
| 4 | [[Lecture 4 - Query Execution and Processing, Part 1]] | Exercises + Quiz + First-Principles Assignments for Lecture 4 | Iterator/Volcano vs. vectorized execution models |
| 5 | [[Lecture 5 - Query Execution and Processing, Part 2]] | Exercises + Quiz + First-Principles Assignments for Lecture 5; **spaced review:** re-skim Lecture 2-3, redo their Medium tier cold | Parallel execution, exchange operators, string/expression fast paths |
| 6 | [[Lecture 6 - Vectorized Query Execution Using SIMD]] | Exercises + Quiz + First-Principles Assignments for Lecture 6 | SIMD lanes, masking/predication, why auto-vectorization has limits |
| 7 | [[Lecture 7 - JIT Query Compilation and Code Generation]] | Exercises + Quiz + First-Principles Assignments for Lecture 7; **spaced review:** re-skim Lecture 4, redo its Hard tier cold | Compiled (HyPer-style) execution vs. vectorized interpretation — when each wins |
| 8 | [[Lecture 8 - Query Scheduling and Coordination]] | Exercises + Quiz + First-Principles Assignments for Lecture 8 | Task scheduling, morsel-driven parallelism, the straggler problem |
| 9 | — (no new lecture) | **Arc d consolidation:** redo the Very Hard quiz tier for Lectures 4-8 cold; re-skim all five "Core concepts" tables; review Lectures 4-8 flashcards (`#flashcards/cmu-adb/lec4` through `lec8`) | Consolidate the entire execution-acceleration arc (iterator→vectorized→SIMD→compiled→scheduled) into one coherent mental model before moving to joins |
| 10 | [[Lecture 9 - Parallel Hash Join Algorithms]] | Exercises + Quiz + First-Principles Assignments for Lecture 9 | Radix partitioning, build/probe phases, NUMA-aware hash join design |
| 11 | [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]] | Exercises + Quiz + First-Principles Assignments for Lecture 10; **spaced review:** re-skim Lecture 9, redo its Hard tier cold | Why binary join trees can be asymptotically suboptimal; worst-case-optimal joins |
| 12 | — (no new lecture) | **Arc e consolidation:** redo Very Hard tier for Lectures 9-10 cold; review their flashcards | Lock in the joins arc before UDFs/networking |
| 13 | [[Lecture 11 - User-Defined Function Optimizations]] | Exercises + Quiz + First-Principles Assignments for Lecture 11 | Why UDFs defeat optimizer/vectorization reasoning, and how inlining/batching fix it |
| 14 | [[Lecture 12 - Database Networking Protocols]] | Exercises + Quiz + First-Principles Assignments for Lecture 12; **spaced review:** re-skim Lecture 11, redo its Hard tier cold | Wire-protocol design, binary vs. text, columnar result transmission |
| 15 | — (no new lecture) | **Arc f consolidation:** redo Very Hard tier for Lectures 11-12 cold; review their flashcards; **30-day-equivalent review:** re-skim Lectures 4-5, redo one Medium-tier quiz question per lecture from memory | Close out the "core execution techniques" half of the course before the optimizer arc |
| 16 | [[Lecture 13 - Query Optimizer Implementation 1]] | Exercises + Quiz + First-Principles Assignments for Lecture 13 | Why query optimization is a search problem under a time budget (NP-completeness of join ordering); Cascades vs. System R |
| 17 | [[Lecture 14 - Query Optimizer Implementation 2]] | Exercises + Quiz + First-Principles Assignments for Lecture 14; **spaced review:** re-skim Lecture 13, redo its Hard tier cold | Memo tables, branch-and-bound search, randomized/genetic search (PostgreSQL GEQO) |
| 18 | [[Lecture 15 - Query Optimizer Implementation 3]] | Exercises + Quiz + First-Principles Assignments for Lecture 15 (shorter lecture, lighter load this week) | Adaptive query optimization — reversion, replanning, proactive reoptimization |
| 19 | — (no new lecture) | **Arc g consolidation:** redo Very Hard tier for Lectures 13-15 cold; review their flashcards | Consolidate the full optimizer-implementation arc before the real-systems tour |
| 20 | [[Lecture 17 - Google BigQuery and Dremel]] | Exercises + Quiz + First-Principles Assignments for Lecture 17; **spaced review:** re-skim Lecture 3 (Dremel shredding mechanics this lecture builds on), redo one question cold | First system in the taxonomy: BigQuery's shuffle-based execution architecture |
| 21 | [[Lecture 18 - Databricks Photon and Spark SQL]] | Exercises + Quiz + First-Principles Assignments for Lecture 18; **spaced review:** re-skim Lectures 6-7 (vectorization/JIT this lecture applies), redo one question each cold | Photon's native vectorized engine replacing Spark's JVM execution |
| 22 | [[Lecture 19 - Snowflake Data Warehouse Internals]] | Exercises + Quiz + First-Principles Assignments for Lecture 19; **spaced review:** re-skim Lecture 1's Snowflake survey section | Micro-partitions, virtual warehouses, multi-cluster elasticity |
| 23 | [[Lecture 20 - DuckDB Embedded Database System]] | Exercises + Quiz + First-Principles Assignments for Lecture 20 | Embedded/in-process OLAP design vs. the distributed cloud warehouses just covered |
| 24 | [[Lecture 21 - Yellowbrick Data Warehouse System]] | Exercises + Quiz + First-Principles Assignments for Lecture 21; **spaced review:** re-skim Lecture 12 (networking protocols — Yellowbrick's custom UDP stack applies it), redo one question cold | Appliance-to-cloud migration, and why Yellowbrick rewrote its own storage-access stack |
| 25 | [[Lecture 22 - Amazon Redshift Data Warehouse System]] | Exercises + Quiz + First-Principles Assignments for Lecture 22 (final lecture) | Leader/compute-node architecture; the course's closing "OLAP internals are now commoditized" thesis |
| 26 | — (no new lecture) | **Arc h consolidation:** redo Very Hard tier for Lectures 17-22 cold; review their flashcards | Consolidate the full real-systems taxonomy — be able to say, for each of the 6 systems, what it does differently and why |
| 27 | — (no new lecture) | **Full-course 30-day-equivalent review:** redo one Hard-tier question per lecture, cold, across all 22 lectures (spread across the week — roughly 3-4 lectures/day); flag any lecture where you can't answer its Medium tier cleanly and re-skim just that lecture's "Core concepts" table | Surface genuine gaps before the final checkpoint, while there's still a week to patch them |
| 28 | — (no new lecture) | **Final mastery checkpoint** (see below) | Confirm the whole course holds together as one system, not 22 disconnected lectures |

## Final mastery checkpoint (Week 28)

One consolidated session, done after every lecture and every arc-consolidation week above:
1. **Very Hard tier, all 22 lectures.** Go through every lecture's Quiz.md Very Hard section cold, lecture by lecture, without re-reading the note first. Grade yourself against the Answers file afterward, not question-by-question as you go.
2. **The toughest First-Principles Assignments.** Pick the single hardest-feeling assignment from each of the 8 arcs (one per arc, 8 total) and write out a full answer cold, then compare against the Answers file. These are the assignments that test whether you can derive a lecture's central claim from fundamentals, not just recall it — the real test of "general mastery."
3. **Cross-arc synthesis check**, since this course is explicitly more about how techniques fit together than any one technique alone (per Lecture 0's framing of the final exam): for each of the 6 real systems in Lectures 17-22, name which specific techniques from Lectures 2-15 it actually uses, and which it skips or does differently — the [[CMU Advanced Database Systems (15-721, Spring 2024) - Cheat Sheet|Cheat Sheet]]'s "if you're trying to do X, see technique Y" table is a useful cross-check here, not a crutch to read from during the exercise itself.
4. If any of the three steps above expose a real gap (not just a slow recall, but a wrong answer), re-skim that lecture's note in full and redo its Hard-tier quiz once more a few days later — don't consider the course "mastered" until a cold pass succeeds.

## Notes on this plan

- **Why weekly, not daily, spacing.** The source skill recommends spaced checkpoints at roughly 1/3/7/14/30 days after first reading a unit. At a 3-5 hour/week, once-weekly cadence, the natural unit of spacing is the week itself: "redo last week's quiz cold" approximates the 7-day checkpoint, and the end-of-arc consolidation weeks (every 3-6 lectures) approximate the 14-30 day checkpoints without requiring a daily study habit this plan isn't assuming you have.
- **Lecture 15 is intentionally light** (it's roughly half the length of the other lectures, and Lecture 16 doesn't exist in the public playlist) — Week 18's load is lower than its neighbors by design, not an oversight.
- **If 3-5 hours/week turns out to be too slow or too fast**, the arc structure (not the week numbers) is the part worth keeping — compress or stretch each arc's block proportionally rather than re-deriving the whole plan.
- **Full-stack review** means every lecture's Exercises, Quiz, and First-Principles Assignments all eventually get redone cold at least once (via the spaced-review and consolidation weeks above) — if time gets tight, drop Exercises re-dos first (they're the most open-ended and slowest to grade yourself on) before dropping Quiz or First-Principles re-dos.

## Related
- MOC: [[CMU Advanced Database Systems (15-721, Spring 2024) - MOC]]
- Cheat Sheet: [[CMU Advanced Database Systems (15-721, Spring 2024) - Cheat Sheet]]
- Flashcards: [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]]
- Links: [[CMU Advanced Database Systems (15-721, Spring 2024) - Links]]
