---
title: "Chapter 12 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 12 — Exercises

No answers here — see [[Chapter 12 - Exercises - Answers]].

1. Explain why digest reads reduce coordinator-to-replica traffic compared to plain read repair, and describe exactly what happens when a digest mismatch is detected.

2. A 5-node cluster {A,B,C,D,E} has replicas {A,B,C} for key K. B is down during a write. Walk through the sloppy quorum + hinted handoff process from write through B's eventual recovery.

3. Two replicas' Merkle trees have matching root hashes at the top level but differ at one child subtree. Explain exactly what the comparison process does next, and why this is cheaper than comparing every record.

4. A node's bitmap version vector shows (5, 0110₂) for a peer. Explain precisely which sequence numbers this node has seen from that peer, and which are still missing.

5. Explain why blocking read repair restores read monotonicity while asynchronous read repair does not, tracing the argument to what each guarantees before returning to the client.

6. A gossip protocol has fanout f=3 in a 1000-node cluster. Explain qualitatively why increasing cluster size without adjusting fanout would increase convergence latency, and name the two ways interest loss can be computed to help manage this.
