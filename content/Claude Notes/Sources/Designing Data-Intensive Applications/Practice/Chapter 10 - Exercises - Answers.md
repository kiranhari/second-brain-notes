---
title: "Chapter 10 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 10
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 10 - Exercises - Answers

Detailed answers to [[Chapter 10 - Exercises]]. Try each question yourself first.

## 1. Linearizability vs. serializability

Serializability is a transaction isolation guarantee: the outcome of concurrently running transactions must match some serial order, but that order does not have to match the order in which the transactions were actually sent or completed in real time. Linearizability is a recency guarantee on a single register: if one operation finishes before another begins, the later operation must observe a result at least as new as the earlier one. Concrete example: under serializability, a long-running transaction is allowed to read data from an earlier point in time, even stale data, as long as the overall set of transactions still matches some valid serial order. Under linearizability, that same stale read would be forbidden the moment a client's earlier operation had already completed with a newer value, since linearizability demands the read reflect the most recent state, not merely some historically valid ordering.

## 2. Why quorum reads/writes don't guarantee strong consistency

In Figure 10-6, a writer sets x = 1 across all three replicas (w = 3). Client A performs a quorum read (r = 2) and happens to see one node with the new value and one with the old value, so it correctly returns the new value, 1. Client B starts its own quorum read only after A's read has already completed, but B happens to query a different pair of replicas, both of which still hold the old value, so B returns 0. The quorum condition w + r > n is satisfied in both cases, yet B's read, which started later in real time, returned an older result than A's earlier-completing read. That is exactly the violation linearizability forbids (a later operation observing an older state than an earlier one already revealed), so quorum overlap alone does not guarantee it.

## 3. Why multi-core CPU RAM is not linearizable

Each CPU core keeps its own memory cache and store buffer, since reading and writing cache is dramatically faster than going all the way to main memory. A write made by one core is placed in that core's cache and store buffer first, and is only asynchronously flushed out to main memory later. If a thread on a different core reads the same address shortly afterward, it may still see the old value, since the write hasn't propagated yet, unless the program explicitly uses a memory barrier to force that propagation. This has nothing to do with fault tolerance, no core is expected to keep working independently if disconnected from the rest of the machine, the trade-off exists purely because caching is faster than guaranteeing instant cross-core visibility, the same reasoning the chapter applies to many distributed databases that skip linearizability for performance reasons having nothing to do with surviving faults.

## 4. What's misleading about "pick two of consistency, availability, partition tolerance"

This framing implies partition tolerance is an optional design choice you weigh against the other two, as if a team could simply decide not to have it. In reality, network partitions are a kind of fault: they happen or they don't, based on real network conditions outside any team's control, not based on a design decision. The only genuine choice a team actually has is what to do once a partition occurs, keep serving requests and accept nonlinearizable results (AP), or refuse requests on the disconnected side until the partition heals (CP). The chapter's own suggested correction, "consistent or available, when partitioned," makes this explicit: outside of a partition, a well-built system can usually provide both consistency and availability at once, the trade-off only activates during the partition window itself, it is not a permanent three-way choice made once up front.

## 5. Why Lamport timestamps can't implement a fault-tolerant lock

Using the lowest Lamport timestamp to decide who wins a lock sounds workable in principle, but it requires each node to be certain its own timestamp really is the lowest one generated for that request. The only way to be certain of that is to hear from every other node that might have generated a competing timestamp, since a node you haven't heard from yet could still turn out to have proposed a lower value. If even one node is slow, paused, or unreachable, due to exactly the network and process-pause problems described in Chapter 9, the requesting node can never be fully sure it has truly won, and the whole system stalls waiting for a response that may never come. This is precisely the kind of fault intolerance this chapter is trying to eliminate, Lamport clocks solve ordering cleanly, but they do not solve the separate problem of making a decision despite some nodes being unreachable, which is what consensus exists to do instead.

## 6. Why fetch-and-add has a consensus number of 2, but CAS has infinity

With exactly two nodes racing to perform fetch-and-add on a shared counter starting at 0, one node will read 0 and the other will read 1 (since the operation is atomic), and critically, the node that reads 1 can safely conclude the other node won, without needing any further communication, since there is only one other possible participant it could have been. With three or more nodes, this reasoning breaks: a node that reads some value greater than 0 knows it didn't win, but it has no way of knowing which of the several other nodes actually did, since several of them read non-zero values too. The winning node (the one that read 0) would have to explicitly notify everyone else, and if that winning node crashes before sending the notification, the rest are left permanently unable to determine the outcome. CAS and shared logs avoid this problem entirely, since every node directly reads back the single decided value from the shared state itself (the register's current value, or the log's first entry), regardless of how many nodes are competing, so they scale to any number of proposers without this notification bottleneck.
