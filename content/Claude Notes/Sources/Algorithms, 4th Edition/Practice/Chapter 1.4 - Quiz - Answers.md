---
tags: ["algorithms", "practice", "answers"]
---

# Chapter 1.4 — Quiz Answers

## Medium
- **M1.** B — `lim(N→∞) f(N)/g(N) = 1` is the formal definition.
- **M2.** C — ratio → 2 = 2¹ means b = 1, i.e., linear.
- **M3.** B — the doubling-ratio observation is empirical (a property); the other three are proven theorems (propositions).
- **M4.** C — 24 bytes header + 8N bytes for N `double` values.
- **M5.** B — the tilde statement gives the leading-order coefficient and exponent precisely; Big-O only promises an upper bound and is compatible with many different true growth rates.

## Hard
- **H1.** B — both the sort and the search phase cost O(N log N); they are balanced, which is why the total stays at O(N log N) rather than being dominated by one or the other.
- **H2.** B — 40 bytes: 16 overhead + 8 (item ref) + 8 (next ref) + 8 (extra overhead for the non-static inner class's hidden enclosing-instance reference). A static nested class would have no such hidden reference and would cost 32 bytes instead.
- **H3.** B — this is the precise distinction the chapter draws between Proposition D (worst-case, per-operation) and Proposition E (amortized, per-sequence).
- **H4.** B — Big-O is an upper bound only; actual performance can be far below it, and it doesn't distinguish between algorithms that share the same bound but differ greatly in practice.
- **H5.** B — 3SUM still requires enumerating all O(N²) pairs before binary-searching for the third element, so the "outer" work alone is already quadratic; 2SUM's outer loop is only linear (one element at a time), which is why it can reach N log N overall.

## Very Hard
- **V1.** B — for N below roughly 31,600, the linear term `1000N` exceeds the cubic term `0.001N³`, so a doubling experiment run only in that range would show ratios near 2 (linear-looking) and mislead you about the algorithm's true asymptotic behavior, which only becomes visibly cubic for much larger N. This illustrates the "large constants" caveat from the chapter.
- **V2.** B — shared substrings add only object overhead (40 bytes each) on top of one already-allocated array, while independently built strings each pay for their own array plus object overhead, roughly doubling the total cost in this scenario.
- **V3.** B — an asymmetric 1/4 threshold (shrink only when usage drops to 1/4, not 1/2) guarantees that after any resize, a long run of cheap operations (at least a constant fraction of the current capacity) must occur before another resize can be triggered, which is exactly what the amortized-analysis argument needs; a symmetric 1/2 threshold allows an adversarial push/pop/push/pop sequence to resize on almost every operation.
- **V4.** B — O(N²) is a correct but loose bound for an N log N function, since N log N never exceeds N² for N ≥ 1; this means Big-O labels alone cannot be used to safely rank two algorithms unless you know each bound is tight (i.e., actually `Θ`, not just `O`).
