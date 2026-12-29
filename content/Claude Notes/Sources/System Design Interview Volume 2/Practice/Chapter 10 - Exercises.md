---
title: "Chapter 10 - Exercises"
chapter: 10
tags: [practice, exercises, sources/system-design-interview-vol2, chapter/10]
---

See [[Chapter 10 - Real-time Gaming Leaderboard]]. Answers: [[Chapter 10 - Exercises - Answers]].

1. Explain why a relational database works for updating a user's score but fails for computing their rank at scale.
2. Describe the two internal data structures behind a Redis sorted set, and what role each plays.
3. Explain how a skip list achieves O(log n) search, using the multi-level index idea.
4. List the four core Redis sorted-set operations used to build the leaderboard and what each does.
5. Why does the design avoid putting a message queue between the game service and the leaderboard service, and under what condition would that decision change?
6. Compare fixed (range) partitioning and hash partitioning for scaling Redis, and explain why the chapter recommends fixed partitioning.
7. Explain the DynamoDB hot-partition problem for this use case, and how write sharding fixes it (and what it costs).
8. Why can't a sharded leaderboard easily compute a user's exact global rank, and what practical alternative does the chapter propose?
9. Describe how the system could recover the entire Redis leaderboard state after a catastrophic Redis outage.
10. Explain the man-in-the-middle concern that rules out letting the client set its own score directly.
