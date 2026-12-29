---
tags: [book-notes, course-notes, cmu-db, practice, quiz]
---

# Lecture 23 - Quiz

See [[Lecture 23 - Distributed Databases Part 1]] for the full note. Answers: [[Lecture 23 - Quiz - Answers]]

## Medium

**M1.** What is the key assumption a parallel database can make about inter-worker communication that a distributed database cannot?
A. That communication is encrypted
B. That communication is fast and reliable
C. That communication always uses TCP/IP
D. That communication never needs a catalog service

**M2.** In a shared-nothing architecture, how does one node access data that physically resides on a different node's local disk?
A. It reads the other node's disk directly via a shared bus
B. It sends a message over the network and waits for the owning node's CPU to process it and respond
C. It is not possible; shared-nothing systems cannot access remote data at all
D. It copies the owning node's entire disk to itself on startup

**M3.** What is the primary resting location of the database in a shared-disk architecture?
A. Local SSD on each individual node
B. In-memory only, with no persistence
C. A single logical shared storage device (e.g., a distributed object store) that every node can read/write
D. Whichever node most recently wrote the data

**M4.** Why is adding a new node generally easier in a shared-disk architecture than in a shared-nothing architecture?
A. Shared-disk requires no catalog updates at all
B. In shared-disk, adding a node is a logical reassignment with no physical data movement required
C. Shared-nothing automatically rebalances data with zero cost
D. Shared-disk nodes do not need local memory

**M5.** What problem does hash partitioning have that range partitioning does not, when a query specifies a range predicate on the partitioning key?
A. Hash partitioning requires more storage per partition
B. Hashing destroys the key's ordering, so a range of values scatters across many partitions instead of staying contiguous
C. Hash partitioning cannot be used with numeric keys
D. Range predicates are not supported in SQL at all

## Hard

**H1.** What specifically happens to existing data when a new node is added to a consistent-hashing ring?
A. All data on the ring is redistributed evenly across every node
B. Only the data that falls within the new node's position and its immediate clockwise neighbor's prior boundary is moved; all other nodes are untouched
C. No data moves; the new node starts empty and stays empty
D. The entire ring must be rehashed from scratch using a new modulus

**H2.** In rendezvous hashing, how is a key assigned to a node?
A. By hashing the key alone and taking the result modulo the number of nodes
B. By walking a circular keyspace clockwise from the key's hashed position
C. By computing a separate hash for each (key, node) pair and assigning the key to the node with the highest resulting score
D. By asking a centralized coordinator to pick randomly among available nodes

**H3.** Under synchronous (strong-consistency) replication, what must happen before the primary reports a transaction as committed to the client?
A. Nothing extra; synchronous replication has no effect on commit latency
B. The primary must receive durability acknowledgment from the required replica(s) before reporting commit
C. The client itself must poll each replica directly
D. The replicas must independently re-execute the entire transaction from scratch before any acknowledgment

**H4.** What is the key risk introduced specifically by asynchronous replication propagation?
A. Replicas become permanently read-only
B. A transaction reported as "committed" to the client could still be lost if the primary crashes before the change actually propagates
C. Asynchronous replication cannot support more than one replica
D. Asynchronous replication requires every replica to use a different consistency protocol

**H5.** What distinguishes a centralized coordinator architecture from a decentralized coordinator architecture for distributed transaction commit?
A. Centralized coordinators do not support multi-node transactions at all
B. A centralized coordinator maintains a complete, system-wide view of every running transaction and often holds all lock state; a decentralized architecture has no single node with that global view, even though it may still elect a per-transaction leader
C. Decentralized architectures never use leader election
D. Centralized coordinators are only used for read-only queries

## Very Hard

**VH1.** A system uses K-safety = 1 with 3 total copies of a given object. Two of the three nodes holding copies of that object go down simultaneously. What does the system do regarding new writes to that object?
A. It continues accepting writes normally, since one copy is still live and K-safety = 1 is satisfied
B. It stops accepting all writes system-wide, regardless of K-safety
C. It automatically promotes a new primary without any further checks
D. It silently drops any new writes without notifying the client

**VH2.** Why does the lecture argue that federated database systems "don't work very well" in practice, compared to a system built natively for distributed execution?
A. Federated systems cannot be built using middleware at all
B. Supporting many different heterogeneous backend engines forces the middleware down to a lowest-common-denominator query interface, often degenerating to pulling all data with something like `SELECT *` rather than pushing down predicates/joins
C. Federated systems require every backend to run the exact same database engine, defeating their purpose
D. Federated systems cannot use TCP/IP for communication

**VH3.** Spanner is described in the lecture as architecturally shared-nothing, yet its storage layer reads from and writes to Borg's shared file system underneath. What does this illustrate about the shared-nothing/shared-disk taxonomy?
A. The taxonomy is purely academic and no real system can be classified at all
B. Spanner is actually a shared-memory system in disguise
C. The categories can blur in practice — a system can look shared-nothing at the node-to-node communication level while its underlying storage layer behaves more like shared-disk
D. Shared-nothing systems are incapable of using any form of distributed file system

**VH4.** A table is fully replicated onto every node in a cluster rather than partitioned. Based on the lecture's ZIP-code-table example, under what condition does this make sense as a design choice?
A. Only when the table is updated continuously and must always be perfectly fresh on every node
B. Only when the table is the largest table in the database
C. When the table is small and rarely updated, so the cost of keeping every local copy in sync is low relative to the benefit of avoiding network hops for local joins
D. Only when the cluster has fewer than two nodes
