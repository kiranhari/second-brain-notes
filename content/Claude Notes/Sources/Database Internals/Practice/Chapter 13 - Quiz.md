---
title: "Chapter 13 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 13 — Quiz

No answers here — see [[Chapter 13 - Quiz - Answers]].

## Medium

1. What is the key difference between what atomic commitment and consensus each agree on?
   - A) They are identical problems
   - B) Atomic commitment agrees on whether to accept one externally-proposed value (yes/no); consensus agrees on what the value itself should be, among possibly many candidates
   - C) Consensus only works with two participants
   - D) Atomic commitment tolerates Byzantine failures, consensus does not

2. What are the two phases of 2PC?
   - A) Read and write
   - B) Prepare (collect votes) and commit/abort (finalize based on unanimity)
   - C) Propose and elect
   - D) Lock and unlock

3. Why is 2PC called a "blocking" protocol?
   - A) It blocks all reads during normal operation
   - B) A coordinator that fails permanently after collecting votes but before broadcasting any decision leaves cohorts stuck indefinitely
   - C) It requires a global lock on the entire database
   - D) It blocks writes from any client other than the coordinator

4. What extra phase does 3PC add compared to 2PC, and what does it enable?
   - A) A rollback phase; it enables faster aborts
   - B) A prepare phase broadcasting the vote outcome; it lets cohorts safely default to commit or abort on timeout without waiting indefinitely for the coordinator
   - C) A validation phase; it enables Byzantine fault tolerance
   - D) A replication phase; it enables snapshot isolation

5. What is Calvin's core strategy for avoiding execution-time coordination?
   - A) Using a single global lock
   - B) Pre-agreeing on a deterministic global transaction order before execution, so replicas given the same inputs in the same order produce equivalent results independently
   - C) Allowing Byzantine participants to vote
   - D) Eliminating the need for replication

## Hard

6. Why does 3PC's split-brain vulnerability specifically arise under network partitions rather than ordinary node crashes?
   - A) Node crashes never occur in distributed systems
   - B) A partition can let some cohorts (still connected to the coordinator) correctly reach prepared and commit, while cohorts cut off never reach prepared and correctly abort — both following the protocol but reaching contradictory outcomes
   - C) 3PC does not use timeouts at all
   - D) Partitions always cause every cohort to abort

7. What does Spanner's TrueTime API provide beyond an ordinary timestamp?
   - A) A cryptographic signature
   - B) An explicit uncertainty bound around the returned timestamp, allowing the system to wait out that bound (commit-wait) before exposing a commit's results
   - C) A globally unique transaction ID
   - D) A guarantee of zero clock drift

8. Why does Spanner run 2PC over Paxos groups instead of individual nodes?
   - A) To reduce the number of replicas needed
   - B) So a single node's failure within a group doesn't block the whole transaction, since the group's Paxos-elected leader can represent it even if some group members are down
   - C) To eliminate the need for TrueTime
   - D) To allow Byzantine fault tolerance

9. What does Percolator use to store locks, write metadata, and data records?
   - A) A separate dedicated lock server
   - B) Extra columns within the same Bigtable rows, using Bigtable's conditional-mutation API for atomic read-modify-write
   - C) A client-side in-memory cache only
   - D) A blockchain-based ledger

10. What specific anomaly does coordination avoidance's Invariant Confluence (I-Confluence) property guarantee is impossible?
    - A) Any read anomaly whatsoever
    - B) That merging two independently-diverged, individually valid database states could ever produce an invalid merged state
    - C) Network partitions
    - D) Byzantine failures

## Very Hard

11. A RAMP transaction's two-phase write process (prepare, then commit/abort) sounds similar to 2PC. What is the key structural difference that lets RAMP avoid 2PC's blocking behavior?
    - A) RAMP does not actually use two phases
    - B) RAMP's prepare phase places writes without requiring unanimous cross-partition agreement to proceed, and uses MVCC plus in-flight metadata so readers can detect and fetch newer versions rather than blocking on locks — avoiding the single-coordinator dependency that causes 2PC's blocking failure mode
    - C) RAMP eliminates the need for a commit phase entirely
    - D) RAMP requires a synchronous network, unlike 2PC

12. Why does the book argue that Calvin's restriction (read/write sets must be declared upfront, not discovered during execution) is a direct consequence of its deterministic-ordering strategy, not an arbitrary limitation?
    - A) It is arbitrary and unrelated to determinism
    - B) The sequencer must know a transaction's participants before establishing global order, and every replica must be able to independently determine its role without mid-execution communication — both requirements break if the write set can only be known after an in-transaction read
    - C) Calvin does not use a sequencer at all
    - D) This restriction exists only for performance reasons, unrelated to correctness

13. Comparing Spanner's and Calvin's approaches to cross-partition transaction cost, what specific tradeoff does the book identify?
    - A) They have identical costs in all cases
    - B) Spanner's extra 2PC round makes multipartition transactions more expensive than Calvin's, in exchange for not requiring Calvin's upfront-declared-read/write-set restriction
    - C) Calvin is always slower because it requires TrueTime
    - D) Spanner eliminates the need for any coordination, unlike Calvin

14. Why does snapshot isolation prevent read skew but not write skew, given that both involve consistency violations across multiple values?
    - A) Snapshot isolation prevents all anomalies equally
    - B) Snapshot isolation only checks for write-write conflicts on the same cell (first-committer-wins); read skew involves observing an inconsistent cross-time view that a fixed snapshot prevents by construction, while write skew involves two transactions writing to disjoint cells, which no same-cell conflict check can catch
    - C) Write skew is actually prevented by first-committer-wins
    - D) Read skew and write skew are the same anomaly under a different name

15. A system uses consistent hashing for partitioning instead of naive modulo hashing. When a node is added to an N-node cluster, what is the expected proportion of keys that need to be relocated under each scheme?
    - A) Both schemes relocate roughly the same proportion of keys
    - B) Naive modulo hashing relocates most keys, since nearly every key's hash(v) mod N changes when N changes; consistent hashing relocates only about K/n keys on average, affecting just the new node's immediate ring neighbors
    - C) Consistent hashing relocates more keys than modulo hashing
    - D) Neither scheme requires any relocation when nodes are added
