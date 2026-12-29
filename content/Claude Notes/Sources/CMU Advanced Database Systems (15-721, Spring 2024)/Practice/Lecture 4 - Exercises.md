---
title: "Lecture 4 - Exercises"
tags: [practice, exercises, cmu-adb, lecture4]
---

# Lecture 4 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 4 - Exercises - Answers]].

**E1.** You are handed a row-store OLTP engine that uses the pure iterator (Volcano) model, and asked to add a vectorized execution mode for a new analytical workload without rewriting the whole engine. Explain, step by step, what has to change in the `next()` interface and in each operator's internal state, and what stays the same.

**E2.** A colleague claims: "Since the branchless scan trick always removes a branch, it should always be faster than the branching version." Using the lecture's own selectivity-vs-cycles benchmark, design a short experiment (describe the setup, not code) that would prove or disprove this claim, and state what result would falsify it.

**E3.** Trace through the worked `R ⋈ S` query from Section 3/9 of the note under the *push-based* model instead of pull-based. Describe, operator by operator, who invokes whom, where the "first tuple" actually starts, and what has to happen before the probe side of the join can run.

**E4.** Design a selection-vector-based representation for a batch of 8 tuples where a two-stage filter is applied (first `col0 IS NOT NULL`, then `col1 LIKE 'a%'`) and only tuples passing both survive. Walk through what the selection vector looks like after each stage, and explain why the second stage doesn't need to touch `col0`'s already-discarded offsets.

**E5.** The lecture says JIT compilation gets "amazing results" but is "a big pain to maintain and build," so most systems choose pre-compiled parameterized operations instead. Propose a concrete engineering plan (not code) for a small team building a new OLAP engine from scratch, choosing between the two approaches, and justify the choice using the actual tradeoffs named in the lecture (not just "compilation is complex").

**E6.** A teammate wants to represent "which rows survived a filter" using a plain Python/Rust list of booleans (one bool per row in the batch) instead of either a selection vector or a bitmap. Compare this third representation against both options discussed in the lecture — what do you gain, what do you lose, and would Pavlo's stated preference (selection vectors) still apply?
