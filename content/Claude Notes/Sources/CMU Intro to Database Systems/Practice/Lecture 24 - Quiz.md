---
tags: [book-notes, course-notes, cmu-db, practice, quiz]
---

# Lecture 24 - Quiz

See [[Lecture 24 - Distributed Databases Part 2]] for the full note. Answers: [[Lecture 24 - Quiz - Answers]]

## Medium

**M1.** What does the lecture identify as the relationship between an "atomic commit protocol" and a "consensus protocol"?
A. They solve unrelated problems in distributed systems
B. A consensus protocol is a weaker, best-effort version of an atomic commit protocol
C. They are essentially the same thing, just named differently by the database vs. distributed-systems communities
D. An atomic commit protocol only applies to single-node systems

**M2.** Under two-phase commit, what happens the instant the coordinator receives an `ABORT` vote from one participant during Phase 1?
A. The coordinator waits for all remaining participants to vote before deciding anything
B. The coordinator immediately switches to Phase 2 and sends `ABORT` to everyone, without waiting for remaining votes
C. Only the participant that voted `ABORT` is rolled back; the rest proceed to commit
D. The transaction is automatically retried from the beginning

**M3.** Why does the lecture dismiss Byzantine fault tolerant (BFT) protocols for ordinary database systems?
A. BFT protocols are mathematically unproven
B. BFT protocols assume malicious/untrusted participants, which real production database clusters don't need to tolerate, and they are significantly slower
C. BFT protocols cannot provide atomicity at all
D. BFT protocols only work with a single coordinator node

**M4.** What is the core difference between Paxos and two-phase commit, according to the lecture?
A. Paxos requires a majority of participants to agree; 2PC requires unanimous agreement
B. Paxos has no coordinator-equivalent role at all
C. 2PC can tolerate node failures better than Paxos
D. Paxos only works for read-only transactions

**M5.** Under the CAP theorem, which guarantee do NoSQL systems historically favor over the other?
A. Consistency over availability
B. Availability over consistency
C. Partition tolerance over both consistency and availability simultaneously
D. None of the three — NoSQL systems ignore CAP entirely

## Hard

**H1.** In Multi-Paxos, what problem does adding a leader-election step specifically solve?
A. It removes the need for a majority quorum entirely
B. It prevents proposers from repeatedly invalidating ("clobbering") each other's in-flight proposals, which otherwise stalls throughput even though liveness is maintained
C. It eliminates the need for acceptors to vote at all
D. It converts Paxos into a Byzantine fault tolerant protocol

**H2.** A coordinator in 2PC crashes after Phase 1 completed with a unanimous `OK` vote, but before any Phase 2 messages were sent. What is the correct resolution?
A. The transaction must be aborted, since the coordinator never explicitly sent `COMMIT`
B. The transaction is considered committed, because every participant already agreed in Phase 1; a new coordinator or recovery process must ensure this outcome is eventually reflected everywhere
C. Each participant independently decides its own outcome, with no requirement to agree with the others
D. The transaction is left in an undefined state permanently, with no recovery possible

**H3.** Why does the lecture argue that integrity-constraint checking (e.g., a `NOT NULL` violation) can't simply rely on a majority vote the way plain commit/abort voting under Paxos can?
A. Integrity constraints are never checked in distributed systems
B. If verifying a constraint genuinely requires input from every relevant participant/replica, the protocol locally needs everyone to weigh in, not just a majority, unless constraints are checked in a reconnaissance pass before the real commit vote
C. Majority votes are always sufficient for integrity constraints; this is not actually a problem
D. Integrity constraints can only be checked by the coordinator, never by participants

**H4.** Why is PACELC described as a necessary extension to CAP rather than a replacement for it?
A. PACELC replaces "consistency" with "correctness" as a goal
B. CAP only concerns the partitioned case; PACELC adds that even without a partition, there's a real latency-vs-consistency trade-off, since waiting for full replica acknowledgement costs time
C. PACELC removes partition tolerance as a concern entirely
D. PACELC only applies to single-node databases

**H5.** In a shuffle join, why must the system repartition data from BOTH tables rather than just one?
A. Because neither table is partitioned on the join key and neither is small enough to broadcast, so both must be moved into alignment on the join key before a local join is possible
B. Because shuffle joins always broadcast one table by definition
C. Because repartitioning one table is sufficient; the other table's partitioning is irrelevant to correctness
D. Because shuffle joins never actually move data; they only reorder it locally

## Very Hard

**V1.** Why does the lecture argue 2PC's blocking problem is not an implementation flaw that could be patched, but a direct logical consequence of its design?
A. Because any protocol requiring unanimous agreement, under a model where "slow" and "dead" cannot be reliably distinguished, has no way to safely proceed without waiting indefinitely on the slowest/least-reachable required participant
B. Because 2PC was never formally specified, so "blocking" is just an informal observation, not a provable property
C. Because 2PC blocks only due to poor network hardware, which has since been fixed in modern datacenters
D. Because 2PC's blocking only occurs when malicious nodes are present

**V2.** A 5-node Paxos group uses a majority quorum of 3. Two nodes are currently down for unrelated reasons, and a third node now also becomes unreachable. What happens, and why does this NOT contradict the claim that "majority quorum removes 2PC's blocking problem"?
A. The group continues committing normally; majority quorum removes blocking under all failure counts
B. The group now blocks, because only 2 of 5 nodes remain reachable — majority consensus relocates the blocking threshold to "more than half unreachable," it does not eliminate the underlying unanimity-under-total-failure problem, it just requires a worse failure to trigger it
C. The group automatically reverts to 2PC semantics once quorum is lost
D. The remaining 2 nodes form their own valid quorum regardless of size

**V3.** Relating Raft to Multi-Paxos: what specific mechanism does Raft use for leader election that Multi-Paxos, as described in the lecture, does not emphasize in the same way?
A. Raft elects leaders purely at random, with no regard for node state
B. Raft favors the candidate with the most up-to-date (freshest) log, ensuring the elected leader is never behind a majority of the cluster's committed state
C. Raft requires every node to be leader simultaneously
D. Raft eliminates the concept of a leader entirely, unlike Multi-Paxos

**V4.** A query joins a 2TB fact table (partitioned by `customer_id`) against a 1.8TB dimension table (partitioned by `product_id`) on `product_id`. Why is this scenario a shuffle join rather than a broadcast join or a partitioned join, and what is the actual dominant cost once the join executes?
A. It's a broadcast join, because one of the two tables is always broadcast regardless of size
B. Neither table is partitioned on the join key in a way that aligns for this join, and neither is small enough to broadcast, so both must be repartitioned by `product_id` first; the dominant cost is the shuffle/repartitioning phase itself, not the local join algorithm that runs afterward
C. It's a partitioned join, because both tables happen to already be partitioned on some key
D. The dominant cost is always the broadcast of the smaller table, regardless of partitioning

**V5.** The lecture states a semi-join optimization can send a Bloom filter instead of a literal list of keys between nodes. Why does this remain correct even though Bloom filters can have false positives, but would NOT remain correct if Bloom filters could have false negatives?
A. False positives only risk sending a few extra, ultimately-unneeded rows across the wire (a performance cost, not a correctness one); false negatives would incorrectly filter out rows that should have matched, silently dropping valid join results
B. False positives and false negatives are equally dangerous to correctness in this context
C. Bloom filters cannot produce false positives, only false negatives, so this scenario is impossible
D. The semi-join optimization does not rely on filtering correctness at all
