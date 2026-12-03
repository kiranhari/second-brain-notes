---
title: "Chapter 7 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 7 — Exercises

No answers here — see [[Chapter 7 - Exercises - Answers]].

1. A disk-resident table holds `k1=v1`. The memtable then receives an update `k1=v2`, which is later deleted. Walk through, step by step, what must be recorded so that a subsequent flush and compaction do not resurrect `v1`.

2. Three iterators feed a merge: Iterator A yields `{k1:v1@t1}`, Iterator B yields `{k1:v2@t3}`, Iterator C yields `{k1:v3@t2}` (the same key from three sources, with timestamps t1 < t2 < t3). Walk through reconciliation and state the final result.

3. Explain why leveled compaction confines level-1-and-above tables to non-overlapping key ranges, but allows level-0 tables to overlap.

4. A Bloom filter with a 16-bit array and 3 hash functions has bits 2, 7, and 11 set from prior inserts. A lookup for a new key computes hash positions 2, 7, and 9. What does the filter report, and is this a true or false result?

5. Explain why Bitcask cannot support range scans but WiscKey can, tracing the difference back to what each structure keeps sorted.

6. A database writes its WAL and its SSTable data files as two separate, interleaved write streams to the same SSD. Explain why this can still cause fragmentation even though each individual stream is written sequentially.
