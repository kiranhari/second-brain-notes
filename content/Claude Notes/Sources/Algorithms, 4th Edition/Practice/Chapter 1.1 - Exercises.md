---
title: "Chapter 1.1 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 1.1 — Exercises
Unit note: [[Chapter 1.1 - Basic Programming Model]]

1. **Trace the loop.** What does the following print, and why?
   ```java
   int f = 0;
   int g = 1;
   for (int i = 0; i <= 10; i++) {
       StdOut.println(f);
       f = f + g;
       g = f - g;
   }
   ```

2. **Aliasing.** Explain, in terms of how Java passes array arguments, why the following leaves `a` sorted after the call even though `a` was never reassigned:
   ```java
   int[] a = {5, 3, 1, 4, 2};
   Arrays.sort(a);
   ```

3. **Fix the overflow.** A colleague writes `int mid = (lo + hi) / 2;` inside a binary search on a very large array. Explain what can go wrong and rewrite it correctly.

4. **Design a recursive method.** Write a recursive static method `sum(int[] a, int lo, int hi)` that returns the sum of `a[lo..hi]`, following the book's three rules of thumb for recursion. Identify the base case and explain why the subproblems don't overlap.

5. **Trace a recursive call.** Given the recursive `rank()`:
   ```java
   public static int rank(int key, int[] a, int lo, int hi) {
       if (lo > hi) return -1;
       int mid = lo + (hi - lo) / 2;
       if (key < a[mid]) return rank(key, a, lo, mid - 1);
       else if (key > a[mid]) return rank(key, a, mid + 1, hi);
       else return mid;
   }
   ```
   trace the sequence of `(lo, mid, hi)` triples when searching for `23` in the sorted array `{10, 11, 12, 16, 18, 23, 29, 33, 48, 54, 57, 68, 77, 84, 98}`.

6. **Why sorting first?** The whitelist program sorts the whitelist once, then does millions of binary searches against it. Explain, using Big-O reasoning, why this beats doing a brute-force linear scan per transaction, and identify the break-even point conceptually (what has to be true about the number of lookups for sorting-then-searching to win).
