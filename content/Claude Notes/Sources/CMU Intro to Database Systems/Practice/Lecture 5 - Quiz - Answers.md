---
title: "Lecture 5 - Quiz - Answers"
tags: [quiz, cmu-db, lecture5, answers]
---

# Lecture 5 — Quiz — Answers

## Medium
1. B — Multiple buffer pools let each sub-pool run tailored eviction and reduce latch contention versus one shared structure.
2. C — Index-organized storage stores the full tuple in the leaf node, not a record ID.
3. B — Reads always check the mem-table first since it holds the newest data.
4. B — An SS-table is the immutable, sorted, on-disk file produced when a mem-table is flushed.
5. C — Universal compaction suits heavy write/insert workloads where queries mostly target recent data.
6. B — A tombstone marks a key as logically deleted, even if older physical copies still exist.

## Hard
1. B — Compaction into those levels enforces non-overlapping key ranges by construction, so a key maps to at most one file per level.
2. C — The newer record (whatever operation it is, including a tombstone) always wins on conflict during compaction; here it's the tombstone.
3. B — SingleStore makes the column-store encoding seekable, adds secondary hash indexes with offsets, and uses row-store-style locking over a hot row-store segment.
4. B — A tuple written once to a page in tuple-oriented storage stays there; LSM trees can re-read/re-write the same tuple across multiple compaction passes.
5. C — The first change was removing mmap() in favor of an explicit buffer-pool manager.
6. A — Level 0 receives raw mem-table flushes with no merge step, so ranges can overlap; higher levels result from a merge that produces non-overlapping ranges by definition.

## Very Hard
1. B — Universal compaction keeps the newest SS-tables most relevant, so recency-biased queries resolve against them quickly without scanning full history.
2. B — Each mem-table flush before the 1,000th update can capture one surviving (latest-so-far) value, so multiple records for the same key can exist pre-compaction depending on flush timing.
3. A — Index-organized storage still relies on in-place updates within pages; it solves the double-lookup problem but not the in-place-update/append-only motivation behind LSM trees.
4. B — Row-oriented layouts keep a record's attributes physically adjacent (one localized read); column-oriented layouts scatter them across per-column structures, requiring multiple fetches to reconstruct a row.
5. B — The existing on-disk data must be read back in before the merge can produce and write the new consolidated SS-table(s), hence both a ~10GB read and a ~10GB write.
