---
title: "Chapter 10 - Quiz"
chapter: 10
tags: [practice, quiz, sources/system-design-interview-vol2, chapter/10]
---

See [[Chapter 10 - Real-time Gaming Leaderboard]]. Answers: [[Chapter 10 - Quiz - Answers]].

## Medium

**M1.** Why does a relational database leaderboard fail at scale?
- A) It cannot store scores as integers
- B) Computing a user's rank requires comparing against the whole table, which becomes too slow (tens of seconds) at millions of rows
- C) SQL does not support the UPDATE statement
- D) Relational databases cannot store more than 1 million rows

**M3.** What is a Redis sorted set internally composed of?
- A) Two hash tables
- B) A hash table and a skip list
- C) A B+ tree and a bloom filter
- D) A single sorted array

**M3.** What does `ZREVRANGE leaderboard 0 9 WITHSCORES` return?
- A) The bottom 10 scores ascending
- B) The top 10 scores descending, with scores included
- C) A count of all entries
- D) The user with the single highest score only

**M4.** Why is the score set server-side rather than client-side?
- A) Clients cannot perform arithmetic
- B) A client-set score is vulnerable to man-in-the-middle tampering
- C) Redis does not accept writes from clients
- D) Server-side scores are required by HTTP

## Hard

**H1.** Why does fixed (range) partitioning preserve a path to computing exact global rank, while hash partitioning does not?
- A) Fixed partitioning uses more memory
- B) Range partitioning keeps shards ordered relative to each other (higher-score shards vs. lower), so rank = local rank + counts of all higher shards; hash partitioning scatters scores with no such relationship
- C) Hash partitioning does not support the ZADD command
- D) Fixed partitioning is only usable with MySQL

**H2.** Why does DynamoDB's `game_name#{year-month}` partition key create a hot partition?
- A) DynamoDB limits partitions to 100 items
- B) All of one month's leaderboard data maps to a single partition key, so it all lands on one physical partition under consistent hashing
- C) DynamoDB does not support secondary indexes
- D) The year-month format is not a valid key type

**H3.** Why does a skip list achieve O(log n) search instead of a plain linked list's O(n)?
- A) It stores data in a hash table instead of a list
- B) Multiple index levels each skip roughly half the remaining nodes, mirroring binary search's halving strategy over a linked structure
- C) It pre-sorts data at write time only
- D) It eliminates the need for pointers

## Very Hard

**VH1.** Why is percentile ranking proposed as a practical substitute for exact rank once a leaderboard is sharded, rather than engineering a way to compute exact rank across shards?
- A) Percentile is always more accurate than exact rank
- B) Computing exact rank across many shards scales with the number of shards queried and combined, while percentile can be precomputed per-shard periodically and is often a more meaningful answer to the user than a precise but huge number anyway
- C) Redis does not support rank queries at all
- D) Percentile requires no computation whatsoever

**VH2.** What is the deeper structural reason both Redis Cluster hash partitioning and DynamoDB write sharding break exact global rank, despite being different technologies?
- A) Both technologies have the same underlying codebase
- B) Any sharding scheme that distributes data by a key unrelated to score inherently fragments the dataset's relative ordering across physically separate partitions, so no single shard retains the global context needed to compute an exact rank without querying every other shard
- C) Both require the same number of shards
- D) Neither supports the INFO command
