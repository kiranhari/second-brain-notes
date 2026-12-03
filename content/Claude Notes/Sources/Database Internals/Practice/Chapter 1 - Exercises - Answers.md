---
title: "Chapter 1 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 1 — Exercises — Answers

See the questions in [[Chapter 1 - Exercises]].

### 1. Sensor readings, average temperature per device over 24 hours
Column-oriented. The query touches two fields (`timestamp`, `temperature`), filtered by a third (`device_id`), across potentially millions of rows — it never needs the full record. A row-oriented layout would force the engine to pull `humidity` and every other field into memory just to compute an average over `temperature`, wasting I/O. A column layout stores `temperature` values contiguously, so the scan reads only what it needs, benefits from SIMD aggregation over a single numeric type, and compresses better (numbers next to numbers). This is a textbook case of the chapter's rule: aggregate over a subset of columns, across many rows → column-oriented.

### 2. "Cassandra = column store"
False in the analytical-column-store sense, true-ish in the wide-column-store sense — and conflating the two is exactly the terminology trap the chapter calls out. Cassandra is a **wide column store**: it organizes data as a sorted map keyed by a row key (partition key + clustering key), groups related columns into column families, and stores data row-wise within each family — optimized for fast lookup by key, not for scanning one column across all rows the way ClickHouse or Parquet are. Calling it "a column store" like Vertica or MonetDB would lead you to expect analytical-scan performance it isn't built for.

### 3. Secondary index on `email`, direct-offset vs. indirection
- **Direct offset:** the `email` index entry stores the physical file offset of the matching record. A lookup is one seek straight to the data. But if the user record is ever moved (compaction, page defragmentation, update that changes size), every index pointing at it — `email` included — must be updated to the new offset.
- **Primary-key indirection:** the `email` index entry stores `user_id` instead of an offset. A lookup first finds `user_id` in the `email` index, then does a second lookup in the primary index (keyed by `user_id`) to get the current offset. This costs one extra read per lookup, but when a record moves, only the primary index needs updating — all 5 secondary indexes stay untouched.
- **With 5 secondary indexes and heavy writes:** pick indirection. Direct offsets would mean every record move fans out to 5 separate index updates; indirection confines that cost to one place (the primary index), trading a small, constant per-read cost for a much cheaper per-write cost — the right trade when writes (and the moves they cause) are frequent.

### 4. Crash during garbage collection, after copy but before discard
If the crash happens after the live record is written to its new location but before the old copy is discarded, you now have two copies of the same logical record on disk — the old (now-shadowed) one and the new one. This is **recoverable only if the engine can tell, on restart, which copy is authoritative** — typically via a write-ahead log entry or a commit marker written *after* the new copy is durably on disk, which the recovery process replays. Without that marker, a naive recovery might not know which copy to trust, leading to either silently serving stale data or double-counting space. The minimum guarantee needed: the "new copy is valid" fact must itself be durably logged (or atomically swapped via a single-pointer update) before the old copy is reclaimed — this is the same ordering discipline the book's Recovery chapter (5) calls "write-ahead logging" and revisits in detail.

### 5. Bounded vs. unbounded datasets fitting in memory
Student records at a university are bounded by a real-world ceiling: a university has, at most, tens of thousands of students at any time, each record a few KB — the *maximum possible size* of the dataset is knowable in advance and small. A general-purpose e-commerce catalog has no such ceiling: it grows with the business, can include millions of SKUs across variants/regions/sellers, and that growth is open-ended by design (the whole point of the business is to add more products). "Assume it fits in RAM" is a one-time calculation for the student-records case and a false, eventually-violated assumption for the catalog case — it will keep growing until it doesn't fit.

### 6. "No backup, no log, pure RAM" shopping cart service
On a crash (process restart, host failure, OOM kill, deploy), **every in-flight cart is lost instantly and permanently** — there is no durable copy anywhere to recover from, unlike a disk-based or log-backed in-memory store, which can replay a log or restore from a backup. The minimum addition to avoid this: a **write-ahead log** of cart mutations (add item, remove item, checkout) written to disk before the operation is considered complete, so a restart can replay the log to reconstruct cart state. A fuller solution (matching the chapter's checkpointing discussion) would periodically snapshot cart state to a sorted on-disk backup and truncate the log up to that point, so recovery doesn't require replaying the entire history from day one.
