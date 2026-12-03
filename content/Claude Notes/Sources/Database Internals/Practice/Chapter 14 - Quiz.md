---
title: "Chapter 14 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 14 — Quiz

No answers here — see [[Chapter 14 - Quiz - Answers]].

## Medium

1. What are the three required properties of a consensus algorithm?
   - A) Speed, accuracy, and cost
   - B) Agreement, validity, and termination
   - C) Safety, liveness, and partition tolerance
   - D) Consistency, availability, and partition tolerance

2. Why is validity essential to a meaningful consensus definition?
   - A) Without it, the algorithm would be too slow
   - B) Without it, processes could trivially "agree" on a fixed default value regardless of what was actually proposed, satisfying agreement vacuously but uselessly
   - C) Validity guarantees Byzantine fault tolerance
   - D) Validity is only relevant for atomic broadcast, not consensus

3. What are the three roles in Paxos?
   - A) Leader, follower, candidate
   - B) Proposer, acceptor, learner
   - C) Primary, backup, client
   - D) Coordinator, cohort, replica

4. What is the key safety rule a Paxos proposer must follow during the replication phase?
   - A) It must always use its own originally proposed value
   - B) It must adopt the value of the highest-numbered already-accepted proposal reported by any acceptor, rather than its own value
   - C) It must randomly pick between its own value and any reported value
   - D) It must wait for all acceptors to respond, not just a quorum

5. What does Multi-Paxos add to classic (single-decree) Paxos?
   - A) Byzantine fault tolerance
   - B) A distinguished leader that can skip the propose phase for subsequent values after being established once
   - C) A requirement for all acceptors to respond
   - D) Support for reading without any quorum at all

## Hard

6. Why are leases in Multi-Paxos described as a performance optimization rather than a safety guarantee?
   - A) Leases are never used in real implementations
   - B) Their correctness depends on bounded clock drift between participants; if clocks drift enough, linearizability can actually break despite the lease mechanism
   - C) Leases eliminate the need for quorums entirely
   - D) Leases only matter for Byzantine fault tolerance

7. What specific risk does Fast Paxos's "fast round" introduce that classic Paxos rounds don't have?
   - A) A larger total number of acceptors is always required
   - B) Collisions — different acceptors may independently accept conflicting values from different concurrent proposers, requiring a recovery round
   - C) Fast rounds cannot tolerate any node failures
   - D) Fast rounds require Byzantine fault tolerance

8. What does Flexible Paxos relax compared to classic Paxos's quorum requirements?
   - A) It eliminates quorums entirely
   - B) It only requires the propose-phase quorum (Q1) and accept-phase quorum (Q2) to overlap (Q1+Q2>N), rather than both independently being majorities
   - C) It requires every node to be part of every quorum
   - D) It removes the need for a leader entirely

9. In Raft, what determines whether a candidate's vote request is granted?
   - A) Whichever candidate asks first always wins
   - B) The voter denies its vote if its own log is more up-to-date (higher term, or same term with a longer log) than the candidate's
   - C) Votes are granted randomly
   - D) Only the previous leader can grant votes

10. What is the minimum number of nodes PBFT requires to tolerate f Byzantine failures, and why is it larger than crash-fault tolerance's requirement?
    - A) 2f+1, the same as crash-fault tolerance
    - B) 3f+1, since the system must tolerate up to f actively malicious nodes plus up to f more merely unresponsive honest nodes, while still having enough correct nodes to outvote the faulty ones
    - C) f+1, since Byzantine faults are easier to tolerate than crashes
    - D) There is no fixed minimum

## Very Hard

11. A Raft log entry with term 3 and index 7 exists identically on two different followers. What does this fact alone provably guarantee about the rest of each follower's log?
    - A) Nothing; logs could differ arbitrarily elsewhere
    - B) All entries preceding index 7 on both followers are also guaranteed to be identical, by Raft's log matching property
    - C) The followers must have different leaders
    - D) The entry is guaranteed to be uncommitted

12. Why does the chapter describe EPaxos as attempting to combine benefits of both classic Paxos and Multi-Paxos, rather than simply replacing one with the other?
    - A) EPaxos is identical to Multi-Paxos in every respect
    - B) Classic Paxos offers high availability via per-round leader establishment but higher message complexity, while Multi-Paxos offers high throughput via a fixed leader at the cost of a potential bottleneck; EPaxos's dependency-based ordering avoids a fixed leader bottleneck while still achieving low-overhead fast-path commits for most commands
    - C) EPaxos eliminates the need for quorums entirely
    - D) EPaxos only works for single-node deployments

13. What is the structural reason PBFT's view-change mechanism is necessary, and what triggers it?
    - A) View changes occur on a fixed schedule regardless of failures
    - B) A view change occurs when enough replicas (2f matching view-change votes) suspect the current primary has failed, allowing a new primary to be established without permanently stalling the system
    - C) View changes are only used for read-only operations
    - D) View changes eliminate the need for checkpointing

14. Why does the chapter frame the "generalized solution to consensus" (write-once registers, quorum states Any/Maybe v/None/Decided v) as a different lens on Paxos rather than a fundamentally new algorithm?
    - A) Because it uses an entirely different quorum size requirement
    - B) Because it reconstructs the same safety guarantees as classic Paxos (e.g., a client adopting a "Maybe v" decision mirrors a Paxos proposer adopting an already-accepted value) using immutable state and message passing instead of role-based interactions
    - C) Because it eliminates the need for any quorums
    - D) Because it only applies to Byzantine fault-tolerant systems

15. Comparing the message complexity of crash-fault-tolerant consensus (Paxos/Raft) to Byzantine fault-tolerant consensus (PBFT), what is the core reason for the difference?
    - A) Byzantine algorithms are always slower due to network latency alone
    - B) Crash-tolerant algorithms can trust that any response received is honest and only need quorum-sized coordination; Byzantine-tolerant algorithms cannot trust any single node's report and must cross-validate messages among nodes directly, driving up message complexity toward O(N²) per step
    - C) Crash-tolerant algorithms use more total nodes than Byzantine-tolerant ones
    - D) There is no meaningful difference in message complexity between the two
