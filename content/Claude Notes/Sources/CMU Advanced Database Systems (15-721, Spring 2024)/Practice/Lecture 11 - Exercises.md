---
title: "Lecture 11 - Exercises"
tags: [exercises, database-systems, udf, course-notes]
---

# Lecture 11 — Exercises

Open-ended exercises for [[Lecture 11 - User-Defined Function Optimizations]]. No answers here — see [[Lecture 11 - Exercises - Answers]].

1. A colleague proposes: "we don't need UDF inlining at all — just compile every UDF to native machine code and it'll be fast." Explain, using the three concrete problems the lecture identifies (selectivity/cost blindness, parallelization failure, dynamic SQL), exactly which of these compilation alone fails to solve, and why.

2. Walk through, in your own words, what Froid's five-step process would produce for a UDF that takes a single integer `n`, declares a variable `result`, sets `result = n * 2` if `n` is positive and `result = 0` otherwise, then returns `result`. Describe the SQL form each step would produce, without writing full formal relational algebra.

3. The lecture shows that calling a UDF directly in Postgres was faster than the German group's recursive-CTE inlined version, for one small live demo. Design an experiment (describe it in words) that would let you determine whether this result generalizes — i.e., whether inlining is a net loss on Postgres specifically because of table size, UDF complexity, or something else entirely.

4. The lecture's batching approach stores UDF "variables" as columns in a shared temporary state table, one row per input tuple. Describe what would need to change in this design if the same UDF needed to maintain a value that depends on the *previous* row's final state (e.g., a running total across all input rows, not independent per row) — is state-table batching, as described in the lecture, naturally suited to this case? Why or why not?

5. Using the ProcBench cross-engine comparison table (Section 8), explain why "the database supports UDF inlining" and "a UDF-heavy workload will run fast on this database" are not the same claim. Give a concrete scenario (not from the lecture) where a database could technically support inlining yet still deliver poor performance on a real UDF-heavy workload.

6. The lecture frames this lecture's UDF-inlining philosophy ("embed application logic inside the database") as the opposite of next lecture's Arrow-based philosophy ("embed the database inside your application"). Pick a concrete, realistic data-processing task and argue which philosophy would serve it better, and under what conditions your answer would flip.
