---
title: "Lecture 22 — Database Crash Recovery ✸ ClickHouse Database Talk"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 22
tags: [book-notes, databases, crash-recovery, aries, write-ahead-logging, course-notes, cmu-db]
status: done
---

# Lecture 22 — Database Crash Recovery ✸ ClickHouse Database Talk

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 22: "Database Crash Recovery." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University (confirmed from the video itself). This lecture is flagged as a "Database Talk": the final ~11 minutes (from 1:06:35) are a guest flash talk by **Robert Schulze** of **ClickHouse** on data organization and sparse/skipping indices. Video: [YouTube](https://www.youtube.com/watch?v=X2jc4qalNy0&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=22), published 20 Nov 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:17:53 (per the video player). Fetched via full transcript extraction (YouTube transcript panel) on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> ARIES recovers a crashed database in exactly three ordered passes over a write-ahead log — analysis (figure out who was running and what pages were dirty), redo (replay *every* change, even ones later undone, to deterministically reach the exact pre-crash state), then undo (roll back only the losing transactions, logging every reversal as a compensation log record so a second crash mid-recovery is itself idempotently recoverable) — and fuzzy checkpointing makes this bounded in time without ever stopping the world.

## Why this matters
Lecture 21 covered the write side of recovery: what to put in the write-ahead log during normal operation so that a later recovery is *possible* (undo/redo records, the steal/no-force buffer pool policy, a naive blocking checkpoint). This lecture is the other half — the actual algorithm, ARIES (Algorithms for Recovery and Isolation Exploiting Semantics), that reads that log back after a crash and reconstructs the database to exactly the state it was in at the moment of the crash, with no torn writes and no half-finished transactions surviving. This is the last "how do I build a safe, correct single-node database" lecture of the course — Pavlo says so explicitly at the end ("at this point in the semester, you know how to build now a safe and correct single-node database system") — before the course pivots to distributed databases next lecture, where crash recovery and consensus interact in much harder ways. The ClickHouse talk is a capstone data point for a very different engineering trade-off: an analytical, append-mostly columnar system that deliberately sacrifices update/delete speed for ingest and scan speed, using sparse indexing and granule-level pruning instead of fine-grained B+Tree secondary indexes — a direct contrast to every OLTP-oriented system discussed all semester.

## Direct quotes from the source
> [!quote] On ARIES's guiding philosophy
> "One of the key differences that we'll see in ARIES is that it's going to be overly careful to make sure we don't lose anything... I'd rather make sure I'm super careful and then slowly peel back some of the pieces to make it faster." (4:24–4:43)

> [!quote] On the three phases and their fixed order
> "What differs [in] what ARIES does from what other data systems were doing prior to this paper is that sometimes they were doing the redo first and sometimes they were doing the undo first. But this thing is going to be super careful and make sure that you do the redo first [then] the undo, and then once you finish that last phase then you say that now the [database] is fully returned back to the correct state." (4:51–5:06)

> [!quote] On why CLRs exist at all
> "There's not going to be any log records that say has this page been flushed to disk. So we don't know when we come back and crash which of these changes actually made it out to disk yet. Sometimes we can, sometimes we don't." (30:54–31:08)

> [!quote] On recovering from a crash during recovery itself
> "If I crash during the redo... I do nothing. I because all I'm doing is just pedantically reapplying the changes over again. I may be overwriting the same change over and over again, but that's okay. I'm guaranteed to end up with the same database state." (1:03:51–1:04:17)

> [!quote] Robert Schulze (ClickHouse) on why sparse indexing works
> "We say that this index is a sparse index because it points only to every 8,192 row and not to every row... the index is so small that we load it and pin it in memory." (1:13:11–1:13:35)

> [!quote] Pavlo's closing assessment of ClickHouse's engineering
> "ClickHouse is an amazingly engineered system... when I think Yandex first announced it in 2016, I thought it was fake. I thought it was vaporware... the amount of engineering these guys do to make this work is phenomenal." (1:16:38–1:17:17)

## The chapter in full (so you never need to go back to the source)

### 1. Recap and framing (0:26–3:41)
Every recovery protocol has two halves. Lecture 21 covered the first half — what you do *during normal operation* (maintaining a write-ahead log of undo/redo information) so that recovery is possible later. This lecture covers the second half: after a crash, the system comes back online, reads what it recorded, and reconstructs the database to its exact pre-crash state — restoring committed transactions' effects, and fully rolling back any transaction that was active (uncommitted) at the moment of the crash, so there are no torn writes or partial transactions. The buffer pool policy is **steal, no-force**: *steal* means dirty pages belonging to uncommitted transactions can be evicted to disk before commit; *no-force* means committed transactions' dirty pages are *not* required to be flushed at commit time. Lecture 21 also introduced a naive blocking checkpoint scheme, which this lecture replaces with something far better (§7).

### 2. Introduction to ARIES (3:42–7:42)
**ARIES** = Algorithms for Recovery and Isolation Exploiting Semantics, developed at **IBM Research** as part of the DB2 project, published circa 1992 (it has its own Wikipedia article — "it's so important"). It is described as the gold-standard recovery protocol. Its single defining innovation relative to prior recovery schemes (which sometimes redid first, sometimes undid first, inconsistently) is a **strict three-phase order, always redo-then-undo**: (1) **analysis** — scan forward to figure out which transactions need to be redone/undone and which pages might be dirty; (2) **redo** — repeat history, reapplying *every* logged change, even changes made by transactions that will later be undone; (3) **undo** — only after redo has restored the exact pre-crash state, roll back the transactions that didn't commit. Pavlo stresses that different real systems implement ARIES with minor variations, but this three-phase structure plus compensation log records (CLRs, §6) are the universal core. The scheme deliberately writes a lot of "redundant" information — intentional, in service of correctness first, speed second.

ARIES's three load-bearing ideas: (a) maintain a write-ahead log during normal operation — the log record for a change must hit disk before the page it describes; (b) **repeat history during redo** — redo every change unconditionally, even ones that later get undone; (c) during undo, write new log records (CLRs) that record the *reversal* itself, so that undoing is itself logged and therefore itself recoverable if a second crash interrupts recovery.

### 3. Log sequence numbers, LSNs, and the page/flush/rec/last/master LSN family (7:43–16:47)
Every log record now gets a **globally unique, monotonically increasing log sequence number (LSN)** — the physical order in which changes are actually applied to pages, distinct from the *logical* order established by 2PL/OCC/timestamp-ordering concurrency control running above it. Several LSN-valued "watermarks" exist, each with a distinct purpose:
- **pageLSN**: stored in every data/index page's header; the LSN of the most recent log record that modified that page's contents.
- **flushedLSN** (flush LSN): a single global value — the largest LSN that has actually been flushed to disk (the log buffer boundary between "on disk" and "still only in memory").
- **recLSN** (recovery LSN): per dirty page, the *oldest* LSN that modified the page since it was last written to disk — kept in the in-memory dirty page table, not in the page header itself.
- **lastLSN**: per transaction, the most recent log record for that transaction — lets a rollback jump directly to the right place and walk backward via the **prevLSN** chain (§6) instead of scanning the whole log.
- **masterRecord**: a single global LSN pointing at the start of the most recently *completed* checkpoint — recovery's starting point.

The critical use of pageLSN vs. flushedLSN: the buffer pool manager's eviction logic must check, before flushing a dirty page, whether `pageLSN <= flushedLSN`. If true, the log record describing that page's last change is already safely on disk, so the page can be flushed. If `pageLSN > flushedLSN`, the corresponding log record is still only in memory — the buffer pool must force the log buffer to flush first (speeding up the group-commit process if needed), then flush the page. This is the literal, mechanical enforcement of the write-ahead-log rule: the log record for a change must reach disk *before* the dirty page that change produced is written out.

### 4. Commit and transaction-end (16:48–20:54)
Design assumptions for the lecture (stated explicitly): every log record fits in a single page (bigger changes get segment numbers); the system is single-version, strict two-phase locking (no weird replay interleavings to reason about); physical (or physiological) logging, not logical/SQL-statement logging; index updates are treated the same as table-page updates and not covered separately.

On **commit**: the system writes a commit log record to the (in-memory) log buffer, flushes it to disk (immediately, or batched via group commit), and only then tells the outside world the transaction committed. A new log record type, **transaction end**, is then appended — it marks "this transaction is fully done, no further bookkeeping needed for it ever again." For a committed transaction, transaction-end can be written immediately after commit and does *not* need to be flushed right away (it can sit in the log buffer and get written out eventually, with no correctness problem) — in contrast to aborts, where transaction-end can only be written once every one of the transaction's changes has actually been reversed (§6).

### 5. Abort and compensation log records (CLRs) (20:55–33:21)
Aborting a transaction during normal operation performs exactly the same work recovery's undo phase will later need to do — the lecture frames abort as "doing recovery's undo step early, live." Every log record now gets one more field, **prevLSN**, forming a backward linked list of every log record belonging to one transaction (needed purely for performance — so recovery or an abort can jump straight to a transaction's most recent record and walk backward, rather than scanning the entire log for records belonging to that transaction).

Locks are **not released** the moment a transaction decides to abort — under strict 2PL, all locks are held until the rollback is *fully complete*, because the transaction still needs exclusive access to the records it's about to reverse (releasing early could let another transaction read or clobber a value mid-rollback).

The mechanics of undo: a new log record type, the **compensation log record (CLR)**, is written for *every* reversed change — structurally identical to a normal update record, but with the before/after values swapped (reverse the physical effect). Each CLR carries an **undoNextLSN** pointer: "the next LSN I still need to undo after this one" — letting the undo process walk backward through a transaction's prevLSN chain. When undoNextLSN eventually points at the transaction's begin message, undo is complete, and only then is the transaction-end record written and locks released. CLRs **never need to be flushed immediately** — the outside world is told "aborted" as soon as the abort decision is logged, without waiting for the actual rollback to finish durably on disk.

A load-bearing invariant: **CLRs are never themselves undone.** A CLR already *is* a reversal; undoing a reversal makes no sense, and critically this guarantees undo work is always bounded and terminates — you never create an infinite regress of "undo the undo of the undo."

Why bother logging the undo at all, rather than just "crash = treat like abort and recompute from the regular update records"? A student asks almost exactly this in class. Pavlo's answer: fuzzy checkpoints (§7) deliberately do **not** freeze the whole buffer pool — concurrent transactions keep modifying pages *while* a checkpoint is being taken. This means, after a crash, the system genuinely does not know which changes made it to disk and which didn't ("sometimes we can [tell], sometimes we don't") — there is no log record that says "this page got flushed." The CLR mechanism, plus the three-phase structure, is what lets recovery correctly reconstruct the true state despite this uncertainty, without needing to pause the system during normal operation to get a clean snapshot.

### 6. Fuzzy checkpointing (33:22–44:16)
**Why checkpoint at all**: without it, the log grows forever and a crash recovery would have to replay the *entire* log history since the database was created — unacceptable. A checkpoint lets recovery start from a recent point instead of the beginning of time.

Three checkpoint designs, each fixing a problem with the previous:
1. **Blocking, wait-for-completion checkpoint** (naive, from Lecture 21): stop all new transactions, wait for every in-flight transaction to finish, flush the buffer pool, write a checkpoint record. Recovery is trivially easy (the checkpoint *is* a consistent snapshot), but this can block the system for hours.
2. **Blocking, pause-in-place checkpoint**: instead of waiting for transactions to finish, just pause them mid-execution, flush dirty pages, then resume. Still broken: a transaction can modify page 3, get paused, have the checkpoint flush pages 1/2/3 (now including its *partial* change), resume, then modify page 1 — leaving the checkpoint holding half of that transaction's effects with no record of what exactly it captured.
3. **Fuzzy checkpoint** (what every real system uses): record, at checkpoint start, two metadata snapshots instead of stopping anything —
   - **Active Transaction Table (ATT)**: every currently-running transaction's ID and status (running / committing / **candidate for undo**, the default pessimistic assumption until told otherwise).
   - **Dirty Page Table (DPT)**: every page in the buffer pool that is dirty (not yet flushed) at checkpoint-start time, each with its recLSN.

   The checkpoint is allowed to write out dirty pages *while transactions keep running concurrently* — hence "fuzzy": some pages written during the checkpoint window may contain changes from *after* the checkpoint started, and some changes made during that window may be entirely missed. The ATT and DPT don't eliminate this uncertainty — they just give recovery the metadata needed to go "snoop around" in the log and figure out exactly what state the system was really in. A **checkpoint-begin** and **checkpoint-end** log record bracket the process (rather than one single record), and the global **master record** is updated, on checkpoint completion, to point at the *beginning* of that checkpoint — this is the jump target recovery will use after a crash.

### 7. ARIES recovery: analysis phase (44:17–52:54)
Recovery, like checkpointing, is **three passes over the log**, each potentially jumping to a different point determined by information gathered in the previous pass:

**Analysis** scans forward from the master record's checkpoint-begin point to the end of the log, reconstructing the ATT and DPT as if replaying the checkpoint live:
- A **transaction-end** record removes that transaction from the ATT (it's done, no further action needed).
- A transaction seen for the first time (not yet in the ATT) is added with status **candidate-for-undo** — the conservative assumption, corrected if a later commit record is seen for it.
- A **commit** record updates that transaction's ATT status to "will commit" (not yet removed — only transaction-end removes it).
- Any page referenced by an update/CLR record that isn't already in the DPT gets added, with its recLSN set to the LSN of that very record (since it clearly wasn't dirty-and-known at checkpoint time, or it would already be there).

At the end of analysis: the ATT lists exactly the transactions that need rolling back (everything still "candidate for undo" or otherwise not yet ended), and the DPT lists every page that *might* hold un-flushed changes — the DPT doesn't tell you definitively what's on disk, only what you need to go check.

### 8. ARIES recovery: redo phase (52:55–57:15)
Redo starts from the **smallest recLSN across the entire DPT** (built during analysis) — guaranteed to be at or before anything that could have been missed. It scans forward and, for **every** update or CLR record encountered (regardless of whether that transaction will ultimately be committed or undone — "repeat history" per §2), decides whether to reapply it using only metadata, in two of three cases without touching disk at all:
1. If the page isn't in the DPT at all → its change already made it to disk before the crash; skip, no disk access needed.
2. If the page is in the DPT and the DPT's recLSN for it is *greater than* this log record's LSN → this change was already captured as part of (or before) what's tracked; skip.
3. Otherwise (DPT recLSN ≤ this record's LSN) → ambiguous from metadata alone; must actually bring the page in from disk and compare the record's LSN against the page's **real pageLSN**. If the record's LSN is ≤ the page's actual pageLSN, the change is already there (redo would be a no-op, but it's safe either way); if greater, the change truly needs to be reapplied.

To redo an action: reapply the logged change, update the page's pageLSN to the LSN just applied — **no new logging, no forced flushing** during this step (there's no concurrent workload to protect against, so flushing would just waste time). At the end of redo, successfully-committed transactions get their transaction-end record written; everything still flagged for undo moves into phase three.

