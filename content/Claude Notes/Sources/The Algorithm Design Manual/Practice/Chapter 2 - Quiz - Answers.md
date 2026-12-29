---
title: "Chapter 2 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 2 — Quiz — Answers
Questions: [[Chapter 2 - Quiz]]

## Medium

**M1. C.** The RAM model treats each simple operation (`+, *, -, =, if, call`) as exactly one time step; loops and subroutines are explicitly *not* single-step operations, since their cost depends on how many times they iterate or what they do internally. (A), (B), (D) all describe compositions of many steps, which the chapter explicitly distinguishes from single-step operations.

**M2. B.** The casino analogy makes this concrete: the best case (walking out owning the place) is possible but too unlikely to plan around; the worst case (losing everything) is easy to calculate and distressingly likely; the average case is genuinely hard to define (average over what population of gamblers, using what skill distribution?) and harder to compute. (A), (C), (D) all invent claims the chapter never makes — in fact the chapter explicitly says all three are well-defined numerical functions, just of varying practical usefulness.

**M3. C.** `Θ(g(n))` requires both an upper bound (`O`) and a lower bound (`Ω`) to hold simultaneously, meaning `g(n)` provides a "nice, tight bound" on `f(n)`. (A) is too strong — Θ allows different constants `c₁` and `c₂`, not exact equality. (B) describes `O` alone. (D) describes strict dominance, a different (stronger) relationship than Θ.

**M4. A.** This is the chapter's own stated dominance chain from Section 2.3.1: `n! ≫ 2ⁿ ≫ n³ ≫ n² ≫ n log n ≫ n ≫ log n ≫ 1`, in order of *increasing* dominance (each function dominates everything to its right). (B) reverses the order. (C) and (D) contradict the chain directly.

**M5. B.** The book's own example: a 2× speedup from using C instead of Java says nothing about the algorithm, since both implement the same algorithm — such multiplicative factors are implementation artifacts, and per Figure 2.4's table, huge constant-factor gaps between algorithms are empirically much rarer than simply encountering large problem sizes. (A), (C), (D) are fabricated claims never made in the chapter.

## Hard

**H1. B.** The outer loop in `findmatch` runs `i` from `0` to `n-m`, because once `i > n-m`, there aren't enough characters left in `t` (starting at position `i`) to even possibly contain all `m` characters of the pattern `p` — "no complete alignment is possible once we get too far to the right of the text." (A), (C), (D) are fabricated or false.

**H2. B.** The book explicitly uses both bounds together rather than solving the exact summation: `S(n) ≤ n(n-1) = O(n²)` from "at most `n` terms, each at most `n-1`," and `S(n) ≥ (n/2)×(n/2) = Ω(n²)` from "`n/2` terms each bigger than `n/2`" — together proving `Θ(n²)`. (A) omits the lower bound the book actually gives. (C) is false — the book explicitly chooses the bounding approach *instead of* exact summation for pedagogical reasons. (D) is fabricated.

**H3. B.** The book's own "Stop and Think: Importance of an Even Split" makes this explicit: changing the base of a logarithm only involves dividing by a constant (`log_c a`), and this conversion factor disappears under Big Oh when the bases are constants — so `log_{3/2}(1,000,000) ≈ 35` is "not a significant change from `log_2(1,000,000) ≈ 20`." The power of binary search comes from its logarithmic complexity class, not the specific base. (A), (C), (D) are false or fabricated.

**H4. B.** The original program brute-force tested each of the billion target numbers against sums of 2, 3, 4, then 5 pyramidal numbers from scratch, costing at least `O(n²)` overall. Skiena's fix recognized this as a knapsack-style problem and precomputed a sorted "two-table" of all pairwise sums of pyramidal numbers once, then used binary search against that table to test sum-of-three (and reused it again for sum-of-four), reducing the total cost to `O(n^(4/3) lg n)`. (A), (C), (D) are fabricated or false — the actual fix was algorithmic, not about hardware or language, and the number of pyramidal numbers (1,818) stayed the same; only how they were combined and reused changed.

**H5. B.** The book draws this general divide-and-conquer principle directly from `power(a,n)`: halving the exponent each recursive call (the evenest possible split) bounds the number of rounds to `O(lg n)`, each costing at most two multiplications; when `n` isn't a power of two, the unevenness is at most one element per split, which "cannot cause any serious imbalance" to the asymptotic bound. (A), (C), (D) are false or fabricated — the algorithm handles both even and odd `n` explicitly and correctly.

## Very Hard

**V1. B.** The book resolves the "jarring" feeling directly: read "=" in `n² = O(n³)` as "`n²` is one of the functions that are `O(n³)`" rather than as a symmetric equivalence — going back to the definition, there's nothing contradictory about `n²` being one of the (infinitely many) functions upper-bounded by some constant times `n³`. (A) is false — the book explicitly resolves rather than abandons the notation. (C) and (D) misstate what `O(n³)` means and falsely claim `n²` and `n³` are asymptotically identical, which they are not (`n³` strictly dominates `n²`).

**V2. B.** This is exactly the book's own worked example: `f(n)=n³` seconds beats `g(n)=1,000,000·n²` seconds only once `n < 1,000,000` — below that threshold the "worse" asymptotic class actually wins in real terms, because Big Oh deliberately discards the constant that's doing the work here. The book explicitly frames such huge constant gaps as empirically rare, not impossible. (A) misunderstands Big Oh as a claim about real-world speed rather than growth rate. (C) and (D) are fabricated thresholds/claims.

**V3. B.** The limit-based definition (`f` dominates `g` iff `lim(n→∞) g(n)/f(n)=0`) is a mechanical, provable criterion — the book uses it to directly verify claims like "`nᵃ` dominates `n^b` whenever `a>b`" (so `n^1.2` dominates `n^1.1999999`, a pair far too fine-grained for the informal chain to settle by inspection) and "any polynomial dominates any logarithm," by actually computing the limit. (A) is false — the chapter explicitly says the two are consistent, with limits providing the rigorous foundation for the informal chain, not a replacement. (C) reverses the actual logical dependency (Big Oh is defined via explicit `c`/`n₀` inequalities, not limits, though limits characterize strict dominance). (D) is fabricated — the chapter explicitly applies limits to exponential pairs like `3ⁿ` vs. `2ⁿ` too.

**V4. B.** The chapter's two halves are not independent: the formal vocabulary (RAM model, Big Oh, dominance relations) built in Sections 2.1-2.7/2.9 is precisely what let Skiena identify that the original program was `O(n²)`, recognize the problem's hidden knapsack structure, and *prove* (not just claim) that a reframed algorithm would hit `O(n^(4/3) lg n)` — turning "this feels slow" into a provable, comparable claim against both the old algorithm and the maximum plausible hardware upgrade. (A) contradicts the war story's entire point. (C) ignores the book's explicit framing of war stories as the "process" companion to the formal material. (D) is a non sequitur never suggested by the text.
