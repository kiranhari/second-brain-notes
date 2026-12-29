---
title: "Chapter 1 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 1 — Exercises
Unit note: [[Chapter 1 - Introduction to Algorithm Design]]

1. **Build a counter-example from scratch.** Using the "think small" and "go for a tie" tactics from Section 1.3.3, construct your own 4-point counter-example (different from Figure 1.3) on which the nearest-neighbor TSP heuristic fails, starting from any point you like. Show the tour it produces and a strictly shorter tour.

2. **Trace the greedy algorithms.** Given the interval set (format `[start, finish]`) `WarAndPeace: [0,10]`, `ShortA: [1,3]`, `ShortB: [3,5]`, `ShortC: [5,7]`, `ShortD: [7,9]`, `Left: [10,15]`, `Shortest: [14,16]`, `Right: [15,20]`, trace what `EarliestJobFirst`, `ShortestJobFirst`, and `OptimalScheduling` each select (ties broken by earliest-listed job). Which algorithm gets closest to optimal, and which is worst?

3. **Strengthen a weak hypothesis.** Consider the recursive function `f(n) = 1` if `n ≤ 1`, else `f(n) = f(⌈n/3⌉) + f(⌊2n/3⌋)`. Explain, in the style of the chapter's `Increment` proof, why a naive inductive hypothesis of "assume `f` is correct for `n-1`" is not strong enough to prove a claim about `f(n)`, and state the correctly strengthened hypothesis you would need instead.

4. **Model a real problem.** Pick a scheduling or matching problem from your own work or life (e.g., assigning people to time slots, matching tasks to workers) and identify which of the chapter's 7 combinatorial objects (permutations, subsets, trees, graphs, points, polygons, strings) best models it. Justify your choice using the "tell-tale word" each object is associated with, and note one detail of your real problem that doesn't fit the model cleanly.

5. **Summation practice.** Using the arithmetic/geometric classification from Section 1.3.5, state in one line (without doing the full proof) whether `Σ(i=1 to n) i^3` and `Σ(i=0 to n) (1/2)^i` are `Θ(n^k)` for some k, or converge to a constant as `n → ∞` — and say which.

6. **Apply the Psychic Modeling lesson.** Describe, in 3-4 sentences, a concrete small hand-worked example you would use to sanity-check a proposed "covering" model *before* building a full search algorithm for it — using either the book's lottery scenario or a scenario of your own choosing.
