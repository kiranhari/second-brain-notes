---
title: "Chapter 10 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 10
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 10 - Quiz

Multiple choice. No answers here, check [[Chapter 10 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 10 - Consistency and Consensus]].

## Medium

**M1.** Per the chapter, what does linearizability guarantee?
A. That every transaction reads from a consistent snapshot
B. That once a write completes, every subsequent read sees that value or something newer
C. That writes are always faster than reads
D. That a database can tolerate Byzantine faults

**M2.** What is a "register," as the term is used in this chapter?
A. A special type of CPU instruction
B. An abstract single object, such as one key or one row, that linearizability is defined over
C. A list of all nodes in a cluster
D. A log of every transaction a database has committed

**M3.** Per the chapter, what is the key difference between linearizability and serializability?
A. Linearizability is a recency guarantee on a single object; serializability is a multi-object transaction isolation guarantee with no recency requirement
B. They are different names for the exact same guarantee
C. Serializability only applies to NoSQL databases
D. Linearizability requires multiple objects; serializability requires only one

**M4.** What is a Lamport clock's timestamp made of?
A. A GPS-synchronized physical time value
B. A pair of (counter, node ID)
C. A random 128-bit number
D. The number of seconds since the database started

**M5.** Per the chapter, does satisfying the quorum condition w + r > n guarantee linearizability on a leaderless database?
A. Yes, always
B. No, as Figure 10-6 demonstrates with a concrete nonlinearizable execution despite a satisfied quorum
C. Yes, but only if w equals r
D. No, because leaderless databases never use quorums

**M6.** What is the termination property in the formal definition of consensus?
A. A safety property requiring that no two nodes decide differently
B. A liveness property requiring that every node that does not crash eventually decides a value
C. A requirement that all nodes must crash at the same time
D. A rule limiting consensus to exactly two nodes

## Hard

**H1.** Per the chapter, why is CAP theorem's "pick two" framing considered misleading?
A. Because availability and consistency are the same thing
B. Because partition tolerance is not a choice, partitions happen or they don't, so the real choice is only what to do during a partition, consistency or availability
C. Because CAP only applies to single-node databases
D. Because the theorem has since been formally disproven

**H2.** Per the chapter, what does the Attiya-Welch result prove about linearizable operations?
A. That they are impossible to implement in any system
B. That their response time is bounded below by the network's own delay uncertainty, so no faster linearizable algorithm can exist
C. That they only work with single-leader replication
D. That they require Byzantine fault tolerance

**H3.** Per the chapter's Figure 10-10 example, why can a nonlinearizable, logical-clock-based ID generator cause a private photo to be shown to an unauthorized viewer?
A. Because logical clocks always assign identical timestamps to every write
B. Because the photos database's local counter can lag behind the accounts database's counter, letting the photo's timestamp land before the privacy-setting change's timestamp even though the user performed them in the opposite order
C. Because photos are never assigned timestamps at all
D. Because MVCC snapshot isolation cannot be used with logical clocks

**H4.** Per the chapter, why can fetch-and-add solve consensus between exactly two nodes but not three or more?
A. Because fetch-and-add only works on even numbers
B. Because with two nodes, the one that reads the incremented value can safely infer the other node won without further communication, but with three or more, the winner must explicitly notify everyone else, and a crash before that notification leaves the rest unable to decide
C. Because three-node clusters cannot use atomic operations
D. Because fetch-and-add requires a leader election first

**H5.** Per the chapter, why does Raft's basic design have a documented pathological case under one consistently unreliable network link?
A. Because Raft cannot function with fewer than five nodes
B. Because leadership can bounce endlessly between nodes, or the leader can be repeatedly forced to resign, starving the system of real progress, which is why a pre-vote phase was later added
C. Because Raft does not use timeouts at all
D. Because Raft requires Byzantine fault tolerance to handle unreliable links

## Very Hard

**V1.** A coordination service is used both for distributed locks and for general service discovery. Per the chapter, why does the book suggest this is often a design mistake for the service-discovery half?
A. Because service discovery should use the same consensus guarantees as locking, with no trade-offs
B. Because service discovery mainly needs speed and availability, not linearizability, so a cache with TTL refresh is usually preferable to paying the cost of consensus for it
C. Because coordination services cannot store IP addresses
D. Because locks and service discovery cannot coexist in the same cluster

**V2.** Per the chapter, why does Lamport clocks' lowest-timestamp-wins approach fail to implement a fault-tolerant lock, even though the ordering itself is perfectly correct?
A. Because a node can never be certain its own timestamp is truly the lowest without hearing from every other node that might have proposed one, and an unreachable node stalls the whole decision
B. Because Lamport timestamps are not unique
C. Because Lamport clocks require synchronized physical clocks
D. Because locks require vector clocks, not Lamport clocks, by definition

**V3.** Per the chapter, why is a database that provides serializability but not strict serializability (such as CockroachDB, per its own documentation) still a reasonable design choice rather than a flaw?
A. Because strict serializability is strictly impossible to implement at all
B. Because achieving full strict serializability requires expensive extra cross-transaction coordination, and many applications' correctness needs are already met by serializability alone
C. Because serializability and strict serializability are identical guarantees with different names
D. Because CockroachDB does not support transactions
