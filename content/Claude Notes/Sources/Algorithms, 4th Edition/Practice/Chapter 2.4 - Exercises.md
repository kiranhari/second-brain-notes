---
title: "Chapter 2.4 — Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 2.4 — Exercises

1. Draw the binary heap that results from inserting the keys `P Q E-S O S` (in that order, treating later duplicates as distinct items) into an initially empty max-oriented heap. Show the array representation after each insert.
2. Is an array that is already sorted in increasing order a valid max-heap? Is one sorted in decreasing order? Justify both answers from the heap-order definition.
3. Give the sequence of array contents after each `sink()` call during bottom-up heap construction (Algorithm 2.7's first loop) for the array `[S O R T E X A M P L E]` (as 1-indexed, index 0 unused).
4. How many compares does `delMax()` perform in the worst case on a heap of exactly 1,000,000 elements? Use Proposition Q to compute the bound precisely.
5. Explain, in your own words, why a complete binary tree of N nodes has height exactly `⌊lg N⌋` (Proposition P), and why this fact is the reason heap operations are logarithmic.
6. Why must `delMax()` null out the array slot it vacates (`pq[N+1] = null` after swapping and decrementing N), rather than simply decrementing N and leaving the old reference in place?
