---
title: "Part II Conclusion - Quiz"
tags: [book-notes, practice, quiz]
---

# Part II Conclusion — Quiz

No answers here — see [[Part II Conclusion - Quiz - Answers]].

## Medium

1. According to the conclusion, what primarily determines a database's local request-processing performance versus its cluster scalability?
   - A) Both are determined by the same subsystem
   - B) The storage engine primarily determines local performance; cluster communication/coordination primarily determines scalability
   - C) Network bandwidth alone determines both
   - D) Scalability is determined entirely by hardware cost

2. Name the six distributed-algorithm classes the conclusion recaps from Part II.
   - A) Indexing, caching, compression, replication, sharding, backup
   - B) Failure detection, leader election, dissemination, anti-entropy, distributed transactions, consensus
   - C) Encryption, authentication, authorization, auditing, logging, monitoring
   - D) B-Trees, LSM Trees, hashing, partitioning, quorums, snapshots

## Hard

3. Why does the conclusion argue that a fast storage engine paired with a slow atomic commit protocol still yields poor overall results?
   - A) Because atomic commit protocols are never actually slow
   - B) Because local performance and cluster scalability/coordination are independent bottlenecks; improving one does not relieve the other, so the system's overall usefulness is capped by whichever constraint binds first
   - C) Because storage engines and commit protocols are actually the same subsystem
   - D) Because atomic commit protocols replace the need for a storage engine

## Very Hard

4. Why does the conclusion's Further Reading list include an "operating databases" category (SRE, Database Reliability Engineering, Observability) distinct from its "database systems" and "distributed systems" categories?
   - A) Because operating databases requires no theoretical knowledge
   - B) Because understanding the theoretical mechanisms (this book's scope) is necessary but not sufficient — reliably running these systems in production is a distinct, additional discipline the book points toward without itself covering
   - C) Because SRE and database theory are identical fields
   - D) Because the operating category replaces the need for the other two
