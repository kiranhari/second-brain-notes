---
title: "Chapter 10 - Quiz - Answers"
chapter: 10
tags: [practice, quiz, answers, sources/system-design-interview-vol2, chapter/10]
---

Quiz: [[Chapter 10 - Quiz]].

## Medium
- **M1: B.** Computing a user's rank requires comparing against the whole table, which becomes unacceptably slow at millions of rows.
- **M2: B.** A hash table and a skip list.
- **M3: B.** The top 10 scores in descending order, with scores included.
- **M4: B.** A client-set score is vulnerable to man-in-the-middle tampering.

## Hard
- **H1: B.** Range partitioning keeps shards ordered relative to one another, so a global rank can be computed as local rank plus the counts of all higher shards; hash partitioning scatters scores arbitrarily with no such ordering relationship between shards.
- **H2: B.** All of one month's leaderboard data maps to the same partition key, so under DynamoDB's consistent-hashing placement it all lands on a single physical partition.
- **H3: B.** Multiple index levels each skip roughly half the remaining nodes, applying binary search's halving strategy to a linked-list structure.

## Very Hard
- **VH1: B.** Computing exact rank across many shards scales with the number of shards that must be queried and combined, while percentile can be precomputed per-shard on a periodic schedule and is often a more meaningful answer to a real user than a precise but practically meaningless large number.
- **VH2: B.** Any sharding scheme that distributes data by a key unrelated to score inherently fragments the dataset's relative ordering across separate physical partitions, so no single shard retains enough global context to compute an exact rank without querying every other shard — true of hash slots and write-sharded partitions alike, regardless of the underlying technology.
