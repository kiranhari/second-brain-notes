---
title: "Chapter 2.2 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 2.2 — Quiz — Answers
Questions: [[Chapter 2.2 - Quiz]]

## Medium
**M1. B.** The book states explicitly mergesort's "prime disadvantage is that it uses extra space proportional to N." (A) is false — mergesort is always correct. (C)/(D) are fabricated constraints not in the text.

**M2. B.** This is the recurrence used in Proposition F's proof. (A) describes a linear recurrence, not mergesort's divide-and-conquer structure. (C) and (D) are not the stated recurrence.

**M3. B.** Bottom-up mergesort's outer loop is `for (sz = 1; sz < N; sz = sz+sz)` — sz doubles each pass. (A), (C), (D) don't match the algorithm.

**M4. A.** The book defines compare-based algorithms as those that "make their decisions about items only on the basis of comparing keys" and "cannot get any information about a key except by comparing it with another one." (B), (C), (D) are fabricated, unrelated definitions.

**M5. B.** The book states this specific optimization — skipping `merge()` when `a[mid] <= a[mid+1]` — "reduce[s] the running time to be linear for arrays that are already in order." (A) is a different optimization (speeds up small-subarray handling, doesn't create linear-time behavior for sorted input specifically). (C) eliminates copying overhead but doesn't change the asymptotic behavior on sorted input the way the skip-test does. (D) is unrelated/fabricated.

## Hard
**H1. A.** The recurrence `C(N) = C(⌊N/2⌋) + C(⌈N/2⌉) + N` comes purely from counting how many times `sort()` recurses and how many compares each `merge()` does in the worst case — none of these counts reference the actual *values* being compared, only the *sizes* of the subarrays, so the bound holds universally regardless of data. (B), (C), (D) are all fabricated or false claims about the proof's actual basis.

**H2. B.** Propositions F and H state essentially the same bounds (between ½N lg N and N lg N compares, at most 6N lg N array accesses) because both algorithms, despite organizing their merges differently (recursive top-down split vs. iterative bottom-up doubling), end up doing the exact same total amount of merging work across `lg N` "levels" — the book explicitly notes that for power-of-2 N, they perform "precisely the same compares and array accesses, just in a different order." (C) overstates this — the *bounds* hold for all N, only the exact equivalence of compares/accesses is noted specifically for powers of 2. (D) is false — both propositions are about compares/accesses, not space.

**H3. B.** Since there are exactly N! distinct orderings of N distinct keys, and the algorithm must correctly sort (and thus correctly identify) every one of them, the compare tree needs a distinct leaf for each — omitting even one means the algorithm would fail to correctly report that specific permutation. (A) confuses "number of leaves" with "number of compares" (the latter is the tree's height, a separate quantity). (C) is false — binary trees have no such constraint; (D) confuses height with leaf count entirely.

**H4. B.** "Asymptotically optimal compare-based sorting algorithm" is a precisely scoped claim: among algorithms restricted to learning about data via pairwise comparisons, mergesort's worst-case compare count matches the proven lower bound for that entire class — but the book explicitly notes elsewhere that "one can sort certain data without using any compares," meaning algorithms outside this model (like radix sort, covered later) aren't bound by this result at all. (A) dismisses a precisely defined technical claim as mere marketing, which the text clearly isn't. (C) directly contradicts the text's own listed limitation about space. (D) is false — this is a *proven* lower bound (Proposition I), not merely an unbeaten record.

**H5. B.** The book states explicitly: "we could not notice the difference between such an algorithm and (for example) mergesort for large N" — the practical point of asymptotic analysis is to capture meaningful differences, and the gap between `lg(N!)` and `~N lg N` (mergesort's actual count) vanishes in relative terms as N grows, making a tighter definition pointless for distinguishing real algorithms. (A), (C), (D) are all false claims not supported by the text.

## Very Hard
**V1. B.** The book's Q&A states this exact scenario explicitly: "suppose that the input array consists of N items with one value in odd positions and N items with another value in even positions. The running time is linearithmic for such an array... not linear" — because the alternating pattern does not generally satisfy `a[mid] <= a[mid+1]` at the boundaries the skip-optimization checks, so merges still generally proceed as in the fully-distinct case, preserving the full `N log N` recurrence. (A) and (D) incorrectly assume "few distinct values" alone guarantees a speedup — the book is explicit that it doesn't, this specific arrangement being the counterexample. (C) invents a quadratic bound with no basis in the text.

**V2. B.** Proposition I proves that *any* compare-based algorithm needs at least `lg(N!) ~ N lg N` compares in the worst case — this is not "the best known algorithm so far," it is a mathematically proven floor that applies to every conceivable compare-based algorithm, including hypothetical ones not yet invented. A claimed `0.3·N lg N` algorithm would need to beat this proven lower bound by more than a constant factor's worth of slack is allowed for — and since the lower bound itself is derived as `~N lg N` exactly (not some looser bound with room for a 0.3 factor), such a claim is impossible within the compare-based model. (A), (C), (D) all treat the lower bound as if it were merely an empirical record rather than a mathematical certainty.

**V3. B.** The book explicitly flags optimality as model-and-resource-specific: Proposition J's claim is scoped precisely to "the number of compares used by mergesort in the worst case" matching "the minimum number of compares that any compare-based sorting algorithm can guarantee" — both about *compares specifically*. Space usage is an entirely separate resource with its own (different, unaddressed here) lower-bound question; being optimal in one resource dimension says nothing about any other, which is exactly why the book lists "not optimal with respect to space usage" as a separate limitation immediately after stating Proposition J. (A) and (D) both assume "optimal" must be a single, totalizing claim, which the book explicitly rejects. (C) contradicts the book's own explicit text.

**V4. B.** Exercise 2.2.16 describes natural mergesort's pass count as depending on "the number of maximal increasing sequences in the array" rather than being fixed — real-world partially-sorted data (e.g., mostly-sorted logs, slightly-updated datasets) tends to have few, long natural runs, so natural mergesort needs correspondingly few merge passes to finish, potentially approaching linear time, while standard bottom-up mergesort mechanically performs all `⌊lg N⌋` passes regardless of how ordered the input already is — directly paralleling the lesson from Section 2.1 that insertion sort (and its logic, reused here) exploits partial order while input-insensitive algorithms cannot. (A) is false, as this very property is the exercise's point. (C) and (D) are fabricated — no quicksort dependency is involved, and the worst-case bound remains the same N lg N class.
