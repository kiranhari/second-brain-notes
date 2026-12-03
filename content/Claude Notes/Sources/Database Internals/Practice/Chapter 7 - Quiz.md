---
title: "Chapter 7 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 7 — Quiz

No answers here — see [[Chapter 7 - Quiz - Answers]].

## Medium

1. What is a memtable?
   - A) An on-disk immutable sorted table
   - B) A mutable, in-memory, sorted buffer for reads and writes, flushed to disk at a threshold
   - C) A cache of recently read disk pages only
   - D) A compaction strategy

2. Why must deletes in an LSM Tree be recorded as explicit tombstones rather than simply removing the key from the memtable?
   - A) Tombstones are required for checksumming
   - B) Simply removing the key could resurrect an older, still-present value from an already-flushed disk table
   - C) The memtable does not support removal at all
   - D) Tombstones make compaction unnecessary

3. What guarantee does a Bloom filter provide?
   - A) No false positives, but false negatives are possible
   - B) No false negatives, but false positives are possible
   - C) Neither false positives nor false negatives
   - D) Exact set membership with no error

4. In leveled compaction, what is true of key ranges at level 1 and above?
   - A) They always overlap across tables
   - B) They are non-overlapping between tables at the same level
   - C) They are randomly assigned regardless of key
   - D) They are identical to level 0

5. What is the main limitation of Bitcask compared to an ordered LSM Tree?
   - A) It cannot perform point queries
   - B) It does not support range scans, and its keydir must be rebuilt in memory on startup
   - C) It requires a write-ahead log in addition to its logfiles
   - D) It cannot be compacted

## Hard

6. What does the RUM Conjecture state?
   - A) Read, Update, and Memory overheads can all be minimized simultaneously with the right algorithm
   - B) Reducing two of Read, Update, and Memory overhead inevitably worsens the third
   - C) Only Read overhead matters for storage engine design
   - D) RUM applies only to B-Trees, not LSM Trees

7. Why does the book caution against directly comparing B-Tree write amplification to LSM Tree write amplification?
   - A) Because LSM Trees have no write amplification
   - B) Because the two come from different mechanisms — B-Tree write amplification comes from page writeback/rewrites, LSM write amplification comes from compaction migrating data between files
   - C) Because B-Trees never need to be rewritten
   - D) Because write amplification cannot be measured in LSM Trees

8. What is "table starvation" in size-tiered compaction?
   - A) A table runs out of disk space during compaction
   - B) A compacted result stays small enough (e.g., due to tombstone-shadowed records) that it never accumulates enough same-tier peers to trigger further compaction, stranding its tombstones
   - C) A table is accidentally deleted before compaction completes
   - D) Too many tables exist at level 0

9. How does WiscKey solve Bitcask's two main limitations (full in-memory key set, no range scans)?
   - A) By compressing all keys and values together
   - B) By keeping keys sorted in an ordinary LSM Tree while storing values in unordered append-only vLog files
   - C) By eliminating the need for a key index entirely
   - D) By using a B-Tree instead of an LSM Tree for keys

10. What does the Flash Translation Layer (FTL) have to do before erasing a block that still contains some live pages?
    - A) Nothing; live pages are automatically preserved during erasure
    - B) Relocate the live pages to a block containing empty pages first
    - C) Compress the live pages in place
    - D) Convert the block to a read-only state permanently

## Very Hard

11. A storage engine's merge-iteration encounters three records for the same key arriving in the priority queue from three different sources. What does the invariant "each iterator holds at most one record per key" imply about how this situation could arise?
    - A) It implies a bug, since this should never happen
    - B) It implies the three records necessarily came from three different sources (e.g., memtable plus two disk tables), since no single sorted source could contribute more than one record for that key
    - C) It implies the priority queue has exceeded its capacity
    - D) It implies the key must be a range tombstone

12. LLAMA's garbage collection is described as "access-method aware." What specific additional capability does this awareness provide beyond a generic log-structured storage GC that only relocates data contiguously?
    - A) It can relocate data faster using parallel I/O
    - B) It can logically consolidate chained Bw-Tree delta nodes into a single base node during GC, and cancel out logically-negating operation pairs (e.g., insert followed by delete), not just physically rewrite them contiguously
    - C) It eliminates the need for a mapping table
    - D) It allows the Bw-Tree to use latches instead of compare-and-swap

13. Why does the book argue that reducing read, write, and space amplification simultaneously in a log-structured system is not achievable, connecting this to the RUM Conjecture?
    - A) Because hardware limitations make all three equally expensive regardless of design
    - B) Because the RUM Conjecture formalizes that optimizing two of the three overhead dimensions (here mapped to read/write/space amplification) necessarily worsens the third, so any specific tuning choice is a position on that tradeoff, not an escape from it
    - C) Because only read amplification is actually controllable by the engine
    - D) Because space amplification is always negligible in practice

14. A database issues two logically sequential but temporally interleaved write streams (WAL and data file writes) to the same SSD. Why can this still produce the same fragmentation problems log-structured storage is meant to avoid, even though neither stream individually writes out of order?
    - A) Because SSDs cannot handle more than one write stream at all
    - B) Because the hardware sees the interleaved arrival order, not each stream's internal order, so WAL and data blocks end up physically intermixed within the same erase blocks, and later discarding one stream's segment can fragment or force relocation of the other stream's neighboring data
    - C) Because SSDs only support a single write stream per file
    - D) Because this only affects HDDs, not SSDs

15. Comparing leveled compaction and size-tiered compaction, what is the core structural tradeoff between them in terms of read and write amplification?
    - A) They have identical amplification profiles
    - B) Leveled compaction generally bounds read amplification more tightly (via non-overlapping ranges per level) at the cost of higher write amplification from more frequent rewrites across levels; size-tiered compaction can reduce write amplification by compacting less often, at the cost of potentially higher read amplification from more overlapping tables
    - C) Size-tiered compaction eliminates write amplification entirely
    - D) Leveled compaction eliminates the need for Bloom filters
