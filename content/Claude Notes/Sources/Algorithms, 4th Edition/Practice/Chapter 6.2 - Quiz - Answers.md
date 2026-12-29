---
title: "Chapter 6.2 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 6.2 — Quiz — Answers
Questions: [[Chapter 6.2 - Quiz]]

## Medium
**M1. B.** The book defines a probe explicitly as "the first access to a page" — subsequent accesses to an already-loaded page are considered cheap/local. (A), (C), (D) all describe unrelated quantities.

**M2. B.** By definition, a B-tree of order M allows at most M-1 key-link pairs per node (M would overflow and trigger a split); the minimum (except at the root) is M/2. (A) overstates the max by one (that's the overflow trigger, not the max). (C)/(D) invert or distort the actual bound.

**M3. B.** Internal nodes exist purely to route search — they hold copies of keys for comparison, paired with links to subtrees. External nodes hold the actual client data, with no duplication. (A) reverses this. (C)/(D) describe schemes not in the book.

## Hard
**H1. B.** A split is triggered when a page, after an insertion, temporarily holds M key-link pairs (one more than the structural maximum of M-1) — this "overflow" state is resolved by splitting into two (M/2)-ish nodes. (A), (C), (D) are all incorrect triggers.

**H2. B.** The book explicitly states: "when M is 1,000, the height of the tree is less than 4 for N less than 62.5 billion" — so well under 4 probes (plus possibly one more if the root isn't cached). (A) describes the cost of a plain binary search, which is exactly what B-trees improve on. (C)/(D) misunderstand the whole point of the logarithmic, large-M design.

**H3. B.** A split of any M-node (including the root) always produces exactly two roughly-(M/2)-sized pieces. When the *root* is the thing splitting, there's no existing parent to receive the new sibling entry, so a brand-new root is created specifically to hold references to both halves — it's not a special hardcoded rule, it's simply what "the root just split" necessarily looks like structurally. (A), (C), (D) all invent rules not actually present in the algorithm.

## Very Hard
**V1. B.** As this unit's worked example directly demonstrated, index 0's recorded "minimum" can go stale the moment a smaller key is inserted deep into its subtree after the fact — if the implementation treats that stale value as a real numeric lower bound during routing (rather than correctly treating index 0 as an unconditional catch-all, independent of its literal stored value), searches and sibling-insertion logic can silently misroute keys to the wrong subtree. (A) is the exact misconception that caused the real bug found in this unit. (C) invents an unrelated rule about sentinels. (D) correctly notes 0-indexing is just a Java convention but misses that the actual issue is about routing-key staleness, not indexing per se.

**V2. B.** Even when the original probe-cost asymmetry shrinks (fast uniform-latency storage), B-trees/B+-trees remain valuable because they minimize total I/O volume moved and — critically — keep data in sorted order, enabling efficient range queries and ordered iteration that a hash-based index structurally cannot provide (hashing deliberately scrambles key order for even distribution, as covered in [Chapter 3.4 - Hash Tables](<Chapter 3.4 - Hash Tables.md>)). (A), (C), (D) all overstate or misstate the real, more nuanced situation — B-trees/B+-trees remain the default choice for ordered, range-query-friendly indexes regardless of underlying storage speed.
