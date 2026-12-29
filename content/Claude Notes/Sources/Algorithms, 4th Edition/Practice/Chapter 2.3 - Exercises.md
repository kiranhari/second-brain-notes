---
title: "Chapter 2.3 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 2.3 — Exercises
Unit note: [[Chapter 2.3 - Quicksort]]

1. Trace `partition()` on `E A S Y Q U E S T I O N` (ignore the initial shuffle).
2. Why does quicksort's own correctness proof depend on the partitioning step always fixing *one* item into its truly final position, each call?
3. Explain why skipping the initial `StdRandom.shuffle(a)` call turns an already-sorted input array into quicksort's worst case.
4. Why does scanning past (rather than stopping at) items equal to the pivot make the algorithm quadratic on an array of all-equal keys?
5. Using Proposition K and Proposition L, explain in your own words why quicksort's running time "tends to the average" rather than sitting anywhere near the worst case for large N.
6. What specific property of 3-way partitioning makes it reduce to ordinary 2-way quicksort's behavior exactly when all keys are distinct?
