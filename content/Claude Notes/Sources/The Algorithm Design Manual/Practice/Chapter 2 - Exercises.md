---
title: "Chapter 2 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 2 — Exercises
Unit note: [[Chapter 2 - Algorithm Analysis]]

1. **Trace a nested loop.** Consider the function below. Express the value returned as a function of `n`, and give the worst-case running time using Big Oh notation.
   ```
   function mystery(n)
       r := 0
       for i := 1 to n-1 do
           for j := i+1 to n do
               r := r+1
       return(r)
   ```

2. **Apply the "round up" rule of thumb.** Using Section 2.5.2's worst-case reasoning (assume every loop runs its maximum possible number of iterations), derive a worst-case Big Oh bound for the following, then say whether the bound is tight (`Θ`) or possibly loose:
   ```
   for i := 1 to n do
       for j := 1 to i do
           output "foobar"
   ```

3. **Big Oh classification drill.** For each pair, state whether `f(n) = O(g(n))`, `f(n) = Ω(g(n))`, or `f(n) = Θ(g(n))`, briefly justifying using the definition (go back to picking explicit `c` and `n₀`, as the chapter's "Stop and Think" boxes do):
   (a) `f(n) = n² + 3n + 4`, `g(n) = 6n + 7`
   (b) `f(n) = 2n`, `g(n) = 10n²`
   (c) `f(n) = log(n²)`, `g(n) = log n + 5`

4. **Apply the addition/multiplication rules.** Using Section 2.4's rules (`O(f)+O(g)→O(max(f,g))`, `O(c·f)→O(f)`, `O(f)·O(g)→O(f·g)`), simplify `7n³ + 1000n² + 42n + 1` to its simplest Big Oh form, and explain in one sentence why the `1000n²` term can be dropped entirely despite its large constant.

5. **Reconstruct the string-matching derivation.** The chapter derives `findmatch`'s running time starting from `O(n + m + (n-m)(m+2))` and ending at `O(nm)`. Reproduce the key algebraic steps in your own words (you do not need to re-derive the raw loop-counting step), explicitly naming which Section 2.4 rule licenses each simplification.

6. **Apply the Mystery of the Pyramids lesson.** Describe, in 3-4 sentences, a situation (from your own work or a hypothetical) where an `O(n²)` approach was/would be the "obvious" first implementation, and sketch what kind of precomputed lookup table (analogous to the war story's "two-table" of pair-sums) could plausibly reduce it to a lower complexity class — you do not need to prove the new bound rigorously, just identify the reusable substructure.
