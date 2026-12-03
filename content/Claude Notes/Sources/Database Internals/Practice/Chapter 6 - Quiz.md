---
title: "Chapter 6 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 6 — Quiz

No answers here — see [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - Quiz - Answers]].

## Medium

1. In a copy-on-write B-Tree, what happens when a page needs to be modified?
   - A) The page is modified in place and latched for the duration
   - B) Its contents are copied, the copy is modified, and a parallel path up to the root is built before an atomic pointer swap
   - C) The page is compressed before modification
   - D) The modification is queued and applied during the next checkpoint only

2. Why do readers in a copy-on-write B-Tree need no synchronization?
   - A) Reads are disabled during writes
   - B) Written pages are immutable, so a page can never be observed in a partially-modified state
   - C) All reads are served from a separate replica
   - D) Readers acquire a shared latch automatically

3. What is the main advantage of deferring B-Tree structural changes (splits/merges) to a background thread, as WiredTiger does?
   - A) It eliminates the need for a page cache
   - B) Foreground reads and writes do not have to wait for the more expensive structural maintenance to complete
   - C) It removes the need for an update buffer
   - D) It guarantees stronger isolation levels

4. What does an FD-Tree's head tree do?
   - A) Stores the final, permanent copy of all data
   - B) Buffers all updates in a small, mutable B-Tree before they're written out as an immutable sorted run
   - C) Tracks only deleted keys
   - D) Replaces the need for fractional cascading

5. In a Bw-Tree, what is a delta node?
   - A) A compressed version of the base node
   - B) A record of a single update (insert, update, or delete) prepended to a node's chain, without modifying the base node
   - C) A node used only during tree construction
   - D) A checksum computed over the base node

## Hard

6. Why does LMDB not use sibling pointers between leaf nodes?
   - A) Sibling pointers are incompatible with memory-mapped files
   - B) Its append-only, copy-on-write design means sibling pointers would need constant updating; instead, sequential scans ascend back to the parent
   - C) LMDB does not support range scans
   - D) Sibling pointers are only needed for Blink-Trees

7. What problem does fractional cascading solve for FD-Trees?
   - A) It reduces the storage overhead of tombstones
   - B) It reduces the cost of searching across multiple separate sorted runs, by building bridges so each level's search can start near the right position instead of from scratch
   - C) It eliminates the need for a head tree
   - D) It guarantees write operations are lock-free

8. Why can't a Bw-Tree simply free an old base node and its deltas immediately after consolidation?
   - A) Consolidation does not actually remove old nodes
   - B) Some in-flight readers, which registered no latch and thus cannot be directly tracked, might still be traversing the old chain; epoch-based reclamation defers freeing until it's provably safe
   - C) Freeing memory requires acquiring a latch, which Bw-Trees do not support
   - D) The mapping table does not allow entries to be removed

9. What specific problem do Bw-Trees solve that buffering-based approaches (lazy B-Trees, FD-Trees) do not directly address?
   - A) Space amplification
   - B) Write amplification
   - C) Concurrency/latching complexity
   - D) Range scan performance

10. What is the defining property of a cache-oblivious data structure?
    - A) It never uses a cache at all
    - B) It gives asymptotically optimal performance across memory hierarchies without needing to know block/cache-line sizes in advance
    - C) It is immune to Bélády's anomaly
    - D) It requires manual tuning per hardware platform

## Very Hard

11. A Bw-Tree split SMO installs a split delta on the splitting node before updating the parent pointer. A reader arrives before the parent update completes. What does the reader do, and why does this not compromise correctness?
    - A) The reader fails, since the tree is in an inconsistent state
    - B) The reader follows the split delta's link to reach the new sibling directly, since all elements remain reachable even though the parent hasn't been updated yet — only performance, not correctness, is affected
    - C) The reader must wait until the parent update completes
    - D) The reader triggers a full tree rebuild

12. Why does the book argue that cache-oblivious B-Trees have seen little non-academic adoption, despite their elegant theoretical guarantee?
    - A) They cannot support range queries
    - B) They have the same asymptotic block-transfer complexity as cache-aware designs, and abstracting away cache-loading doesn't eliminate the real cost of paging and eviction
    - C) They require specialized hardware
    - D) They cannot be made durable

13. An FD-Tree's lower-level runs are merged with higher-level ones once a size threshold is crossed, directly analogous to a process in another storage structure covered later in the book. Which process is this analogous to?
    - A) B-Tree node splitting
    - B) LSM Tree compaction
    - C) Write-ahead log checkpointing
    - D) Two-phase commit

14. A Bw-Tree reader traverses a logical node with an abort delta installed on its parent during an in-progress SMO. What does this abort delta prevent, and what happens once the SMO completes?
    - A) It prevents reads entirely until the SMO finishes
    - B) It prevents a second, concurrent SMO from starting on the same parent (any thread attempting to append there aborts instead); it is removed once the original SMO completes
    - C) It permanently blocks all future writes to that node
    - D) It triggers an immediate consolidation

15. Comparing a WiredTiger-style per-node update buffer to an LA-Tree's per-subtree cascaded buffer, what is the key structural tradeoff between them?
    - A) WiredTiger's approach requires more disk space in all cases
    - B) The LA-Tree batches structural changes (splits/merges) across a whole subtree at once when buffers cascade down to the leaves, at the cost of more complex buffer-propagation logic, versus WiredTiger's simpler but more localized per-node buffering
    - C) LA-Trees cannot support deletes
    - D) WiredTiger's approach does not use skiplists
