---
title: "Chapter 6 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 6 — Quiz — Answers

Questions in [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - Quiz]].

## Medium

1. **B.** Copy-on-write modifies a copy of the page, builds a parallel path of copied/updated ancestors up to the root, and only then atomically swaps the topmost root pointer.
2. **B.** Because pages are immutable once written, a page can only ever be observed as either fully old or fully new — never in a partially-modified state — so readers need no latching or other synchronization.
3. **B.** Deferring splits/merges to a background thread means foreground reads and writes aren't blocked waiting for that more expensive structural maintenance to finish.
4. **B.** The head tree is a small, mutable B-Tree that absorbs all updates first; once full, its contents are written out as a new immutable sorted run.
5. **B.** A delta node records a single update (insert, update, or delete) and is prepended to the node's chain — the base node itself is never modified.

## Hard

6. **B.** LMDB's append-only, copy-on-write structure would require constantly updating sibling pointers on every change (since pages are never modified in place); instead, sequential scans simply ascend to the parent node when they need to move to the next sibling.
7. **B.** Fractional cascading builds bridges between adjacent sorted-run levels so that, after the first (more expensive) search on the top level, each subsequent level's search can begin near the correct position instead of starting from scratch.
8. **B.** Because Bw-Trees are latch-free, there's no registration mechanism to know which readers might still be mid-traversal through an old chain; epoch-based reclamation defers freeing until every reader active at replacement time has finished, which is provably safe without needing to track individual readers directly.
9. **C.** Buffering-based approaches (lazy B-Trees, FD-Trees) target write and/or space amplification, but do nothing to simplify latching; Bw-Trees specifically target concurrency/latching complexity via their CAS-based, latch-free design.
10. **B.** Cache-oblivious structures are defined by giving asymptotically optimal performance across arbitrary memory hierarchies without needing block/cache-line/page sizes to be known or tuned for in advance.

## Very Hard

11. **B.** Because the split delta already links to the new sibling, every element remains fully reachable even before the parent is updated — a reader simply follows that link; the parent update is purely a performance optimization (avoiding the extra hop for future readers), not a correctness requirement.
12. **B.** The book notes that, measured in block transfers, cache-oblivious and cache-aware B-Trees have the same asymptotic complexity, and that abstracting away cache-loading parameters doesn't remove the real-world cost of paging and eviction — reducing the practical incentive to adopt them outside academic settings.
13. **B — LSM Tree compaction.** The book explicitly draws this analogy: merging a lower-level run with a higher-level one once a size threshold is crossed mirrors how LSM Trees merge and compact their own immutable table levels.
14. **B.** The abort delta functions like a write lock on the parent, specifically preventing a second concurrent SMO from starting there (any thread attempting to append aborts instead); it's removed once the original SMO finishes.
15. **B.** LA-Trees cascade updates down through per-subtree buffers, batching structural changes (splits/merges) across the whole subtree at once when they finally reach the leaves — a more complex propagation mechanism than WiredTiger's simpler, more localized per-node update buffer, but one that can reduce the total number of structural changes needed overall.