### 9. ARIES recovery: undo phase, idempotent recovery, and optimizations (57:16–1:06:35)
**Undo** walks every transaction still marked for rollback in reverse chronological order (by lastLSN, following prevLSN backward as in a normal abort, §6), writing a new CLR for every reversed change, until each transaction's undoNextLSN chain bottoms out at its begin record, at which point its transaction-end record is finally written.

A detailed worked trace in the lecture (58:34–1:03:38) walks a scenario with a checkpoint, several transactions (one of which — T1 — already fully committed before the crash, two of which — T2, T3 — are still mid-flight), a crash, a *second* crash partway through the first recovery attempt's undo, and a full re-recovery from scratch. The key payoff of this trace is **idempotent recovery**: recovery can itself be crashed and safely restarted at any point, with no special-casing —
- Crash during **analysis**: analysis is purely read-only bookkeeping; just redo it from scratch — no risk.
- Crash during **redo**: reapplying the same changes twice is harmless (the lecture calls this "pedantically reapplying... I may be overwriting the same change over and over again, but that's okay. I'm guaranteed to end up with the same database state") — redo is naturally idempotent, so it's simply restarted.
- Crash during **undo** (mid-rollback of a still-undoing transaction): the CLRs already written for that transaction's earlier reversals are themselves just normal log records that get picked up and *redone* on the next recovery attempt's redo phase; analysis then finds the transaction still incomplete (it never got a transaction-end), and undo resumes exactly where it left off via the undoNextLSN chain — nothing is lost or double-applied.

