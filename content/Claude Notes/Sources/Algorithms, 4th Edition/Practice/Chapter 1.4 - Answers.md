---
tags: ["algorithms", "practice", "answers"]
---

# Chapter 1.4 — Exercise Answers

1. **Tilde approximations.**
   - (a) `N + 1 ~ N`
   - (b) `1 + 1/N ~ 1`
   - (c) `2N³ - 15N² + N ~ 2N³` (keep only the highest-order term and its coefficient)

2. **Order of growth.** The outer loop runs `i = 1, 2, 4, 8, ..., N` (doubling each time), so it executes ~lg N times. For each value of `i`, the inner loop runs `i` times. Total iterations = `1 + 2 + 4 + ... + N ~ 2N` (a geometric series dominated by its last term). So the order of growth is **linear, N** — not `N log N` as the nested-loop shape might suggest at a glance; the doubling outer index changes the analysis completely.

3. **Frequency count.** Every unordered triple `i<j<k` chosen from N indices is evaluated exactly once, so the exact count is `C(N,3) = N(N-1)(N-2)/6`. Tilde approximation: `~N³/6`.

4. **Doubling ratio.** If `T(2N)/T(N) → 4 = 2²`, then by Proposition C, `b = 2`, so the order of growth is **quadratic, ~aN²**.

5. **2-sum speed-up.** Sorting first costs O(N log N) once. After sorting, for each of the N elements `a[i]`, binary search for `-a[i]` costs O(log N), for a total of O(N log N) for the search phase. Both phases are O(N log N), so the whole algorithm is O(N log N) — much better than the O(N²) of checking every pair directly, because binary search replaces an O(N) linear scan for each element with an O(log N) search.

6. **Memory accounting.** 16 bytes (object overhead) + 4 + 4 + 4 bytes (three `int`s) + 4 bytes (padding, to round 32 up to a multiple of 8 — note 16+12=28, padded to 32) = **32 bytes**.

7. **Substring aliasing.** `String` stores a reference to a `char[]` array plus an `offset` and `count` into it, not the characters themselves. `substring()` creates a new `String` *object* (a fixed 40 bytes) that points at the *same* underlying `char[]` as `genome`, just with a different offset and count. Because `String` is immutable, this sharing is always safe — no other code can later mutate the characters out from under either string. No characters are copied, so the cost does not depend on the length of `genome` or of the substring.

8. **Amortized vs. worst case.** The two claims are about different things: "O(N) per resizing push" is a statement about a *single* operation in isolation (worst case per call). "O(M) total for M operations" is a statement about a *sequence*. A resize only happens when the array is full, and after it happens the array has roughly twice the room, so the *next* resize cannot happen again for roughly that many more pushes. The few expensive resizes are rare enough, and get rarer as N grows, that their total cost summed over the whole sequence is still only proportional to M — the expensive operations are "paid for" by the many cheap O(1) pushes that happen between them. This is exactly what amortized analysis measures: average cost per operation over a worst-case *sequence*, not the worst-case cost of any single operation.
