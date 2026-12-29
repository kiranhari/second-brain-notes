---
title: "Chapter 1.1 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 1.1 — Exercises — Answers
Questions: [[Chapter 1.1 - Exercises]]

1. **Trace the loop.** This prints the Fibonacci sequence: `0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55`. Each pass: `f` is printed (current Fibonacci number), then `f` becomes `f+g` (next Fibonacci number), then `g` is recomputed as `f_new - g_old = f_old` (so `g` becomes the *previous* `f`, which is exactly what's needed to compute the next sum). This is a compact iterative Fibonacci using only two variables instead of an array.

2. **Aliasing.** `Arrays.sort(a)` receives the *value of the reference* to `a`'s array object, not a copy of the array's contents. Inside `sort()`, that reference is used to read and write the very same underlying array storage that `a` in the caller points to. So when `sort()` reorders entries in place through its local reference variable, those writes are visible through `a` back in the caller — not because `a` was reassigned, but because both names pointed at the same object the whole time.

3. **Fix the overflow.** If `lo` and `hi` are both large (close to `Integer.MAX_VALUE`, e.g. in an array backed by memory-mapped data with billions of conceptual indices, or more realistically any case where `lo+hi` exceeds `2^31-1`), `lo + hi` overflows a 32-bit `int` and wraps to a negative number, producing a garbage `mid` index (possibly negative, causing an `ArrayIndexOutOfBoundsException`, or simply wrong). The fix is `int mid = lo + (hi - lo) / 2;` — since `hi - lo` is bounded by the array size (never close to `Integer.MAX_VALUE` for any realistic array), this never overflows, and it's algebraically equivalent to `(lo+hi)/2` when no overflow occurs.

4. **Design a recursive method.**
   ```java
   public static int sum(int[] a, int lo, int hi) {
       if (lo > hi) return 0;              // base case: empty range sums to 0
       return a[lo] + sum(a, lo + 1, hi);   // shrink toward base case
   }
   ```
   Base case: `lo > hi` (empty range) returns `0` and performs no further recursive call. Each call recurses on `[lo+1, hi]`, strictly smaller than `[lo, hi]`, so it converges toward the base case. The subproblems are the single element `a[lo]` plus the disjoint remaining range `[lo+1, hi]` — no index is counted in more than one call, so the subproblems don't overlap.

5. **Trace a recursive call.** Array (0-indexed): `10 11 12 16 18 23 29 33 48 54 57 68 77 84 98` (indices 0–14).
   - Call 1: `lo=0, hi=14` → `mid = 0 + (14-0)/2 = 7` → `a[7]=33`. `23 < 33` → recurse left: `rank(23, a, 0, 6)`.
   - Call 2: `lo=0, hi=6` → `mid = 0 + (6-0)/2 = 3` → `a[3]=16`. `23 > 16` → recurse right: `rank(23, a, 4, 6)`.
   - Call 3: `lo=4, hi=6` → `mid = 4 + (6-4)/2 = 5` → `a[5]=23`. `23 == 23` → return `5`.
   Triples in order: `(0,7,14) → (0,3,6) → (4,5,6)` → found at index 5, matching the direct array lookup `a[5] == 23`.

6. **Why sorting first?** A single brute-force linear scan costs `O(N)` per lookup, with no setup cost. Sorting costs `O(N log N)` once (mergesort/`Arrays.sort`), after which each binary search costs only `O(log N)`. So: total cost of `M` lookups via brute force is `O(M·N)`; total cost via sort-then-search is `O(N log N + M log N)`. Sorting-then-searching wins once `M` is large enough that `M·N` clearly exceeds `N log N + M log N` — concretely, once you're doing more than roughly `log N` lookups (a very small number in practice — for N=1,000,000, `log₂N ≈ 20`, so doing more than about 20 lookups already favors sorting first), the one-time sort cost is amortized away and binary search wins by orders of magnitude, exactly as the book's whitelist example (1 million entries, 10 million lookups) demonstrates.
