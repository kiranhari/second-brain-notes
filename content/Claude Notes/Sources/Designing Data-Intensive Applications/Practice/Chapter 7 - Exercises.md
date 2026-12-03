---
title: "Chapter 7 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 7
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 7 - Exercises

Work through these before checking [[Chapter 7 - Exercises - Answers]]. Chapter note: [[Chapter 7 - Sharding]].

1. A sensor network stores readings keyed by timestamp, using key-range sharding. Explain why this design produces a hot shard, and describe the chapter's own fix, including its trade-off.

2. Explain why `hash(key) % N` is a poor choice for rebalancing, and explain how the fixed-number-of-shards approach avoids the same problem.

3. A social app wants to let users search "all posts containing a given hashtag" across a dataset sharded by post ID. Explain why this requires a secondary index, and compare how a local versus a global secondary index would each handle this query.

4. Explain why "consistent hashing" does not guarantee that load is evenly distributed across shards, using the chapter's own celebrity-post example.

5. A team configures automatic rebalancing alongside automatic failure detection. Explain the specific cascading-failure risk the chapter describes, and explain why some teams prefer manual rebalancing despite the extra operational work.

6. Explain why a write to a record with a global secondary index is more complex than a write to the same record under a local secondary index, tracing through what must happen in each case.
