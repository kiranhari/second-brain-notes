---
title: "Chapter 9 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 9
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 9 - Quiz - Answers

Answers to [[Chapter 9 - Quiz]].

## Medium

**M1. B.** Partial failure means some nodes or links break unpredictably while the rest of the system keeps functioning, the defining difference between a distributed system and a single computer.

**M2. B.** The sender only ever observes "no response yet." That single observation is equally consistent with a lost request, a lost response, a dead node, or a slow node, so the sender cannot distinguish between them.

**M3. A.** A time-of-day clock can be forcibly reset or adjusted and can jump forward or backward. A monotonic clock is guaranteed to always move forward, which is why it is the right tool for measuring elapsed time.

**M4. B.** A network partition (netsplit) is simply part of the network cut off from the rest due to a fault. The chapter is explicit that this has nothing to do with sharding, despite the similar naming.

**M5. B.** A fencing token is a monotonically increasing number issued with each lease. The storage service rejects any write carrying an older token than one it has already accepted, which blocks a stale client's write.

**M6. B.** Liveness properties are defined by an "eventually" condition. They do not need to hold at every moment, only eventually, given the stated caveats.

## Hard

**H1. B.** A short timeout cannot distinguish a dead node from one that is merely overloaded or experiencing a transient slowdown. A node under a load spike can respond slightly late without actually having failed, and a short timeout declares it dead anyway.

**H2. B.** Even a small clock skew between two nodes can cause the node that performed the causally later write to tag it with a numerically earlier timestamp than the earlier write received. Last-write-wins only compares timestamp numbers, so it keeps the wrong one.

**H3. A.** STONITH can shut down a node it believes is a zombie, but it cannot retract a write that the zombie already sent before being shut down, if that write is merely delayed in the network, it can still arrive and corrupt storage after the shutdown.

**H4. B.** TrueTime reports an earliest-possible and latest-possible timestamp, an explicit confidence interval, rather than pretending a single number is perfectly precise.

**H5. B.** A limping node can still answer simple health-check pings correctly while being too slow to do its real work, so monitoring that only checks "is it responding" sees a healthy node and misses the actual problem.

## Very Hard

**V1. A.** Synchronizing clocks itself requires sending messages over the same network whose delay is fundamentally unbounded. Clock accuracy is therefore capped by network round-trip time, the same limitation the clocks are trying to compensate for, so you cannot improve synchronization past that ceiling.

**V2. B.** The fencing token is embedded in the timestamp's most significant digits, so the new leaseholder's writes always sort higher than the old leaseholder's, even at only one replica. A later quorum read will prefer the higher timestamp, and anti-entropy or read repair will eventually propagate the correct value to every replica, overwriting the zombie's stray write.

**V3. B.** A safety violation is permanent, once it happens (for example, a duplicate value returned where uniqueness was promised), there is no way to undo it, so it must never be allowed to happen under any condition the system model permits. A liveness property only requires that the good outcome eventually occurs, so it tolerates temporary delay as long as the stated conditions (like a majority of nodes staying up) eventually hold.
