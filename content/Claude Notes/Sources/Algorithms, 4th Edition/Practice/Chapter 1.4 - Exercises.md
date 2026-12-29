---
tags: ["algorithms", "practice", "exercises"]
---

# Chapter 1.4 — Exercises

1. **Tilde approximations.** Give tilde approximations for: (a) `N + 1`, (b) `1 + 1/N`, (c) `2N³ - 15N² + N`.

2. **Order of growth.** What is the order of growth of the running time (as a function of N) of this code?
   ```java
   int sum = 0;
   for (int i = 1; i < N; i *= 2)
       for (int j = 0; j < i; j++)
           sum++;
   ```

3. **Frequency count.** `ThreeSum.count()` increments `cnt` once per triple `(i,j,k)` with `i<j<k` that sums to zero. For an array of size N, what is the exact formula (not tilde-approximated) for the number of *times the comparison `a[i]+a[j]+a[k]==0` is evaluated* (regardless of whether it's true)? Give the tilde approximation too.

4. **Doubling ratio.** You run `DoublingRatio` on an algorithm and observe the ratio of consecutive running times converge to 4 as N doubles. What is the order of growth (as `N^b`) of the algorithm?

5. **2-sum speed-up.** Explain, in one or two sentences, why sorting the array first makes `TwoSumFast` faster than `TwoSum`, and name the two steps (with their individual orders of growth) that together produce the O(N log N) total.

6. **Memory accounting.** Using the book's 64-bit rules (16-byte object overhead, 8-byte references, padding to a multiple of 8), compute the total memory usage of a `Date` object (three `int` instance variables: day, month, year).

7. **Substring aliasing.** Explain why `String codon = genome.substring(6, 3);` takes constant time and constant extra space, no matter how long `genome` is.

8. **Amortized vs. worst case.** A single `push()` on a `ResizingArrayStack` that triggers a resize costs O(N). Reconcile this with Proposition E's claim that any sequence of M operations costs O(M) total.
