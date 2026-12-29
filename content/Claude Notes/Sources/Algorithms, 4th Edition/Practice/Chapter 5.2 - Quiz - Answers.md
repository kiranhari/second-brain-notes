---
title: "Chapter 5.2 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 5.2 — Quiz — Answers
Questions: [[Chapter 5.2 - Quiz]]

## Medium
**M1. B.** A null value means no stored key ends at this exact node — the node may still exist purely to route deeper searches. (A), (C), (D) all misstate the semantics the book gives explicitly.

**M2. B.** Proposition G states at most 1 plus the key's length — the recursion's depth parameter `d` runs from 0 to the key length, giving length+1 total node visits. (A) is off by one; (C)/(D) misapply unrelated quantities.

**M3. C.** A TST node has exactly 3 links (left, mid, right) plus one explicit character, regardless of alphabet size. (A) describes an R-way trie; (B)/(D) don't match the book's design.

**M4. B.** Proposition F's defining property is order-independence — a unique trie shape exists for any given key set, unlike BSTs/TSTs. (A), (C), (D) are all irrelevant or fabricated factors.

## Hard
**H1. B.** The remarkable part, stated explicitly in the book, is that search-miss cost (~logᵣN) depends only on N and R, not on how long the actual keys are — 7-character and 20-character keys cost about the same to rule out. (A) misreads the claim entirely; (C)/(D) invent unsupported conditions.

**H2. B.** Each TST node needs only 3 links instead of R, because the TST implements the same branching logic as an R-way array but via a compact per-character BST rather than a dense array — directly explaining Proposition J's 3N-to-3Nw bound versus Proposition I's RN-to-RNw bound. (A), (C), (D) are all fabricated mechanisms not in the source.

**H3. C.** `mid` is taken only on an exact character match and advances the search to the next key character (`d+1`); `left`/`right` are taken on a mismatch and keep comparing the *same* key character against a different node, exactly mirroring how a BST narrows down among siblings. (A), (B), (D) misstate or invent behavior not in Algorithm 5.5.

**H4. B.** The book states plainly: "if space is available, R-way tries provide the fastest search" — but only for short keys / small alphabets where the RN-to-RNw space cost is affordable. (A) and (D) overclaim in either direction; (C) invents an unsupported restriction.

## Very Hard
**V1. B.** Per Proposition F, trie shape is always unique regardless of insertion order; TSTs, however, are structurally BSTs keyed on characters, so inserting keys in already-sorted order risks the classic BST degenerate case — a long unbalanced chain — at any level of the TST, exactly as it would for an ordinary BST built from sorted data. (A), (C), (D) all contradict the book's explicit statement that "Property A does not hold for TSTs."

**V2. B.** Trie search-miss cost ≈ `logᵣN = log₂₅₆(1,000,000) ≈ 2.5` node visits (Proposition H); TST search-miss cost ≈ `ln N = ln(1,000,000) ≈ 13.8` character compares (Proposition K) — roughly `ln R = ln 256 ≈ 5.5` times more compares, which is exactly the "multiply trie cost by ln R" relationship the book's proof of Proposition K describes, traded for using only `3N` to `3Nw` links instead of `RN` to `RNw`. (A) ignores this explicit tradeoff the book derives; (C) overclaims a universal advantage that contradicts the actual cost comparison; (D) is simply false — neither proposition's N/R-dependent cost involves key length at all in this comparison.
