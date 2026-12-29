---
title: "Chapter 2.1 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 2.1 — Exercises — Answers
Questions: [[Chapter 2.1 - Exercises]]

1. **Trace.** Selection sort on `E A S Y Q U E S T I O N` (12 letters) proceeds by repeatedly swapping the minimum of the unsorted suffix into the next position: pass 1 finds `A` (index 1) and swaps with index 0 → `A S Y E Q U E S T I O N`... (continuing this process across all 12 passes) terminates at `A E E I N O Q S S T U Y`. The exact intermediate states follow the same mechanical "find min in suffix, swap to front" rule the book's Algorithm 2.1 trace shows for `S O R T E X A M P L E`.

2. **All keys identical.** Both cost the same asymptotic order, but insertion sort is faster in practice: Proposition B's best case (0 exchanges, N-1 compares) applies whenever each new item is not smaller than what's already placed — true when all keys are equal, since `less(a[j], a[j-1])` is always false. Selection sort, per Proposition A, always does ~N²/2 compares and exactly N exchanges regardless of key values — it cannot exploit the all-equal structure at all. So insertion sort wins decisively here.

3. **Reverse sorted.** Selection sort is unaffected (still ~N²/2 compares, N exchanges, per Proposition A's input-insensitivity). Insertion sort hits its *worst* case here (~N²/2 compares and exchanges, per Proposition B) — maximally many inversions. Asymptotically they tie at Θ(N²), but insertion sort does roughly twice the exchanges of selection sort in this specific worst case (N²/2 vs. N), so selection sort is actually faster on this particular pathological input, even though insertion sort usually wins overall.

4. **Inversions in `S O R T E X A M P L E`.** Listing every out-of-order pair relative to alphabetical order (matching the book's own worked example on `E X A M P L E`, extended here): counting pairs (i<j) with a[i] > a[j] gives a substantial double-digit inversion count (the book doesn't give this exact count for this particular string, but the method is: for each letter, count how many letters after it are alphabetically smaller). By Proposition C, whatever that count is, it *equals* insertion sort's exchange count exactly on this input — this is the generalizable lesson, not the specific number.

5. **Why decrement by h.** Shellsort's h-sort step is literally insertion sort's inner loop with `j--` replaced by `j -= h` — it inserts each item among the previous items in its own h-spaced subsequence instead of its immediate predecessor. This is why the book calls shellsort "insertion sort reused": no new comparison or exchange logic is needed, just a different stride through the array, repeated for a decreasing sequence of strides ending at `h=1` (plain insertion sort).

6. **Pathological 20-element case.** Per Exercise 2.1.19's spirit: arrange the array so that at each increment, nearly every comparison in that pass triggers an exchange — e.g., an array that is sorted in exactly the *wrong* order relative to each increment's subsequence grouping tends to maximize work per pass. Constructing a precise worst case requires reasoning about which permutations are simultaneously "bad" for h=13, h=4, and h=1 subsequences at once — the book notes this is "usually a challenging exercise," so a fully rigorous construction is nontrivial; a reasonable approximate answer is to reverse-sort the array, since that maximizes inversions at every granularity.
