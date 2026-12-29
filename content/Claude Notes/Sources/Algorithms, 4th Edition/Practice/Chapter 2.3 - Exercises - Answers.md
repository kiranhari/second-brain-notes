---
title: "Chapter 2.3 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 2.3 — Exercises — Answers
Questions: [[Chapter 2.3 - Exercises]]

1. **Partition trace.** Pivot `v = E` (a[lo]). Scanning right from index 1 for the first entry `>= E`, and left from the end for the first entry `<= E`, exchanging whenever the scans find a violating pair, and repeating until the pointers cross, then swapping the pivot into its final slot — following exactly the mechanism the book's own trace on `K R A T E L E P U I M Q C X O S` demonstrates (same algorithm, different letters) — ends with `E` placed at its correct final index, everything to its left `<= E`, everything to its right `>= E`.

2. **Why "one item per call" matters for correctness.** The inductive proof requires a strictly *shrinking* subproblem at every recursive step — if a call didn't guarantee fixing at least the pivot into a truly final position, the "left subarray sorted + pivot in place + right subarray sorted ⟹ whole array sorted" argument wouldn't have a solid base to induct on, and more practically, the recursion might never provably terminate (the classic infinite-recursion bug the book warns about).

3. **Why skipping the shuffle breaks on sorted input.** With an unshuffled, already-sorted array and the pivot always chosen as `a[lo]` (the smallest remaining element in a sorted subarray), every single partition produces one empty subarray (everything is `>= pivot`) and one subarray of size `N-1` — exactly the pathological case described in Proposition L's proof (`N + (N-1) + ... + 1 = (N+1)N/2`), giving true quadratic time, not just a statistically unlikely edge case.

4. **Why scanning past equal keys causes quadratic blowup.** On an array of all-equal keys, if both scans only stop on strict `<`/`>`, neither scan pointer ever stops at all (since no entry is ever strictly less than or greater than the pivot) until hitting the array boundary — meaning every single partition degenerates to one side holding nearly the entire remaining array and the other holding almost nothing, which is exactly Proposition L's worst-case pattern, repeated at every level of recursion; this is precisely why the book insists on stopping scans at `>=`/`<=` instead.

5. **Why running time concentrates near the average.** Proposition K gives the average (~2N ln N), and the book notes the standard deviation of the compare count is only about `0.65N` — small relative to the average's `~2N ln N` for any reasonably large N. By Chebyshev's inequality, deviating far from the average (say, approaching the `N²/2` worst case) becomes astronomically unlikely as N grows, because a deviation of that size would require being many, many standard deviations away from the mean — so for any large real-world array, you can trust actual performance to sit very close to the proven average, not drift toward the much rarer worst case.

6. **Why 3-way partitioning reduces to 2-way behavior with distinct keys.** When every key is distinct, the "equal to pivot" region can only ever contain the pivot itself (exactly one element) — so the three-way split degenerates to "less than pivot," "the pivot alone," and "greater than pivot," which is precisely what standard 2-way partitioning already produces; the entropy-optimality machinery (Propositions M, N) only yields a genuine improvement over 2-way quicksort when the "equal to pivot" region can actually grow larger than 1, which requires duplicate keys to exist in the first place.
