---
title: "Lecture 23 - Exercises"
tags: [course-notes, cmu-db, exercises]
---

# Lecture 23 — Distributed Databases Pt. 1 — Exercises

1. Explain, in your own words, why a distributed database cannot make the same two assumptions about inter-node communication that a parallel database makes about inter-worker communication. Name both assumptions.

2. For each of the following systems, classify it as shared-everything, shared-nothing, or shared-disk, and justify your answer in one sentence: (a) a single Postgres instance with no replicas; (b) a classic on-prem shared-nothing NoSQL cluster where each node owns its own SSD; (c) Snowflake.

3. You are adding a 5th node to a 4-node shared-nothing cluster. Describe exactly what has to happen physically that would *not* have to happen if you were adding a 5th node to a 4-node shared-disk cluster.

4. A table has a `user_id` primary key and your application almost always queries it with `WHERE user_id = ?`. Would you choose hash partitioning or range partitioning on `user_id`? What specifically goes wrong if you later need to run `WHERE user_id BETWEEN 1000 AND 2000`?

5. Walk through what happens on a 3-node consistent-hashing ring (P1, P2, P3) when a 4th node (P4) is added between P2 and P3 on the ring. Which node's data gets disturbed, and which nodes' data is untouched?

6. In rendezvous hashing, explain in one sentence why adding a node can only ever move a key *to* the new node, never to a different, already-existing node.

7. Define K-safety and explain what a K-safety value of 2 means operationally when you have 3 total copies of a piece of data and 2 nodes go down simultaneously.

8. Compare synchronous and asynchronous replication propagation along two axes: (a) commit latency as perceived by the client, (b) what can go wrong if the primary crashes immediately after telling the client "committed."

9. What is the difference between "continuous" and "on-commit" propagation timing, and why does the lecture say most systems use continuous rather than on-commit?

10. Explain the difference between a centralized coordinator and a decentralized coordinator for distributed transaction commit. Does a decentralized architecture still ever involve a form of "leader"? If so, how does it differ from the centralized coordinator's role?

11. A colleague argues: "Federated database systems should always outperform a purpose-built distributed database, because they let you keep using whatever specialized engine is best for each kind of data." Identify the flaw in this argument using the lecture's own framing.

12. Why does Pavlo say Parquet is acceptable as a "lowest common denominator" file format for general-purpose distributed systems, even though it's not state-of-the-art columnar compression technology anymore?
