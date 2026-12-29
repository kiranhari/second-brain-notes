---
title: "Chapter 1 - Quiz - Answers"
tags: [book-notes, algorithms, practice, trial-unit]
---

# Chapter 1 — Quiz — Answers

Answer key and explanations for [[Chapter 1 - Quiz]].

## Medium

**M1. B — The list must already be sorted.**
This is the chapter's explicit, repeated precondition ("binary search only works when your list is in sorted order"). A: binary search works on any comparable type, not just integers. C: list size (even/odd) is irrelevant — the `(low+high)//2` formula handles both. D: fitting in memory is a general systems concern, not specific to binary search's correctness.

**M2. D — 7.**
The chapter states directly: "Whatever number I'm thinking of, you can guess in a maximum of seven guesses." A and B wildly overstate it (those would be simple-search-scale numbers). C (10) is a plausible-sounding distractor but not the book's stated figure for a 1–100 range.

**M3. B — How the number of operations grows as input size grows.**
This is the chapter's central definition: "Big O notation lets you compare the number of operations... Algorithm speed isn't measured in seconds." A is explicitly contradicted by the text. C and D describe real properties of algorithms/code but are not what Big O notation measures.

**M4. C — O(n).**
Simple search checks up to n elements in the worst case, one at a time — directly stated in the chapter. B is binary search's running time, a common mix-up. A and D don't match any algorithm discussed in this chapter.

**M5. B — 3, because 2³ = 8.**
The chapter defines log (base 2, by its convention) as the inverse of exponentiation: log₂ 8 asks "2 to what power gives 8?" — answer 3. A and D apply division logic, which is not what a logarithm computes. C is nonsensical (log is not always equal to its input).

## Hard

**H1. B.**
Bob's error, as the chapter walks through explicitly, is extrapolating a ratio (15×) measured at n=100 to a vastly larger n (1 billion), where the actual ratio turns out to be ~33 million×. This happens precisely because the two algorithms belong to different Big O classes (O(n) vs. O(log n)), which grow at fundamentally different rates — a ratio from one class comparison doesn't transfer across input sizes. A is a red herring (the measurements themselves are fine in the book's illustration). C is false — binary search is in fact faster, just not by a *fixed* ratio. D misstates what Big O notation is for; it's exactly the right tool to explain why the ratio changes.

**H2. B — 11.**
Doubling n for a logarithmic algorithm adds roughly **one** more step: log₂(2048) = 11, versus log₂(1024) = 10. This is the chapter's own point about binary search scaling gracefully. A (20) would be the answer if the running time scaled linearly with n, which it doesn't for O(log n). C and D don't follow from any reasoning about this algorithm.

**H3. B.**
Binary search's O(log n) guarantee depends on being able to jump directly to the middle element of any remaining range in O(1) time — true for arrays/lists backed by contiguous, indexable memory, but not true for a singly linked list, where reaching the middle requires traversing roughly half the nodes (itself an O(n) operation), which would make a "binary search" on a linked list no better than O(n) overall. A is false (linked lists can absolutely store sorted data). C is false (nodes can still be compared). D is a surface-level restatement rather than the actual mechanical reason.

**H4. C — O(n).**
The chapter directly poses this exact scenario (finding "Adit" on the first try) and answers: simple search is still O(n), because Big O describes the worst-case guarantee, independent of what happened on any one lucky run. A and B misapply Big O as if it described an observed outcome rather than a guaranteed upper bound. D is incorrect — Big O is precisely meant to classify algorithms, including on the basis of hypothetical worst-case runs.

**H5. C — O(n!) → the traveling salesperson problem (brute force).**
This is the chapter's own stated pairing. A is backwards (the chapter pairs O(n log n) with quicksort, not selection sort). B is backwards (O(n²) is paired with selection sort, not quicksort). D is backwards (O(log n) is paired with binary search, not simple search).

## Very Hard

**V1. B — A single linear scan.**
For exactly one lookup: sorting costs O(n log n) up front (for n=50, roughly 50 × log₂(50) ≈ 50 × 5.6 ≈ 280 "operations"), then binary search adds O(log n) (~6 operations) — total ≈ 286. A single linear scan costs up to O(n) = 50 operations worst case. The linear scan is cheaper because the sorting cost is a one-time investment that only pays off when **amortized across many subsequent lookups** — exactly the boundary condition surfaced in this note's first-principles breakdown. A is the tempting-but-wrong intuition that "O(log n) always wins," which ignores the hidden sorting cost. C and D are not supported by the actual operation counts.

**V2. B.**
The chapter is explicit that its O(n)/O(log n) classifications for simple search and binary search are **worst-case** analyses, and it flags (in a "Note" sidebar) that average-case analysis is a distinct, important concept covered later (chapter 4, with quicksort specifically). A misstates which kind of analysis this chapter performs. C and D are both false generalizations not supported by the text.

**V3. B.**
Two algorithms in the *same* Big O class (both O(n)) differ only by a constant factor (e.g., Algorithm Y does slightly more work per element) — that constant-factor ratio is preserved as n grows, unlike the binary-vs-simple-search case where the two algorithms belong to *different* classes (O(log n) vs. O(n)) and therefore diverge dramatically. This question specifically tests whether the chapter's dramatic "15× → 33 million×" example gets over-generalized to *all* algorithm comparisons — it shouldn't be. A incorrectly imports the binary/simple-search dynamic into a same-class comparison. C and D aren't supported by the reasoning.

**V4. C — 20.**
Each fold doubles the box count: 2^(folds) = boxes, so folds = log₂(boxes). log₂(1,048,576) = log₂(2²⁰) = 20. This directly extends the chapter's own 4-folds-for-16-boxes example (log₂16 = 4) to a much larger case, testing whether the log-as-inverse-of-exponent relationship was actually internalized rather than just pattern-matched to the one worked number in the text. A and B apply linear/half-linear scaling, which doesn't describe this folding process. D (10) would be the answer for 1,024 boxes, not 1,048,576 — a scale mix-up.

**V5. B.**
This question targets the note's first-principles breakdown directly: binary search's O(log n) guarantee requires O(1) random access to any index. If the underlying storage medium only supports sequential access (a magnetic tape, or a network stream read incrementally), "jumping to the middle" itself costs O(n) to reach, which erases the logarithmic advantage entirely — even though the data is sorted. A, C, and D describe real but unrelated properties of a list (sign of values, duplicates, raw size) that don't affect whether binary search's time-complexity guarantee holds.
