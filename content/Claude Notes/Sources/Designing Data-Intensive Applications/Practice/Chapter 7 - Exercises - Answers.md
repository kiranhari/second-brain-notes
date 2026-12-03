---
title: "Chapter 7 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 7
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 7 - Exercises - Answers

Detailed answers to [[Chapter 7 - Exercises]]. Try each question yourself first.

## 1. Sensor network with timestamp key-range sharding

Because key-range sharding assigns each shard a contiguous range of keys, and new sensor readings are written with the current timestamp as they happen, every new write lands in whichever shard currently owns "now," while every older shard sits idle. This concentrates the entire live write load onto one shard at a time, exactly the hot-shard problem the chapter describes for exactly this scenario. The chapter's own fix is to prefix the timestamp with the sensor ID, so the key ordering becomes sensor-ID-first, timestamp-second, spreading concurrent writes from many different sensors across many different shards instead of all converging on one. The trade-off: fetching a time range across multiple sensors now requires a separate range query per sensor, instead of one combined range query, since records are no longer grouped purely by time.

## 2. Why `hash(key) % N` rebalances poorly, and why fixed shards fix it

`hash(key) % N` ties every key's location directly to the current value of `N`, so changing `N` (adding or removing a node) changes the modulo result for most keys at once, forcing the vast majority of records to move between nodes simultaneously, exactly what Figure 7-3 shows when going from 3 to 4 nodes. The fixed-number-of-shards approach breaks this coupling: keys are mapped to a *shard* using `hash(key) % fixed_shard_count`, a number that never changes once chosen, so a key's shard assignment never changes either. The only thing that changes when a node is added or removed is which node owns which already-existing shard, a cheap, whole-shard reassignment rather than a wholesale recomputation of every individual key's location.

## 3. Searching "all posts containing a given hashtag," sharded by post ID

This requires a secondary index because the hashtag is not the partition key (post ID is), so there's no way to know, from the hashtag alone, which shard(s) contain matching posts without some additional indexing structure. With a **local secondary index**, each shard maintains its own hashtag index covering only its own posts, writing a new post only touches its own shard's index (cheap), but finding every post with a given hashtag requires querying every shard and merging the results, since matching posts could be scattered across all of them. With a **global secondary index**, one hashtag-indexed structure covers every shard's posts, itself partitioned by hashtag value, so finding every post with a given hashtag requires querying only the one index shard responsible for that hashtag (cheap read), but writing a new post now potentially touches a different, hashtag-determined index shard than the shard the post itself lives on, making writes more complex to keep correctly in sync.

## 4. Why consistent hashing doesn't guarantee even load

Consistent hashing guarantees that *keys* are distributed roughly evenly across shards, a statistical property of the hash function applied to a large population of distinct keys. It says nothing about how often any individual key is actually *read or written*. The chapter's own celebrity-post example makes this concrete: a celebrity's post (or user ID) is just one key among many, consistent hashing places it on some shard exactly as evenly as any other key, but the sheer volume of reads and comments that single key attracts can overwhelm that one shard regardless, since nothing about the hashing scheme accounts for, or can account for, per-key request frequency. Even perfectly uniform key placement cannot prevent a hot *key* from creating a hot *shard*.

## 5. Automatic rebalancing plus automatic failure detection

The specific risk the chapter describes: an overloaded node that is still technically alive, just slow to respond, can be misdiagnosed by automatic failure detection as having failed outright. The system then automatically rebalances, moving that node's load onto other nodes, exactly the opposite of what's needed, since the node wasn't actually dead, just struggling, and now the nodes it got rebalanced onto are suddenly carrying extra load too. If those nodes then also become slow under this new load, they risk being misdiagnosed as failed in turn, triggering further rebalancing, a genuine cascading-failure spiral the chapter names directly. Manual rebalancing avoids this specific failure mode by inserting human judgment before any large, disruptive data movement happens, slower and more operationally burdensome day to day, but it prevents an automated system from making a bad situation actively worse by reacting to a transient overload as if it were a hard failure.

## 6. Writing a record under a global vs. local secondary index

Under a **local secondary index**, writing a record only ever requires updating the index stored in that same record's own shard, since the local index for a shard only ever covers that shard's own data, the index update and the primary data write live in the exact same place and can be handled together as one local operation. Under a **global secondary index**, the index is partitioned independently by indexed *value*, not by record location, so a single record write can require updating index entries on several entirely different shards at once, one per indexed field or term the record contains, each of which may live on a different node than the record's own primary shard. This means a global-index write is no longer a single-shard operation at all, it is potentially several separate, network-spanning updates that all need to stay consistent with each other and with the primary write, which is exactly why the chapter names a distributed transaction (Chapter 8) as one real way of keeping a global secondary index correctly in sync.
