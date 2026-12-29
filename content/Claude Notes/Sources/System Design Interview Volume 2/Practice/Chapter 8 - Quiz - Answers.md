---
title: "Chapter 8 - Quiz - Answers"
chapter: 8
tags: [practice, quiz, answers, sources/system-design-interview-vol2, chapter/8]
---

Quiz: [[Chapter 8 - Quiz]].

## Medium
- **M1: B.** Metadata and attachment storage reach the petabyte scale per year by the chapter's own back-of-the-envelope estimate.
- **M2: B.** Cassandra's blob type has a practical size limit far below its theoretical 2GB max, and large blobs break row-cache memory efficiency.
- **M3: B.** It sorts emails chronologically within a partition, enabling an efficiently-ordered inbox view.
- **M4: B.** IMAP leaves emails on the server (supporting multi-device access); POP downloads and deletes them from the server (single-device access only).

## Hard
- **H1: B.** NoSQL databases generally can't efficiently filter on a column that isn't a partition or clustering key, so `is_read` requires a dedicated denormalized table to be queryable at scale.
- **H2: B.** None of send/receive/delete needs to wait for the search index to update before returning to the client, so reindexing can safely happen asynchronously, decoupled via Kafka.
- **H3: B.** Correctness matters more than availability for a mailbox; a single primary avoids conflicting/split-brain writes during a partition, at the cost of that mailbox being unavailable during failover.

## Very Hard
- **VH1: B.** Email index-building is write-heavy (every send/receive/delete triggers reindexing), and LSM trees are specifically optimized for fast, sequential writes via an in-memory buffer that's periodically merged down to on-disk levels — a direct structural match for that access pattern, not just an appeal to precedent.
- **VH2: C.** The recommended strategy is to name the required characteristics a custom-built store should have — I/O minimization, strong consistency, high availability/fault tolerance, easy incremental backups, support for large column values — rather than attempting to fully design a new distributed database within interview time constraints.
