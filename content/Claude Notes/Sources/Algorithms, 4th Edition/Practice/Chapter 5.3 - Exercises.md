---
title: "Chapter 5.3 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 5.3 — Exercises
Unit note: [[Chapter 5.3 - Substring Search]]

1. **Brute-force worst case.** Construct a pattern and text (each under 10 characters) that triggers brute-force substring search's worst case, and explain why.
2. **KMP DFA.** Give the `dfa[][]` array for the pattern `AAAAAAB` (per the book's own exercise 5.3.17a) and explain, in words, what state the DFA is in after reading `AAAA`.
3. **Boyer-Moore right[] table.** Compute the `right[]` array for the pattern `ABRACADABRA` (restricted to characters A, B, C, D, R).
4. **Why no verification in Monte Carlo Rabin-Karp?** Explain why skipping the character-by-character verification step in Rabin-Karp's `check()` is what makes it "Monte Carlo," and why this specifically avoids backup in the text.
5. **Streaming constraint.** A colleague is building a tool that scans an infinite, unbuffered network stream for a fixed signature pattern. Which of the four algorithms in this section are viable, and which are not? Why?
6. **Boyer-Moore worst case.** Explain, using the structure of the mismatched-character heuristic, why a pattern and text both built from a very small alphabet (e.g., binary strings) tend to erode Boyer-Moore's typical sublinear advantage.
