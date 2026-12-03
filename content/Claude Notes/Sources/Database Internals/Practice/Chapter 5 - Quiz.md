---
title: "Chapter 5 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 5 — Quiz

No answers here — see [[Claude Notes/Sources/Database Internals/Practice/Chapter 5 - Quiz - Answers]].

## Medium

1. Which ACID property is primarily controlled by the application rather than the database itself?
   - A) Atomicity
   - B) Consistency
   - C) Isolation
   - D) Durability

2. What does it mean for a page to be "dirty" in the page cache?
   - A) It has been checksummed
   - B) It contains modifications not yet flushed to disk
   - C) It is scheduled for eviction
   - D) It failed a validation check

3. What is the main purpose of the write-ahead log?
   - A) To store the current schema version
   - B) To persist operations before the corresponding page changes, enabling crash recovery
   - C) To cache frequently read pages
   - D) To replace the need for a page cache

4. What distinguishes a dirty read from a nonrepeatable read?
   - A) A dirty read involves uncommitted data; a nonrepeatable read involves committed data that changed between two reads in the same transaction
   - B) A dirty read only applies to range queries
   - C) A nonrepeatable read always causes a transaction to abort
   - D) There is no difference; they are synonyms

5. What is the key difference between a lock and a latch, as this chapter defines them?
   - A) Locks guard logical data integrity and are held for a transaction's duration; latches guard physical structure integrity and are held briefly
   - B) Latches are only used in distributed systems
   - C) Locks are always faster to acquire than latches
   - D) Latches are managed by the lock manager, locks by the storage engine

## Hard

6. Why does a no-steal policy mean recovery never needs undo logging for committed data?
   - A) Because no-steal transactions always use physical logging
   - B) Because under no-steal, an uncommitted transaction's pages are never flushed to disk, so there is nothing to undo on disk from an aborted transaction
   - C) Because no-steal disables the write-ahead log entirely
   - D) Because no-steal only applies to read-only transactions

7. What specific anomaly does snapshot isolation prevent, and what anomaly can it still allow?
   - A) It prevents write skew but allows lost updates
   - B) It prevents lost updates but can still allow write skew
   - C) It prevents all anomalies; it is equivalent to serializability
   - D) It prevents dirty reads only

8. In optimistic concurrency control's three phases, what happens during the validation phase?
   - A) The transaction's changes are immediately made visible to others
   - B) Read and write sets are checked against concurrent transactions for conflicts that would violate serializability
   - C) The transaction acquires all necessary locks
   - D) The write-ahead log is checkpointed

9. What is Bélády's anomaly?
   - A) A security vulnerability in page caching
   - B) The counterintuitive result that increasing cache size can increase the number of evictions under a non-optimal replacement policy
   - C) A race condition specific to LRU caches only
   - D) A deadlock that occurs only in distributed caches

10. What does latch crabbing allow a thread to do during a B-Tree insert?
    - A) Hold every latch from root to leaf for the entire operation
    - B) Release a parent's latch as soon as the child below it is confirmed not full, since no structural change can then propagate upward
    - C) Avoid acquiring any latches at all
    - D) Replace latches with a single global lock

## Very Hard

11. A system uses the Thomas Write Rule under timestamp-ordering concurrency control. A write operation arrives with a timestamp older than the current max_write_timestamp for that value. What happens, and why is this safe?
    - A) The transaction is aborted, since the write is out of order
    - B) The write is silently ignored (not applied, not aborted), since a newer value already exists and the outdated write can have no correctness-relevant effect
    - C) The write overwrites the newer value, since writes always take priority
    - D) The system blocks until the newer transaction commits

12. A Blink-Tree reader is traversing toward a leaf and finds that the search key exceeds the current node's high key. What does this indicate, and what does the reader do?
    - A) The key does not exist anywhere in the tree; the search terminates
    - B) A concurrent structural change (e.g., a split) has occurred; the reader follows the node's sibling link to continue the search
    - C) The page is corrupted; the search aborts with an error
    - D) The reader must restart the entire search from the root

13. Why can the root node of a B-Tree almost always be latched optimistically (in shared mode) with very low cost, even under heavy concurrent write load?
    - A) The root is never modified
    - B) The root is always the last node in the tree to require a split, since all of its children must fill first, making the cost of an occasional retry rare
    - C) The root does not require a latch at all
    - D) The root is replicated across all cache levels

14. A database uses ARIES (steal/no-force). After a crash, which transactions does the redo phase apply to, and why does this include transactions that were never actually committed?
    - A) Only committed transactions, because redo only applies to successful work
    - B) Both committed and still-in-progress transactions, because redo first reconstructs the complete pre-crash state by repeating history, and incomplete transactions are rolled back separately afterward in the undo phase
    - C) Only in-progress transactions, since committed ones are already durable
    - D) No transactions; redo only processes checkpoint records

15. A real-world database's documented isolation level name (e.g., "repeatable read") is later found, via independent testing, to permit an anomaly its name would not suggest (e.g., lost updates or write skew). What is the most defensible conclusion to draw from this chapter's framework?
    - A) The chapter's isolation-level ladder must be wrong
    - B) Isolation-level names are conventions, not guarantees; the chapter's actual anomaly table, verified against the engine's tested behavior, is the only reliable way to know what protection a given level truly provides
    - C) The database in question cannot be ACID-compliant at all
    - D) This can only happen in distributed databases, never in a single-node engine