Two practical **optimizations** mentioned but not built out mechanically: (1) during redo, most systems (unlike the original, maximally-cautious ARIES paper, which flushed near-constantly) avoid flushing on every single transaction-end, deferring flushes since a repeated redo is always safe anyway; (2) a cited research technique speeds up undo by *not* immediately applying reversed changes during undo at all — instead queuing a small "mod log" of pending undos on each affected page (analogous to the compression-scheme "mod log" idea from earlier in the course), letting new transactions start executing immediately and only applying a pending undo lazily when something actually touches that page. A final, non-technical mitigation: just avoid long-running transactions in application design, since they make every phase of this worse.

**Closing summary** (1:05:34–1:06:32): steal/no-force plus fuzzy checkpointing lets the system take snapshots without ever stopping transactions; redo always starts from the earliest potentially-dirty page and reapplies everything unconditionally; CLRs guarantee that no matter how many times recovery itself restarts, aborted transactions' changes always end up correctly and completely reversed; LSNs are the mechanism recording the true physical ordering that must be respected throughout. Pavlo's assessment: this is the last piece needed to "build a safe and correct single-node database system" — next lecture (distributed databases) is where this gets substantially harder.

### 10. ClickHouse guest talk — Robert Schulze (1:06:36–1:17:53)
Robert Schulze, an engineer at **ClickHouse**, gave an ~11-minute flash talk on data organization and indexing. **ClickHouse** is an open-source, column-oriented, distributed analytics database, in development for 10 years (originated at Yandex, publicly announced 2016), ~45,000 GitHub stars, written in C++, runs from a Raspberry Pi to clusters of hundreds of nodes. It optimizes heavily for **append-only workloads** (events, logs, time series, financial data) — inserts are very fast; updates and deletes are deliberately slower (though recently optimized somewhat).

