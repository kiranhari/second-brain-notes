---
title: "Chapter 10 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 10 — Quiz

No answers here — see [[Chapter 10 - Quiz - Answers]].

## Medium

1. What distinguishes leader election from distributed locking, per this chapter?
   - A) Locking never has a liveness requirement
   - B) A leader's identity must be known to all participants; a lock holder's identity doesn't need to be, as long as the lock is eventually released
   - C) Leader election never involves message passing
   - D) Locking requires a quorum, leader election does not

2. In the bully algorithm, which process becomes the new leader?
   - A) The process that detects the failure first
   - B) The highest-ranked live process
   - C) A randomly chosen process
   - D) The process with the most recent heartbeat

3. What is split brain?
   - A) A process that crashes and recovers repeatedly
   - B) Two or more leaders elected independently, unaware of each other's existence
   - C) A network with no partitions
   - D) A failure detector that never produces false positives

4. What does the invitation algorithm allow that the bully algorithm does not?
   - A) Zero-message elections
   - B) Multiple leaders by design, since each group has its own leader until groups merge
   - C) Leaderless operation
   - D) Guaranteed safety against split brain

5. What is the single mechanism the chapter identifies as necessary to prevent split brain?
   - A) A faster network
   - B) Obtaining a cluster-wide majority of votes (a quorum)
   - C) Using only odd-ranked processes
   - D) Disabling failure detection

## Hard

6. Why does the candidate/ordinary optimization reduce the number of messages compared to the plain bully algorithm?
   - A) It eliminates the need for any response messages
   - B) Only candidate-role processes need to be contacted during an election, rather than every higher-ranked process in the system
   - C) It removes the need for a tiebreaker
   - D) It requires fewer total processes in the system

7. What problem does the tiebreaker variable δ solve in the candidate/ordinary algorithm?
   - A) It determines which candidate becomes leader
   - B) It staggers when different ordinary processes initiate an election, reducing the chance of multiple simultaneous redundant elections
   - C) It replaces the need for ranks entirely
   - D) It is used only for failure detection, not election

8. In the invitation algorithm, why does the leader of the larger group typically remain leader after a merge?
   - A) Larger groups always have more stable leaders
   - B) It minimizes the number of processes that need to be notified of a leadership change — only the smaller group's members need updating
   - C) It is required by the algorithm's correctness proof
   - D) Smaller groups cannot have leaders

9. Why is the ring algorithm, like the bully algorithm, vulnerable to split brain?
   - A) It uses heartbeats instead of pings
   - B) A partitioned ring can split into separate arcs, each independently completing a full traversal and electing its own leader
   - C) It requires a centralized coordinator
   - D) It cannot detect any failures at all

10. What does next-in-line failover add to the plain bully algorithm?
    - A) A requirement for Byzantine fault tolerance
    - B) A pre-published ordered list of alternates, letting the detecting process skip the full election round by contacting the top alternate directly
    - C) A guarantee against split brain
    - D) A faster network protocol

## Very Hard

11. The book states that electing a leader is itself a consensus problem. What specific property of the leader-election problem supports this claim?
    - A) Leader election never requires agreement, only detection
    - B) Electing a leader requires all correct processes to agree on exactly one value (the leader's identity), which is precisely the definition of consensus — any protocol solving this can generalize to agreeing on other values
    - C) Leader election is only a consensus problem in synchronous systems
    - D) Consensus requires Byzantine fault tolerance, but leader election does not

12. Why does the book describe production consensus algorithms (Multi-Paxos, Raft) as tolerating temporary multiple leadership rather than preventing it outright?
    - A) Because preventing it entirely is impossible in any system
    - B) Because allowing brief multiple leadership and resolving the resulting conflict quickly (via a second quorum in Multi-Paxos, or term comparison in Raft) is a performance optimization — strict prevention would cost more coordination overhead than fast detection-and-resolution
    - C) Because these algorithms do not use quorums at all
    - D) Because multiple leadership has no effect on correctness

13. A system uses the bully algorithm with a strong preference toward a specific unstable high-ranked node. What specific failure mode does the chapter describe resulting from this, and what is the suggested fix?
    - A) Permanent split brain; fixed by disabling the bully algorithm entirely
    - B) A repeating reelection loop (the unstable node wins, crashes, wins again); fixed by incorporating actual host-quality metrics into the ranking rather than using a static rank alone
    - C) Total system deadlock; fixed by adding more nodes
    - D) Data loss; fixed by adding a write-ahead log

14. Why does the chapter emphasize that leader election must be paired with ongoing failure detection, even after a leader has been successfully elected?
    - A) Because elections never actually terminate
    - B) Because the leader's identity can change (via crash and re-election) without all processes immediately knowing, so processes need an ongoing way to verify their local belief about the current leader is still valid
    - C) Because failure detection replaces the need for election entirely
    - D) Because safety is guaranteed only during the initial election, never afterward

15. Comparing the bully, invitation, and ring algorithms' approaches to reducing message overhead, what is the common underlying strategy across their respective optimizations (next-in-line failover, candidate/ordinary split, larger-group-leader-persists)?
    - A) All three eliminate the need for any messages at all
    - B) Each narrows the set of processes that must be actively contacted or notified during an election/merge, exploiting known structure (a failover list, a candidate subset, relative group size) to avoid redundant communication
    - C) All three require a centralized coordinator to reduce messages
    - D) All three achieve this by increasing the number of required quorum votes
