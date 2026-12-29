---
tags: [book-notes, course-notes, cmu-db, practice, quiz, answers]
---

# Lecture 20 - Quiz - Answers

Questions: [[Lecture 20 - Quiz]]

## Medium

**M1. B** — Writers never block readers; readers never block writers.
- A is wrong: writer-vs-writer blocking is *not* eliminated by MVCC alone (§7 shows it's still handled by a concurrency-control protocol). C is wrong: aborts can still happen (write-write conflicts). D is backwards: MVCC readers *do* see appropriate committed data, and writers can see whatever version is visible per the rules, not necessarily "the latest."

**M2. B** — It's the current, newest version.
- A is wrong: an aborted transaction's version is simply garbage, not marked via end timestamp = null. C is wrong: garbage-collected versions are removed entirely, not flagged this way. D is backwards: null end timestamp means maximally visible going forward, not unreadable.

**M3. B** — Tracks active/committed/aborted status per transaction.
- A describes a record ID/physical pointer's job, not the status table's. C is wrong — both pieces of information are needed together (§3). D is wrong: the status table is consulted during ordinary reads too, to determine whether a version's creator actually committed.

**M4. C** — Append-only storage.
- A is InnoDB/Oracle's scheme, not Postgres's. B is SQL Server's scheme. D isn't a real option discussed; Postgres is disk-persistent.

**M5. B** — First-writer-wins.
- A is explicitly the wrong, naive behavior the lecture contrasts against. C and D describe mechanisms not discussed in the lecture.

## Hard

**H1. B** — The updated value, because read committed re-establishes a snapshot per statement.
- A describes MySQL's default (repeatable read), not Postgres's. C is wrong: no conflict/abort occurs for a read-only re-read in this scenario. D is nonsensical — not how MVCC visibility works.

**H2. B** — Avoids updating every secondary index when the version-chain head moves.
- A is not the stated rationale (and isn't universally true). C is factually wrong — MySQL/InnoDB does have physical record identifiers internally. D is invented; no such SQL-standard requirement exists.

**H3. C** — "Dusty corners": versions nobody reads again never get cleaned.
- A is not the lecture's stated reason. B is backwards: cooperative cleaning specifically avoids logical locks (uses physical latches only). D is wrong: cooperative cleaning is discussed independent of which storage scheme is used.

**H4. B** — The GC watermark can't advance past the long-running transaction's start, so dead versions pile up unreclaimed.
- A is the opposite of what the lecture implies (and of real-world Postgres bloat incidents). C and D describe mechanisms the lecture never claims exist automatically.

**H5. B** — Trades faster scans for slower deletes.
- A is false — Postgres fully supports secondary indexes. C mischaracterizes this as a bug; it's a deliberate design trade-off per the lecture. D is unrelated to time-travel queries specifically.

## Very Hard

**V1. C** — Serializability.
- A (atomicity) and B (durability) are unrelated to this specific anomaly — both transactions did commit atomically and durably; the problem is that the *combination* of their individually-valid, atomic commits produced a result no serial order could reach. D is a real but different, narrower property (handled by the "no torn writes" guarantee within snapshot isolation itself, not the failure described here).

**V2. B** — Time-travel storage confines old versions to a separate area, avoiding GC/live-transaction interference; append-only forces GC to touch the hot main table.
- A is false — time-travel storage still needs GC, it's just less disruptive to run. C is false — time-travel storage absolutely supports multiple versions; that's its entire purpose. D mischaracterizes the actual trade-off, which is about *where* GC work happens, not raw CPU cost per version.

**V3. B** — Materialize current tuple, apply diffs backward; cheaper because diffs store only changed columns.
- A ignores that delta storage specifically avoids full-table scanning for this. C is not how delta storage reconstruction works — it doesn't require touching secondary indexes to replay deltas. D is false — this reconstruction is exactly what delta storage is designed to support efficiently.

**V4. B** — A scan walks immutable physical versions rather than a tuple that can physically relocate mid-scan.
- A overstates it — MVCC does not prevent concurrent scans and writes; it just changes what a scan encounters when they overlap. C invents a false dependency on secondary indexes. D is false — old versions persist until garbage collection, they are not deleted immediately; the point is that what remains is immutable, not that it vanishes instantly.

**V5. C** — Writer-vs-writer still uses exclusive locking on the logical object; reads need no lock at all.
- A is false — something very much does change (reads become lock-free). B is backwards — reads specifically no longer need shared locks under MVCC + 2PL, which is the whole point of the hybrid (§7). D overstates it — writes still use exclusive locking for conflict resolution; 2PL is not reduced to deadlock detection only.
