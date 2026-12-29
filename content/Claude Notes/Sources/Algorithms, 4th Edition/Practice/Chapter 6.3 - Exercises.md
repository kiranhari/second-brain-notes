---
title: "Chapter 6.3 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 6.3 — Exercises
Unit note: [[Chapter 6.3 - Suffix Arrays]]

1. **Every substring is a prefix of a suffix.** Explain, in your own words, why this single fact is enough to justify that sorting all of a string's suffixes groups every repeated substring together.

2. **LRS by brute force vs. by suffix sort.** (Book context) The brute-force approach to finding the longest repeated substring compares all pairs of starting positions directly, costing roughly O(N²) time or worse. Explain what specific step the suffix-sort approach replaces that all-pairs comparison with, and why that step is cheaper.

3. **The newline gotcha.** This unit's worked example found that transcribing the book's `tinyTale.txt` as five newline-separated lines (rather than one unbroken line) changed the actual longest repeated substring found. Explain, concretely, why inserting a newline between two words that are adjacent in the real file can hide a repeat that would otherwise be found.

4. **KWIC's three jobs.** (Book Exercise 6.25 context) `KWIC` needs to: (a) find where a query occurs, (b) know how long the query is to skip past it, and (c) print surrounding context without running off either end of the text. Identify which suffix-array operation (`rank`, `select`, `index`, `lcp`) each job relies on.

5. **Non-Java cost.** The book's elementary suffix array relies on Java's substrings being O(1)-space views into the original character array. Explain what would happen to the time and space complexity of this exact algorithm if ported naively to a language where taking a substring always copies the characters.
