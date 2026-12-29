---
title: "Chapter 2.1 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 2.1 — Quiz — Answers
Questions: [[Chapter 2.1 - Quiz]]

## Medium
**M1. B — N.** Proposition A states selection sort always uses exactly N exchanges, one per outer-loop iteration, regardless of input order. (C) is the compare count, not exchanges. (A) and (D) don't match the proven result.

**M2. B — N-1.** Proposition B's best case (already-sorted input) requires exactly one failed comparison per index to confirm no shift is needed, giving N-1 compares and 0 exchanges. (A) would mean no comparisons at all, which isn't possible since the algorithm must still check each entry. (C)/(D) are the average/worst cases, not best.

**M3. B.** An inversion is specifically a pair of entries out of order relative to each other (e.g. a larger key appearing before a smaller one). (A) describes equal entries, not inverted ones. (C) and (D) are fabricated, unrelated definitions.

**M4. B.** The book explicitly lists reflexive, antisymmetric, and transitive as the required total-order properties for `compareTo()`. (A) is false — `compareTo()` for equal objects per the *user's* definition of equality, not some universal rule. (C) is explicitly contradicted by the text ("compareTo() need not use all of the instance variables"). (D) is an invented, irrelevant constraint.

**M5. B.** h-sorted means every h-th entry, taken as its own subsequence, is internally sorted — equivalently, h interleaved sorted subsequences. (A), (C), (D) are all fabricated definitions not used by the book.

## Hard
**H1. A.** The book states explicitly that selection sort always costs ~N²/2 compares and N exchanges "no matter what the initial order" — this is literally the definition of being insensitive to input, proven directly from the algorithm's structure (it always scans the entire remaining suffix regardless of whether it's already in order). (B) describes insertion sort's behavior, the opposite of selection sort's. (C) and (D) are fabricated and not supported by Proposition A.

**H2. C.** Proposition C states the exchange count equals the inversion count *exactly* — each exchange fixes exactly one adjacent inversion, and the array is sorted precisely when inversions reach zero. (B) and (D) invent incorrect relationships; (A) directly contradicts the proven proposition.

**H3. A.** H-sorting a subsequence with stride h is mechanically identical to insertion sort's logic (compare each element to its predecessor in the subsequence, shift if needed) — only the step size used to find "the predecessor" changes, from 1 to h. (B) and (C) are fabricated non-reasons. (D) is false — shellsort's worst case (O(N^3/2)) is provably better than insertion sort's worst case (O(N²)), so their complexities are not identical.

**H4. C.** The book states explicitly that the worst-case number of compares for the `3h+1` increment sequence is proportional to N^3/2 — a specific, proven asymptotic bound, notably better than the O(N²) of the elementary sorts. (A) and (B) are too optimistic and not supported by the text; (D) is simply the quadratic bound shellsort was designed to beat.

**H5. B.** The book states the property's constant factor and the assumption that compare/exchange costs are similar are both "left unstated" so the property "can apply in a broad variety of situations" — Properties in this book's vocabulary are meant to be empirically re-validated per situation, not stated as universal exact constants. (A), (C), (D) are fabricated and contradicted by the chapter's own framing of empirical vs. proven claims.

## Very Hard
**V1. B.** Proposition C directly guarantees the exchange count equals the inversion count (3, here), and the compare count is between the inversion count and (inversion count + N - 1) — so between 3 and (3 + N - 1) compares, regardless of how large N is otherwise. (A) ignores the "+N-1" slack term for the loop-termination checks. (C) is false — with only 3 inversions, insertion sort runs in near-linear time, not quadratic, since Proposition C ties its cost directly to the (tiny) inversion count, not N² generically. (D) invents an incorrect minimum.

**V2. B.** Selection sort's exchange count is always exactly N (Proposition A, input-insensitive); insertion sort's worst case (reverse-sorted, maximal inversions) is ~N²/2 exchanges (Proposition B). So on this specific pathological input, selection sort does dramatically fewer exchanges, even though both algorithms are Θ(N²) in *compares* for this case — this question specifically tests separating "same asymptotic order" from "same constant/actual count," a distinction the quiz draws directly from Propositions A and B. (A) conflates compare-order with exchange-count. (C) is a false generalization — insertion sort's exchange count beats selection sort's only on average/partially-sorted inputs, not on this adversarial one. (D) misunderstands "reverse sorted" as "already sorted."

**V3. B.** This is the core mechanism behind shellsort's improvement: h-sorting with large h lets items travel long distances in a *single* exchange, which plain insertion sort (only ever able to move an item one slot per exchange) cannot do — so by the time h reaches 1, the array already has very few inversions left, making that final (equivalent-to-plain-insertion-sort) pass cheap. This directly extends the note's First-Principles Breakdown (inversions = exchanges) to explain *why* front-loading large-h passes reduces total exchange work across the whole algorithm. (A) incorrectly dismisses a proven result from the text. (C) and (D) are fabricated mechanisms not used by shellsort at all.

**V4. B.** The book explicitly distinguishes Properties (empirical, could in principle be falsified by a new experiment or adversarial input) from Propositions (mathematically proven, universally true) — Property E is presented with the hedge "extensive experiments suggest," not a proof, exactly like Property D's constant-factor claim earlier in the chapter. Treating an empirical Property with the same certainty as a proven Proposition (like C) is a category error the book is careful to avoid, and the quiz is testing whether you preserve that distinction too. (A), (C), (D) all collapse or invert this deliberate epistemic distinction.
