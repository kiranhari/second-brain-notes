---
title: "Chapter 2.3 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 2.3 — Quiz — Answers
Questions: [[Chapter 2.3 - Quiz]]

## Medium
**M1. B.** The book states explicitly that quicksort's desirable features are being in-place and requiring N log N average time, and that "none of the algorithms that we have so far considered combine these two properties" (mergesort needs extra space; the Section 2.1 sorts are in-place but quadratic). (A), (C), (D) describe properties not claimed by the text.

**M2. B.** Shuffling is explicitly done to "eliminate dependence on input" and protect against the worst case. (A), (C), (D) are fabricated or irrelevant reasons.

**M3. B — ~2N ln N.** This is Proposition K's exact stated result. (A) is the *best*-case bound, not average. (C) is the worst case. (D) is far too low for any comparison sort.

**M4. C — ~N²/2.** Proposition L states this exactly, for the pathological case where every partition is maximally unbalanced. (A) is the average/best case. (B) is also average case (same order, different constant — but the stated worst case is quadratic, not linearithmic). (D) is unrelated.

**M5. C.** The book's 3-way partition code advances `i` with no exchange for the `cmp == 0` (equal) case. (A) and (B) describe the less-than and greater-than cases respectively. (D) is false — the loop continues normally.

## Hard
**H1. B.** The book states explicitly that quicksort "does much less data movement" than mergesort despite more compares, and that its inner loop is uniquely short (increment + compare only) versus mergesort's inner loop which also moves data. (A) is false — quicksort does NOT use significant extra memory (that's mergesort's drawback). (C) is false — mergesort is commonly implemented recursively in this very book. (D) is an unsupported, fabricated claim.

**H2. B.** The book states directly that this policy, despite creating "unnecessary exchanges," is "crucial to avoiding quadratic running time in certain typical applications" — specifically arrays with many duplicate/equal keys. (A) understates a performance-critical design choice as merely cosmetic. (C) is a fabricated, incorrect numeric claim. (D) overstates the issue — termination can be ensured other ways, but *performance* specifically depends on this choice.

**H3. B.** Shannon entropy captures the actual frequency distribution of key values, generalizing the all-distinct-keys assumption behind Proposition I's `lg(N!)` bound to the more general and realistic case where duplicates exist. (A), (C), (D) are fabricated, unrelated uses of entropy not described in the text.

**H4. B.** With all distinct keys, the "equal to the pivot" region in 3-way partitioning can only ever contain the single pivot element itself, so there's no "wasted" re-partitioning on duplicates to save — 3-way partitioning degenerates exactly to the 2-way case the book already analyzed in Propositions K/L. (A), (C), (D) are fabricated or false claims.

**H5. B.** The book explicitly invokes the small standard deviation (~0.65N) relative to the average, and uses Chebyshev's inequality to bound the probability of a large deviation as vanishingly small for sizable N (its own vivid comparison: less likely than a lightning strike). (A) overstates this as a proof of impossibility, which it is not — it's a probabilistic argument. (C) is an unrelated, invented justification. (D) is false — shuffling makes the worst case *extremely unlikely*, not literally impossible; an adversarial or astronomically unlucky random shuffle could still in principle produce it.

## Very Hard
**V1. B.** Proposition J's lower bound (via Proposition I) is over the *entire* space of possible inputs with no assumed structure — the absolute worst case any input could present. Propositions M and N instead measure performance relative to the *actual* entropy of the given input's key distribution — a refined question that only becomes meaningful once you know something about the input beyond "it's some permutation of N items." These are two different, compatible optimality claims answering two different questions (worst-case-over-everything vs. optimal-given-this-specific-distribution), not a contradiction. (A) incorrectly assumes the two claims must conflict. (C) and (D) are fabricated, false qualifications not present in either proposition's actual statement.

**V2. B.** With only 2 equally-frequent values, each has probability `p = 1/2`, giving entropy `H = -(½lg½ + ½lg½) = 1` — dramatically smaller than `lg N` for any large N (which is what fully-distinct keys would give). Plugging this into Proposition N's `~(2 ln 2)·N·H` gives roughly `2N ln 2`, which is linear in N (no logarithmic factor at all) — a qualitative speed class improvement, not just a constant-factor one, exactly matching the text's claim that 3-way quicksort "is linear" for arrays with only a constant number of distinct values. (A) incorrectly assumes compares are value-independent, ignoring the entire point of entropy-optimal sorting. (C) directly contradicts the proven result. (D) is false — entropy is well-defined for any frequency distribution, duplicates included; that's precisely entropy's purpose here.

**V3. B.** The book notes known linear-time median-finding algorithms are themselves based on quicksort-style partitioning, carrying their own substantial constant-factor cost — so even though perfectly balanced partitioning is theoretically available and would save the ~39% gap between average and best case, achieving it costs more than it saves. This illustrates a general principle beyond just quicksort: a provably available theoretical improvement is not automatically a practically worthwhile one if the overhead of achieving it exceeds the benefit gained — a useful filter to apply whenever tempted by a "theoretically better" algorithm. (A) is false — median-finding in linear time is a known, real, solved problem (just not a cheap one in this context). (C) and (D) are fabricated, unrelated claims.

**V4. B.** This section's own statistical argument (small standard deviation, Chebyshev's inequality, the lightning-strike comparison) is specifically built to show that quicksort's worst case, once properly randomized, poses negligible practical risk — while its typical-case advantage (less data movement, shorter inner loop) is realized essentially every single run, not just occasionally. The programmer's reasoning treats a vanishingly-improbable worst case as equally decision-relevant to an all-but-guaranteed typical-case speed advantage, which the book's analysis explicitly argues against: "you can certainly rely upon" quicksort's near-1.39N lg N performance in practice. (A) and (C) both overstate the case in the opposite, equally unjustified direction (ignoring real contexts where mergesort's hard guarantee genuinely matters, e.g. real-time systems). (D) is false — mergesort's N log N bound is a true worst-case guarantee, not probabilistic, which is precisely the asymmetry the question is testing understanding of.