**Storage structure**: every insert creates an on-disk file called a **part** (file + metadata) — no synchronization with other parts, no uniqueness index lookups, so insert throughput is bounded only by raw disk performance. Rows within each part are physically sorted by the table's user-defined **primary key / ORDER BY** columns. Inserts can additionally buffer through an async-insert mode before a part is flushed. As parts accumulate, a background **compaction** process continuously merges multiple sorted parts into larger ones using a **K-way merge sort** (parts are already sorted, so this is efficient) — structurally similar to an LSM-tree, but critically **parts are not organized into tiered levels or a hierarchy** the way classic LSM trees are. This buys two things: scans can parallelize freely across all parts (no implicit chronological ordering constraining concurrency), and the compaction job can pick *any* parts to merge, not just adjacent-level ones. Trade-off: updates/deletes can't use simple tombstones in this design, but ClickHouse accepts that cost given its workload assumptions.

**Granules and the sparse primary index**: each part is further split into **granules** of 8,192 rows each (the smallest unit the scan operator can load from disk). Because rows are already sorted by primary key within a part, ClickHouse builds a tiny **sparse index** storing only the primary-key value of the *first row of each granule* — one entry per 8,192 rows, not per row. This makes the index small enough to fully pin in memory (roughly 1,000 entries can index 8 million rows). A query filtering on the primary key binary-searches this sparse index to find the candidate granules, loads only those granules from disk, then filters within them for exact matches — this is **pruning**: every byte not read makes the query faster, and random-access binary search alone (without the in-memory sparse index) would be too slow against high-latency object storage.

**Two further pruning mechanisms** (mentioned briefly): **projections** — a full permutation of a table's rows sorted by a different key, implemented per-part so the query optimizer can pick whichever projection (if any) best matches a given query's filter columns; the cost is storage — can double or triple a table's footprint. **Skipping indices** — lightweight metadata attached to granules (minmax ranges, unique value sets, bloom filters) letting a scan check "could any row in this granule possibly match?" and skip the whole granule if not; cheaper than projections but harder to tune since their effectiveness depends on the data's actual distribution.

