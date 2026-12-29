---
title: "Chapter 11 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 11 — Quiz — Answers

Answers and explanations for [[Chapter 11 - Quiz]].

## Medium

**M1.** **B** — Rows are items; columns are knapsack capacities from 1 up to the maximum. The smaller-capacity columns are the "sub-knapsacks" whose answers get reused by later rows.

**M2.** **B** — DP builds up from every smaller subproblem's true best answer (keeping all relevant candidates), rather than committing irreversibly to one choice early the way greedy does. This is why DP guarantees the true optimum for 0/1 knapsack while greedy only approximates it.

**M3.** **B** — `cell[i][c] = max(cell[i-1][c], values[i] + cell[i-1][c - weights[i]])`. Option A ignores the "without this item" comparison entirely; C always adds the item regardless of fit; D takes the minimum instead of the maximum.

**M4.** **A** — Substring requires contiguous matching letters; subsequence only requires the same relative order, allowing gaps between matched letters.

**M5.** **B** — No; fractional items require a greedy algorithm instead. The book is explicit: "With the dynamic programming solution, you either take the item or not. There's no way for it to figure out that you should take half an item."

## Hard

**H1.** **A** — $2,000 (laptop alone) + $1,500 (the best value already computed for the 1 lb of capacity left over, looked up from the guitar row) = $3,500, which beats the old $3,000 estimate. This is the chapter's central "aha" moment: reusing an already-solved smaller subproblem's answer for leftover capacity.

**H2.** **C** — The largest value anywhere in the grid, which the book explicitly notes may not be the last cell — unlike the knapsack problem, where the final answer is always in the last (bottom-right) cell.

**H3.** **B** — Add one new row for the iPhone, using the exact same formula as every other row. No rebuild of the existing grid is needed, because dynamic programming "keeps progressively building on your estimate."

**H4.** **B** — Dynamic programming requires each subproblem to be discrete and independent; here, the Louvre's effective cost depends on whether the Eiffel Tower (and its travel cost) was already chosen, which the standard grid formula has no mechanism to represent.

**H5.** **B** — No; a cell's value can only stay the same or improve as more rows are added, never regress, because each new row's formula always takes a `max()` against the prior best — it can never produce something strictly worse than what was already there.

## Very Hard

**V1.** **B** — Rule A (always take the single highest-value item that fits) can grab the stereo ($3,000) and get stuck there, missing the better guitar+laptop combination ($3,500); Rule B (best ratio first) happens to reach $3,500 in this specific instance by taking the guitar then the laptop. Neither rule is *guaranteed* optimal for the general 0/1 knapsack problem — only DP guarantees it, and only the fractional knapsack variant has a provably-optimal greedy algorithm.

**V2.** **B** — O(m · n) time and space: the grid has (m+1)×(n+1) cells, and each cell is computed in O(1) time from at most a constant number of already-computed neighboring cells.

**V3.** **B** — W is a *numeric value* (the capacity), not the size of the input measured in bits; an algorithm whose running time depends on the magnitude of a numeric input rather than the number of bits needed to represent it is "pseudo-polynomial." For capacities that grow exponentially relative to the number of input bits, the DP approach becomes impractically slow, which is consistent with 0/1 knapsack remaining classified as NP-hard overall.

**V4.** **B** — `diff` tools use longest-common-subsequence-style alignment: the lines that are identical between two file versions form a longest common subsequence, and the tool displays everything else as an insertion or deletion relative to that shared backbone. This is explicitly named in the book's own "real world" closing section of the chapter.

**V5.** **C** — Selecting marketing campaigns where funding one changes a second, overlapping campaign's expected return is structurally identical to the book's own Paris-dependency FAQ example: the subproblems are not discrete/independent, which is the exact precondition DP's standard grid formula requires and cannot work around. (A, B, and D all fit cleanly into either the knapsack-style or longest-common-X-style grid without any item-interdependency problem.)
