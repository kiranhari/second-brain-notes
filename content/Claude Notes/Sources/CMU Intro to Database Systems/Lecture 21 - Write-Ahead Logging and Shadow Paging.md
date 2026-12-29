---
title: "Lecture 21 — Write-Ahead Logging + Shadow Paging"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 21
tags: [book-notes, databases, crash-recovery, write-ahead-logging, shadow-paging, course-notes, cmu-db]
status: done
---

# Lecture 21 — Write-Ahead Logging + Shadow Paging

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 21: "Write-Ahead Logging + Shadow Paging." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University (confirmed from the video itself — no guest speaker this lecture). Video: [YouTube](https://www.youtube.com/watch?v=CedEy54pe3g&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=21), published 18 Nov 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:21:50. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Durability after a crash comes down to a strict rule — never let a dirty page reach disk before the log record describing that change has been safely written first — and nearly every real database implements this as write-ahead logging with steal/no-force policies, rather than the historically older but much less practical shadow-paging alternative.

## Why this matters
Lectures 17–20 built up atomicity, consistency, and isolation through concurrency-control protocols (2PL, OCC, timestamp ordering, MVCC). This lecture and the next add the fourth ACID property, durability, plus the "A" that still needs defending after a crash: if the system ever tells the outside world a transaction committed, that has to remain true no matter what happens to the machine afterward (short of the data center melting down — that's next lecture's problem, and distributed replication's problem two weeks from now). This lecture sets up the vocabulary (steal/no-steal, force/no-force, physical/logical/physiological logging, checkpoints) that Lecture 22's ARIES recovery algorithm depends on entirely — you cannot understand how a database recovers from a crash without first understanding what it wrote down while it was still healthy.

## Direct quotes from the source
> [!quote] On the core motivating problem
> "The problem is if there's a bad storm and there's a major disruption to power... the system crashes and we lose everything in our buffer pool... we told the outside world that our transaction committed and we applied their change. But now... when we come back, we're not going to see that modification we made to A because we didn't write it out to disk." (7:24–8:00)

> [!quote] On the write-ahead rule itself
> "The database system is not allowed to write out any page that's been modified by a transaction from the buffer pool... before the log record that corresponds to those changes has been safely written out to disk... Why it's called the write ahead log — because you're writing ahead to the log before you write to the database system." (46:27–46:56)

> [!quote] On why shadow paging is a dead end
> "I don't want to dwell too much on shadow paging because again nobody does this or very few systems do it." (39:22–39:27)

> [!quote] On why logical logging mostly loses
> "If a query took an hour to run during normal operations, when I crash and come back, it's going to take an hour again to run that same query. So recovery could be potentially slow... So most systems do not do logical logging. Most systems are going to do physiological logging." (1:07:06–1:07:28)

> [!quote] On the "dirty secret" of commit durability
> "The dirty secret is every major data system is going to support what are called synchronous commits... It's not on by default in most systems, like in Postgres and in MySQL... even though write-ahead logging, you say your transaction committed, there's still like a five millisecond window depending on your group commit interval where you could still crash and lose data." (1:19:20–1:19:46)

## The chapter in full (so you never need to go back to the source)

### 1. The motivating problem (6:25–9:58)
The lecture opens with the simplest possible failure scenario: transaction T1 reads A, writes A (the change is applied directly in the buffer pool page), and commits. The database tells the application "you've committed" — the ACID guarantee that follow-on operations can rely on this change. Then a storm knocks out power before the dirty page in the buffer pool is flushed to disk. On restart, the buffer pool is gone and the change to A never made it to nonvolatile storage — the system has lied to the outside world about durability. **Crash recovery is the set of algorithms that make this impossible**: whatever happens to the machine (short of total destruction, covered under distributed replication later in the course), if the system acknowledged a commit, that data must survive. Recovery has two halves: (1) what the system does *during normal operation* to set itself up for recovery (this lecture), and (2) what it does *after a crash* to reconstruct correct state (Lecture 22, via the ARIES algorithm).

A subtlety Pavlo flags explicitly: there's a narrow, theoretically-acceptable race where the database safely durable-writes a commit but the acknowledgment network message to the client is lost before it arrives — the application is responsible for checking commit status itself in that case, even though "people don't write code that way" in practice.

### 2. Buffering, persistence, and the undo/redo primitives (10:24–14:21)
Reiterating a running theme of the course: data lives durably on nonvolatile storage (SSD, disk, S3), gets copied into the volatile, byte-addressable buffer pool to be manipulated, and dirty pages eventually get flushed back out — but only at page granularity (4 KB/8 KB), and hardware can only atomically guarantee a single page-sized write, not multiple. Durability therefore requires guaranteeing no partial transaction ever survives a crash — not "page 1 of 2 made it out but page 2 didn't."

Two recovery primitives follow directly from this:
- **Undo**: remove the effects of an incomplete or aborted transaction (whether aborted explicitly, rejected by a concurrency-control protocol, or caught mid-flight by a crash).
- **Redo**: reapply the effects of a transaction that *did* commit, so that after recovery it looks exactly as if that transaction fully executed.

Which of these you need, and how expensive they are, depends entirely on the buffer-pool policies chosen next.

### 3. Steal and force policies (14:29–21:51)
Two independent binary policies govern what the buffer pool is allowed to write to disk and when:

- **Steal / no-steal**: whether the system may evict a dirty page modified by an **uncommitted** transaction from the buffer pool, overwriting the last-committed version on disk. No-steal means uncommitted changes can never hit disk at all.
- **Force / no-force**: whether the system is **required** to flush every page a transaction modified to disk *before* acknowledging that transaction's commit. Force makes recovery trivially easy (a committed transaction's changes are guaranteed already durable) at the cost of commit-time latency; no-force defers that work.

The lecture's worked example shows why **no-steal + force** is awkward in practice: T1 writes A (uncommitted) and T2 writes B (about to commit), and A and B happen to live on the same physical page. Force says "flush everything T2 touched, including this shared page" the instant T2 commits; no-steal says "never write out A's uncommitted change." The straw-man fix is to make a page copy containing *only* T2's committed change, write that out, and keep T1's uncommitted change private — which is exactly the multi-versioning idea from Lecture 20, just applied at page granularity instead of per-tuple. Pavlo is explicit this toy fix is impractical (what if there's no room to copy the page? what if T1 never finishes — does T2 wait indefinitely, or time out like Databricks' 24-hour notebook-transaction kill switch?). The actual production-grade implementation of no-steal + force is **shadow paging** (§4).

The appeal of no-steal + force in the abstract: rollback becomes trivial (nothing uncommitted ever reached disk, so there's nothing to undo on disk, only in memory), and recovery is trivial (whatever's on disk is, by construction, only from committed transactions). The catch, raised directly in Q&A: no-steal means a transaction that touches more data than fits in memory can never finish, since its dirty pages can never be evicted before commit.

### 4. Shadow paging (24:21–39:22)
**Shadow paging**, invented by IBM for System R in the 1970s, is the real mechanism that implements no-steal + force. The database maintains two logical copies: a **master** copy (containing only committed data, reachable through a single **master page-table/directory pointer**) and a **shadow** copy (the private working area where an in-flight transaction's changes accumulate). Any page a transaction modifies gets **copied-on-write** into the shadow area first; the master copy and its page table are never touched until commit.

Mechanics:
1. On transaction start, the shadow page table initially mirrors the master page table exactly (no changes yet).
2. On each write, copy the affected page into the shadow area, apply the change there, and update the *shadow* page table's pointer for that page.
3. Concurrent read-only transactions always follow the master pointer, so they see only the master/committed version — never the shadow transaction's in-flight changes. (This is why LMDB, built this way, allows only a **single writer** plus multiple concurrent readers — it sidesteps having to reconcile multiple shadow writers.)
4. On commit, once all the transaction's shadow pages are safely flushed to disk, the system does **one atomic write** to the master pointer, swapping it to point at the new (former-shadow) page table. Every reader after that instant sees the committed changes; every reader before it didn't. This single atomic pointer flip is how shadow paging gets atomicity despite having touched arbitrarily many pages — you can't atomically write N pages, but you can atomically write one pointer.
5. On abort or crash mid-transaction, the shadow pages are simply discarded and the master pointer is never touched — rollback requires zero cleanup work, because nothing uncommitted was ever reachable from the master pointer.
6. Garbage collection of old/invalidated shadow pages happens afterward, same as multi-version garbage collection (Lecture 20).

This is structurally identical to multi-versioning (Lecture 20), just operating at **page granularity** instead of per-tuple, and it explains why LMDB (the most famous shadow-paging system today), early CouchDB (which append shadow pages to the end of the file to dodge fragmentation, then compact), FastDB, GemStone, and SQLite's pre-2010 "rollback mode" (actually a shadow-paging variant, not true shadow paging — see §5) all gravitated toward this family of ideas.

Pavlo also notes shadow paging, write-ahead logging, log-structured merge trees, and MVCC all share deep structural DNA (never overwrite in place; keep old + new versions around; atomically flip a pointer to make new data visible) — they get treated as separate concepts mainly because systems designers abstract the concerns of each subsystem (storage engine, concurrency control, durability, replication) separately, producing real redundancy across layers (Postgres itself effectively logs at multiple levels: the WAL, then the underlying filesystem's own journal, then the SSD's own internal logging).

**Shadow paging's two fatal weaknesses**, which explain why almost nobody uses it today:
1. **Copying cost.** Copying an entire page table (or, worse, an entire B+Tree path for an index-organized store like LMDB) on every write is expensive, especially at scale — this is strictly more work than writing a small diff.
2. **Fragmentation.** Repeated copy-on-write leaves holes/empty pages scattered through the database file. Since sequential I/O beats random I/O (a constant refrain all semester, true even on modern SSDs and was reportedly still true on Intel's Optane persistent-memory hardware per a live Q&A aside), these holes progressively degrade the file into something that behaves like random I/O, requiring expensive periodic garbage collection/compaction to fix. In 1970s hardware (System R's era) this was brutal; it remains a real tax today.

A side note on concurrency: shadow paging's awkward "two transactions modify the same page" conflict (§3) disappears cleanly if the system takes **exclusive page-level locks**, restricting each page to one writer at a time — this is exactly what a single-writer design like LMDB or SQLite's old rollback mode effectively guarantees by construction.

### 5. SQLite's (old) rollback journal mode (39:25–44:16)
SQLite used a shadow-paging-flavored scheme called **rollback journal mode** until 2010 (still available today for backward compatibility — SQLite famously guarantees its file format will be supported until 2035, since it's embedded in planes, satellites, and other infrastructure that must run essentially forever). Mechanically: before modifying a page in memory, SQLite first copies the page's *original, pre-change* content into a separate **journal file** on disk and flushes that copy. Only then does it modify the page in memory. On commit, all modified pages are written out to the main database file; once that's done, the journal file is deleted, and *that deletion is the commit point*.

If a crash happens mid-commit (say page 2 made it to the database file but page 3 didn't before the crash), recovery works backward from the surviving journal file: since the journal holds the *pre-transaction* version of every page the transaction touched, recovery simply copies every page recorded in the journal straight back into the main database file, unconditionally — overwriting whatever partial state the crash left, without needing to know which specific pages did or didn't make it out. Once recovery finishes reapplying the journal, it's deleted and new transactions can start.

This is the structural mirror image of shadow paging: shadow paging's master pointer says "here's the data to keep, ignore the shadow"; SQLite's journal file says "here's the data to roll back to, undo everything since." Both still suffer the same core shadow-paging weakness — potentially random I/O to scattered pages, even though in SQLite's specific example the two modified pages happened to be adjacent.

### 6. Write-ahead logging: the core protocol (44:43–54:55)
Shadow paging (and SQLite's old journal mode) force random I/O to arbitrary pages on every commit. The fix: maintain one **separate, append-only log file**, distinct from the database file, that records every change a transaction makes while running — with enough information to undo or redo any transaction regardless of whether it ultimately committed or not.

**The single rule that defines WAL** (the lecture's own most load-bearing sentence): *the database system may never write a modified page out to disk until the log record describing that modification has already been durably written to disk.* This is why it's called "write-ahead" — you write ahead to the log before you write to the actual data file. (A research-only inversion, "write-behind logging," exists for exotic hardware, but Pavlo is explicit: "don't do that for real.")

WAL is specifically what makes **steal + no-force** practical — the best-performing combination during normal operation:
- **Steal** is now safe because even if an uncommitted transaction's dirty page gets evicted and overwrites the committed version on disk, the log has a complete record of what it changed and from what, so it can always be undone later.
- **No-force** is now safe because even if a committed transaction's dirty pages haven't yet reached disk, the log record proving the commit happened lets recovery redo those changes with certainty.

**Log record structure**: when a transaction starts, a **begin** record is appended (used next lecture to mark the "demarcation line" for a transaction during recovery). Every subsequent write to an object appends a record containing the transaction ID, the object ID, the **before value** (for undo) and the **after value** (for redo). Under pure append-only MVCC-style storage, the before value is technically unnecessary (nothing is ever overwritten in place) — but most systems record it anyway for robustness. On commit, a **commit record** is appended, and crucially, every log record for that transaction *up to and including* the commit record must be flushed to durable storage *before* the system acknowledges the commit to the application. Log records from transactions that haven't committed yet may well already be sitting durably on disk at that point — that's fine, since the absence of a matching commit record is exactly the signal recovery uses to know a transaction must be undone.

**Performance trade-off named explicitly**: flushing (fsync) on every single commit is expensive — at "one to five milliseconds" per flush on a fast SSD, a database could be capped at roughly a thousand transactions per second, far short of the "hundreds of thousands to millions of transactions per second" some systems target.

### 7. Group commit (55:00–59:46)
**Group commit** batches multiple transactions' log flushes into one physical write: instead of flushing immediately on every commit request, the system waits for a short timeout window (think low single-digit milliseconds) and then flushes everything accumulated in the log buffer for every transaction that wants to commit within that window, in one shot. Pavlo cites a rule of thumb that most applications tolerate up to ~50ms of end-to-end latency per transaction (a figure borrowed from real-time ad-bidding auctions, which must respond within ~40-50ms) — so a 5ms group-commit window is well within budget for most workloads, while batching potentially thousands of commits into one flush.

Mechanically, the system alternates between (at least) two log buffers: while one buffer is being asynchronously flushed to disk, new transactions keep appending to the other buffer, so appends never block waiting on a flush in progress. This keeps every physical write to the log file sequential (pure appends), which is what makes WAL fast relative to the random I/O that shadow paging/journaling require. High-frequency-trading systems bypass this trade-off differently: in-memory databases with hardware-level fault tolerance (replicated execution across multiple machines, specialized low-latency networking) rather than relying on a durable on-disk log at all for their latency-critical path.

### 8. Logging schemes: physical, logical, and physiological (59:46–1:08:05)
Having established *when* log records must be written, the lecture turns to *what exactly* they should contain — three approaches:

1. **Physical logging.** Record a byte-level diff: "at this page, this offset, write these new bytes" (plus the before value, for undo) — conceptually a binary patch/diff, the same idea as a `git diff` at the byte level. Must be done for both data pages and every index touched by the change (indexes are, functionally, a second copy of the data and need their own recovery guarantees — skipping this means rebuilding indexes from scratch on recovery, which is what some in-memory/HFT systems deliberately choose to do, since they have to reload the whole dataset into memory anyway).
2. **Logical logging.** Record the actual query/statement that caused the change (e.g., the literal SQL string) rather than its physical effect. Recovery replays the query. Advantage: a single query that updates a billion rows produces *one* log record, versus physical logging's one record per modified row/page. Disadvantages, named explicitly: (a) non-deterministic constructs (random functions, current-timestamp calls) must be made deterministic on replay, or recovery produces different results than the original execution; (b) logs must preserve the *true* execution order of concurrently-running transactions at whatever isolation level they ran under, not just a logically-equivalent order; (c) **replay time is bounded below by original execution time** — a query that took an hour to run the first time takes an hour again during recovery, with "no magic wand" to speed it up. For these reasons, **most production systems do not use pure logical logging**.
3. **Physiological logging** (the hybrid most systems actually use). Record which *page* and *slot number* (a logical position within the page, corresponding to one tuple) were modified, plus a higher-level description of the change — without committing to an exact byte offset the way physical logging does. Because the log only pins down the *slot*, not the literal byte layout, the storage engine retains freedom to reorganize bytes within a page (e.g., during compaction) without invalidating already-written log records, while still being far cheaper and far more precise/replayable than full logical logging.

**Most systems — Postgres, MySQL/InnoDB, and the textbook/exam-relevant default for this course — use physiological logging.**

### 9. WAL-based replication and change data capture (1:05:11–1:10:32)
A write-ahead log's utility isn't limited to crash recovery — it's also the standard mechanism for **replication**: stream the log's records (not necessarily to disk; it can go straight over the network) to a second database node, which treats the incoming stream exactly like its own recovery log and replays it as if it were recovering from a crash. The receiving node never has to distinguish "recovering from my own crash" from "catching up on another node's committed changes" — the mechanism is identical either way.

This underlies **change data capture (CDC)**: tools that parse a database's WAL format and convert it into a structured stream of changes for downstream consumption (ETL pipelines, analytical warehouses like Snowflake/Databricks, the kind of pipeline a dbt-style tool builds on top of). Named tools: **Oracle GoldenGate** (the most expensive commercial option) and **Debezium** (open-source), which can feed a Kafka stream that downstream consumers turn into JSON documents for further transformation. The deeper point: "write-ahead log" doesn't have to mean "a file on local disk" — it can be a network stream to another system, and every mechanism discussed in this lecture (steal/no-force, physiological logging, group commit) still applies unchanged in that setting. Full cross-node consistency guarantees during replication are deferred to the distributed-databases unit later in the course.

### 10. Checkpoints — naive "blocking" version (1:10:32–1:19:53)
The obvious failure mode of WAL as described so far: the log **grows forever**. A database running for a year accumulates a year's worth of log records, and after a crash, recovery would have to scan the *entire* log from the beginning — even with fast physiological replay (not re-executing queries, as logical logging would require), scanning a year of records is still unacceptably slow.

**Checkpointing** bounds how far back recovery ever has to look. A checkpoint: flush all currently-dirty buffer-pool pages to disk, then write a **checkpoint log record** marking that this moment is a safe point — any change recorded before the checkpoint is now guaranteed to be durably reflected in the data files themselves, so recovery never needs to look earlier than the most recent checkpoint.

Pavlo deliberately presents the **naive/blocking (consistent) checkpoint protocol** first, flags it explicitly as "what you don't want to do," and saves the real, non-blocking version (fuzzy checkpointing) for Lecture 22:
1. Pause all query execution — no new transactions, nothing proceeds.
2. Flush every buffered log record to disk.
3. Flush every dirty buffer-pool page to disk.
4. Write a checkpoint record to the log and flush it.
5. Resume query execution.

**Recovery with a checkpoint**: scan the log *backward* from the most recent record toward the checkpoint. Any transaction that committed *before* the checkpoint can be ignored entirely — its effects are already durably on disk. Any transaction found with a commit record *after* the checkpoint must be **redone**. Any transaction found with changes recorded but no matching commit record must be **undone**. (This still requires scanning potentially the *entire* log beyond the checkpoint to discover every transaction active at checkpoint time — Lecture 22 fixes this by tracking an explicit list of in-flight transactions as part of the checkpoint itself.)

**Three concrete problems with blocking checkpoints**, all raised directly by students in Q&A and confirmed by Pavlo:
1. **Full-log scan is still sometimes required** to find every transaction that was active across the checkpoint boundary, since the naive scheme doesn't record who was running at checkpoint time.
2. **Pausing all queries to flush a potentially enormous buffer pool is itself slow** — on a system with, say, a 100-terabyte buffer pool that's heavily dirty, a single checkpoint could in the worst case require writing 100 TB before any query is allowed to resume.
3. **No universally correct checkpoint interval exists.** Checkpoint too often and you tax live query performance with constant flushing; checkpoint too rarely and recovery time balloons because more log has to be replayed. Real systems trigger checkpoints either on a time interval or on an accumulated-log-volume threshold (e.g., "take a checkpoint every 512 MB of log written," so an idle system isn't needlessly checkpointing) — the right tuning is workload- and risk-tolerance-specific; HFT-style systems might checkpoint every five minutes, while most systems need far less frequent checkpoints.

On log retention: checkpointing means you generally don't need to keep the *entire* historical write-ahead log forever (Postgres cleans up old WAL segments; Pavlo notes older MySQL versions were worse about this than newer ones) — but external regulatory requirements can override this (e.g., financial firms retaining logs for seven years under Sarbanes-Oxley-style audit rules), independent of what crash recovery itself strictly requires.

### 11. Closing summary and preview (1:19:53–1:21:50)
Pavlo's wrap-up: write-ahead logging is the dominant, superior choice for durability in virtually every production database, built on the steal + no-force combination enabled by the single "write log before data" rule. The one caveat flagged as a "dirty secret": **synchronous commit (forcing a real fsync before acknowledging commit) is often not the default** in major systems (Postgres and MySQL both ship with it off by default in many configurations), meaning there's a real window — bounded by the group-commit interval — where an acknowledged commit could still be lost on crash unless an operator explicitly enables synchronous commit.

Lecture 22 covers the full recovery algorithm, **ARIES** (Algorithm for Recovery and Isolation Exploiting Semantics), IBM's 1992 paper (a notoriously dense ~70-page description of exactly how to make redo/undo/analyze work correctly even if the system crashes *again* during recovery itself — a failure mode shadow paging never has to handle). Pavlo notes wryly that IBM researchers claim to have invented nearly every database technique "in the 80s" but frequently never published it — ARIES itself is the rare, fully-documented exception, and remains the field's gold standard reference for crash recovery even though most real systems implement variations on its high-level ideas (analyze/redo/undo) rather than the letter of the original paper.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Durability (the problem) | A committed transaction's changes must survive any crash, even though they were only applied to volatile-memory pages at commit time |
| Undo | Removing the effects of an incomplete/aborted transaction |
| Redo | Reapplying the effects of a transaction that did commit, so recovery reflects full execution |
| Steal / no-steal | Whether uncommitted-transaction dirty pages may be evicted/overwritten on disk before commit |
| Force / no-force | Whether all of a transaction's dirty pages must be flushed to disk before acknowledging its commit |
| No-steal + force | Simplest policy pairing: trivial rollback/recovery, but commit-time-expensive and blocks transactions bigger than memory |
| Shadow paging | Maintains a master (committed-only) and shadow (in-flight) copy of the database; commit = one atomic master-pointer swap |
| Master pointer | The single atomically-writable record pointing at the current committed page table/directory |
| Copy-on-write (shadow paging) | A transaction's first write to a page copies it into the shadow area rather than modifying the master version in place |
| LMDB | Most prominent production shadow-paging system; single-writer, multi-reader, B+Tree-path copy-on-write |
| SQLite rollback journal mode | Pre-2010 SQLite default; copies original page content to a separate journal file before modifying the main file in place |
| Write-ahead logging (WAL) | A separate append-only log recording every change; the database may never write a dirty page before its log record is durable |
| Write-ahead rule | The log record for a change must be flushed to disk before the corresponding data page may be flushed |
| Steal + no-force | The combination WAL enables; fastest normal-operation performance, at the cost of needing undo+redo on recovery |
| Begin / update / commit record | The three core WAL record types: marks transaction start, records a change (before/after values), marks successful completion |
| Group commit | Batches many transactions' log flushes into one periodic flush instead of flushing per-commit, trading a few ms of latency for throughput |
| Physical logging | Byte-level diff of exact page/offset changes; precise but expensive, one record per changed page |
| Logical logging | Records the executed query/statement itself; compact but non-deterministic-function-unsafe and no faster to replay than to originally execute |
| Physiological logging | Hybrid: records page + slot number + a higher-level change description; the scheme most real systems (Postgres, InnoDB) actually use |
| Change data capture (CDC) | Using the WAL's stream of changes to replicate or feed downstream systems (e.g., via Debezium, Oracle GoldenGate) |
| Checkpoint | A recorded safe point after flushing dirty pages/log, bounding how far back recovery must scan |
| Blocking (consistent) checkpoint | Naive checkpoint protocol: pause all queries, flush log then dirty pages, write checkpoint record, resume — simple but costly |
| Synchronous commit | Actually forcing an fsync before acknowledging commit; often off by default, creating a small window of possible data loss |
| ARIES | IBM's 1992 recovery algorithm (analyze/redo/undo), the field's gold-standard reference, covered next lecture |

## Explain it simply (the Feynman test)
Imagine you're writing an important letter by hand, and you're terrified the power might go out and you'll lose your place. Two strategies:

**Shadow paging** is like photocopying the entire notebook before you write a single new word, writing your changes only on the photocopy, and only when you're totally done do you staple a note to the front saying "use the new copy now, not the old one." If the power goes out mid-write, you just throw away the half-finished photocopy — the original notebook (the "master copy") was never touched, so nothing is lost or broken. The catch: photocopying the *whole* notebook every single time you want to change one sentence is slow and wasteful, and you end up with piles of half-used photocopies lying around that you have to clean up later.

**Write-ahead logging** is the opposite instinct: instead of copying the whole notebook, you keep a separate, skinny diary next to it. Before you write anything new in the actual notebook, you first jot down in the diary exactly what you're about to do ("crossing out word X on page 12, replacing with word Y"). Only after that's written down do you actually touch the notebook. If the power goes out mid-sentence, you don't need the notebook to be in a consistent state at all — you just read the diary from the last safe checkpoint forward, and it tells you exactly what you were in the middle of doing, so you can finish it or undo it. The diary is cheap to write (you're just jotting a line, not re-photocopying everything), and because you're always just adding to the end of it, writing to it is fast.

The one rule that makes the diary trick work at all: **you must write the diary entry before you touch the notebook, every single time, no exceptions** — otherwise the diary can't be trusted to tell you the truth about what state the notebook was really in when the power died.

## First-principles breakdown

**Claim examined**: "The write-ahead rule — log record before data page, always — is what makes steal and no-force simultaneously safe, and this is a strict logical necessity, not just a convention."

1. **Plain restatement**: once you allow steal (uncommitted changes can reach disk) and no-force (committed changes might *not* yet be on disk), the actual physical state of the data file at any instant can disagree with "the truth" in either direction — it might contain changes that should be undone, or be missing changes that should be redone. Something else has to be the single reliable source of truth about what *should* be true, and that something is the log.
2. **Ground truths this depends on**: (a) a log record, once flushed, is strictly append-only and never itself subject to the same steal/no-force ambiguity — the log's own durability has to be unconditionally guaranteed, which is exactly why the log flush, not the data-page flush, is the operation gating the commit acknowledgment; (b) the *order* of guarantees matters, not just their existence — if a data page could reach disk *before* its log record, a crash in that exact window would leave a physical page reflecting a change with no record anywhere of what that change was or whether its transaction ever committed, making both undo and redo impossible for that specific change; the log record must exist first precisely so there's always something to consult, regardless of which side of the "did the page also make it to disk" coin flip you land on.
3. **Empirical vs. asserted**: the lecture's own worked examples (§6, the T1/T2 begin-write-write-commit trace with the log buffer) directly demonstrate the mechanism rather than just asserting it — and the "dirty secret" of synchronous commit being off by default (§11) is a genuinely falsifiable, checkable claim about real Postgres/MySQL configuration defaults, not lecture color (it is independently confirmed by PostgreSQL's own WAL documentation, which describes `synchronous_commit` as a tunable, not an always-on guarantee).
4. **Rebuilt plainly**: durability isn't "write everything to disk before you say yes" (that's force, and it's slow) — it's "make sure *something* durable and append-only exists that fully describes what happened, before you let anything riskier (a dirty page write) happen." The log is a narrower, cheaper promise (sequential append, small records) that's made unconditionally, substituting for the more expensive promise (full random-access page flush) that would otherwise have to be made on every single write.
5. **Boundary this reveals**: the entire argument assumes the log flush itself is genuinely durable the instant it returns — if the underlying disk lies about having completed an fsync (a documented real-world failure mode called a "torn write" or a disk that caches writes and reports false completions, which PostgreSQL's own documentation explicitly warns about), the write-ahead rule's guarantee silently evaporates even though every line of database code did exactly what it was supposed to do. This is also exactly why `synchronous_commit=off` (§11) isn't a bug — it's the same boundary condition being deliberately, consciously traded away for latency, in a context where the operator has decided a few milliseconds of potential data loss is acceptable.

## Visual representation

### Write-ahead log record sequence for two interleaved transactions
```mermaid
sequenceDiagram
    participant T1 as Transaction T1
    participant LogBuf as Log Buffer (in memory)
    participant Disk as WAL file (on disk)

    T1->>LogBuf: BEGIN(T1)
    T1->>LogBuf: UPDATE(T1, A, before=A0, after=A1)
    Note over T1: page A updated in buffer pool (steal allowed)
    T1->>LogBuf: UPDATE(T1, B, before=B0, after=B1)
    T1->>LogBuf: COMMIT(T1)
    LogBuf->>Disk: flush ALL records up to and incl. COMMIT(T1)
    Disk-->>T1: fsync acknowledged
    Note over T1: ONLY NOW may the system tell the<br/>application "T1 committed"
    Note over Disk: dirty pages A, B may reach disk<br/>any time AFTER their log records are durable<br/>(no-force: could even be after commit ack)
```
The write-ahead rule is the arrow order: every `UPDATE` record reaches the WAL file before its corresponding data page does, and the `COMMIT` record must be durable before the commit is ever acknowledged to the caller.

### Shadow paging: copy-on-write page swap at commit
```mermaid
flowchart TD
    MP["Master Pointer\n(single atomically-writable record)"] --> MPT["Master Page Table\n(committed-only data)"]

    subgraph before["Before commit"]
    MPT --> PA0["Page A (v0)"]
    MPT --> PB0["Page B (v0)"]
    end

    T1["Transaction T1"] -->|"copy-on-write"| SPT["Shadow Page Table\n(T1's private working copy)"]
    SPT --> PA1["Page A (v1, T1's change)"]
    SPT -.unchanged, shared.-> PB0

    SPT -->|"on COMMIT: one atomic\npointer swap"| MP2["Master Pointer now points here"]
    MP2 -.becomes new master.-> SPT

    style MP fill:#555,color:#fff
    style SPT fill:#2a5,color:#fff
    style MP2 fill:#2a5,color:#fff
```
Readers following the master pointer before commit see only Page A (v0); the instant the master pointer is atomically swapped, every subsequent reader sees the shadow table (now itself the new master) with Page A (v1) — no reader ever observes a half-committed state.

## Worked example — built directly in your vault
Built `Examples/Lecture21-wal-trace.py`: a small, runnable simulation of a write-ahead log and crash-recovery replay, implementing the lecture's §6, §8, and §10 mechanics directly. It models a `WALRecord` (type: `BEGIN`/`UPDATE`/`COMMIT`/`CHECKPOINT`, transaction ID, object, before/after values), a `WriteAheadLog` that appends records and can be "flushed" (simulating durability) independently of whether the corresponding data page was ever written, and a `recover(log)` function implementing the lecture's backward-scan-to-last-checkpoint algorithm: it walks the log from newest to oldest, finds the last checkpoint, then classifies every transaction active since that point as either **redo** (has a commit record) or **undo** (no commit record) — exactly the steal/no-force recovery logic from §6 and §10. The script traces three scenarios straight from the transcript: (1) a committed transaction whose dirty pages were never flushed before a simulated crash, proving redo recovers it correctly from the log alone (§6); (2) an in-flight, uncommitted transaction that had already "stolen" (written) a dirty page to disk before crashing, proving undo correctly reverses it using the log's before-values (§3, §6); (3) a full checkpoint-bounded recovery trace matching the lecture's T1/T2/T3 example (§10) where T1 committed before the checkpoint (ignored), T2 committed after (redone), and T3 never committed (undone). Includes `assert`-based self-checks confirming the final reconstructed state matches what each scenario's correct recovery outcome should be.

## Real-world implementation guide
You run Oracle and MongoDB in production (Spring/JPA), and Postgres/MySQL are extremely likely somewhere in your stack too — every one of these systems is implementing a variant of exactly what this lecture describes:

1. **Know your database's actual durability default before you trust it.** Per §11, `synchronous_commit` (Postgres) and the equivalent InnoDB flush setting in MySQL are frequently *not* fully durable-by-default in their out-of-the-box configuration — a crash within the group-commit window can silently lose a small number of "committed" transactions. If your application has any workload where losing a just-acknowledged commit is unacceptable (financial transactions, order confirmations), explicitly check and, if needed, enable the fully-synchronous setting, and understand the latency cost you're accepting in exchange.
2. **Understand what your ORM/driver assumes about commit acknowledgment.** Per §1's network-race aside, a client that treats "my commit() call returned" as unconditionally meaning "my data is safe" is making an assumption the protocol technically doesn't 100% guarantee (the ack message itself could be lost) — for most applications this is a non-issue, but it matters for anything that must reconcile "did this actually commit" after a connection drop.
3. **If you ever evaluate an embedded/edge database (SQLite, LMDB), know which durability family it uses.** Per §4–§5, LMDB's shadow-paging, single-writer design and SQLite's WAL-mode-vs-rollback-journal choice have very different concurrency and performance characteristics (steal+no-force WAL generally wins on write throughput; shadow paging wins on recovery simplicity) — picking the wrong one for a write-heavy, multi-writer workload is a design mistake you'd otherwise only discover under load.
4. **If you ever build or evaluate a CDC/replication pipeline**, per §9, know that tools like Debezium are reading your database's actual physiological WAL format, not re-running your queries — meaning schema changes, non-deterministic functions, and replication lag are governed by exactly the physiological-logging trade-offs this lecture describes, not some independent replication-specific mechanism.

Checklist for this week:
- [ ] Check whether your production Postgres/MySQL instance has synchronous/durable commit enabled, and if not, document the actual data-loss window you're accepting (group-commit interval) so it's a conscious decision, not an accident.
- [ ] Run `Examples/Lecture21-wal-trace.py` and trace the checkpoint-bounded recovery scenario (3) by hand before running it, predicting which transactions get redone vs. undone, then check your prediction against the script's output.
- [ ] If you've ever used SQLite in an embedded context, check which journal mode it's actually running in (`PRAGMA journal_mode`) and confirm whether that matches the concurrency behavior you assumed.

## What the source doesn't tell you — community perspective (2024–2026)
- **PostgreSQL's own WAL documentation independently confirms the write-ahead rule and the checkpoint mechanism described in §6 and §10**, including the exact trade-off the lecture names: checkpoints are triggered by `checkpoint_timeout` (default 5 minutes) or `max_wal_size` (default 1 GB), whichever comes first, and reducing either makes checkpoints more frequent (faster recovery, more flush overhead) — a direct, documented confirmation of Pavlo's "no right answer, it depends on pain tolerance" framing. Postgres also documents `full_page_writes`, a mechanism the lecture doesn't cover: the *first* modification to a page after a checkpoint gets logged as a full physical page image (not just a diff), specifically to guard against torn writes where an OS crash mid-write leaves a page containing a mix of old and new data — a real-world refinement the lecture's physiological-logging description glosses over. *(Source: [PostgreSQL docs — WAL Configuration](https://www.postgresql.org/docs/current/wal-configuration.html), [PostgreSQL wiki — Full page writes](https://wiki.postgresql.org/wiki/Full_page_writes))*
- **SQLite's own WAL documentation confirms §5's rollback-journal description and shows the inverse scheme SQLite eventually adopted** (true write-ahead logging, not shadow paging, as of SQLite 3.7+): instead of copying original pages into a journal before overwriting the main file (rollback journal / "roll back mode"), SQLite now appends *changed* pages into a separate `-wal` file while leaving the main database file untouched until a checkpoint — meaning modern SQLite actually ended up on the same side of the steal/no-force-vs-shadow-paging divide as Postgres/MySQL, confirming Pavlo's "they got rid of this and switched to WAL" claim precisely. SQLite's docs add an operational caveat the lecture doesn't mention: WAL mode is not recommended for very large (gigabyte-plus) single transactions, where traditional rollback-journal mode is actually faster. *(Source: [SQLite — Write-Ahead Logging](https://www.sqlite.org/wal.html))*
- **Real-world WAL bugs still happen even in mature systems.** A December 2026 community write-up documents a known SQLite WAL-mode corruption bug affecting versions before 3.51.3 (and an earlier patched 3.44.6/3.50.7), underscoring that even a "solved," thirty-plus-year-old technique like WAL still has live, version-specific correctness edge cases in production software — a useful real-world caveat against treating "we use WAL" as an automatic guarantee of correctness without also tracking the specific implementation's bug history. *(Source: community SQLite WAL-mode analysis, December 2026 — see also the official SQLite WAL documentation's own version-compatibility notes)*

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle/MongoDB background, the most valuable connection in this lecture is realizing that **"durable" in your application code is a layered promise, not a single fact** — Oracle's redo log, MongoDB's own WAL-equivalent (the oplog/journal), the underlying filesystem's journal, and the SSD's own internal logging are all independently implementing some version of the write-ahead rule described here, stacked on top of each other, each unaware of the others (exactly the redundancy Pavlo calls out explicitly in §4). When you've seen "write amplification" cited as a mysterious performance tax in production incidents, this lecture gives you the actual mechanism: every layer in that stack is separately paying the cost of its own write-ahead guarantee, and none of them can safely skip it just because a layer above or below already did the same work.

The second connection worth making explicit: **Lecture 20's MVCC and this lecture's shadow paging are not just "structurally similar" as Pavlo says in passing — they are the same idea at two different granularities facing the same fundamental trade-off.** MVCC keeps multiple tuple versions to avoid reader/writer blocking; shadow paging keeps multiple *page* versions to avoid the no-steal/force conflict. Both pay the identical tax (extra storage, garbage collection) for the identical benefit (never blocking a reader against an in-flight writer) — the only real difference is where in the stack the versioning happens. If you've ever wondered why Postgres's MVCC implementation and its WAL implementation both need to agree on what "committed" means (a connection the lecture explicitly flags as "we'll need this next lecture"), it's because they're solving structurally related problems (what's visible/durable as of this instant) using different versioning granularities, and a bug in either one's notion of "committed" would corrupt the other's guarantees too.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production database you actually operate.
- [ ] Before Lecture 22 (crash recovery / ARIES), be able to explain from memory why a blocking checkpoint's "scan to find all active transactions" problem specifically requires tracking in-flight transaction IDs at checkpoint time, not just scanning backward — this is exactly the gap Lecture 22's fuzzy checkpointing closes.
- [ ] Run `Examples/Lecture21-wal-trace.py` and add a fourth scenario: a transaction that started before the checkpoint and committed after it, to check your own intuition about which direction of "straddling the checkpoint boundary" requires redo vs. undo.

## Questions / things to decide for your own vault
- Whether to add a short companion note comparing the three "never overwrite in place" families covered across Lectures 5 (LSM trees), 20 (MVCC), and 21 (shadow paging/WAL) side by side, since this lecture explicitly names all three as structurally related ideas applied at different granularities — a strong candidate for the Step 5 quick-reference pattern once this vault has a few more lectures to compare against.
- Whether to track, in a running note, every place this course mentions a *specific* default configuration value for a real system (Postgres synchronous_commit, MySQL's old vs. new WAL cleanup behavior, checkpoint intervals) as a single consolidated "production defaults to check" checklist, since these keep surfacing lecture over lecture as practically actionable facts distinct from the conceptual material.

## Practice
- Exercises: [[Lecture 21 - Exercises]] · Answers: [[Lecture 21 - Exercises - Answers]]
- Quiz: [[Lecture 21 - Quiz]] · Answers: [[Lecture 21 - Quiz - Answers]]
- First-principles assignments: [[Lecture 21 - First-Principles Assignments]] · Answers: [[Lecture 21 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture21` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [PostgreSQL docs — WAL Configuration](https://www.postgresql.org/docs/current/wal-configuration.html) — confirms checkpoint triggers (checkpoint_timeout, max_wal_size) and the tuning trade-off described in §10
- [PostgreSQL wiki — Full page writes](https://wiki.postgresql.org/wiki/Full_page_writes) — documents the torn-write protection mechanism not covered in the lecture itself
- [SQLite — Write-Ahead Logging](https://www.sqlite.org/wal.html) — confirms SQLite's rollback-journal-to-WAL transition described in §5 and the lecture's claim about the 2010 switch

## Footnotes
[^1]: The IBM System R shadow-paging origin and LMDB/CouchDB/FastDB/GemStone comparison, cited at ~24:21–26:55.
[^2]: The SQLite rollback-journal-mode walkthrough and its 2010 replacement by write-ahead logging, cited at ~39:25–44:16.
[^3]: The ARIES algorithm attribution (IBM, 1992 paper, ~70 pages) and Pavlo's aside about IBM's historical but frequently unpublished precedence in database research, cited at ~1:20:01–1:21:08.

## Claude's pick — what I'd flag as most important
- The single-sentence write-ahead rule in §6 ("log record before data page, no exceptions") is the one idea in this entire lecture that, if internalized precisely, makes every other mechanism (steal, no-force, group commit, checkpoints) fall out as a direct consequence rather than a separate thing to memorize.
- The structural kinship between shadow paging (§4), MVCC (Lecture 20), and LSM trees (Lecture 5) — all three are "never overwrite in place, atomically flip a pointer to the new version, clean up garbage later" — is the single most transferable insight in the lecture, because it means understanding any one of them deeply makes the other two much easier to reason about, even though the course presents them as unrelated topics weeks apart.
- The "dirty secret" about synchronous commit defaults (§11) is the most immediately actionable fact in the lecture for anyone running a real production database — it's a one-line configuration check that most engineers have never actually verified against their own assumptions about what "committed" means on their system.

## Related
- Previous: [[Lecture 20 - MVCC Multi-Version Concurrency Control]]
- Next: [[Lecture 22 - Database Crash Recovery]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built)*
