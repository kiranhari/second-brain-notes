---
title: "Chapter 3.4 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 3.4 — Exercises
Unit note: [[Chapter 3.4 - Hash Tables]] · Answers: [[Chapter 3.4 - Exercises - Answers]]

1. Why must `hashCode()` and `equals()` always be overridden together for a custom key type, never just one?
2. Explain why naively setting a deleted key's slot to `null` in `LinearProbingHashST` can break lookups for other keys.
3. A table using linear probing has load factor α = 0.9. Using Proposition M, is this a reasonable operating point? Why or why not?
4. Why is average list length in separate chaining always exactly N/M, regardless of how keys are distributed?
5. Why should you never use `M = 2^k` (a power of 2) for modular hashing of binary-structured keys like IP addresses?
