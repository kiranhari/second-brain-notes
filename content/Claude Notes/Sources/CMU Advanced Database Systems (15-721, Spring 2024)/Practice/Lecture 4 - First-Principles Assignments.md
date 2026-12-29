---
title: "Lecture 4 - First-Principles Assignments"
tags: [practice, first-principles, cmu-adb, lecture4]
---

# Lecture 4 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 4 - First-Principles Assignments - Answers]].

## Assignment 1 — "Vectorized execution is just materialization with extra steps"
Claim to interrogate: **"Since both the materialization model and the vectorized model return more than one tuple per `next()` call, vectorization is really just materialization with an arbitrary batch-size cap bolted on."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about cache sizing, pipelining, and LIMIT/early-termination behavior that would have to hold for "a batch size cap" to be the *whole* story.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology.
5. Find the boundary — describe a realistic query (think about sorting, aggregation, or a LIMIT clause) where the "just a capped materialization" framing breaks down and the two models genuinely diverge in behavior.

## Assignment 2 — "Branchless code is always better for the CPU"
Claim to interrogate: **"Removing a branch always helps performance, because branch misprediction is expensive and branchless code has no branches to mispredict."**
1. Restate this claim plainly, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths about branch predictor accuracy and selectivity that this claim quietly relies on.
4. Rebuild the argument in plain language, independent of the lecture's own terms.
5. Find the boundary — using the lecture's own cited benchmark (branching vs. branchless cycles-per-tuple as a function of selectivity), name the specific selectivity regime where this claim is false, and explain mechanically why.

## Assignment 3 — "Push-based execution is strictly better than pull-based"
Claim to interrogate: **"Because push-based execution enables operator fusion and keeps data in registers longer, it is strictly better than pull-based execution."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what specifically gives push-based execution its performance advantage, versus what is merely *correlated* with push-based implementations in practice).
3. Identify the ground truth about what operator fusion actually requires (JIT compilation or pre-compiled function-pointer arrays) versus what the push/pull distinction alone guarantees.
4. Rebuild the argument in your own words.
5. Find the boundary — name one specific operator or query shape (hint: something requiring two simultaneous iterators, or a LIMIT clause) where pull-based execution has a genuine, not merely incidental, advantage.

## Assignment 4 — "Selection vectors are always better than bitmaps"
Claim to interrogate: **"Since the lecture says current research shows selection vectors are faster, selection vectors should always be used instead of bitmaps when representing filtered rows in a batch."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truth about *what kind of instruction* (e.g., AVX-512 masked operations) can directly consume a bitmap but not a selection vector, and what that implies about hardware-dependence in this claim.
4. Rebuild the argument from that ground truth, independent of the lecture's own terms.
5. Find the boundary — describe a realistic scenario (hint: think about selectivity, SIMD instruction set availability, or batch size) where a bitmap would plausibly outperform a selection vector despite the lecture's stated literature consensus.

## Assignment 5 — "Code specialization eliminates all runtime type dispatch"
Claim to interrogate: **"Once a database system knows every column's type from the catalog, it can fully eliminate runtime type-dispatch overhead by specializing every operator ahead of time."**
1. Restate the claim plainly, with no jargon.
2. Name one assumption it depends on.
3. Identify the ground truths about what "knowing the type from the catalog" actually buys you at compile time versus what still has to be resolved when the query itself is submitted (not at database-build time).
4. Rebuild the argument in your own words from those ground truths.
5. Find the boundary — describe a case (hint: a query submitted at runtime against a schema not known until then, or a SQL feature like implicit casts between a column's actual numeric type and a literal in the query) where some dispatch cost is fundamentally unavoidable no matter how aggressively the system specializes.
