---
title: "Chapter 7 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 7
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 7 - Quiz - Answers

Answers to [[Chapter 7 - Quiz]].

## Medium

**M1. B.** The chapter frames sharding as a scaling technique. It splits a dataset across nodes so the system can hold more data, and handle more write throughput, than one node could alone.

**M2. A.** The partition key is the field the system uses to decide which shard owns a record.

**M3. B.** A hot shard carries far more load, reads, writes, or both, than the other shards in the cluster.

**M4. B.** Key-range sharding keeps nearby keys together. If an application writes many records with nearby keys around the same time, for example sequential timestamps, those writes concentrate on one shard.

**M5. C.** The chapter is explicit about this. "Consistent" here means a key tends to stay mapped to the same shard, or close to it, even when the number of shards changes. It has nothing to do with ACID consistency or replica consistency.

**M6. B.** A local secondary index lives inside each shard and covers only that shard's own records. A global secondary index spans the whole dataset but is partitioned by the indexed value, so it has its own, separate sharding scheme.

## Hard

**H1. B.** Under `hash(key) % N`, the result for almost every key changes the moment N changes. The key did not move, the arithmetic that locates it did, and most keys land on a different node.

**H2. B.** Fixed shards separate two decisions: which shard a key maps to (fixed forever, chosen once) and which node owns which shard (changed freely as nodes join or leave). Only the second mapping moves, so only whole shards move, not individual keys.

**H3. A.** Consistent hashing spreads keys evenly across shards on average. It makes no promise about how often any single key gets read or written. One extremely popular key can still overload its shard.

**H4. B.** A node under heavy but legitimate load can look the same, from the outside, as a node that has failed. If the system reacts by rebalancing its data away, the nodes that receive that data now carry extra load, and may get misdiagnosed as failed in turn.

**H5. B.** Under a global index, each search term typically lives in a different index shard. Answering a query with two conditions means fetching a list of matching record IDs from each shard, which can be long, and sending them over the network to be intersected.

## Very Hard

**V1. B.** A fixed shard count sets a hard ceiling. The cluster can never usefully run more nodes than there are shards, since a node with no shard to own sits idle. 150 nodes with only 100 shards means 50 nodes have nothing to do, so the team must reshard, choosing a new, larger fixed count and moving data accordingly.

**V2. B.** Splitting a hot key's writes across several suffixed variants, for example `key_1`, `key_2`, `key_3`, spreads those writes across different shards. But a read for the original, un-suffixed key still has to know to check every suffixed variant and merge the results, so the read side does not get the same simple win.

**V3. B.** Riak is a leaderless system, so it already accepts weaker consistency guarantees than a system built around consensus. Accepting gossip's split-brain risk, two parts of the cluster briefly disagreeing on who owns what, costs little extra given what Riak already tolerates, in exchange for a protocol that keeps working through network partitions without needing every node to agree first.
