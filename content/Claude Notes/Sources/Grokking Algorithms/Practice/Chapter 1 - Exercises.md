---
title: "Chapter 1 - Exercises"
tags: [book-notes, algorithms, practice, trial-unit]
---

# Chapter 1 — Exercises

Applied practice questions for [[Chapter 1 - Introduction to Algorithms]]. No answers here — see [[Chapter 1 - Exercises - Answers]].

1. You're building a feature that looks up a user by exact ID in an in-memory list of 2 million sorted user IDs, many times per second. Explain, step by step, whether you'd reach for binary search, a hash set, or something else — and why. What would change your answer?

2. Trace `binary_search([2, 4, 6, 8, 10, 12, 14], 10)` by hand: write out `low`, `high`, `mid`, and `guess` for every iteration until it returns.

3. A colleague says: "I benchmarked our search function on a 1,000-row table and it took 2 ms; on a 10,000-row table it took 4 ms, so it must be O(n)." Is this reasoning sound? What would you ask them to check before agreeing?

4. Design an algorithm (in plain English, no code required) that uses the *same halving idea* as binary search, but for a problem that isn't "find an item in a sorted list." (Hint: think about the 16-box paper-folding example in the chapter.)

5. Suppose you must search an **unsorted** list of 1 million items exactly once (never again). Walk through whether sorting it first and then binary-searching is actually faster overall than one linear scan. Justify your answer using the Big O classes involved.

6. The chapter's "drawing a 16-box grid" example shows O(n) vs. O(log n). Extend the comparison: if drawing all boxes one at a time is O(n), and folding paper is O(log n), what would an O(n²) approach to the *same* grid-drawing task look like? Describe one.
