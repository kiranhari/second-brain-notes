---
title: "Lecture 13 - Exercises"
tags: [exercises, database-systems, query-optimization, course-notes]
---

# Lecture 13 — Exercises

For [[Lecture 13 - Query Optimizer Implementation 1]]. No answers here — see [[Lecture 13 - Exercises - Answers]].

1. **Trace System R's bottom-up search on a 4-table join.** Suppose you have tables W, X, Y, Z to join, and the optimizer has already independently chosen an access method for each (per Section 10). Explain, step by step, how the bottom-up dynamic-programming search would proceed from the base tables up to the final joined result, including what gets discarded at each level and why. Then explain precisely why this same search strategy cannot also decide, mid-search, to push a filter predicate further down the tree if it discovers a benefit to doing so.

2. **Design a heuristic rule that would have helped (or hurt) Ingres's single-value-query rewriting approach.** Given Section 6's description of how 1970s Ingres decomposed a multi-table query into a chain of single-tuple queries re-planned on every iteration, propose one concrete heuristic rule a modern engineer might add to speed this up — and then argue whether adding that rule would break the "adaptive-by-accident" property the lecture credits this approach with.

3. **Explain why a hash join "loses" a sort-merge join in Section 11's example, then changes its mind.** Walk through, in your own words, why System R's dynamic-programming search would pick a hash join based on cost alone, and then explain the exact two numbers that get compared at the very end to decide whether to actually keep the hash join (plus an explicit sort) or revert to the sort-merge join instead.

4. **You are extending OPD (this course's DataFusion-based optimizer project) with a new rule that rewrites `WHERE x = x` into `WHERE x IS NOT NULL`.** Using Section 18's four Cascades design ideas, decide: (a) should this rule's application be remembered in search history, or discarded immediately after firing (per idea 4)? (b) should it be implemented using the same rule engine CockroachDB uses for WHERE-clause expressions (per idea 3), or kept as a separate pass? Justify both answers using the lecture's own reasoning.

5. **A classmate claims "unified search is strictly better than stratified search, so Cascades-based systems should never use a heuristic pre-pass."** Using Pavlo's own description of Microsoft's actual SQL Server implementation (Section 14), construct the strongest counter-argument you can, grounded in the lecture's content rather than in general software-engineering intuition.

6. **Design a minimal memo-table schema (as a sketch, not code) for a 3-table join search that also needs to track a required physical property (sorted output).** Specify what fields each memo entry needs so that the search can correctly distinguish "the cheapest plan overall" from "the cheapest plan that also satisfies the sort requirement" — the exact gap Section 11 says System R originally handled as an afterthought.
