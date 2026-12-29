---
title: "Lecture 15 — Quiz — Answers"
tags: [practice, mit-6824, lecture15, quiz, answers]
---

# Lecture 15 — Quiz — Answers

Pairs with [[Lecture 15 - Quiz]]. Back to the note: [[Lecture 15 - Big Data Spark]].

## Medium

**M1. Correct: B.**
An RDD is an immutable, distributed collection built by applying a chain of deterministic transformations to raw input or another RDD.
- A is wrong: HDFS's on-disk replicated-file format is the storage layer underneath Spark, not the RDD abstraction itself.
- C is wrong: RDDs are explicitly immutable, not mutable/shared.
- D is wrong: RDDs are distributed across workers, not confined to the driver.

**M2. Correct: C.**
Transformations are lazy — `.map()` only extends the lineage graph with a new recipe node; nothing is computed yet, exactly as demonstrated when the lecturer prints a variable right after a transformation and sees a graph node, not data.
- A is wrong: that would be eager evaluation, which Spark explicitly does not do for transformations.
- B and D describe actions or unrelated mechanics, not what a transformation call does.

**M3. Correct: B.**
Only an action (like `collect()`) forces Spark to actually execute the accumulated lineage graph.
- A, C, D don't trigger execution — declaring a variable or starting the shell just sets up the environment; the program text itself doesn't run until an action is called within it.

**M4. Correct: C.**
PageRank needs multiple distinct processing steps plus a loop that runs until convergence; MapReduce provides exactly one map phase and one reduce phase per job and "has nothing to say about iteration," per the lecture.
- A, B, D are not real limitations the lecture raises — MapReduce reads from GFS fine and has no such file-size or format restriction mentioned.

**M5. Correct: B.**
`cache()`/`persist()` tells Spark to keep an RDD's materialized output around (in memory by default) so it can be reused directly instead of being recomputed from the lineage graph on every subsequent use — exactly what the lecture does with `links4`.
- A overstates it (that's what checkpointing to HDFS does, not plain `cache()`).
- C and D are unrelated to what caching does.

**M6. Correct: B.**
A narrow transformation's output for a given partition depends only on that same partition's input — no data needs to move across the network.
- A, C, D are not accurate characterizations given anywhere in the lecture.

## Hard

**H1. Correct: B.**
Finding duplicates requires bringing every instance of a given value together so they can be recognized as duplicates and collapsed to one — and since the data starts out spread arbitrarily across partitions, that requires a shuffle. `map()`, in contrast, only ever needs the one record it's currently looking at.
- A is wrong: the lecture is explicit it doesn't know whether Spark implements `distinct()` via hashing or sorting — sorting the *entire* dataset isn't stated or required.
- C, D are unrelated/false.

**H2. Correct: B.**
The lecture's own reasoning: `distinct()` already had to group records by key (to find duplicates), so the resulting data may already be partitioned exactly the way `groupByKey()` needs it — letting Spark skip a second shuffle.
- A is false — `groupByKey()` can require a shuffle in general; it's the specific prior partitioning here that may make it skippable.
- C is false — `groupByKey()` is a wide transformation by nature; it's just that the shuffle work may already have happened.
- D is unsupported by the lecture.

**H3. Correct: B.**
With no wide transformation yet reached, the lost partition's upstream data is just the original (HDFS-durable) input plus narrow, per-record transformations — cheaply redone on a different worker, and parallelizable across several workers if more than one partition was lost, per the lecture's description of this exact "narrow dependencies" recovery case.
- A, C, D all describe unnecessarily expensive or incorrect recovery procedures that the lecture reserves specifically for problems *after* a wide transformation, not before one.

**H4. Correct: B.**
The lecture's own reasoning (as an acknowledged, honest uncertainty) is that cached data can be evicted under memory pressure, and that even surviving cached data on one node doesn't prevent the exact "need data from a discarded upstream stage" problem that checkpointing specifically exists to solve.
- A, C, D are fabricated/unsupported specifics not stated in the lecture.

**H5. Correct: B.**
The lecture's explicit performance explanation: Spark avoids round-tripping reusable data like `links` through GFS/HDFS on every iteration by keeping it cached in memory, unlike chained MapReduce jobs which must write/read the full dataset between every stage.
- A, C, D are not claims the lecture makes; C is actually false in general (wide transformations can still require substantial shuffle work), and D misstates Spark's behavior (data replication is HDFS's job, not something Spark itself does by default for every RDD).

## Very Hard

**VH1. Correct: B.**
Because W's output was already consumed and discarded by downstream workers that moved on, recovering the lost partition requires re-deriving the relevant portion of W's output — which, without a checkpoint, can mean re-running W (and everything feeding into it) across every partition that contributed to it, not just a narrow local reread. This is exactly the lecture's "could in fact have to re-execute this part of every other worker as well as... the entire lineage graph on the failed worker" scenario — the expensive case checkpointing exists to prevent.
- A is wrong because it ignores that W's own intermediate output (not just the raw HDFS input) is what's actually needed and missing.
- C overstates the problem (recovery is expensive, not literally impossible without a full driver restart).
- D is false — the lecture is explicit that Spark does not automatically checkpoint wide transformations; checkpointing is an explicit, opt-in programmer call.

**VH2. Correct: B.**
A transformation depending on something outside the record's own data (wall-clock time) is non-deterministic: rerunning it after a failure can legitimately produce a different result than the original run did, breaking the guarantee that replaying a lost partition reproduces exactly what would have existed anyway.
- A, C, D are all pure, deterministic, per-record (or key-derived) operations that are perfectly safe to recompute — they don't violate the determinism assumption at all.

**VH3. Correct: B.**
The lecture explicitly frames this as a historical design-constraint shift: DSM systems' mutable, non-deterministic execution model undermines Spark-style cheap partial recovery, and as clusters scaled from a handful of machines (where failure was rare enough not to matter) to hundreds/thousands (where some failure during a long job becomes near-certain), only designs with an efficient recovery strategy — which DSM's model does not support well — survived.
- A, C, D are not claims made by the lecture and are not accurate characterizations of DSM systems' actual history or properties.

**VH4. Correct: B.**
Both systems share the principle of recovering lost/crashed state by replaying a recorded, deterministic history of operations rather than by restoring from a full backup or starting over blindly — Raft replays its persisted log, Spark replays its lineage graph. Each system also has an explicit mechanism to bound how far back that replay has to go: Raft's log-compaction/snapshotting (introduced in Lecture 7) versus Spark's checkpointing to HDFS (this lecture, §6) — without either, both systems would, in the worst case, need to replay from the very beginning.
- A, C, D describe mechanisms (human verification, randomized timeouts, majority replication before recompute) that neither system's recovery process as described in these lectures actually depends on.
