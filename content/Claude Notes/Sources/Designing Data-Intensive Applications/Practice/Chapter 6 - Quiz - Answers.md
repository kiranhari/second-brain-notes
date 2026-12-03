---
title: "Chapter 6 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 6
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 6 - Quiz - Answers

Answer key and explanations for [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - Quiz]].

## Medium

**M1. Correct: B.** A follower applies the leader's replication stream and is read-only from the client's point of view. (A) describes the leader. (C) and (D) are invented functions never attributed to followers.

**M2. Correct: A.** Synchronous replication guarantees the follower has confirmed receipt before the write is reported successful. (B), (C), and (D) are invented, unsupported claims the chapter never makes.

**M3. Correct: B.** Eventual consistency means replicas converge to the same state once writes stop and enough time passes, "eventually" is deliberately vague about the bound. (A) overstates it into a constant guarantee. (C) is false, the chapter notes asynchronous relational followers exhibit the same property. (D) is backwards, eventual consistency is specifically a property of asynchronous replication.

**M4. Correct: B.** Concurrency is defined precisely by lack of awareness/dependency between writes, not wall-clock timing. (A) is the misconception the chapter explicitly corrects. (C) and (D) are unrelated, invented conditions.

**M5. Correct: B.** Leaderless replication means any replica can directly accept writes, with no leader concept and therefore no failover. (A) describes single-leader. (C) and (D) are invented, unrelated mechanisms.

**M6. Correct: B.** The quorum condition guarantees overlap between a read's queried set and a write's confirming set, so at least one queried replica has seen the latest write. (A) misdescribes it as requiring all n replicas. (C) and (D) are invented, unsupported overstatements.

## Hard

**H1. Correct: B.** With asynchronous replication, writes confirmed to the client may not yet have reached the follower that gets promoted, and those writes are typically discarded, a real durability loss despite having been "confirmed." (A) contradicts this directly. (C) is an invented, false claim, the chapter states such writes are simply lost, not automatically replayed. (D) is false, the chapter explicitly discusses this risk for asynchronous replication specifically.

**H2. Correct: B.** For genuinely concurrent writes, "which is most recent" has no principled answer, since neither write knew about the other, making the timestamp ordering of concurrent writes essentially random, not a meaningful "last" in any causal sense. (A) overstates it, LWW only loses data specifically among concurrent writes, not universally. (C) and (D) are invented, unrelated claims.

**H3. Correct: B.** The chapter states this directly as the biggest downside of multi-leader systems: you cannot guarantee invariants like global uniqueness or a non-negative balance, since independently-valid writes on different leaders can jointly violate such a constraint. (A) is false, reads from any replica remain possible. (C) is backwards, multi-leader specifically improves regional-outage tolerance. (D) is an invented, false claim, multi-leader is built around asynchronous replication.

**H4. Correct: B.** CRDTs anchor each character to a unique, immutable ID and insert "after ID X," so a concurrent insertion elsewhere never invalidates another insertion's reference point, unlike numeric indexes which must be transformed when concurrent operations shift them. (A) is false, the chapter's own example is text editing. (C) is false, both concurrent insertions are kept in the merged result. (D) is false, that describes neither CRDTs nor is it a stated requirement.

**H5. Correct: B.** The chapter names this directly: a sloppy quorum (Dynamo/Riak's term) or consistency level ANY (Cassandra/ScyllaDB) accepts writes from any reachable node during such a partition, trading a guarantee of later readability for continued availability. (A) overstates the situation, the chapter presents sloppy quorums as a real alternative. (C) and (D) are invented, unsupported claims.

## Very Hard

**V1. Correct: B.** With n=7, tolerating 3 simultaneous failures while satisfying w+r>7 requires each of w and r to independently be achievable with only 4 of the 7 nodes available (since 3 could be down), so w=4 and r=4 (summing to 8, greater than 7) is the minimum valid choice meeting both the fault-tolerance target and the overlap condition. (A) sums to 4, failing the overlap condition entirely. (C) satisfies overlap (8 > 7) but r=1 cannot tolerate 3 failures affecting read availability as robustly as the fault-tolerance goal implies alongside a matching w. (D) fails the overlap condition outright (2 is not greater than 7).

**V2. Correct: B.** The chapter states this precisely: WAL shipping replicates low-level, storage-engine-specific byte/block changes, tightly coupling it to one software version's internal format, while logical (row-based) replication describes changes at the row level, independent of internal storage format, allowing version differences between leader and followers. (A) is an invented, irrelevant performance claim. (C) is backwards, logical replication is exactly what the chapter says enables zero-downtime upgrades. (D) contradicts the chapter's explicit distinction between the two.

**V3. Correct: B.** This is the chapter's own stated mechanism: a leaderless system's ordinary operation already queries multiple replicas in parallel and uses the fastest responses, so a slow (gray-failure) replica is handled by the same code path as normal operation, with no special "is this bad enough to fail over" decision required, unlike a single-leader system where a slow leader directly and immediately degrades every request routed to it. (A) is false, the slow replica is still queried, just not waited on exclusively. (C) is an invented overstatement. (D) is an invented, unsupported claim about automatic shutdown.

**V4. Correct: B.** A single shared version counter cannot distinguish which replica produced a given write once multiple replicas independently accept writes concurrently, a per-replica counter (collectively a version vector) is needed so the system can tell, for each replica's perspective, which writes it has already seen versus which are genuinely new and potentially concurrent with its own. (A) understates it, this is a correctness requirement, not merely a performance one. (C) contradicts the chapter's explicit point about needing version vectors specifically because of multiple replicas. (D) is false, version vectors and quorums solve different, complementary problems.

**V5. Correct: B.** The chapter states this directly (Figure 6-8): faster and slower network links in an all-to-all topology can cause one node to receive a later write before an earlier, causally-related one, an ordering problem circular/star topologies are less prone to in the same way because writes typically propagate along one path from the original node, version vectors are the chapter's named technique for detecting and correcting this. (A) is false, the chapter attributes all-to-all specifically with *better* fault tolerance, not worse. (C) is an invented, unsupported claim. (D) is false and contradicts the whole surrounding discussion of conflict resolution.
