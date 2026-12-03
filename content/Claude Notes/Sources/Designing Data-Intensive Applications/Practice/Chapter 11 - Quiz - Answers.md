---
title: "Chapter 11 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 11
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 11 - Quiz - Answers

Answers to [[Chapter 11 - Quiz]].

## Medium

**M1. B.** Batch jobs are measured by throughput, how much data they can process per unit of time, not by how quickly any single request gets a response.

**M2. B.** Human fault tolerance names the fact that batch output is always regenerated from scratch, so a bug only requires fixing the code and rerunning, not repairing already-corrupted data.

**M3. A.** A card shuffle produces randomness. The batch-processing shuffle produces a sorted, grouped order, the opposite effect, which is why the chapter flags the name as confusing.

**M4. B.** A mapper extracts a key and value from each input record independently, with no memory of other records, which is exactly what lets mappers run in parallel.

**M5. B.** HDFS can schedule a task on the same node already storing its input block, saving network bandwidth. Object stores generally keep storage and compute separate, trading some bandwidth for independent scaling of each.

**M6. B.** Per-record network requests are far slower than batch throughput, concurrent tasks can overwhelm the database, and writing external side effects mid-job breaks the clean all-or-nothing guarantee batch jobs otherwise provide.

## Hard

**H1. B.** Sorted data can be processed in memory-sized chunks, spilled to disk as sorted segments, and later merged using sequential access patterns, which disks handle efficiently, unlike a hash table that needs its entire working set to fit in memory at once.

**H2. B.** A secondary sort arranges records within one key's group in a chosen order, letting the reducer rely on seeing a specific record type (like a user profile) before others (like that user's events).

**H3. A.** Operators like map and filter don't change which shard a record belongs to, so there is no need to redistribute data between them, letting the engine fuse them into one task and skip the extra data-copying step.

**H4. B.** Gang scheduling reserves all requested cores before starting, which can leave nodes sitting idle while waiting, and risks deadlock if multiple jobs are each waiting for a full allocation that the others are also holding up.

**H5. B.** Spark keeps intermediate data in memory, spilling to local disk only if needed, and tracks exactly how each piece was computed, so it can recompute lost data instead of needing every intermediate result durably written to a replicated distributed filesystem.

## Very Hard

**V1. B.** Since computing a truly optimal allocation is NP-hard at realistic scale, real schedulers rely on heuristics like FIFO, dominant resource fairness, and bin-packing to make reasonable, not optimal, decisions quickly.

**V2. B.** Local, in-memory DataFrames like Pandas are typically indexed and ordered. Distributed DataFrames generally are not, which is exactly the kind of surprise the chapter warns engineers to expect when migrating code to a cluster.

**V3. B.** Streaming systems buffer and sequence data well, but they don't make partial job output disappear on their own. Consumers must still treat not-yet-finalized data as invisible until an explicit completion signal arrives, the same pattern as an uncommitted transaction under read-committed isolation.
