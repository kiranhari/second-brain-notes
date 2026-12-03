---
title: "Chapter 10 - First-Principles Assignments - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 10
tags: [book-notes, first-principles, answers, ddia]
status: done
---

# Chapter 10 - First-Principles Assignments - Answers

Model answers to [[Chapter 10 - First-Principles Assignments]]. Compare your own reasoning against this, do not just read it as the "correct" answer.

## Assignment 1

CAP's formal scope covers exactly one consistency model, linearizability, and exactly one kind of fault, a network partition. It says nothing about weaker consistency models, about node crashes that aren't partitions, about latency under normal conditions, or about how long a partition actually lasts. Partition tolerance is not a choice because a network partition is a physical event, cables get cut, switches misconfigure, regions lose connectivity, that happens or does not happen entirely independent of any decision a system's designers make. No architectural choice prevents the network itself from partitioning, the only thing a team actually controls is how the system behaves once a partition has already occurred. The real, narrower choice CAP describes: during an active partition, serve requests on the disconnected side and accept nonlinearizable results, or refuse to serve requests there until the partition heals. Outside of an active partition, this trade-off does not apply at all, a well-built system can be both consistent and available simultaneously.

## Assignment 2

The quorum overlap condition w + r > n guarantees that the set of nodes a write touches and the set of nodes a subsequent read touches must share at least one node in common, since if both sets were smaller than or equal to half of n with no overlap required, it would be mathematically possible to write to one disjoint subset and read from another, missing the write entirely. This overlap guarantees only one narrow thing: the reading client will contact at least one node that has seen the write, eventually. It says nothing about timing, specifically, it does not guarantee that a read which started after an earlier read already completed will see at least as much as that earlier read saw. Figure 10-6 exploits exactly this gap: client A's quorum read happens to include one replica that already has the new value, returning it correctly, while client B's quorum read, though starting later, happens to contact a different pair of replicas that have not yet received the write, each node overlap is guaranteed per individual read, but there is no guarantee that two different reads, spaced apart in real time, overlap with each other's view of the system in a way that preserves recency between them.

## Assignment 3

Linearizability is defined over a single register, one key, one row, one document, and it is entirely about time: once any operation on that register completes, every operation that starts afterward must observe a result at least as recent. Serializability is defined over whole transactions, potentially touching many objects at once, and it is entirely about equivalence to some valid serial order, with no requirement that the chosen order match real, wall-clock time at all. Example of linearizable-but-not-serializable: a single-object key-value store with only single-key get/set operations and no multi-key transactions at all can trivially be made linearizable (every operation touches one register, recency is easy to enforce), but since it has no transaction concept spanning multiple objects, the notion of serializability doesn't even meaningfully apply to it, there's nothing for it to group or reorder. Example of serializable-but-not-linearizable: a database offering snapshot-isolation-based serializable transactions (like many systems using SSI) can guarantee that the result of any set of concurrent transactions matches some valid serial order of those transactions, while still allowing an individual transaction to read from a slightly stale snapshot taken moments before it started, a stale read that is completely acceptable under serializability's definition but would be a direct violation if linearizability's recency requirement also applied.

## Assignment 4

Picture any decision rule based on a fraction f of n nodes needing to agree before a decision counts as valid. If f were 50% or less, it becomes possible for the network to split into two genuinely disjoint groups, each containing exactly f (or close to it) of the nodes, and for each group, isolated from the other, to independently reach what it believes is a valid decision, producing two different, conflicting outcomes that both satisfy the stated threshold, this is precisely the split-brain risk consensus exists to prevent. Requiring strictly more than half, a true majority, mathematically closes this gap: it is impossible for two disjoint subsets of the same fixed set of nodes to both contain a strict majority, since their combined size would have to exceed the total number of nodes, a contradiction. This is why majority quorums are not merely a convention but a structural necessity, any threshold at or below half leaves room for two separate, non-overlapping groups to each satisfy it simultaneously, while any threshold strictly above half guarantees at most one such group can ever exist at a time.