Q&A: joins were historically not a priority because most ClickHouse users denormalize into one large fact table specifically to avoid needing them; join reordering and further join optimizations are an active, recent engineering focus. Pavlo closes by praising ClickHouse's engineering as comparable to Umbra and SingleStore/Yellowbrick in sophistication, admitting he initially (2016) assumed the system's feature list sounded too good to be real.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| ARIES | IBM's gold-standard recovery algorithm; three fixed-order phases: analysis, redo, undo |
| LSN (log sequence number) | Globally unique, monotonically increasing ID per log record; physical ordering of applied changes |
| pageLSN | Per-page: LSN of the most recent log record that modified that page |
| flushedLSN | Global: largest LSN actually flushed to disk; the in-memory/on-disk boundary |
| recLSN | Per dirty page (in the DPT): oldest LSN that modified the page since it was last flushed |
| lastLSN | Per transaction: LSN of its most recent log record; entry point for rollback |
| masterRecord | Global pointer to the start of the most recently completed checkpoint |
| prevLSN | Per log record: backward link to the previous record of the same transaction |
| Transaction end | Log record marking a transaction fully done (committed-and-flushed, or fully rolled back) |
| CLR (compensation log record) | Log record describing the reversal of a prior change, written during undo/abort |
| undoNextLSN | Per CLR: pointer to the next record still needing undoing for that transaction |
| Fuzzy checkpoint | Non-blocking checkpoint: records ATT + DPT snapshots while transactions keep running |
| Active Transaction Table (ATT) | Snapshot of every transaction running at checkpoint time, with status |
| Dirty Page Table (DPT) | Snapshot of every dirty (unflushed) page at checkpoint time, with recLSN |
| Repeat history (redo) | Redo *every* logged change unconditionally, even ones later undone |
| Idempotent recovery | Recovery can itself crash and restart from scratch at any phase with no special-casing |
| ClickHouse | Open-source column-oriented distributed analytics DB, optimized for append-heavy workloads |
| Part | A ClickHouse on-disk file (plus metadata) created by one insert; rows sorted by primary key |
| Granule | Fixed-size (default 8,192-row) block; smallest unit ClickHouse's scan operator loads from disk |
| Sparse primary index | Index storing only the first row's primary-key value per granule; small enough to pin in memory |
| Projection (ClickHouse) | A full copy of a table's rows sorted by an alternate key, for queries filtering on other columns |
| Skipping index | Lightweight per-granule metadata (minmax/set/bloom) letting a scan skip whole granules |

## Explain it simply (the Feynman test)
Imagine you're keeping a extremely detailed diary of every single edit you ever make to a giant shared shopping list, and the rule is: **write the diary entry before you touch the list**. One day the power goes out mid-edit. When it comes back, you don't know for sure which edits actually landed on the physical list and which only got as far as the diary. So you do three passes through your diary, starting from the last "I checked everything was fine" bookmark:

**Pass 1 (analysis)**: read forward and make two lists — "who was still mid-edit when the power died" (they probably need undoing) and "which pages of the shopping list might not have been saved yet." You're not fixing anything yet, just figuring out the scope of the mess.

**Pass 2 (redo)**: now go back and redo *every single edit* in your diary, in order, even edits made by people whose edits you're eventually going to cross out anyway. This sounds wasteful, but it's actually the easiest way to guarantee you land on exactly the state the list was in right when the power died — you're not trying to be clever about who "deserves" to have their edit applied; you just mechanically replay everything.

**Pass 3 (undo)**: *now* go cross out the edits made by anyone who never finished ("committed") before the power died — but every time you cross something out, you write a *new* diary entry describing the crossing-out itself. Why? Because if the power dies *again* while you're crossing things out, you need your diary to already contain a record of how far you got, so you can just pick up where you left off instead of starting the whole crossing-out process over, or worse, crossing something out twice.

The reason this works even through multiple crashes-during-recovery is that redo is always safe to repeat (redoing the same thing twice does nothing extra) and every undo step is itself logged as if it were a normal edit — so "recovering" and "crashing in the middle of recovering" end up being handled by exactly the same three-pass machinery, with no special extra case needed.

## First-principles breakdown

**Claim examined**: "ARIES always redoes everything — even changes made by transactions that will later be undone — before it undoes anything, rather than undoing losers first and only then redoing winners."

