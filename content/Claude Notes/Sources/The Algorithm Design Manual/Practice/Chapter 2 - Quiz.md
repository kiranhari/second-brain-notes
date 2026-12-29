---
title: "Chapter 2 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 2 — Quiz
Unit note: [[Chapter 2 - Algorithm Analysis]] · Answers: [[Chapter 2 - Quiz - Answers]]

## Medium

**M1.** Under the RAM model of computation, which of the following is treated as a single, one-time-step operation?
A. A `sort` call on an array of 1,000,000 items
B. A `for` loop that runs `n` times
C. A single `+`, `*`, `=`, `if`, or `call` operation
D. An entire subroutine, regardless of what it does internally

**M2.** Why does the chapter argue that worst-case complexity is usually the most useful of the three (best/worst/average) measures?
A. Worst case is always the fastest to compute mathematically, regardless of the algorithm
B. Worst case is easy to calculate and distressingly likely to happen, while average case is hard to even define rigorously and best case is too rare to plan around
C. Average-case and best-case complexity don't actually exist as well-defined functions
D. The book proves worst-case is mathematically equal to average-case for all algorithms

**M3.** What does `f(n) = Θ(g(n))` mean, precisely?
A. `f(n)` is always exactly equal to `g(n)`
B. `g(n)` is an upper bound on `f(n)` only
C. Both `O(g(n))` and `Ω(g(n))` hold — `g(n)` is a tight bound on `f(n)`
D. `f(n)` grows strictly faster than `g(n)`

**M4.** According to the chapter's dominance chain, which of the following orderings is correct?
A. `n! ≫ 2ⁿ ≫ n³ ≫ n² ≫ n log n ≫ n ≫ log n ≫ 1`
B. `1 ≫ log n ≫ n ≫ n log n ≫ n² ≫ n³ ≫ 2ⁿ ≫ n!`
C. `n² ≫ n! ≫ 2ⁿ ≫ n³`
D. All of these functions grow at the same rate once constants are ignored

**M5.** Why does the book say multiplicative constants can be safely ignored when comparing two algorithms via Big Oh?
A. Constants are mathematically undefined in Big Oh notation
B. A constant-factor difference (e.g. C running twice as fast as the same algorithm in Java) reflects implementation/language details, not the algorithm itself, and such gaps are empirically rare compared to how often problems are simply large
C. Constants only matter for average-case analysis, never worst-case
D. Big Oh cannot represent any function that has a constant in it

## Hard

**H1.** In the chapter's derivation of `findmatch`'s running time, why is the term `(n-m)` used for the outer loop's bound instead of `n`?
A. It's a typo in the book — it should be `n`
B. No complete alignment of the pattern inside the text is possible once you get too far to the right, specifically once fewer than `m` characters of text remain
C. Because `m` is always equal to `n` in this analysis
D. Because the inner while loop can only run `n-m` times

**H2.** The chapter derives `S(n) = Θ(n²)` for selection sort using upper and lower bounds rather than solving the summation exactly. Which pair of bounding arguments does it use?
A. `S(n) ≤ n²` because there are `n` outer iterations each costing `O(n)`; no lower bound is given
B. `S(n) ≤ n(n-1) = O(n²)` (at most `n` terms, each at most `n-1`) and `S(n) ≥ (n/2)×(n/2) = Ω(n²)` (at least `n/2` terms, each bigger than `n/2`)
C. `S(n)` is computed exactly as `n(n-1)/2` and no bounding argument is used at all
D. `S(n) ≤ 2ⁿ` and `S(n) ≥ n`

**H3.** Why does the book say that changing a binary search from a 1/2-1/2 split to a 1/3-2/3 split barely matters (approximately 20 vs. 35 queries on a million-name phone book)?
A. Because binary search doesn't actually use logarithms
B. Because the base of a logarithm only changes the value by a constant factor (`log_c a`), which Big Oh discards — the power of binary search comes from being logarithmic at all, not from the specific base
C. Because 1/3-2/3 splits are actually faster than 1/2-1/2 splits in all cases
D. Because the phone book example only works for exactly 1,000,000 entries

