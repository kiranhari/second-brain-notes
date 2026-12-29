---
tags: [book-notes, course-notes, cmu-db, practice, quiz]
---

# Lecture 20 - Quiz

See [[Lecture 20 - MVCC Multi-Version Concurrency Control]] for the full note. Answers: [[Lecture 20 - Quiz - Answers]]

## Medium

**M1.** What are the two defining properties MVCC provides relative to a single-version pessimistic scheme like 2PL?
A. Writers never block writers; readers never block readers
B. Writers never block readers; readers never block writers
C. All transactions execute serially; no aborts are ever needed
D. Readers never see committed data; writers always see the latest version

**M2.** Under MVCC, what does a version's "end timestamp" of null/infinity indicate?
A. The version was created by an aborted transaction
B. The version is the current, newest version of that logical tuple
C. The version has been garbage collected
D. The version can never be read by any transaction

**M3.** What is the purpose of the global transaction status table in an MVCC implementation?
A. It stores the physical page location of every tuple
B. It tracks whether each transaction is active, committed, or aborted
C. It replaces the need for begin/end timestamps entirely
D. It is only used during garbage collection, never during normal reads

**M4.** Which version storage scheme does the lecture identify as the one Postgres actually uses?
A. Delta storage (rollback segments)
B. Time-travel storage
C. Append-only storage
D. In-memory-only storage with no persistence

**M5.** What rule does the lecture use to resolve two concurrent transactions both trying to write the same object under basic MVCC + timestamp ordering?
A. Last-writer-wins: the most recent write always overwrites
B. First-writer-wins: whichever transaction installs its version first wins, and the other aborts
C. Both writes are merged into a single combined version
D. The transaction with the lower transaction ID always wins, regardless of timing

## Hard

**H1.** A transaction running under Postgres's default isolation level re-reads the same row twice, and a different transaction commits an update to that row in between the two reads. What does the first transaction see on its second read?
A. The original value both times, because Postgres's default is repeatable read
B. The updated value, because Postgres's default (read committed) re-establishes a fresh snapshot per statement
C. An error, because Postgres detects a conflict and aborts
D. Whichever value is smaller, as a deterministic tie-break

**H2.** Why does MySQL/InnoDB store a row's primary key — rather than a physical page/slot pointer — as the value inside every secondary index?
A. Primary keys take less disk space than physical pointers in all cases
B. It avoids having to update every secondary index whenever the head of the version chain moves
C. MySQL does not support physical record IDs at all
D. It is required by the SQL standard for all secondary indexes

**H3.** What specifically makes "cooperative cleaning" (opportunistic GC during normal reads) insufficient on its own, according to the lecture?
A. It is too slow to ever complete before new versions are created
B. It requires taking logical locks on every object it cleans
C. Versions that nobody ever reads again ("dusty corners") never get cleaned this way
D. It only works with delta storage, not append-only storage

**H4.** A long-running read-only analytics transaction starts and stays open for hours against an append-only MVCC table under heavy concurrent writes. What is the direct consequence for garbage collection?
A. None — garbage collection is unaffected by read-only transactions
B. The GC watermark cannot advance past that transaction's start point, so otherwise-dead versions accumulate and cannot be reclaimed
C. The analytics transaction is automatically killed to let GC proceed
D. Garbage collection switches to transaction-level GC automatically to compensate

**H5.** Why does Postgres store multiple index entries per logical tuple when a version chain spans multiple physical pages, unlike most other MVCC systems?
A. Postgres does not support secondary indexes
B. It trades faster scans for slower deletes, avoiding the need to walk an entire version chain to find one tuple
C. It is a bug that has never been fixed
D. It only happens when time-travel queries are enabled

## Very Hard

**V1.** Two transactions, T1 and T2, both start under snapshot isolation and each reads a shared invariant before independently writing based on what they read, producing a combined final state that respects neither transaction's individual intent correctly and could not arise from any serial execution of the two. Which specific guarantee does snapshot isolation fail to provide that would have prevented this?
A. Atomicity
B. Durability
C. Serializability
D. Read consistency within a single statement

**V2.** Consider a table using time-travel storage (SQL Server's scheme) versus one using append-only storage (Postgres's scheme). A background GC process needs to reclaim dead versions. Why does the time-travel scheme avoid a specific interference problem that the append-only scheme has?
A. Time-travel storage never needs garbage collection at all
B. In append-only storage, GC must touch the same live table pages that active transactions are concurrently reading/writing, while time-travel storage confines old versions to a separate area GC can clean without touching the hot main table
C. Time-travel storage does not support multiple versions, so there is nothing to collect
D. Append-only storage uses more CPU per version than time-travel storage, unrelated to interference

**V3.** A database uses delta storage and newest-to-oldest version chain ordering. A transaction needs to reconstruct the value of a tuple as of three versions ago. What must the engine do, and why is this more efficient than append-only storage would be for a wide row with many columns but only one column typically modified per update?
A. It must scan the entire table; delta storage offers no advantage here
B. It materializes the current tuple in memory and applies stored diffs backward in order; this is cheaper because each diff stores only the changed columns, not a full-row copy
C. It must contact every secondary index to find the old version
D. It is impossible to reconstruct old versions under delta storage

**V4.** Relating this lecture to Lecture 13's Halloween problem: why does MVCC's "never update in place" design structurally avoid the Halloween problem's specific failure mode, even though MVCC was not designed with that bug class in mind?
A. MVCC prevents all scans from ever running concurrently with writes
B. A scan under MVCC walks immutable, fixed physical versions rather than a row that can physically relocate out from under the scan mid-traversal
C. The Halloween problem only occurs in systems without secondary indexes, which MVCC requires
D. MVCC physically deletes old versions immediately, so there is nothing stale left for a scan to re-encounter

**V5.** Under MVCC + 2PL (not basic timestamp ordering), what specifically still requires locking, and what no longer does, compared to pure single-version 2PL?
A. Nothing changes; MVCC + 2PL behaves identically to single-version 2PL
B. Reads still require shared locks exactly as before; only writes are lock-free
C. Writer-vs-writer conflicts still use exclusive locking on the logical object; reads no longer need any lock at all, since timestamp visibility handles them
D. Both reads and writes become entirely lock-free; 2PL is only used for deadlock detection
