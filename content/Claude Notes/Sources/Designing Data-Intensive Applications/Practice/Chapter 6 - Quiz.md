---
title: "Chapter 6 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 6
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 6 - Quiz

Multiple choice. No answers here, check [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 6 - Replication]].

## Medium

**M1.** Per the chapter, what is the role of a follower in single-leader replication?
A. It accepts writes directly from clients
B. It applies the leader's stream of changes and can serve read-only queries
C. It elects a new leader on every write
D. It merges conflicting writes from multiple leaders

**M2.** What does synchronous replication guarantee, per the chapter?
A. The follower is guaranteed to have an up-to-date copy before the write is confirmed
B. Writes are always processed in under one millisecond
C. The leader can never fail
D. Followers never need to catch up after an outage

**M3.** What is "eventual consistency," per the chapter?
A. A guarantee that all replicas are always identical
B. The property that replicas converge to the same state if writes stop and enough time passes
C. A guarantee specific to NoSQL databases only
D. A synonym for synchronous replication

**M4.** Per the chapter, what makes two writes "concurrent"?
A. They occurred at exactly the same wall-clock time
B. Neither write was aware of, or built upon, the other at the time it was made
C. They were both written by the same client
D. They were both successfully committed

**M5.** What is the core idea of leaderless replication?
A. One designated node accepts all writes and streams changes to followers
B. Any replica can directly accept writes, with no leader and no failover concept
C. Writes are queued and processed one at a time by a central coordinator
D. Replication only happens during scheduled maintenance windows

**M6.** Per the chapter, what does the quorum condition w + r > n guarantee?
A. Every write is synchronously confirmed by all n replicas
B. Every read is guaranteed to overlap with at least one replica that has the latest write
C. The system can tolerate an unlimited number of node failures
D. Writes and reads are always served by the same replica

## Hard

**H1.** A database promotes an asynchronously-replicated follower to leader after the old leader crashes. What risk does the chapter say this creates?
A. None, asynchronous replication guarantees no data loss
B. Writes that were confirmed to clients but not yet replicated to the new leader may be permanently lost
C. The new leader will automatically replay all lost writes from a backup
D. This risk only applies to synchronous replication, never asynchronous

**H2.** Per the chapter, why is "last write wins" misleading as a name?
A. Because it always loses data, even when there is no conflict
B. Because for genuinely concurrent writes, which one is "last" is essentially arbitrary, not a meaningful ordering
C. Because it only works with synchronous replication
D. Because it requires manual conflict resolution by the user

**H3.** A team deploys a multi-leader database across three regions to reduce write latency for global users. Per the chapter, what capability do they give up as a direct trade-off?
A. The ability to read from any replica
B. Strong cross-record invariants, such as guaranteeing a username is globally unique
C. The ability to tolerate a regional outage
D. The ability to use asynchronous replication at all

**H4.** Per the chapter, why can CRDTs merge concurrent text insertions without an explicit "transformation" step, unlike operational transformation (OT)?
A. CRDTs don't support text editing at all
B. CRDTs anchor insertions to unique, immutable character IDs rather than numeric positions, so concurrent inserts don't invalidate each other's reference points
C. CRDTs always discard one of the two concurrent insertions
D. CRDTs require a central server to sequence every edit

**H5.** A leaderless datastore experiences a large-scale network partition that disconnects a client from most replicas, making it impossible to form a normal quorum. What option does the chapter describe for this situation?
A. The database must refuse all writes until the partition heals, with no alternative
B. A sloppy quorum, accepting writes from any reachable node even if it isn't normally a replica for that key
C. The database automatically switches to single-leader mode
D. The client must wait for a human administrator to manually approve each write

## Very Hard

**V1.** A leaderless datastore has n=7, and the operator wants fault tolerance against up to 3 simultaneous node failures while still satisfying the quorum overlap condition. Per the chapter's reasoning, what is the minimum valid choice of w and r?
A. w=2, r=2
B. w=4, r=4
C. w=7, r=1
D. w=1, r=1

**V2.** Per the chapter, why does WAL shipping replication typically prevent running different software versions on the leader and followers, while logical (row-based) replication does not?
A. WAL shipping is always faster, so version mismatches are irrelevant
B. The WAL describes changes at a low, storage-engine-specific level tightly coupled to a particular software version, while a logical log describes row-level changes independent of internal storage format
C. Logical replication cannot be used for zero-downtime upgrades
D. WAL shipping and logical replication are functionally identical in this respect

**V3.** A team observes that their leaderless datastore's response times barely change when one replica becomes extremely slow (a gray failure), while their single-leader system's response times spike sharply when its leader becomes slow. Per the chapter's own reasoning, what is the precise structural reason for this difference?
A. Leaderless systems never query the slow replica at all
B. A leaderless system's normal-case code path already queries multiple replicas in parallel and uses the fastest responses, so a slow replica is handled the same way as normal operation, not as a special case requiring a decision
C. Single-leader systems are incapable of using multiple replicas under any circumstances
D. Leaderless systems automatically detect and shut down slow nodes within milliseconds

**V4.** Per the chapter, what is the precise reason version vectors (one version number per replica per key) are necessary in a multi-replica leaderless system, when a single version number per key (as in the single-replica shopping cart example) was sufficient there?
A. Version vectors are only needed for performance optimization, not correctness
B. With multiple replicas independently accepting writes, a single shared counter cannot by itself distinguish which replica's writes a given version reflects, so per-replica counters are needed to correctly detect concurrency across replicas
C. Single version numbers work identically well regardless of how many replicas exist
D. Version vectors replace the need for quorums entirely

**V5.** A geo-replicated multi-leader system uses an all-to-all replication topology specifically to improve fault tolerance over a circular topology. Per the chapter, what new problem does this introduce that the circular topology did not have in the same way?
A. All-to-all topologies cannot tolerate any node failures
B. Differing network link speeds can cause replication messages to arrive out of causal order at some nodes, requiring techniques like version vectors to detect and correct
C. All-to-all topologies require synchronous replication by definition
D. All-to-all topologies are incompatible with conflict resolution of any kind
