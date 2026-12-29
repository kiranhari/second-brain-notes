---
title: "Chapter 3.1 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 3.1 — Exercises
Unit note: [[Chapter 3.1 - Symbol Tables]] · Answers: [[Chapter 3.1 - Exercises - Answers]]

1. Trace the process of inserting the keys `E A S Y Q U E S T I O N` into an initially empty `SequentialSearchST`. How many compares are used in total?
2. Trace the same insertion sequence into an initially empty `BinarySearchST`. How many compares are used in total, and why is it so much lower?
3. Prove that `rank()` in `BinarySearchST` is correct: argue that the iterative `rank()` loop always terminates with `lo` equal to the number of keys smaller than the search key.
4. A client does `10³` `put()` operations and `10⁶` `get()` operations, randomly intermixed. Which of this section's two implementations would you pick, and why?
5. A client does `10⁶` `put()` operations and `10³` `get()` operations, randomly intermixed. Which implementation would you pick instead, and why?
6. Implement the `delete()` method for `BinarySearchST` (eager deletion: physically shift remaining keys left to close the gap).
