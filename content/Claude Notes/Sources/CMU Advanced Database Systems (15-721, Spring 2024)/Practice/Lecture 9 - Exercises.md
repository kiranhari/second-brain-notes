---
title: "Lecture 9 - Exercises"
tags: [exercises, database-systems, joins, course-notes]
---

# Lecture 9 — Exercises

Open-ended exercises for [[Lecture 9 - Parallel Hash Join Algorithms]]. No answers here — see [[Lecture 9 - Exercises - Answers]].

1. The lecture describes two non-blocking partitioning strategies: shared (global) partitions protected by latches, and private (per-core) partitions requiring a consolidation pass. Design a scenario — in terms of core count, data size, and NUMA topology — where the shared-partition approach would actually beat the private-partition approach, even though the lecture frames private partitions as generally preferable for avoiding latch contention.

2. Radix partitioning's histogram-then-prefix-sum approach eliminates the need for latches during the write pass by precomputing every tuple's destination offset. Walk through, mechanically, what breaks if the input relation's size changes between the histogram pass and the write pass (e.g., a concurrent insert happens between the two passes in a system that doesn't fully isolate the join from concurrent writers).

3. The lecture reports that hash join is typically only ~10-15% of total query execution time (TPC-H Query 19). Construct a realistic query shape where this would *not* hold — where the join itself would dominate total query time — and explain what about that query's structure changes the balance.

4. Robin Hood hashing minimizes the *average* distance any key sits from its ideal slot, but the lecture's classroom discussion confirms the *total* summed distance across all keys is unchanged versus plain linear probing. Explain, with a concrete small example (5-8 keys), a specific access pattern where this redistribution helps a workload, and a different access pattern where the exact same redistribution hurts it.

5. Cuckoo hashing guarantees O(1) (two-slot) lookups but can suffer expensive or even cycling inserts. Design a small but concrete key set and pair of hash functions (you can use simple arithmetic hash functions, not real cuckoo-safe ones) that would cause an infinite insertion cycle, and describe what information the insert algorithm needs to track to detect and break that cycle.

6. The lecture notes that variable-length keys (e.g., strings) cannot be stored inline in an open-addressing hash table, since every slot must be a fixed size. Propose two different concrete storage layouts that would let an open-addressing table support variable-length string keys anyway, and state one cost each layout introduces that a fixed-length-key table doesn't have.
