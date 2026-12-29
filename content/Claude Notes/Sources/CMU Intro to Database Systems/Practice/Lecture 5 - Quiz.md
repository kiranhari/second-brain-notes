---
title: "Lecture 5 - Quiz"
tags: [quiz, cmu-db, lecture5]
---

# Lecture 5 — Quiz

## Medium

1. What is the primary benefit of maintaining multiple buffer pools instead of one monolithic pool?
   A. It eliminates the need for a disk scheduler
   B. It allows tailored eviction policies per object/table and reduces latch contention
   C. It allows the same physical page to be cached in two pools simultaneously for redundancy
   D. It removes the need for a page directory

2. In index-organized storage, what is stored in the leaf nodes instead of a record ID?
   A. A pointer to the mem-table
   B. A checksum of the tuple
   C. The full tuple itself
   D. A Bloom filter for the tuple

3. In a log-structured storage system, where does a read check first?
   A. The oldest SS-table on disk
   B. The mem-table
   C. The page directory
   D. The write-ahead log

4. What is an SS-table?
   A. A mutable in-memory structure used only for deletes
   B. An immutable, sorted, on-disk file produced by flushing a mem-table
   C. A secondary index used only for range scans
   D. A compressed backup of the buffer pool

5. Which workload characteristic makes universal compaction a good fit?
   A. Reads that need strong consistency guarantees
   B. Point updates to arbitrary old keys spread evenly across the whole dataset
   C. Heavy write/insert volume where reads mostly target recent data
   D. A fixed, small dataset that never grows

6. What does a tombstone record represent in a log-structured system?
   A. A corrupted SS-table that must be discarded
   B. A marker that a key has been logically deleted
   C. The oldest version of a key, kept for audit purposes
   D. A checksum mismatch detected during compaction

## Hard

1. Why does leveled compaction guarantee that a point lookup for a key needs to check at most one SS-table per level, for levels below Level 0?
   A. Because every level uses a shared Bloom filter across all its SS-tables
   B. Because compaction into those levels enforces non-overlapping key ranges across the SS-tables within a level
   C. Because Level 0 SS-tables are deleted immediately after every write
   D. Because leveled compaction disables deletes entirely

2. During compaction, two SS-tables each contain a record for key 103: the newer table has a tombstone (delete) for 103, and the older table has a put for 103 with value "X". What does the merged output contain for key 103?
   A. Both records, preserved for history
   B. Only the put with value "X", since older puts always win
   C. Only the tombstone, since the newer record wins regardless of operation type
   D. Neither record; conflicting records are dropped

3. What is the core mechanism SingleStore uses, according to the guest talk, to let a column store tolerate point updates and concurrent transactions reasonably well?
   A. It replaces the column store entirely with a B+Tree for all tables
   B. It makes the column-store encoding seekable and adds secondary hash indexes with per-row offsets, plus row-store-style locking, over a hot row-store segment
   C. It disables ACID guarantees to speed up writes
   D. It shards every table by column so updates never touch more than one shard

4. Why is "write amplification" specifically a cost of log-structured storage that tuple-oriented (slotted-page) storage does not generally incur for an untouched tuple?
   A. Tuple-oriented storage never writes tuples to disk at all
   B. In tuple-oriented storage, a tuple written once to a page stays there; in LSM trees, the same tuple can be re-read and re-written across multiple compaction passes even without further application writes
   C. Write amplification only affects systems using mmap()
   D. Tuple-oriented storage compresses data, eliminating amplification

5. What was the first significant technical change Facebook made when forking LevelDB into RocksDB?
   A. Switching from C++ to Rust
   B. Adding support for SQL queries
   C. Removing mmap() and replacing it with an explicit buffer-pool manager
   D. Converting the storage format from SS-tables to slotted pages

6. Why does Level 0 in leveled compaction allow overlapping key ranges while Level 1 and below do not?
   A. Level 0 SS-tables are flushed directly from the mem-table without any merge step, while higher levels result from a merge that enforces non-overlapping ranges by construction
   B. Level 0 only ever contains a single SS-table, so overlap is impossible
   C. Level 0 uses a different compaction algorithm that intentionally duplicates keys for redundancy
   D. Overlapping ranges in Level 0 are a bug that gets fixed by the next major RocksDB release

## Very Hard

1. A time-series workload inserts heavily and almost always queries only the last 10 minutes of data. Which compaction strategy is the better fit, and what specific structural property of that strategy makes the "recent data" query pattern cheap?
   A. Leveled compaction, because non-overlapping ranges guarantee single-file lookups for any key regardless of age
   B. Universal compaction, because the newest SS-tables (checked first) are where the queried data almost always resides, avoiding full-history scans
   C. Leveled compaction, because it discards old data automatically after a fixed time window
   D. Universal compaction, because it never requires background compaction at all

2. Suppose a key is updated 1,000 times and never deleted, with no compaction run in between. Before any compaction occurs, how many distinct physical records for that key exist across the mem-table and any flushed SS-tables, and why?
   A. Exactly 1, because the mem-table always overwrites in place and nothing is ever flushed prematurely
   B. Potentially more than 1, because each mem-table flush before the 1,000th update captures whatever single latest value existed in the mem-table at that moment, and a new mem-table starts fresh afterward, so successive flushes can each contribute one surviving record for that key
   C. Exactly 1,000, because every single put is always flushed to its own separate SS-table immediately
   D. Exactly 0, because no record exists until a delete or read forces a flush

3. Why does the lecture frame index-organized storage as solving the "double lookup" problem but explicitly not the deeper motivations behind log-structured storage?
   A. Because index-organized storage still requires in-place updates within pages, which is the deeper problem LSM trees solve by using only appends
   B. Because index-organized storage is only usable with hash indexes, not trees
   C. Because index-organized storage requires a separate buffer pool per index
   D. Because index-organized storage cannot support deletes at all

4. Joseph Victor states "no column store will ever be as fast as a row store on point queries." Given the lecture's framing of row vs. column data structures, what is the most precise underlying reason this holds?
   A. Column stores use more disk space per row than row stores
   B. Row-oriented layouts keep all of a single record's attributes physically adjacent, making a single-row fetch one localized read, while column-oriented layouts scatter a single record's attributes across separate per-column structures, requiring multiple fetches to reconstruct one row
   C. Column stores do not support indexes of any kind
   D. Row stores always run in memory while column stores never do

5. If leveled compaction must merge 10GB of overlapping Level N data down into Level N+1, why does the lecture describe this as potentially both reading ~10GB and writing ~10GB again, rather than just writing 10GB once?
   A. Because compaction always doubles the dataset size on disk permanently
   B. Because the existing on-disk data must first be read back into memory (via the buffer manager) before the merge can produce and write out the new, consolidated SS-table(s)
   C. Because every compaction pass writes two full redundant copies for fault tolerance
   D. Because leveled compaction always compresses, then decompresses, then recompresses the data three times
