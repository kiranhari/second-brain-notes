---
title: "Chapter 10 - Exercises - Answers"
chapter: 10
tags: [practice, exercises, answers, sources/system-design-interview-vol2, chapter/10]
---

Questions: [[Chapter 10 - Exercises]].

**1.** Updating a score is a local, single-row operation whose cost doesn't depend on table size. Computing rank is inherently global — it requires comparing one user's score against every other row to know how many rank above them — so without a structure that maintains ordering as a standing property, a relational database must effectively scan/sort the whole table on every rank query, taking tens of seconds at millions of rows, which is incompatible with a real-time requirement.

**2.** A hash table maps members (users) to scores for O(1) score lookup, and a skip list maps scores to members, keeping them in sorted order and enabling fast (O(log n)) ranked traversal, insertion, and rank lookup. Together they let a sorted set answer both "what's this user's score" and "what's this user's rank/who's in the top 10" efficiently.

**3.** A skip list builds additional "express lane" layers above a base sorted linked list: a level-1 index skips every other base node, a level-2 index skips every other level-1 node, and so on. Searching starts at the topmost, sparsest level and descends only when the next node would overshoot the target — each level eliminates roughly half of the remaining search space, the same halving idea as binary search, giving O(log n) search instead of the base list's O(n).

**4.** `ZINCRBY` increments (or creates) a user's score, O(log n). `ZREVRANGE` fetches a range of members sorted descending by score (used for top 10, and for the 4-above/4-below bonus), O(log n + m). `ZREVRANK` fetches a specific user's descending rank, O(log n). (`ZADD` is also used to directly insert/update a member's score, e.g., when moving a user between fixed-partition shards.)

**5.** A message queue is skipped because the game-score data in this design isn't explicitly required to be consumed by multiple downstream services — only the leaderboard service needs it. The decision would change if the data needed to fan out to multiple consumers (e.g., an analytics service, a push-notification service, or other players in a multiplayer match needing live updates), in which case a Kafka-style queue would decouple the producer from each independent consumer.

**6.** Fixed (range) partitioning shards by score range (e.g., 1-100, 101-200, ...), so the top 10 is simply the top shard's sorted set, and a user's exact rank can be computed by combining their local shard rank with the player counts of all higher shards. Hash partitioning (Redis Cluster's hash slots) spreads data by key hash, which simplifies rebalancing but destroys the ordering relationship between shards — top 10 now requires a scatter-gather across all shards, and there's no clean way to compute a global rank at all. The chapter recommends fixed partitioning because it preserves a tractable path to both top-K and exact rank.

**7.** DynamoDB places items by partition key via consistent hashing; using `game_name#{year-month}` as the partition key puts the entire current month's leaderboard on one physical partition, overloading it (a hot partition). Write sharding fixes this by appending a partition number (`user_id % N`) to the partition key, spreading the month's data across N partitions — reducing per-partition load, but at the cost of read complexity: reading the full month's leaderboard now requires querying all N partitions and merging results.

**8.** Once sharded (by hash or by write-sharded partition), each shard only has visibility into its own subset of the data, and computing an exact global rank requires knowing how many users across *every* shard outrank a given user — a cost that scales with the number of shards queried, with no cheap shortcut. The chapter's practical alternative: precompute and cache per-shard score-distribution percentiles via a periodic cron job (assuming distributions are roughly similar across shards), so the system can quickly return an approximate ranking like "top 10-20%" instead of a precise but expensive-to-compute exact rank.

**9.** Because MySQL durably records every win with a timestamp (in the `point` table), the system can iterate through every recorded win for every user and replay it as a `ZINCRBY` call against a fresh Redis instance — deterministically reconstructing the exact same leaderboard state offline, without needing any separate Redis-level backup mechanism.

**10.** If the client could set its own score directly, an attacker could intercept and modify the request (a man-in-the-middle attack, e.g., via a network proxy) to submit an arbitrary score, since the client has no way to be trusted as the authority on game outcomes. The fix is to keep score-setting entirely server-side: the game service validates that a win actually occurred and is the only party permitted to call the internal score-update API.
