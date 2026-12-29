---
title: "Chapter 11 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 11 — Exercises

Applied practice questions for [[Chapter 11 - Dynamic Programming]]. No answers here — see [[Chapter 11 - Exercises - Answers]].

1. Suppose you can steal another item in the book's original 4 lb knapsack: a mechanical keyboard, 1 lb, worth $1,000 (this is the book's own exercise 11.1). Should you add it? Walk through the grid logic — don't just state the answer.

2. You're going camping with a 6 lb knapsack and these items (this is the book's own exercise 11.2): Water (3 lb, value 10), Book (1 lb, value 3), Food (2 lb, value 9), Jacket (2 lb, value 5), Camera (1 lb, value 6). Draw and fill in the full DP grid by hand, row by row, and state the optimal set of items and total value.

3. Draw and fill in the grid to calculate the longest common substring between `blue` and `clues` (this is the book's own exercise 11.3). State the longest common substring and its length.

4. Using the same two words from question 3 (`blue` and `clues`), build the longest common *subsequence* grid instead. Is the answer the same length as the substring answer? If not, explain why the subsequence formula finds something the substring formula couldn't.

5. A colleague proposes solving the knapsack problem in this chapter with a greedy algorithm instead ("always take the item with the best value-per-pound ratio first"). Using the book's own guitar/stereo/laptop numbers, show whether greedy reaches the same $3,500 answer, and explain the discrepancy (or lack of one) in terms of optimal substructure.

6. Suppose two of your knapsack items are "linked": if you take item A, item B's effective weight drops by 1 lb (because, say, they share packaging). Explain, using the chapter's own Paris-travel FAQ reasoning, exactly why the standard knapsack DP grid cannot correctly account for this, and what breaks mechanically if you try to force it into the grid anyway.

7. Design a DP grid (axes, cell values, and a candidate formula) for a new problem: given a budget in dollars and a list of online courses (each with a cost and a "skill value"), find the subset of courses that maximizes total skill value without exceeding the budget. Which of this chapter's two worked grids (knapsack, or longest-common-X) is this structurally closer to, and why?
