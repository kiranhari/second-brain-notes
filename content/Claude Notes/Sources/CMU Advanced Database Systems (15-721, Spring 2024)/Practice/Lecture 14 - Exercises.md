---
title: "Lecture 14 — Exercises"
tags: [book-notes, course-notes, exercises]
---

# Lecture 14 — Exercises

Applied, open-ended questions on [[Lecture 14 - Query Optimizer Implementation 2]]. Answers: [[Lecture 14 - Exercises - Answers]].

1. **Groups vs. multi-expressions.** Explain, in your own words, why Cascades needs *both* a "group" concept and a "multi-expression" concept — why wouldn't one of the two alone be enough to avoid Volcano's eager-materialization problem?

2. **Branch-and-bound trace.** Suppose you are joining four tables W, X, Y, Z. You've already found one complete plan with total cost 300. While exploring a different join order, you reach a partial plan — just W ⋈ X, not yet joined with Y or Z — whose cost so far is already 310. Explain exactly why the search can stop exploring this partial plan immediately, citing the specific principle that licenses this, and explain what would have to be true about cost accumulation for this shortcut to be invalid.

3. **Design a memo-table property extension.** The lecture describes the memo table tracking, per multi-expression, the lowest cost *for each distinct set of required physical properties* (e.g., "sorted by column X" vs. no sort requirement). Design (in prose, not code) how you would extend the toy `MemoTable` in `Examples/Lecture14-cascades_memo_dp.py` to track a required-sort-column property alongside cost. What new field(s) would the memo need, and how would a lookup change?

4. **Transformation-count vs. wall-clock timeouts.** A colleague argues that a wall-clock timeout is simpler to implement and "basically the same" as a transformation-count timeout. Construct a concrete scenario (with at least two different system load conditions) that demonstrates why these two timeout strategies can produce *different* query plans for the identical query and data.

5. **Trace a dependent-join unnesting by hand.** Take the query: "For every department, find the employee with the highest salary in that department" (schema: `employees(id, name, dept, salary)`). Write out, step by step, how you would apply the dependent-join technique (Section 11 of the note) to this query — express it as a dependent join, identify what duplicate-elimination scan is needed and on what column, and state what the final flattened join-plus-GROUP-BY plan looks like.

6. **When would you choose GEQO-style randomized search over exhaustive search?** Using the lecture's own stated tradeoffs (Section 9), argue for or against enabling PostgreSQL's GEQO at a *lower* threshold than the default of 12 tables for a specific, named workload you can imagine (e.g., a reporting tool that frequently issues 8-10-way star-schema joins). Be explicit about what you're trading away.
