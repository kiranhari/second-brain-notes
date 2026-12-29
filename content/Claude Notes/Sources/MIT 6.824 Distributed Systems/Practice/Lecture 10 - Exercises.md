---
title: "Lecture 10 - Exercises"
tags: [practice, exercises, mit-6824, lecture10]
---

# Lecture 10 — Exercises

No answers here — see [[Lecture 10 - Exercises - Answers]].

1. **Trace the RDS ("Figure 2") write path.** A database server configured like Aurora's RDS predecessor executes a transaction that modifies 2 data pages. Walk through, step by step, every place data has to travel (which servers, which availability zones) before the database can tell the client "committed," and explain exactly why this ends up being network-bandwidth-bound.

2. **Explain why W=4 and R=3 (not some other pair) achieves Aurora's two stated fault-tolerance goals.** Using N=6, show algebraically why R+W>N holds, and explain in your own words why W=4 specifically survives one dead availability zone for writes, while R=3 specifically survives one dead AZ plus one more dead server for reads.

3. **Design a quorum read-free protocol.** Explain, step by step, how Aurora's database server avoids doing a quorum read for an ordinary (non-recovery) page read. What information does it track, and what would go wrong (in terms of extra round trips or complexity) if it instead did a classic quorum read on every page access?

4. **Trace crash recovery after a database-server crash.** A new Aurora database server instance starts up after the previous one crashed mid-transaction. Walk through, in order, what it needs to discover via quorum reads, how it determines the safe log cutoff point, and what it does with log entries past that cutoff versus log entries that belong to uncommitted transactions below that cutoff.

5. **Reason about Protection Group log-sharding.** A database has grown to 30 GB and now uses 3 Protection Groups. Explain how the database server decides which Protection Group(s) receive a given log record, and explain why this approach avoids needing a separate "log partitioning" mechanism.

6. **Design a parallel re-replication plan.** A single physical storage server holding segments for 60 different customers' Protection Groups crashes. Sketch, in plain English, how Aurora would re-replicate all 60 lost segments, and estimate (using the lecture's own order-of-magnitude numbers: ~10 Gbps links, ~1 TB total data) roughly how much faster this parallel approach is compared to copying all the data through a single source-destination pair.

7. **Explain the VDL/VCL atomicity problem for read-only replicas.** Describe a concrete scenario where a read-only replica, reading pages directly from a storage server, could observe a database structure (like a B-tree) in a corrupted or illegal intermediate state if the storage server did not provide any atomicity guarantee — and explain in your own words what guarantee the storage server must actually provide to prevent this.
