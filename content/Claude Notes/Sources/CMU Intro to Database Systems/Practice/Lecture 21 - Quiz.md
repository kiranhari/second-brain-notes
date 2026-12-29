---
title: "Lecture 21 - Quiz"
tags: [book-notes, practice, cmu-db]
---

# Lecture 21 — Write-Ahead Logging + Shadow Paging — Quiz

No answers in this file. See [[Lecture 21 - Quiz - Answers]] for the answer key with explanations. Full note: [[Lecture 21 - Write-Ahead Logging and Shadow Paging]].

## Medium

**M1.** What does the "steal" policy determine?
A. Whether a transaction is allowed to read uncommitted data from another transaction
B. Whether the buffer pool may evict a dirty page modified by an uncommitted transaction, overwriting disk
C. Whether a transaction may abort another transaction's in-progress writes
D. Whether the log buffer may be flushed before a checkpoint completes

**M2.** Under the "force" policy, when must all of a transaction's dirty pages be written to disk?
A. Immediately after each individual write operation
B. Before the transaction is allowed to acknowledge that it has committed
C. Only when the buffer pool becomes full
D. Only during a checkpoint, regardless of commit status

**M3.** In shadow paging, what does the master pointer point to?
A. The most recently created shadow page table, regardless of commit status
B. The current page table/directory containing only committed data
C. The transaction status table tracking active transactions
D. The write-ahead log's most recent flushed record

**M4.** What is the defining rule of write-ahead logging?
A. The database must flush all dirty pages before any log record is written
B. A log record must be durable on disk before its corresponding data page may be written to disk
C. Log records and data pages must always be written in a single atomic batch
D. Only committed transactions may ever produce log records

**M5.** Which combination of buffer-pool policies does write-ahead logging specifically make practical?
A. No-steal and force
B. Steal and force
C. Steal and no-force
D. No-steal and no-force

**M6.** What is the main advantage of logical logging over physical logging?
A. It never requires an undo value
B. It produces far fewer log records for a query that affects many rows
C. It always replays faster than the original query executed
D. It is immune to non-deterministic functions

**M7.** What does a checkpoint record, once written, guarantee about the database?
A. All transactions in the system have committed
B. The dirty pages in the buffer pool as of that point have been flushed to disk
C. The write-ahead log can now be deleted entirely
D. No future transaction can be undone

**M8.** Which company/project is cited as the most prominent production system built on shadow paging?
A. PostgreSQL
B. MySQL/InnoDB
C. LMDB
D. SQLite (current default mode)

## Hard

**H1.** A transaction modifies pages A and B, which happen to live in the same physical page on disk, while a second transaction's write to that same shared page has already committed under a no-steal + force policy. What is the described "straw-man" fix for this conflict?
A. Force the first transaction to abort immediately
B. Copy the page, including only the committed transaction's changes, and write that copy out
C. Delay the commit of the second transaction until the first also commits
D. Merge both transactions' changes into a single new page version

**H2.** Under steal + no-force, why is it acceptable for a log to contain update records from a transaction that never ends up committing?
A. Because those records are deleted before the log is flushed
B. Because the absence of a matching commit record is exactly what recovery uses to know the transaction must be undone
C. Because steal never actually allows uncommitted changes to reach disk
D. Because logical logging ensures uncommitted records are automatically invalid

**H3.** Why does physiological logging record a page and slot number rather than an exact byte offset the way physical logging does?
A. To make the log file smaller regardless of content
B. To allow the storage engine to reorganize bytes within a page without invalidating already-written log records
C. To avoid ever having to record a before-value
D. Because slot numbers are required for replication, unlike byte offsets

**H4.** A database uses group commit with a 5-millisecond batching window. What is the primary trade-off this introduces compared to flushing on every individual commit?
A. It reduces durability guarantees to effectively zero
B. It adds up to roughly one batching-window's worth of commit latency in exchange for much higher throughput
C. It eliminates the need for a write-ahead log entirely
D. It requires switching to logical logging

**H5.** How does shadow paging achieve atomicity across a transaction that modified many pages, given that hardware can only atomically write a single page?
A. By taking a global lock on the entire database during commit
B. By performing one atomic write to a single master-pointer record that switches which page table is current
C. By writing all modified pages in a single hardware transaction across the whole disk
D. By requiring the operating system to guarantee multi-page atomic writes

**H6.** Why does SQLite's pre-2010 rollback journal mode write the *original* (pre-change) page content to the journal file, rather than the new, post-change content?
A. Because the main database file is only modified after the journal write, so recovery can restore pre-transaction state by replaying the journal unconditionally
B. Because post-change content would require more storage space
C. Because SQLite's format requires journal entries to be byte-for-byte diffs
D. Because writing original content allows multiple concurrent writers to proceed safely

## Very Hard

**V1.** A system using steal + no-force crashes. During recovery, before any redo/undo is applied, a second crash occurs partway through the recovery process itself. Which property, uniquely associated with shadow paging and absent by default in the naive checkpoint scheme described in this lecture, would make this double-crash scenario non-issue for a shadow-paging system?
A. Shadow paging transactions are always idempotent during redo
B. Shadow paging's recovery simply ignores whatever is in the shadow area and never performs redo/undo at all, so a second crash during "recovery" has nothing in-progress to corrupt
C. Shadow paging writes two independent master pointers for redundancy
D. Shadow paging automatically triggers a checkpoint on every recovery attempt

**V2.** Consider a transaction T that is active (not yet committed or aborted) both before and after a blocking checkpoint, and the system crashes afterward without T ever committing. Which of the following correctly describes what recovery must do, and why the naive blocking-checkpoint protocol described in this lecture cannot avoid this cost?
A. Nothing is needed, since the checkpoint flushed T's dirty pages
B. Recovery must scan backward past the checkpoint into the earlier log to find T's full set of changes to undo, because the naive protocol does not separately record which transactions were active at checkpoint time
C. Recovery can safely ignore T entirely, since it started before the checkpoint
D. Recovery must redo T's changes, since force guarantees they are already durable

**V3.** A database combines MVCC (per-tuple versioning, Lecture 20) with write-ahead logging (this lecture). Why does the lecture's closing remark that "a version chain and a write-ahead log both need to agree on what 'committed' means" matter specifically for recovery correctness, rather than being a merely cosmetic overlap?
A. Because MVCC and WAL are mutually exclusive techniques and a system must choose only one
B. Because if the WAL's recovered notion of which transactions committed disagrees with which versions the MVCC chain considers visible, recovery could restore a database state where some readers would see tuple versions inconsistent with the transactions the log considers committed
C. Because MVCC eliminates the need for undo records entirely, making WAL's undo logic irrelevant
D. Because write-ahead logging only applies to single-version systems and is incompatible with MVCC by design

**V4.** Why does the lecture argue that logical logging's replay-time-equals-original-execution-time property is a more fundamental limitation than its non-determinism problem, in the specific context of a system that must minimize recovery time after a crash?
A. Because non-determinism can always be fixed by capturing function outputs at original execution time, but no equivalent fix exists for shortening an inherently long-running query's replay — the limitation is structural, not an implementation gap
B. Because non-determinism never actually occurs in real workloads
C. Because replay time is only a problem for physical logging, not logical logging
D. Because physiological logging also suffers from the same replay-time bound, making it irrelevant for comparison
