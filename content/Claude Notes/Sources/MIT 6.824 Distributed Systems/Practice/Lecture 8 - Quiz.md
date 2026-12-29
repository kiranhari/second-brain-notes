---
title: "Lecture 8 — Quiz"
tags: [book-notes, practice, mit-6824, lecture8]
---

# Lecture 8 — Quiz

Multiple choice, no answers in this file — see [[Lecture 8 - Quiz - Answers]] for the answer key and explanations. Based on [[Lecture 8 - Zookeeper]].

## Medium

**M1.** What is the core defining rule of a linearizable history?
A. Every read must return the most recently *written* value, regardless of timing.
B. There exists a total order of operations that respects real time and in which each read sees the most recently preceding write.
C. All replicas must have identical logs at all times.
D. Clients must never retransmit a request more than once.

**M2.** In the lecture's naive "every request goes through the leader" design, what happens to throughput as you add more replica servers?
A. It increases linearly with the number of servers.
B. It stays constant regardless of server count.
C. It decreases, because the leader has more replicas to send every request to.
D. It increases only for read requests, never for writes.

**M3.** What are ZooKeeper's two stated consistency guarantees (Section 2.3 of the paper, per the lecture)?
A. All operations are linearizable; replicas never diverge.
B. Writes are linearizable; each client's own operations execute in the order that client issued them (FIFO client order).
C. Reads are always fresh; writes may be reordered for efficiency.
D. All operations are eventually consistent; no ordering is guaranteed.

**M4.** What does a znode's zxid represent?
A. The number of clients currently watching that znode.
B. A monotonically increasing identifier for a log entry/transaction.
C. The replica ID that currently owns the znode.
D. A hash of the znode's current data value.

**M5.** What does the `sync()` operation do?
A. It blocks all writes until every replica is caught up.
B. It is injected into the system like a write, giving a client a way to force a subsequent read to observe fresh data.
C. It merges two diverged replica logs back into one.
D. It atomically updates multiple znodes in one step.

## Hard

**H1.** A client sends a read to replica R1 and gets zxid 40. It then sends a read to replica R2. What is R2 obligated to do if its own log has only advanced to zxid 35?
A. Immediately return its current (zxid 35) state; ZooKeeper does not track this across replicas.
B. Reject the request permanently; the client must go back to R1 forever.
C. Delay (or otherwise avoid answering with less than) zxid 40's state until it catches up, or decline until it does.
D. Silently forward the request to R1 on the client's behalf.

**H2.** In the `ready`-file configuration example, what specifically goes wrong WITHOUT a watch, in the dangerous scenario described in the note?
A. The worker never finds out that `ready` exists in the first place.
B. The master's writes are rejected because two clients tried to write at once.
C. The worker can read file 1 from an old configuration and file 2 from a newer one, producing a damaged, inconsistent mix, because nothing alerts it that an update started mid-read.
D. The replica crashes and loses all configuration data permanently.

**H3.** Why does the lecture say that sending commutative, unrelated requests (e.g., a `put` on X and an unrelated `put` on Y) to different servers does NOT meaningfully help performance in the basic leader-based design discussed?
A. Because ZooKeeper does not support commutative operations at all.
B. Because every request, regardless of what key it touches, must still pass through the single leader bottleneck, which still has to forward it to every replica.
C. Because commutative operations are always slower than non-commutative ones.
D. Because Zab specifically forbids concurrent writes to different keys.

**H4.** What is the key difference between how ZooKeeper's FIFO client order applies to writes versus how it applies to reads?
A. There is no difference; both are handled identically by the leader.
B. Writes are ordered by arrival time at any replica; reads are ordered by the client's IP address.
C. Writes go through the leader and are committed to the log in the client-specified order; reads go to arbitrary replicas and are only guaranteed to move monotonically forward in log position for that same client, not ordered relative to other clients.
D. Reads are linearizable but writes are not.

**H5.** Why can't a replica that successfully appended a log entry necessarily treat that entry as safe to use for answering reads?
A. Appended entries are always safe immediately; this is not a real constraint.
B. The replica might have the entry in its log but not yet know it has been committed (i.e., reached a majority), similar to the Raft commit-index-propagation mechanism from Lectures 6–7.
C. ZooKeeper does not use logs at all, so this scenario cannot occur.
D. Only the leader is ever allowed to answer reads, so this is moot.

## Very Hard

**V1.** Consider a history where client A writes X=1 then X=2 (sequentially, not concurrently — each completes before the next starts), and client B, after both of A's writes have completed, reads X and gets 1. Is this history linearizable?
A. Yes — since the writes are from the same client, any value either wrote is acceptable for any later read.
B. No — the real-time rule forces write(1) then write(2) in the order, and the value rule requires B's read (occurring after both) to see the most recently preceding write's value, which is 2, not 1.
C. Yes, but only if B is also the client who issued the writes.
D. It cannot be determined without knowing the network topology.

**V2.** A client performs a read that is retransmitted once due to a dropped reply (first send at t0, retransmit at t1, final response received at t2). Another client's write to the same key completes at t1.5 (strictly between the original send and the retransmit). Per the lecture's reasoning about client retransmissions, is it legal for the final response (received at t2) to reflect the PRE-write value?
A. No — any value visible to the client after t1.5 must reflect the write.
B. Yes — because linearizability for a retransmitted request is defined over its full real-time extent, from the very first transmission (t0) to the final received response (t2), and the write at t1.5 falls within that overlapping interval, so either the pre- or post-write value is legal.
C. No — retransmissions are never allowed to observe a value older than the one present at the time of the retransmit.
D. Only if the client explicitly requests a stale read.

**V3.** Two workers W1 and W2 are both reading a ZooKeeper-managed configuration using the `exists(ready, watch=true)` pattern described in the note. W1 registers its watch at zxid 100; W2 registers its watch at zxid 108 (W2 started slightly later). The master deletes `ready` again at zxid 112 to begin a new update. What does the watch-ordering guarantee promise about the relative delivery of notifications and subsequent reads to EACH worker individually (not comparing W1 to W2)?
A. Both workers are guaranteed to receive their notification at exactly the same wall-clock time.
B. Each worker individually is guaranteed to receive its own notification before it receives the result of any of its own subsequent reads that reflect a log position at or after zxid 112 — but nothing is promised about W1's timing relative to W2's.
C. W1 is guaranteed to receive its notification before W2, because it registered its watch first.
D. Neither worker will receive a notification unless they are talking to the leader directly.

**V4.** Why does watching only the immediate predecessor (rather than the entire lock directory) in the sequential-ephemeral-znode lock recipe specifically prevent the "thundering herd" problem, and what would be the cost of watching the entire directory instead, as the number of waiters N grows?
A. There is no difference in cost; both approaches scale identically.
B. Watching the whole directory would mean every one of the N−1 waiters receives a notification on every single release, and nearly all of them would re-check and discover they still don't hold the lock — wasted work that scales with N per release, versus exactly one notification per release when watching only the immediate predecessor.
C. Watching the whole directory is actually faster because it requires fewer watch registrations overall.
D. The herd effect only applies to leader election, not to locks.

## Practice
- Note: [[Lecture 8 - Zookeeper]]
- Answers: [[Lecture 8 - Quiz - Answers]]
