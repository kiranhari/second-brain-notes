---
title: "Chapter 11 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 11 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 11 - Dynamic Programming]]. No answers here — see [[Chapter 11 - Quiz - Answers]].

## Medium

**M1.** In the book's dynamic-programming knapsack grid, what do the rows and columns represent?
A. Rows are knapsack capacities; columns are items
B. Rows are items; columns are knapsack capacities from 1 up to the maximum
C. Rows and columns are both items, forming a comparison matrix
D. Rows are time steps; columns are items considered so far

**M2.** Why does dynamic programming give the *exact* optimal answer to the 0/1 knapsack problem, whereas chapter 10's greedy approach only gives an approximation?
A. Dynamic programming runs faster, so it can check more combinations in the same time
B. Dynamic programming builds up from every smaller subproblem's true best answer, rather than committing irreversibly to one choice at each step
C. Greedy algorithms are only usable for sorting problems, not optimization problems
D. Dynamic programming uses randomization to avoid getting stuck in local optima

**M3.** In the knapsack grid, which formula correctly fills in a cell for item *i* at capacity *c* (assuming the item fits)?
A. `cell[i][c] = values[i]`
B. `cell[i][c] = max(cell[i-1][c], values[i] + cell[i-1][c - weights[i]])`
C. `cell[i][c] = cell[i-1][c] + values[i]`
D. `cell[i][c] = min(cell[i-1][c], values[i])`

**M4.** What is the key difference between the longest common substring and longest common subsequence problems?
A. Substring requires the matching letters to be contiguous; subsequence allows gaps as long as order is preserved
B. Subsequence requires the matching letters to be contiguous; substring allows gaps
C. They are two names for the exact same problem
D. Substring only works on numbers; subsequence only works on letters

**M5.** According to the chapter, can dynamic programming solve the *fractional* knapsack problem (where you can take partial/split items)?
A. Yes, by letting grid cells hold fractional values
B. No — fractional items require a greedy algorithm instead; DP's grid can only represent whole-item take/skip decisions
C. Yes, but only if the weights are already rounded to integers
D. No, no algorithm can solve the fractional knapsack problem exactly

## Hard

**H1.** You're filling the knapsack grid in the book's original example. At the laptop row, 4 lb column, the old estimate (from the stereo row) is $3,000. The laptop alone is worth $2,000. Why does the book end up updating this cell to $3,500 rather than leaving it at $3,000?
A. Because $2,000 (laptop) + $1,500 (best value for the 1 lb left over, looked up from the guitar row) = $3,500, which beats $3,000
B. Because the laptop is heavier than the stereo, so it automatically replaces it
C. Because the book made an arithmetic error that later gets corrected
D. Because 4 lb capacity always defaults to the sum of all item values

**H2.** For the longest common substring problem, where in the completed grid does the book say the final answer is located?
A. Always in the bottom-right (last) cell, exactly like the knapsack grid
B. Always in the top-left (first) cell
C. The largest value anywhere in the grid — which may not be the last cell
D. The average of all cell values in the grid

**H3.** The book's "Knapsack problem FAQ" section explains what happens if you discover a new item (the iPhone) after already building the grid. What does it say you must do?
A. Rebuild the entire grid from scratch, since the old values are no longer trustworthy
B. Add one new row for the iPhone, using the same formula as every other row — no rebuild needed
C. Discard the grid entirely and switch to a greedy algorithm
D. Add a new column, not a new row, since the iPhone introduces a new capacity level

**H4.** Why can't the standard knapsack dynamic-programming grid correctly handle the book's "Paris travel" scenario, where visiting the Eiffel Tower makes visiting the Louvre "cheaper"?
A. The grid can only hold integer values, and travel costs are often fractional
B. Dynamic programming requires subproblems to be discrete and independent of each other; here, one item's effective cost depends on whether another item was already chosen
C. The grid has too many columns to represent travel itineraries
D. Paris is not a valid row label in the dynamic programming framework

**H5.** According to the book's own FAQ, if you add a new row to an already-built knapsack grid (e.g., a new item), can any existing cell's value ever decrease?
A. Yes, frequently, since new items can make old combinations worse
B. No — a cell's value can only stay the same or improve as more rows/items are considered, never regress
C. Only if the new item has a negative value
D. Only in the first column of the grid

## Very Hard

**V1.** Two different "greedy" rules are applied to the book's guitar/stereo/laptop knapsack: Rule A always takes the single highest-*value* item that fits; Rule B always takes the best value-per-pound ratio first. Which statement about their results, compared to the DP optimum of $3,500, is accurate?
A. Both rules always reach $3,500, since greedy is always optimal for 0/1 knapsack
B. Rule A can land on the stereo alone ($3,000, suboptimal), while Rule B happens to reach guitar+laptop ($3,500) in this specific instance — but neither rule is *guaranteed* optimal for 0/1 knapsack in general
C. Neither rule can ever reach the optimal answer for 0/1 knapsack
D. Rule A is always better than Rule B for every knapsack instance

**V2.** For two strings of length *m* and *n*, what is the time and space complexity of filling the full longest-common-substring or longest-common-subsequence DP grid as described in the chapter?
A. O(m + n) time and space
B. O(m · n) time and space, since every cell in the m×n grid is visited once with O(1) work per cell
C. O(2^(m+n)) time, since every subsequence must be enumerated
D. O(log(m · n)) time, since the grid can be binary-searched

**V3.** A colleague claims: "Since the 0/1 knapsack DP grid runs in O(n · W) time (items × capacity), and that looks polynomial, 0/1 knapsack must not actually be NP-hard." What is the flaw in this reasoning?
A. The reasoning is correct — 0/1 knapsack is not NP-hard
B. W (the capacity) is a numeric value, not the size of the input in bits; this makes the algorithm "pseudo-polynomial," not truly polynomial in input size, so the NP-hardness classification still holds for capacities that grow exponentially relative to input size
C. The DP grid doesn't actually solve 0/1 knapsack correctly, so the complexity claim is moot
D. NP-hardness only applies to problems with no known polynomial-time algorithm of any kind, so any algorithm automatically disproves it

**V4.** Which of these is the most accurate description of how `git diff`-style tools relate to this chapter's dynamic programming content?
A. They are unrelated; `diff` uses a completely different, non-DP technique
B. `diff` tools use longest-common-subsequence-style alignment: the unchanged lines form a longest common subsequence between two file versions, and everything else is shown as an insertion/deletion
C. `diff` tools use the knapsack algorithm to decide which lines are "valuable" enough to display
D. `diff` tools use greedy algorithms exclusively, never dynamic programming

**V5.** Given the chapter's own recap criteria for recognizing a dynamic programming problem (optimizing something under a constraint; breaks into discrete, independent subproblems; involves a grid where sub-grid solutions build toward the full solution), which of the following scenarios would be the *worst* candidate for a standard DP grid approach?
A. Selecting a subset of fixed-cost, fixed-value server instances to rent within a monthly budget, maximizing total throughput
B. Finding the longest run of matching product-ID digits between two inventory barcodes
C. Selecting a subset of marketing campaigns to fund within a budget, where funding one campaign changes the expected return of a second, overlapping campaign
D. Finding the length of the longest shared sequence of moves between two chess games' move lists
