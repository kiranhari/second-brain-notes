---
title: "Chapter 13 - Exercises"
chapter: 13
tags: [practice, exercises, sources/system-design-interview-vol2, chapter/13]
---

See [[Chapter 13 - Stock Exchange]]. Answers: [[Chapter 13 - Exercises - Answers]].

1. Explain why a limit order and a market order represent opposite trade-offs between price certainty and execution certainty.
2. Why does the chapter separate the trading flow, market data flow, and reporting flow instead of treating all order/execution processing as one uniform pipeline?
3. Describe the three jobs the sequencer performs beyond simply assigning sequence numbers.
4. Why must the order book use a doubly-linked list inside each price level rather than a plain list, and which specific operations does this fix?
5. Explain how `mmap` over `/dev/shm` eliminates both network and disk latency from the critical trading path.
6. Why is CPU pinning combined with a single-threaded application loop, rather than simply using more threads per component?
7. Walk through how the hot-warm design differs from full Raft-based replication, and explain why an exchange needs the latter in addition to the former.
8. Distinguish functional determinism from latency determinism, and give an example of a system that could have one without the other.
9. Explain why market-data distribution fairness is a genuine design problem, and how multicast helps address it.
10. Why does the chapter consider colocation a fair, paid service rather than a violation of market fairness?