1. **Plain restatement**: it would seem more efficient to first figure out who's a "loser" (will be undone) and skip redoing their work entirely, redoing only the winners' changes. ARIES instead redoes absolutely everything unconditionally, then undoes the losers afterward.
2. **Ground truths this depends on**: (a) after a crash, the system genuinely cannot tell, from the log alone, which of a *loser's* changes made it to disk and which didn't — a fuzzy checkpoint deliberately never freezes the buffer pool, so a losing transaction's dirty pages could have been partially flushed in any order relative to the crash; (b) to correctly undo something, you first need to know its *exact* current on-disk state, because undo is a reversal operation applied to whatever is physically there right now, not a reconstruction from scratch; (c) redo from a well-chosen starting point (the DPT's minimum recLSN) is cheap and mechanical — it requires no judgment calls about transaction outcomes, just "did this already happen on disk, yes or no."
3. **Empirical vs. asserted**: the lecture's own worked example (§9, the trace with T1/T2/T3 and a crash-during-undo) is the strongest evidence — it shows a scenario where the losing transaction T2's partial undo work (a CLR already written) must itself be *redone* on the next recovery pass before undo can safely resume, because that CLR might or might not have made it to disk. If ARIES tried to "undo losers first," there would be no well-defined notion of "undo" to apply yet, because the starting physical state for the undo (what's actually on disk) hasn't been pinned down.
4. **Rebuilt plainly**: redo's entire job is to eliminate uncertainty about physical disk state by making it irrelevant — reapplying every logged change, redundantly if necessary, until the database is provably in the exact state it was in the instant before the crash, with zero remaining ambiguity about what's on disk. Only once that ambiguity is fully eliminated does "undo a specific change" become a well-defined operation with one unambiguous starting point. Trying to undo first would mean undoing against an unknown, possibly-partial physical state — the reversal itself would be unreliable, since you can't correctly subtract an effect whose current on-disk magnitude you don't actually know.
5. **Boundary this reveals**: this ordering constraint is a direct consequence of choosing **steal + no-force** as the buffer pool policy in the first place (Lecture 21) — steal is exactly what introduces the "did a loser's dirty page partially make it to disk?" uncertainty that redo-first exists to resolve. A hypothetical system using **no-steal** (never evict uncommitted transactions' dirty pages) would never have this problem at all — an uncommitted transaction's changes could never have reached disk, so there would be nothing to redo before undoing, and undo-first would be perfectly safe. ARIES's redo-then-undo ordering is therefore not a universal law of recovery — it is the specific, correct consequence of specifically choosing steal, in exchange for the performance benefits steal provides during normal operation.

## Visual representation

### ARIES three-phase recovery flow
```mermaid
flowchart TD
    Crash["💥 Crash"] --> Master["Read master record\n→ find last checkpoint-begin LSN"]
    Master --> Analysis

    subgraph Analysis["1. ANALYSIS (scan forward from checkpoint-begin)"]
        A1["Rebuild ATT: who was running / candidate-for-undo"]
        A2["Rebuild DPT: which pages might be unflushed, + recLSN"]
    end

    Analysis --> Redo

    subgraph Redo["2. REDO (scan forward from min(recLSN) in DPT)"]
        R1["Reapply EVERY update/CLR unconditionally\n(repeat history — even for losing txns)"]
        R2["Check page LSN only when DPT is ambiguous"]
    end

    Redo --> Undo

    subgraph Undo["3. UNDO (walk backward via lastLSN/prevLSN)"]
        U1["For every txn still candidate-for-undo:\nwrite a CLR reversing each change"]
        U2["Follow undoNextLSN until begin record reached"]
        U3["Write transaction-end"]
    end

    Undo --> Done["Database restored to exact\npre-crash state — accept new txns"]

    style Analysis fill:#2a5,color:#fff
    style Redo fill:#c73,color:#fff
    style Undo fill:#35a,color:#fff
```

### LSN chain and watermarks for one transaction
```mermaid
sequenceDiagram
    participant Log as Write-ahead log (LSNs increasing)
    participant Page as Data page P
    participant DPT as Dirty Page Table
    participant Disk as Disk

    Log->>Page: LSN 013: T1 update P (prevLSN=null, BEGIN)
    Page->>Page: pageLSN = 013
    Note over DPT: P enters DPT, recLSN = 013
    Log->>Page: LSN 017: T1 update P (prevLSN=013)
    Page->>Page: pageLSN = 017
    Note over DPT: recLSN stays 013 (oldest unflushed change)
    Log->>Log: LSN 021: T1 ABORT
    Log->>Page: LSN 022: CLR reverses LSN 017 (undoNextLSN=013)
    Log->>Page: LSN 023: CLR reverses LSN 013 (undoNextLSN=BEGIN)
    Log->>Log: LSN 024: T1 transaction-end
    Note over DPT: P can leave DPT once flushed to Disk,\nflushedLSN advances past 024
```

## Worked example — built directly in your vault
Built `Examples/Lecture22-aries-recovery-trace.py`: a small, runnable ARIES-style redo/undo trace directly reproducing the lecture's §8–§9 worked example. It models a tiny `WriteAheadLog` of typed records (`BEGIN`, `UPDATE`, `COMMIT`, `ABORT`, `CLR`, `END`, `CHECKPOINT_BEGIN`, `CHECKPOINT_END`), an `AnalysisPhase` that rebuilds an Active Transaction Table and Dirty Page Table by scanning forward from a checkpoint, a `RedoPhase` that reapplies every update/CLR unconditionally starting from the DPT's minimum recLSN, and an `UndoPhase` that walks still-active transactions backward via `prevLSN`, emitting new CLRs with `undoNextLSN` pointers exactly as described in the lecture. The script traces through: (1) a committed transaction (T1) and two in-flight transactions (T2, T3) across a fuzzy checkpoint, ending in a crash; (2) a full analysis → redo → undo recovery pass; (3) a **second, simulated crash mid-undo** (right after T3 finishes but before T2's last reversal), followed by a second from-scratch recovery pass that correctly resumes undo for T2 alone without re-undoing T3 or redoing-wrongly. Includes `assert`-based self-checks confirming: redo reaches the exact same final page values regardless of how many times it is restarted (idempotence), the undo phase never attempts to undo a CLR, and the second recovery pass terminates with every transaction correctly ended.

## Real-world implementation guide
You work with Spring/JPA over Oracle and MongoDB in production — crash recovery is one of the few subsystems you'll never touch directly, but its failure modes show up constantly as operational symptoms:

1. **Diagnosing slow crash-recovery / long restart times.** Per §7–§8, recovery time is bounded by the gap between the last checkpoint and the crash — if your database (Postgres, MySQL/InnoDB) takes a long time to come back up after an unclean shutdown, check `checkpoint_timeout`/`innodb_log_file_size`-equivalent settings before assuming it's a hardware problem; a stale or infrequent checkpoint means more log to redo.
2. **Understanding why your DBA tunes checkpoint frequency as a trade-off, not a free lunch.** Per §6, more frequent checkpoints shorten recovery time but cost continuous I/O and CPU during normal operation (writing out dirty pages more often); this is a direct, named trade-off in both Postgres (`checkpoint_timeout`, `max_wal_size`) and InnoDB (`innodb_io_capacity`, fuzzy checkpointing) documentation.
3. **Knowing that a crash during recovery is not a special, scarier case.** Per §9's idempotency argument, if you've ever worried "what if the database crashes again while it's still recovering from the first crash" — real ARIES-based systems handle this with the exact same three-phase machinery, no special-casing; this is worth internalizing the next time an on-call runbook says "just restart the database again" after an abrupt failure — that's often the *correct* advice, not a hack.
4. **Recognizing ClickHouse-style trade-offs when picking an analytical store.** Per §10, if your team is choosing between an OLTP database (frequent small updates, fine-grained secondary indexes) and a ClickHouse-style column store (sparse indexing, granule pruning, append-optimized), know explicitly that the latter's speed comes from *denormalizing* and accepting slow updates/deletes — a workload with frequent row-level updates will fight this design, not benefit from it.

Checklist for this week:
- [ ] Look up your production Postgres or MySQL instance's checkpoint interval setting and write down, in your own words, what would change about recovery time if you doubled it.
- [ ] Run `Examples/Lecture22-aries-recovery-trace.py` and trace the second simulated crash-during-undo scenario by hand before running it, predicting which transaction's state survives into the second recovery pass.
- [ ] If you operate any ClickHouse (or similar columnar analytical) deployment, check whether your table's `ORDER BY`/primary key actually matches your most common filter columns — per §10, a mismatch means the sparse index can't prune and every query falls back to scanning full granules.

## What the source doesn't tell you — community perspective (2024–2026)
- **PostgreSQL's own WAL internals documentation independently confirms the ARIES-style pageLSN/flushedLSN enforcement rule described in §3**: "Before the buffer manager can write out a dirty page, it must ensure that xlog has been flushed to disk at least up to the page's LSN" — the exact mechanism the lecture describes as the write-ahead rule's concrete enforcement point, and Postgres's recovery explicitly reads its last checkpoint from `pg_control` and replays WAL forward from the checkpoint's REDO pointer, mirroring §7–§8's analysis/redo structure. *(Source: [PostgreSQL 28.6 — WAL Internals](https://www.postgresql.org/docs/current/wal-internals.html), and a detailed independent ARIES/Postgres comparison at [Write-Ahead Logging and Crash Recovery — Elijah's Notes](https://notes.elimelt.com/systems/databases/write-ahead-logging-and-recovery))*
- **MySQL/InnoDB's official documentation confirms the lecture's checkpoint-LSN and fuzzy-checkpointing claims independently of Pavlo's framing**: InnoDB explicitly documents "fuzzy checkpoint" as its model — dirty pages flushed continuously in the background rather than in one blocking burst — plus a dedicated recovery process that "scans the redo log to collect... changes and applies the changes," starting from the checkpoint LSN stored in the redo log file header, directly corroborating §6–§8's structure in a real, shipping system rather than just the ARIES paper's theory. *(Source: [MySQL 8.4 Reference Manual — Redo Log](https://dev.mysql.com/doc/refman/8.4/en/innodb-redo-log.html) and [How to Configure InnoDB Checkpointing in MySQL](https://oneuptime.com/blog/post/2026-03-31-mysql-innodb-checkpointing/view))*
- **ClickHouse's own documentation confirms every mechanical detail Robert Schulze described in §10** — the sparse primary index storing one entry per 8,192-row granule (keeping a 100-million-row table's index around a few megabytes, small enough to pin in memory), the independent per-part primary index, and the distinct, separately-documented family of skipping indices (minmax, set, bloom filter, n-gram/token bloom filter for text) with their own trade-offs around tuning and false positives — an independent, citable confirmation that the talk's claims are the production reality, not simplified-for-class color. *(Source: [ClickHouse Documentation — Primary Indexes](https://clickhouse.com/docs/primary-indexes) and [ClickHouse Documentation — Data Skipping Indexes](https://clickhouse.com/docs/en/optimize/skipping-indexes))*

## Deeper commentary — how this applies to your setup specifically
Given your 12 years of Java/Spring/Oracle/MongoDB background, the most useful mental shift from this lecture is realizing that **"restart the database" after a crash is not a crude fallback — it is the literal, designed recovery path**, and it's designed to be idempotent precisely so that operators (or automation) never need to reason carefully about "did the first recovery attempt partially succeed." The next time you see an Oracle or Postgres instance come back up slowly after an unclean shutdown and grind through what looks like "replaying transactions," that observable behavior *is* ARIES's redo phase, executing exactly the "repeat history" idea from §8 — and if that recovery itself gets killed (OOM, another crash, a forced restart), restarting it again is the textbook-correct move, not a workaround.

The other connection worth making explicit: Lecture 21's steal/no-force buffer pool policy, which seemed like a performance-only choice at the time, is the *direct cause* of needing a careful redo-then-undo ordering at all (see the First-principles breakdown above). This is a useful general lesson about layered system design — a policy decision made for performance reasons in one subsystem (the buffer pool eviction policy) can silently dictate a correctness-critical constraint in a completely different subsystem (the recovery algorithm's phase ordering) built much later on top of it. When you're reviewing a design doc for caching or write-behind behavior in your own systems, it's worth asking explicitly: "if we allow early eviction/writeback here, what does that force the corresponding recovery/compensation logic elsewhere to guarantee?" — the steal/ARIES relationship is the cleanest textbook example of exactly this kind of cross-subsystem coupling.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production database you actually operate.
- [ ] Be able to explain from memory, without notes, why ARIES always redoes before it undoes — tie your explanation specifically to the steal/no-force buffer pool policy, not just "because the paper says so."
- [ ] Run `Examples/Lecture22-aries-recovery-trace.py` and modify the second-crash scenario to crash during the *redo* phase instead of undo — verify your own prediction that the final state is unaffected before running it, confirming redo's idempotence for yourself.

## Questions / things to decide for your own vault
- Whether to add a short companion note comparing ARIES's redo-then-undo ordering against the alternative "no-steal" design this lecture's first-principles breakdown surfaces (undo-only, no redo needed) — worth doing once a future lecture or project revisits buffer pool policy trade-offs directly.
- Whether the ClickHouse talk (§10) deserves its own small standalone reference note on sparse/skipping-index design, given that Lecture 25 ("Databricks + Yellowbrick + ClickHouse ✸ RelationalAI DB Talk") revisits ClickHouse later in the course — better to wait and merge both talks' material once Lecture 25 exists.

## Practice
- Exercises: [[Lecture 22 - Exercises]] · Answers: [[Lecture 22 - Exercises - Answers]]
- Quiz: [[Lecture 22 - Quiz]] · Answers: [[Lecture 22 - Quiz - Answers]]
- First-principles assignments: [[Lecture 22 - First-Principles Assignments]] · Answers: [[Lecture 22 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture22` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [PostgreSQL 28.6 — WAL Internals](https://www.postgresql.org/docs/current/wal-internals.html) — confirms the pageLSN/flushedLSN write-ahead enforcement rule and checkpoint-based recovery starting point
- [Write-Ahead Logging and Crash Recovery — Elijah's Notes](https://notes.elimelt.com/systems/databases/write-ahead-logging-and-recovery) — independent technical write-up cross-referencing ARIES terminology directly against PostgreSQL's actual source comments
- [MySQL 8.4 Reference Manual — Redo Log](https://dev.mysql.com/doc/refman/8.4/en/innodb-redo-log.html) — confirms InnoDB's checkpoint-LSN-based recovery and fuzzy checkpointing
- [ClickHouse Documentation — Primary Indexes](https://clickhouse.com/docs/primary-indexes) — confirms the sparse, granule-level primary index design described by Robert Schulze
- [ClickHouse Documentation — Data Skipping Indexes](https://clickhouse.com/docs/en/optimize/skipping-indexes) — confirms the minmax/set/bloom-filter skipping index family and their tuning trade-offs

## Footnotes
[^1]: ARIES (Mohan et al.), developed at IBM Research as part of the DB2 project, cited at ~3:42–4:06; Pavlo notes the original paper is ~70 pages and "not an easy read."
[^2]: The worked recovery trace spanning a checkpoint, a commit, two in-flight transactions, a crash, and a simulated second crash mid-undo, cited at ~58:34–1:03:38.
[^3]: Robert Schulze (ClickHouse) guest flash talk on data organization, sparse indexing, projections, and skipping indices, cited at ~1:06:36–1:17:53.

## Claude's pick — what I'd flag as most important
- The first-principles connection between Lecture 21's steal/no-force policy and this lecture's mandatory redo-then-undo ordering (made explicit in the First-principles breakdown above) is the single most valuable thing to carry forward — it reframes "ARIES's phase order" from an arbitrary rule to memorize into a necessary consequence of an earlier design choice, which is exactly the kind of cross-lecture synthesis this course rewards.
- The idempotency argument in §9 — that a crash during recovery is handled by the *same* three-phase machinery, with no special case — is worth internalizing precisely because it's the kind of property that's invisible until you ask "but what if it crashes again?", and real production systems lean on this property constantly (every "just restart it" incident response is implicitly trusting this).
- The ClickHouse talk's sparse index (§10) is worth remembering specifically as a contrast case to every secondary-index discussion earlier in the course (Lectures 7–9, 20): ClickHouse gets away with an index 1,000x smaller than a dense one specifically because it has given up fine-grained point lookups and updates in exchange for scan-heavy analytical workloads — a clean, concrete instance of the course's recurring theme that index design is inseparable from workload assumptions.

## Related
- Previous: [[Lecture 21 - Write-Ahead Logging and Shadow Paging]]
- Next: [[Lecture 23 - Distributed Databases Part 1]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built)*
