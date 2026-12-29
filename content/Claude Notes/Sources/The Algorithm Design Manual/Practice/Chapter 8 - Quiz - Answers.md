---
title: "Chapter 8 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 8 — Quiz — Answers
Questions: [[Chapter 8 - Quiz]]

## Medium

**M1. B.** The chapter opens by defining DP as combining exhaustive search's guaranteed correctness with caching's efficiency — "systematically search all possibilities... while storing results to avoid recomputing." (A), (C), (D) invent relationships the chapter never states.

**M2. B.** The chapter is explicit: those algorithms' "recursive calls... have distinct parameter values," so "it doesn't pay to store something you will never refer to again." (A) is false — all three use recursion heavily. (C) and (D) are fabricated.

**M3. B.** Substitution, insertion, and deletion, each costing 1 under the standard edit distance definition given in Section 8.2. (A), (C), (D) are not the operations the chapter defines.

**M4. B.** Section 8.3 states the three steps explicitly: formulate a recurrence, bound the number of distinct parameter values by a polynomial, and specify a safe evaluation order. (A), (C), (D) describe unrelated or fabricated processes.

**M5. B.** `M[n,k]` is defined as the minimum possible cost (largest partition sum) over all ways of splitting the first `n` elements into `k` contiguous ranges — the chapter explicitly frames it as minimizing the *maximum* range sum, not counting partitions or maximizing a sum. (A), (C), (D) describe different (and in some cases opposite) quantities.

## Hard

**H1. B.** The recursion branches three ways (match/substitute, insert, delete) at every `(i,j)` position without storing any results, so the same `(i,j)` subproblems get recomputed repeatedly down different branches — at least `3^n`-ish calls total. (A) is false — the book explicitly calls the naive algorithm "absolutely correct," just impossibly slow. (C) and (D) are fabricated constraints.

**H2. B.** The graduate students confirmed matched intervals could never cross ("it would be like switching your left and right eyes"), and this non-crossing property is exactly what guarantees any accepted match splits the remaining problem into two independent, strictly smaller left/right subproblems — the structural fact DP exploits. (A), (C), (D) are not the actual constraint discussed.

**H3. B.** The state `(i,j)` alone records only where the path currently is, not which vertices it has already visited, so nothing prevents the recurrence from "reusing" an already-visited vertex and constructing what is actually a cycle while believing it's a simple path. (A) is directly contradicted by the chapter's own analysis. (C) and (D) are fabricated.

**H4. B.** Because rule order must be preserved, any candidate subtree of the optimal trie must correspond to a contiguous run of the (already-ordered) rules — giving only `C(n,2)` possible runs to consider rather than an exponential number of arbitrary groupings, which is precisely what made an efficient DP recurrence possible. (A) reverses the actual story (DP *was* found, not abandoned for a heuristic — the heuristic was the starting point Skiena improved on). (C) and (D) are fabricated.

**H5. B.** The principle of optimality requires that the best way to extend a partial solution depends only on the state reached, not on the specific history of decisions that produced it — exactly the property edit distance satisfies and the naive longest-simple-path recurrence violates. (A), (C), (D) are fabricated constraints the book never states.

## Very Hard

**V1. B.** `LP[i,j,S]` fixes the correctness problem (the state now explicitly tracks which vertices are "used," so no cycle can silently slip through), but the state space is still `2^n` subsets — exponential, just smaller than `(n-3)!` paths. This demonstrates that correctness (principle of optimality) and efficiency (polynomial state space) are genuinely separate requirements a DP solution must satisfy independently; fixing one doesn't automatically fix the other. (A) is directly contradicted by this exact example. (C) and (D) misstate the chapter's point.

**V2. A.** The cheapest way to finish encoding the remaining text depends only on your current character position and current mode — many different sequences of past shift/latch decisions can arrive at the identical (position, mode) pair with the identical remaining-cost-to-finish, so the state doesn't need to remember *which* sequence got there, satisfying the principle of optimality. (B), (C), (D) either state an irrelevant fact or misattribute the reasoning (the greedy heuristic's prior success says nothing about whether a *different* state formulation is theoretically sufficient).

**V3. B.** The same "split at point `k`, solve two smaller same-shaped instances, combine" recurrence shape recurs across approximate string matching, context-free grammar parsing, and polygon triangulation — three domains with no surface relationship to each other. The chapter's own running theme (explicit in the "take-home lesson" after triangulation, and demonstrated by three independent war stories) is that recognizing a recurrence *shape* you've seen before, regardless of the problem's surface domain, is the core transferable DP skill. (A), (C), (D) overstate or misstate this into something the chapter doesn't claim.
