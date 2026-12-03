---
title: "Chapter 14 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 14 — Exercises

No answers here — see [[Chapter 14 - Exercises - Answers]].

1. A Paxos proposer sends Prepare(5) to 3 of 5 acceptors. Two have never seen any proposal; one already accepted Accept!(3, "B") earlier. Walk through exactly what value the proposer must use in its Accept! message, and why it has no choice in the matter.

2. Explain why Paxos only requires a quorum (not all acceptors) to respond at each phase, and what specifically guarantees that two different quorums can never settle on two different values.

3. A Raft cluster has 5 nodes. The leader fails, and two followers simultaneously become candidates in the same new term. Walk through how the split vote is resolved without additional coordination.

4. Explain why PBFT requires n ≥ 3f+1 nodes to tolerate f Byzantine failures, rather than the 2f+1 required for crash-fault tolerance alone.

5. A Flexible Paxos deployment has 5 acceptors, uses Q1=4 for leader election and Q2=2 for replication. Explain why this configuration is still safe, using the Q1+Q2>N condition.

6. Explain why EPaxos's "fast path" is possible for most commands in typical workloads, tracing the argument to what makes two commands "interfere."
