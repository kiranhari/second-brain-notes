---
title: "Lecture 14 — First-Principles Assignments"
tags: [book-notes, course-notes, first-principles]
---

# Lecture 14 — First-Principles Assignments

Derive and defend, don't just recall. Answers (with model answers, not just verdicts): [[Lecture 14 - First-Principles Assignments - Answers]]. See the note's own "First-principles breakdown" section in [[Lecture 14 - Query Optimizer Implementation 2]] for Claude's own derivation on the main claim — these assignments ask you to do the same kind of reasoning yourself, on related but distinct claims.

## Assignment 1 — Branch-and-bound pruning
1. **Restate the claim in one sentence, with no jargon from the source:** "Once a partially-built plan already costs more than the best fully-built plan found so far, there's no point finishing it."
2. **Name one assumption this claim depends on**, and argue what would happen if that assumption were false.
3. **Identify the ground truths** — the more basic facts that would have to hold for this claim to be true.
4. **Rebuild the argument** from those ground truths in your own words, without using the terms "branch-and-bound," "principle of optimality," or "memo table."
5. **Find the boundary** — describe one realistic cost-model design where this pruning shortcut would stop being valid, or would need to be applied more carefully.

## Assignment 2 — Why a memo table works at all
1. **Restate the claim**: "Remembering the best way to build a sub-piece of a plan, and reusing that answer everywhere the same sub-piece is needed, makes the search faster without changing the final answer."
2. **Name one assumption** this depends on.
3. **Identify the ground truths** about *why* the same sub-piece can legitimately recur across different overall plans.
4. **Rebuild the argument** in plain language.
5. **Find the boundary**: describe a (hypothetical or real) situation where reusing a cached sub-plan's cost would actually be *wrong* — i.e., where the "same" sub-group isn't really interchangeable across different contexts.

## Assignment 3 — Transformation-count timeouts and reproducibility
1. **Restate the claim**: "Timing out an optimizer search by counting transformations, rather than by wall-clock time, keeps the chosen plan independent of how busy the machine happens to be."
2. **Name one assumption** behind this claim — something about *what a "transformation" actually costs* that has to be true for transformation-count to be a meaningful proxy at all.
3. **Identify the ground truths.**
4. **Rebuild the argument** in plain language.
5. **Find the boundary**: describe a scenario where even a transformation-count-based timeout could still produce different plans for the same query/data across two different runs.

## Assignment 4 — Why hand-written decorrelation rules don't scale
1. **Restate the claim**: "A fixed list of hand-written rules for unnesting correlated subqueries will always have gaps, no matter how many rules you add."
2. **Name one assumption** this claim depends on, regarding the *structure* of SQL's subquery/predicate combinations.
3. **Identify the ground truths** about combinatorics that make this true (or not).
4. **Rebuild the argument** in plain language, without referencing SQL Server's specific "22 rules" by name.
5. **Find the boundary**: is there a point at which a rule-based approach genuinely *would* be complete (e.g., a sufficiently restricted SQL dialect)? Describe what would have to be true about the dialect for that to hold.

## Assignment 5 — Why randomized search is a real engineering tradeoff, not a free win
1. **Restate the claim**: "Randomized/genetic query-plan search sounds appealing in theory, but in practice almost nobody uses it outside one narrow, size-gated case."
2. **Name one assumption** behind why genetic search isn't simply strictly worse — i.e., what has to be true about large join-order spaces for genetic search to ever be worth considering at all.
3. **Identify the ground truths** about the "engineering cost" the lecture mentions (correctness-preserving guardrails) — what, specifically, makes this costly to build and maintain?
4. **Rebuild the argument** in plain language.
5. **Find the boundary**: describe the conditions under which you personally would recommend a team actually adopt genetic/randomized search for their optimizer, given everything in this lecture.
