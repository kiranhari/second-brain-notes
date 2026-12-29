---
title: "Lecture 9 - Quiz - Answers"
tags: [quiz, database-systems, joins, course-notes]
---

# Lecture 9 — Quiz — Answers

Answers and explanations for [[Lecture 9 - Quiz]].

## Medium

**M1. B** — Hash join wins "nine times out of 10 or 99 times out of 100"; sort-merge only wins when the data is already sorted on the join key, which is rare in practice (Section 3).

**M2. C** — Partition, build, probe, with partition explicitly optional (Section 7).

**M3. C** — Hardware-oblivious ignores low-level hardware specifics; hardware-conscious explicitly tunes to them, trading portability for potential speed (Section 5).

**M4. B** — Private mini-partitions avoid latches during the write phase but require a second consolidation pass that may cross NUMA regions to merge per-core mini-partitions into final partitions (Section 8).

**M5. B** — The histogram counts tuples per radix; the prefix sum converts that into exact starting offsets, letting every thread write without any synchronization (Section 9).

**M6. C** — Roughly 10-15% or less in the lecture's cited TPC-H Q19 benchmark (Section 17).

**M7. B** — A Bloom filter built during the build phase is passed to the probe side so cheap filter checks can rule out non-matches before a full hash-table lookup (Section 16).

## Hard

**H1. B** — A single logical hash table (even if physically split) avoids a probe incorrectly missing a match that landed in an unchecked shard — a false negative (Section 7).

**H2. B** — x86-64 hardware only actually uses 48 of a pointer's 64 bits; HyPer stashes a 16-bit Bloom filter in the unused upper bits (Section 12).

**H3. B** — The incoming key steals the slot only if its own current distance exceeds the resident key's distance — "stealing from the rich to give to the poor" (Section 13).

**H4. B** — Hopscotch bounds movement to fixed, cache-line-sized neighborhoods and declares the table full (triggering a resize) if no room exists within a neighborhood, even if free slots exist elsewhere (Section 14).

**H5. B** — Cuckoo hashing guarantees O(1) lookups because a key can only ever be at one of exactly two hash-determined slots, at the cost of potentially expensive/cycling inserts (Section 14).

**H6. B** — Both are reported (per the lecture's account) to have found Robin Hood hashing made things worse in practice and reversed the change, despite the Saarland and Umbra papers reporting it as an improvement (Section 13). Note: the "community perspective" section of the main lecture note flags that QuestDB's specific reversal was not independently confirmed from their public blog post as checked for this vault — treat this as the lecture's own account.

## Very Hard

**V1. B** — Since total distance is conserved, whether Robin Hood hashing helps depends entirely on whether the keys that happen to be looked up most often end up with shorter distances after rebalancing — a workload-access-pattern property, not something provable from the key set alone (Section 13).

**V2. B** — Both sides must route any given join-key value to the identical partition number, using the same radix function and partition count, or matching tuples could land in different partitions and never be compared — reproducing the "single logical hash table" false-negative concern (Section 7) at the partitioning level.

**V3. A** — Reducing competing costs (scan/filter/materialize) while increasing the join's own cost (e.g., via skew) shifts the join's share of total time higher, directly challenging the "simple is good enough" conclusion for that query — this is a property of query/data shape, not of CPU speed (B), data volume alone (C), or the timing methodology (D).

**V4. A** — Avoiding a one-size-fits-all table lets ClickHouse tune hashing/layout per length bucket, so short strings aren't paying overhead calibrated for long ones and vice versa (Section 17).

**V5. B** — The write-combine buffer only batches writes to an already-uniquely-determined final destination (from the prefix sum); it never needs a second pass to merge multiple cores' separately-built mini-partitions into one shared partition, which is specifically what private partitioning's consolidation step must do (Sections 8 and 10).
