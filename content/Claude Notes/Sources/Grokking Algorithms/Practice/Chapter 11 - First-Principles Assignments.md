---
title: "Chapter 11 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 11 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 11 - First-Principles Assignments - Answers]].

### Assignment 1 — Dynamic programming gives the exact optimal knapsack answer
1. Restate, in one jargon-free sentence, the claim that "dynamic programming solves 0/1 knapsack exactly, where greedy only approximates it."
2. Name the two structural properties (preconditions) a problem must have for this claim to hold at all.
3. Argue what would happen to DP's guarantee of exactness if one of those two properties were false.
4. Identify the ground truths (more basic facts about the knapsack formula itself) that must hold for "reusing a smaller subproblem's answer" to actually be valid, rather than just convenient.
5. Find one realistic situation where DP's exactness advantage over greedy would shrink to nothing (i.e., greedy would already be optimal, making DP's extra bookkeeping unnecessary).

### Assignment 2 — "Every dynamic programming solution involves a grid, but there's no single formula"
1. Restate this claim plainly, without using the words "grid" or "formula."
2. Name an assumption implicit in treating "optimizing something under a constraint" as the right signal for reaching for dynamic programming.
3. What ground truth about subproblems (not about the grid itself) explains why the *same* general technique (store smaller answers, reuse them) can require two genuinely different cell formulas (knapsack's max-of-two-options vs. longest-common-substring's match/reset-to-zero)?
4. Rebuild the argument for why there's no universal DP formula, from those ground truths — i.e., explain *why* experimentation ("the Feynman algorithm" joke) is actually a necessary step, not just the book being informal.
5. Find the boundary: describe a realistic situation where assuming "this problem looks DP-shaped, so some known formula must apply" would lead you to the wrong practical approach.

### Assignment 3 — Dynamic programming requires discrete, independent subproblems
1. Restate the claim "dynamic programming only works when subproblems are discrete" in one sentence.
2. Name the assumption that makes "discrete and independent" a *necessary* condition, rather than just a convenient simplification, for the knapsack grid formula specifically.
3. What ground truth about how the cell formula performs its lookup (`grid[i-1][c - weights[i]]`) explains exactly *why* a dependency between two items breaks the formula mechanically, not just conceptually?
4. Rebuild, from those ground truths, an argument for what kind of fix (expanding the grid's state, redefining what a "subproblem" is, or abandoning DP) would actually be needed if two items were mildly interdependent (e.g., a small, fixed discount rather than the Paris travel-cost restructuring).
5. Find a boundary case: a real scenario where a dependency between choices is subtle enough that someone might build a standard DP grid anyway without realizing it's silently wrong.

### Assignment 4 — Longest common substring vs. longest common subsequence: one formula tweak, one different meaning
1. Restate the claim that these two problems differ by exactly one rule in the cell formula (what happens on a mismatch) in one plain sentence.
2. Name the assumption behind why a "hard reset to zero" on mismatch correctly captures "the letters must be contiguous."
3. What ground truth about how `max(cell[i-1][j], cell[i][j-1])` is computed explains why *not* resetting to zero correctly captures "gaps are allowed, but order must be preserved"?
4. Rebuild, from first principles, why longest common subsequence's length can never be shorter than longest common substring's length for the same two strings, but can sometimes be longer.
5. Find the boundary: describe a realistic string-comparison task (not from the book) where you would specifically want longest common *substring* instead of subsequence, and explain why the subsequence version would give a misleading answer there.
