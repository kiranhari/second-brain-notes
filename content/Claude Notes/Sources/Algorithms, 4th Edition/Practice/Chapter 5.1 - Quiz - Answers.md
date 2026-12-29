---
title: "Chapter 5.1 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 5.1 — Quiz — Answers
Questions: [[Chapter 5.1 - Quiz]]

## Medium
**M1. B.** Key-indexed counting needs keys to be small integers in `[0,R)` so they can serve as direct array indices; it is the basis for all the string sorts in this section, applied one character at a time. (A), (C), (D) describe key types this method specifically does not target directly.

**M2. C.** LSD sorts right to left across fixed character positions, so it requires all strings to be the same length `W`. (A) describes a performance consideration, not a requirement. (B)/(D) are unrelated constraints never mentioned by the book.

**M3. B.** The `-1` return (shifted to `0` after +1) signals "string ended here," ensuring finished strings are grouped first and never recursed into further. (A) and (D) misread the convention; (C) invents a behavior not in the source.

**M4. C.** 3-way string quicksort always partitions into exactly 3 subarrays (less/equal/greater than the pivot character) — its defining advantage over MSD's R-way partition. (A) describes MSD; (B)/(D) don't match either algorithm.

## Hard
**H1. B.** The `N log N` comparison-sort lower bound (Chapter 2) constrains only algorithms that access data through pairwise comparisons; key-indexed counting instead uses the key value directly as an index, a different kind of data access the bound doesn't cover. (A), (C), (D) all misstate the actual mechanism.

**H2. B.** Every recursive MSD call — including the many unavoidable size-1 subarrays typical when keys are all distinct — must allocate and zero a `count[]` array of size `R+2`; with Unicode's much larger R, this fixed per-call overhead multiplies dramatically across potentially millions of tiny subarrays, which is exactly the "minutes to hours" failure mode the book describes. (A) and (C) are false — Unicode characters compare and index just fine. (D) overstates the limitation; MSD works with any R, just at a steeper fixed cost per call as R grows.

**H3. B.** The book's stated reasons are specifically the lack of R-dependence and lack of extra `count[]`/`aux[]` space, which together make it degrade gracefully on exactly MSD's worst cases (duplicates, shared prefixes, narrow-range keys, small arrays). (A) is false — the book explicitly notes 3-way string quicksort is *not* stable (unlike MSD). (C) is false — MSD handles variable-length strings fine via the end-of-string convention. (D) overclaims; the book frames this as a typical-case advantage, not an absolute guarantee in literally every case.

**H4. B.** Only the middle ("equal to the pivot character") subarray has established that its first `d+1` characters match, so only it advances to depth `d+1`; the "less than" and "greater than" subarrays haven't yet been resolved even on character `d`, so they recurse at the same depth to try again (effectively, against a new pivot). (A), (C), (D) all misdescribe which subarray(s) advance.

## Very Hard
**V1. C.** MSD must recurse through up to 50 character-position levels to even discover that the 900,000 duplicate strings are identical, paying a full `count[]` array allocation/zeroing cost (proportional to R) at every one of those levels for that single giant equal-key subarray — this is precisely the "worst case for MSD string sorting is when... large numbers of keys have long common prefixes" scenario the book describes. 3-way string quicksort instead just does repeated 3-way partitions with no R-dependent allocation, degrading far more gracefully on exactly this skew. (A) misstates 3-way string quicksort's actual behavior (it handles duplicates fine, just without the R-cost). (B) is irrelevant since LSD isn't in play (strings aren't necessarily fixed-length here, and the question doesn't hinge on LSD at all). (D) is false — the whole point of this chapter's analysis is that these algorithms have meaningfully different behavior under skew, not identical asymptotics in every regime.

**V2. A.** Proposition C's `N logᵣN` figure counts *characters examined* but hides the fact that each character examined within key-indexed counting carries R-proportional bookkeeping cost (allocating/transforming a `count[]` array of size R) that a raw "character compare" count for 3-way string quicksort does not have to pay — so the two propositions are answering related but distinct questions, and the claim of near-optimality is specifically about the *character-compare* metric, where R's hidden cost doesn't apply the same way. (B)/(C)/(D) misstate or invent relationships not supported by the text.

**V3. A.** The proof sketch's relation `2N ln N ≈ (N logᵣN)·(2 ln R)` shows MSD's nominal character-count bound `N logᵣN` must be scaled up by a factor of `2 ln R` to become comparable to 3-way string quicksort's actual character-compare cost — and that scaling factor grows (without bound) as R grows, while 3-way string quicksort's own cost has no R term at all. This directly explains why, as R increases (ASCII → Unicode), 3-way string quicksort's relative advantage over MSD increases, consistent with the book's own warning about MSD's Unicode performance cliffs. (B), (C), (D) all contradict this relationship or invent unsupported claims (3-way string quicksort's stability/instability is unrelated to R and was already fixed at "not stable" regardless of R).
