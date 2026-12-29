---
title: "Chapter 5.1 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 5.1 — First-Principles Assignments
Unit note: [[Chapter 5.1 - String Sorts]] · Answers: [[Chapter 5.1 - First-Principles Assignments - Answers]]

**1. Breaking the N log N barrier.**
Restate, without using the word "compare," why key-indexed counting can sort in linear time. Name the assumption about keys this depends on. Identify the ground truth (an information-theoretic fact) that makes this not a contradiction of the sorting lower bound. Rebuild the argument in your own words. Find a realistic situation where this trick stops applying.

**2. MSD's alphabet-size danger.**
Restate why MSD string sort can become catastrophically slow on large alphabets. Name the assumption about input data (distinctness of keys) that makes this failure mode likely. Identify the ground truth about memory allocation cost that's really at the heart of the problem. Rebuild the explanation in your own words. Find the boundary — what property of the data would make MSD perform fine even with R=65536?

**3. Why 3-way string quicksort beats MSD on skewed data.**
Restate the claim without using the word "partition." Name the assumption MSD's R-way partitioning relies on to be efficient (something about the distribution of first characters). Identify the ground truth (a cost-accounting principle about fixed per-call overhead vs. variable work) that explains why always splitting into exactly 3 pieces can beat splitting into up to R pieces. Rebuild the argument. Find a case where MSD would actually beat 3-way string quicksort despite this.
