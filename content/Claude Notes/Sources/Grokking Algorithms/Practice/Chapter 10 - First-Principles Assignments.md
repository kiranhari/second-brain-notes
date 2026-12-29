---
title: "Chapter 10 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 10 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 10 - First-Principles Assignments - Answers]].

### Assignment 1 — Classroom scheduling's greedy rule is provably exact
1. Restate, in one jargon-free sentence, the claim that picking the earliest-ending class first can never lead to a worse final schedule than any other valid first choice.
2. Name one assumption this claim depends on (think about what kind of resource — time — is being allocated, and what "overlap" means for that resource).
3. Argue what would happen to the claim's truth if classes could be split or paused and resumed later (i.e., the resource being scheduled were no longer a single contiguous block of time per class).
4. Identify the ground truth (a more basic fact about time intervals) that must hold for "earliest-ending leaves the largest remaining window" to actually be true.
5. Find one realistic situation, beyond classroom scheduling, where this exact same greedy rule (and the same underlying ground truth) would still guarantee optimality.

### Assignment 2 — Knapsack's greedy rule is provably inexact
1. Restate this claim plainly, without using the word "value" or "weight."
2. Name an assumption implicit in why the "pick the single most expensive item first" rule seemed reasonable before the stereo/laptop/guitar counter-example was shown.
3. What ground truth about how the knapsack problem combines two independent quantities (weight and value) explains why no single-item ranking rule can account for all possible combinations?
4. Rebuild the argument for why dynamic programming (deferred to chapter 11) can succeed where this chapter's greedy rule fails, using only what this chapter itself tells you about *why* greedy fails.
5. Find the boundary: describe a realistic variant of the knapsack problem where greedy's "most valuable first" rule actually would be optimal, and explain what special condition makes it safe there.

### Assignment 3 — Set-covering's greedy algorithm is the practical answer to an NP-hard problem
1. Restate the claim "set-covering's greedy algorithm is necessary, not just convenient" in one sentence, without using the word "NP-hard."
2. Name the assumption behind treating O(2ⁿ) brute force as "infeasible" rather than merely "slow."
3. What ground truth about exponential growth (not about set-covering specifically) explains why doubling the number of candidate stations doesn't just double the brute-force work, but squares it?
4. Rebuild, from those ground truths, an argument for why a greedy algorithm's O(n²) runtime remains practical even as n grows into the thousands, while brute force's O(2ⁿ) does not.
5. Find a boundary case: a realistic scenario where even the O(n²) greedy set-covering algorithm itself would become impractical, and what you'd need to do differently at that scale.

### Assignment 4 — Greedy approximation algorithms are judged by speed and closeness, not correctness
1. Restate the claim that "approximation algorithms are judged by how fast they are and how close they are to optimal" in one plain sentence, without using the word "approximation."
2. Name the assumption behind treating "close to optimal" as an acceptable substitute for "exactly optimal" in real systems.
3. What ground truth about the set-covering problem (specifically, that no known algorithm solves it both fast and exactly) makes this trade-off unavoidable, rather than a shortcut taken out of laziness?
4. Rebuild, from first principles, why a problem's greedy approximation quality (how close to optimal, in the worst case) is a property of the *problem's structure*, not of how carefully the greedy code itself is written.
5. Find the boundary: describe a hypothetical discovery (a new algorithm or proof) that would change how this chapter's "greedy is the practical answer to set-covering" framing should be understood, and explain exactly what would have to be true about it.
