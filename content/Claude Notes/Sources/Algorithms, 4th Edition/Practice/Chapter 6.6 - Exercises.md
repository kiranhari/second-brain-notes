---
title: "Chapter 6.6 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 6.6 — Exercises
Unit note: [[Chapter 6.6 - Intractability]]

1. **Certify vs. solve.** Explain, in your own words, the difference between "certifying a solution is correct" and "finding a solution," using boolean satisfiability as a concrete example. Why does NP's definition only require the former to be polynomial-time?

2. **Why NP doesn't mean "not polynomial."** A common misconception is that "NP" stands for "not polynomial." Explain why this is wrong, what "N" actually stands for, and why P is in fact a subset of NP (every problem solvable in polynomial time is trivially also verifiable in polynomial time).

3. **Search vs. decision vs. optimization.** Using longest-path length (an optimization problem) and Hamiltonian path (a search problem), explain why the optimization version is harder to even classify as "in NP," while the search version fits the definition directly.

4. **Why Cook-Levin had to come first.** Explain why poly-time reduction alone could never have established the very first NP-complete problem, and why a direct, from-first-principles argument (like Cook and Levin's) was necessary.

5. **Choosing a coping strategy.** For each of the following scenarios, pick which of the book's four coping strategies (approximation, practically-efficient algorithm/solver, backtracking, or exploring the poly/exponential middle ground) best fits, and explain why: (a) you need a travel-route planner that's provably within 10% of optimal; (b) you're scheduling exam timetables for a university and need an exact solution, and real instances tend to be well-behaved; (c) you're solving a small Sudoku-like puzzle and want the exact answer, pruning impossible branches early.
