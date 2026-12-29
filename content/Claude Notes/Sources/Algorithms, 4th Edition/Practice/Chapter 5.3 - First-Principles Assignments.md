---
title: "Chapter 5.3 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 5.3 — First-Principles Assignments
Unit note: [[Chapter 5.3 - Substring Search]] · Answers: [[Chapter 5.3 - First-Principles Assignments - Answers]]

**1. KMP's no-backup guarantee.**
Restate why KMP never needs to move the text pointer backward, without using the word "DFA." Name the assumption about what information determines the correct resumption point after a mismatch. Identify the ground truth (a combinatorial fact about the pattern's self-overlap) this depends on. Rebuild the argument. Find a case where "never backing up" stops being a meaningful advantage (i.e., where it costs you nothing to give it up).

**2. Boyer-Moore's sublinear typical case.**
Restate why Boyer-Moore can examine fewer than N characters total. Name the assumption about pattern/alphabet relationship this depends on. Identify the ground truth (a safety argument about why skipping is provably correct, not just a heuristic gamble) underlying the "character not in pattern" case. Rebuild the explanation. Find the boundary where this stops being true (i.e., where Boyer-Moore degrades to something closer to brute force).

**3. Rabin-Karp's Monte Carlo tradeoff.**
Restate the core bet Monte Carlo Rabin-Karp makes, without using the word "probability." Name the assumption about Q (the modulus) that makes this bet favorable. Identify the ground truth (a basic counting/pigeonhole argument) about why larger Q makes collisions rarer. Rebuild the argument. Find a scenario where this bet would actually be a bad one to make.