**H4.** In the Mystery of the Pyramids war story, what specifically made the original `O(n²)` approach slow, and what change brought it down to `O(n^(4/3) lg n)`?
A. The original approach used a supercomputer incorrectly; switching to a desktop fixed it
B. The original approach brute-force tested sums of pyramidal numbers from scratch for each target; the fix precomputed a sorted "two-table" of all pairwise sums once, then used binary search against it for each target's sum-of-three test
C. The fix simply used a faster programming language
D. The fix reduced the number of pyramidal numbers that needed to be tested below 1,818

**H5.** Why does the book argue that it "always pays to divide a job as evenly as possible" using the `power(a,n)` fast-exponentiation example?
A. Because uneven splits always produce incorrect results
B. Because halving the exponent each round (splitting as evenly as possible) bounds the recursion depth to `O(lg n)`, and even when `n` is not a power of two, a one-element imbalance between the two halves doesn't cause any serious asymptotic harm
C. Because `power(a,n)` only works when `n` is even
D. Because uneven splits require more memory, not more time

## Very Hard

**V1.** The chapter states `n² = O(n³)` and calls this "somewhat jarring." How does it resolve the apparent oddity of this equality?
A. It doesn't resolve it — the book admits this is a flaw in Big Oh notation
B. By pointing out the "=" should be read as "is one of the functions that are" `O(n³)`, not as a two-way equivalence — going back to the definition, `n²` is indeed one of the (many) functions upper-bounded by a constant times `n³`
C. By redefining `O(n³)` to only include functions exactly equal to `n³`
D. By noting that `n²` and `n³` are actually the same function for large `n`

**V2.** Consider the claim "an `O(n³)`-time algorithm is always worse in practice than an `O(n²)`-time algorithm for the same problem." Using the chapter's own Figure 2.4 reasoning and its discussion of constant factors, what is the most accurate assessment?
A. The claim is always true, by definition of Big Oh
B. The claim is false in general — Big Oh ignores constants, so an `O(n³)` algorithm with a very small constant can beat an `O(n²)` algorithm with a very large constant for all `n` below some (possibly huge) threshold, exactly as the book's own `n³` vs. `1,000,000·n²` example shows (crossover only past `n=1,000,000`)
C. The claim is false only when `n < 10`
D. Big Oh analysis cannot be applied to cubic functions at all

**V3.** Why does the book emphasize that the chapter's dominance relations are provable "from scratch" via limits (Section 2.9.2), rather than just asserted via the informal dominance chain in Section 2.3.1?
A. Because the informal dominance chain is actually wrong and the limit-based version replaces it
B. Because the limit definition (`f` dominates `g` iff `lim(n→∞) g(n)/f(n) = 0`) gives a rigorous, mechanically checkable criterion that explains *why* e.g. `n^1.2` dominates `n^1.1999999` or why any polynomial dominates any logarithm — turning an intuitive ordering into something you can actually verify on novel function pairs the chain doesn't explicitly list
C. Because limits are required to define Big Oh in the first place
D. Because Section 2.3.1's chain only applies to polynomial functions, never exponential ones

**V4.** The chapter's two central examples — the Big Oh/dominance machinery (Sections 2.1-2.7, 2.9) and the Mystery of the Pyramids war story (Section 2.8) — are connected by what overarching thesis?
A. That asymptotic analysis is a purely theoretical exercise with no practical application, as the war story's real hardware numbers prove
B. That a rigorous, machine-independent vocabulary for describing growth rates (built in the first 7 sections) is precisely what let Skiena *recognize* the Pyramids problem's true complexity class and *prove* that a knapsack-style algorithmic reframing would beat any available hardware upgrade — the theory is the tool that made the practical win legible and arguable in the first place
C. That war stories are unrelated anecdotes included only for entertainment, unconnected to the chapter's formal content
D. That the RAM model is invalid for any problem involving a supercomputer
