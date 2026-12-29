---
title: "Lecture 5 - Exercises"
tags: [exercises, cmu-db, lecture5]
---

# Lecture 5 — Exercises

1. Explain the three buffer-pool optimizations covered at the start of this lecture (multiple buffer pools, pre-fetching, scan sharing). For each, state specifically *why* the OS's generic page cache cannot do the same optimization as well as the DBMS can.

2. Walk through index-organized storage: what does a leaf node contain instead of a record ID, and what specific problem from tuple-oriented storage does this solve? What problem does it *not* solve?

3. Define, in your own words, what a mem-table and an SS-table are, and state which operations (put/delete) are allowed on each.

4. A key is updated 5 times, then deleted. Describe exactly what gets written to the mem-table and, eventually, to disk, for this sequence. Why doesn't an LSM tree need to "look up" the old value when processing the delete?

5. Given two SS-tables (newer and older) with overlapping keys, describe the sort-merge compaction algorithm step by step, including how key conflicts are resolved.

6. Explain the difference between leveled compaction and universal compaction. For each, state one workload type that favors it and why.

7. Why does leveled compaction guarantee that, below Level 0, a given key exists in at most one SS-table per level? Why doesn't this guarantee hold within Level 0 itself?

8. What is write amplification in the context of LSM trees? Give a concrete scenario (from the lecture or your own reasoning) where it occurs even though the underlying tuple was never again modified by the application.

9. Summarize Joseph Victor's (SingleStore) claim about row stores vs. column stores. What specific technique does SingleStore use to make a column store tolerate transactional (point-update) workloads?

10. RocksDB is a fork of LevelDB. What was the first significant technical change Facebook made when creating RocksDB, and how does it connect to the buffer-pool material from Lecture 4?
