---
title: "Chapter 4 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 4 — Quiz — Answers

Questions in [[Chapter 4 - Quiz]].

## Medium

1. **B.** A magic number is a constant byte pattern placed in a header specifically because it's statistically very unlikely to appear by chance at a random/misaligned offset — a match is strong evidence the read landed correctly.
2. **A.** A B-Tree node always has N+1 pointers for N keys, so the last pointer structurally has no paired separator key — many implementations store it separately for exactly this reason.
3. **B.** Overflow pages are created when a node's payload exceeds the fixed `max_payload_size` cap and no existing linked overflow page has enough remaining room for the extra bytes.
4. **B.** A negative binary search result encodes the insertion point — the index of the first element greater than the search key, telling you exactly where the key would need to go to preserve sorted order.
5. **B.** Breadcrumbs exist specifically so a split or merge discovered at the leaf can be propagated back up the tree by backtracking through the already-visited path, without needing to re-traverse from the root to rediscover it.

## Hard

6. **B.** The chapter notes sibling-pointer-based leaf traversal can introduce deadlock risk under concurrency (citing Miller & Snyder, and Lehman & Yao); some engines (WiredTiger) prefer parent pointers specifically to avoid that risk.
7. **B.** The high key gives the node's last pointer an explicit upper-bound key, exactly like every other pointer has — removing the "last pointer has no key" special case that the implicit-+∞ convention otherwise requires handling everywhere.
8. **B.** Redistributing into three ~two-thirds-full nodes (instead of splitting into two half-empty ones) raises average occupancy, which directly reduces the number of tree levels (and thus pages touched) needed for a given dataset size — at the cost of more complex balancing logic to manage.
9. **C.** PostgreSQL's fastpath specifically skips the full read path / tree traversal when inserting into the cached rightmost leaf under the right conditions, inserting directly instead.
10. **B.** Because bulk loading works from already-sorted, fully-known input, there's no future unknown insert to reserve space for — pages can be filled completely rather than leaving headroom the way incrementally built pages must.

## Very Hard

11. **B.** Since the free bytes are scattered (fragmented) rather than contiguous, and no overflow page is being created, the only way to satisfy a contiguous-space requirement is to defragment the page — discard the dead cells and rewrite the live ones (plus pointer array) packed together, consolidating the previously scattered free bytes into one usable region.
12. **B.** Because disk transfers happen at block granularity (here, 4 KB) but the compressed page is smaller (1.5 KB), reading it may pull in extra bytes from the same disk block that belong to other, unrelated data — exactly the block-padding effect the chapter illustrates in Figure 4-10.
13. **B.** A parent is always already paged in by the time you'd need to reference it from a child (you can only reach the child by going through the parent first), so the relationship can be reconstructed on the fly; a sibling link exists precisely to *avoid* that kind of re-derivation via a common ancestor, so it has to already be correct and available without that fallback.
14. **B.** The chapter is specific: ghost records are collected "as soon as no other thread accesses them," i.e., once every transaction that might have observed the old version has completed — not simply on commit, and not on any fixed timer.
15. **B.** Since UUIDv4 keys are effectively randomly distributed rather than monotonically increasing, inserts for that table will mostly land at random positions rather than consistently at the rightmost leaf — meaning they'll mostly miss the fastpath/quickbalance-style optimization, triggering ordinary splits across scattered nodes and producing more fragmented internal structure than the monotonic-key table experiences, exactly as the chapter's "Right-Only Appends" section explains.
