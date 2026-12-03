---
title: "Database Internals - Links"
tags: [book-notes, links, reference]
---

# Database Internals — Links

Every external link used across this book's notes, grouped by chapter, updated as each chapter is finished.

## Chapter 1 — Introduction and Overview
- [NVM in Data Storage: A Post-Optane Future (ACM Transactions on Storage, 2025)](https://dl.acm.org/doi/full/10.1145/3731454) — academic retrospective on NVM post-Optane, used to update the chapter's 2019 NVM optimism.
- [Intel pulls the plug on Optane (TechTarget)](https://www.techtarget.com/searchstorage/news/252523339/Intel-pulls-the-plug-on-Optane) — news coverage of Intel's 2022 Optane wind-down.
- [Database Internals Ch. 1 — Storage Engines Intro & Overview (noahtigner.com)](https://noahtigner.com/articles/database-internals-chapter-1/) — independent chapter-by-chapter community walkthrough.
- [Book Review: Database Internals (Hippocampus's Garden)](https://hippocampus-garden.com/book_review_petrov/) — independent book review, used for general reception context.
- [Episode 417: Alex Petrov on Database Storage Engines (YouTube / SE Radio)](https://www.youtube.com/watch?v=wrESIVwc-y4) — the author's own long-form interview on storage engine design.

## Chapter 2 — B-Tree Basics
- [Revisiting B+-tree vs. LSM-tree (USENIX ;login:)](https://www.usenix.org/publications/loginonline/revisit-b-tree-vs-lsm-tree-upon-arrival-modern-storage-hardware-built) — 2023-era research revisiting the B-Tree/LSM-Tree tradeoff on modern NVMe hardware.
- [LSM-Trees, NVMe SSDs, and Modern Storage Realities](https://dev.to/lovestaco/lsm-trees-nvme-ssds-and-modern-storage-realities-5cgd) — community explainer on how NVMe narrows the random/sequential access gap.
- [LSM-Trees vs B-Trees: Which Side of the Disk You Tax](https://dev.to/gxqwb_ai/lsm-trees-vs-b-trees-which-side-of-the-disk-you-tax-4b14) — covers Zoned Namespace (ZNS) SSDs as a newer hardware feature.
- [Database Internals Ch. 2 — B-Tree Basics (noahtigner.com)](https://noahtigner.com/articles/database-internals-chapter-2/) — independent chapter-by-chapter community walkthrough.
- [B-trees and data organization (YouTube)](https://www.youtube.com/watch?v=-FzLvbCYL0o) — video walkthrough built around this chapter.

## Chapter 3 — File Formats
- [SQLite Internals, Postgres 19 Checksums, & PL/CBMBASIC Extension (dev.to)](https://dev.to/soytuber/sqlite-internals-postgres-19-checksums-plcbmbasic-extension-35ll) — covers PostgreSQL 18/19 making checksums default-on.
- [PostgreSQL: Feature Description — checksum on data pages](https://www.postgresql.org/about/featurematrix/detail/checksum-on-data-pages/) — official feature page.
- [PSA: SQLite WAL checksums fail silently and may lose data (2025)](https://avi.im/blag/2025/sqlite-wal-checksum/) — SQLite's WAL checksum edge case.
- [Torn Write Detection and Protection (2025)](https://transactional.blog/blog/2025-torn-writes) — torn writes and why per-page checksums matter.
- [Database Internals Ch. 3 — File Formats (noahtigner.com)](https://noahtigner.com/articles/database-internals-chapter-3/) — independent chapter-by-chapter community walkthrough.

## Chapter 4 — Implementing B-Trees
- [How to handle overflow pages in a database? (Medium)](https://medium.com/@dtianshan7/how-to-handle-overflow-pages-in-a-database-582d7ed7c0f8) — overflow-page/compression interaction case study.
- [sqlite-zstd (GitHub)](https://github.com/phiresky/sqlite-zstd) — row-level dictionary compression for SQLite.
- [Compressing a 250GB SQLite Database with ZSTD](https://anyimossi.dev/journal/sqlite-250gb-zstd-compression/) — page-level compression case study.

## Chapter 5 — Transaction Processing and Recovery
- [Starting from PostgreSQL's fsync Failure (Medium)](https://medium.com/@baotiao/starting-from-postgresqls-fsync-failure-840af156585c) — detailed account of the "fsyncgate" bug and fix.
- [Fsync Errors (PostgreSQL wiki)](https://wiki.postgresql.org/wiki/Fsync_Errors) — official PostgreSQL documentation of the issue.
- [fsync durability guarantees: How Postgres got it wrong for 20 years (Medium)](https://medium.com/@sudojha/fsync-durability-guarantees-how-postgres-got-it-wrong-for-20-years-d50bb392b794)
- [Database MVCC & Isolation Levels Complete Guide 2025 (TT Lab Blog)](https://ttlab.hopto.org/blog/culture/2026-04-15-database-mvcc-isolation-levels-snapshot-serializable-guide-2025?lang=en) — isolation levels across PostgreSQL/MySQL/Oracle.
- [Database isolation levels explained: pitfalls in distributed databases (PlanetScale)](https://planetscale.com/blog/pitfalls-of-isolation-levels-in-distributed-databases)

## Chapter 6 — B-Tree Variants
- [Sled (GitHub)](https://github.com/spacejam/sled) — the Bw-Tree-variant Rust engine the book names; now stalled.
- [Hivebook: sled embedded key-value store](https://hivebook.wiki/wiki/sled-embedded-key-value-store-for-rust-beta-in-rewrite) — Sled's current status and redb as its successor.
- [WiredTiger Storage Engine (MongoDB Docs)](https://www.mongodb.com/docs/manual/core/wiredtiger/) — official current documentation.

## Chapter 7 — Log-Structured Storage
- [Ribbon Filter (RocksDB blog)](https://rocksdb.org/blog/2021/12/29/ribbon-filter.html) — RocksDB's Bloom-filter successor.
- [SplitZNS: Towards an Efficient LSM-Tree on Zoned Namespace SSDs](https://dl.acm.org/doi/full/10.1145/3608476) — ZNS research on LSM-tree integration.
- [ZNS SSD Evolution: From Open-Channel to Zoned Namespaces](https://www.kad8.com/hardware/zns-ssd-evolution-from-open-channel-to-zoned-namespaces/) — history and adoption status.

## Part I Conclusion
- [Indexing meets machine learning: a systematic literature review of learned indexes](https://link.springer.com/article/10.1186/s40537-026-01542-1)
- [A Pragmatic Approach to Learned Indexing in RocksDB](https://arxiv.org/abs/2605.23815)
- [Exploring learned indexes in PostgreSQL (PGConf.dev 2025)](https://www.postgresql.fastware.com/blog/exploring-learned-indexes-in-postgresql)

## Chapter 8 — Introduction and Overview (Distributed Systems)
- [Chaos Engineering in the Wild: Findings from GitHub (2025)](https://arxiv.org/html/2505.13654v1) — current chaos-engineering tool adoption data.
- [Best Chaos Engineering Tools (2025 guide)](https://steadybit.com/blog/top-chaos-engineering-tools-worth-knowing-about-2025-guide/) — current tool landscape.

## Chapter 9 — Failure Detection
- [Failure Detection in Distributed Systems: Heartbeats, Timeouts and the Phi Accrual Detector](https://rahulsuryawanshi.com/distributed-systems/fault-tolerance-high-availability/failure-detection/)
- [Phi Accrual Failure Detector (Akka docs)](https://doc.akka.io/libraries/akka-core/current/typed/failure-detector.html)
- [System Design, Plainly — Gossip Protocols](https://dev.to/danielsamfdo/system-design-plainly-season-2-part-7-gossip-protocols-4mnj)
- [The Ghost in the Datacenter (arXiv, 2026)](https://arxiv.org/pdf/2603.03736v1)

## Chapter 10 — Leader Election
- [Distributed Consensus in Production: Raft in etcd, CockroachDB, Kafka KRaft](https://cloudrps.com/blog/raft-consensus-production-distributed-systems/)
- [System Design: Distributed Consensus — Raft, Paxos, Split Brain, Quorum](https://www.techinterview.org/post/3233474129/system-design-distributed-consensus-raft-paxos-leader-election-log-replication-split-brain-quorum-linearizability/)

## Chapter 11 — Replication and Consistency
- [CRDTs for Collaborative Systems](https://sujeet.pro/articles/crdt-for-collaborative-systems) — Yjs/Automerge/Figma production CRDT usage.
- [History of CRDTs: Lamport to Yjs, Automerge, Peritext](https://www.taskade.com/blog/crdt-history)

## Chapter 12 — Anti-Entropy and Dissemination
- [Merkle Trees and Cassandra Repair: Full vs. Incremental Repair in Production](https://rajivonai.com/blog/2025-05-26-cassandra-merkle-trees-anti-entropy-repair/)
- [Cassandra repair architecture — Merkle trees, incremental, subrange, preview](http://www.aicassindra.com/blogs/cassandra/cassandra_repair_arch_2k.html)
- [Merkle Trees and Anti-Entropy: Keeping Replicas in Sync Cheaply](https://hld.handbook.academy/curriculum/distributed-systems-theory/merkle-trees-anti-entropy/)

## Chapter 13 — Distributed Transactions
- [FaunaDB shutters but hints at open source future (The Register)](https://www.theregister.com/2025/03/24/faunadb_shut_down/)
- [The Future of Fauna (official blog)](https://fauna.com/blog/the-future-of-fauna)
- [Google Spanner vs. Calvin: Is There a Clear Winner? (YugabyteDB)](https://www.yugabyte.com/blog/google-spanner-vs-calvin-global-consistency-at-scale/)
- [Use of Time in Distributed Databases, Part 4 (2025)](http://muratbuffalo.blogspot.com/2025/01/use-of-time-in-distributed-databases.html)

## Chapter 14 — Consensus
- [Distributed Consensus: Paxos vs Raft](https://thecodeforge.io/system-design/consensus-paxos-raft/)
- [System Design: Distributed Consensus — Raft, Paxos, Split Brain, Quorum](https://www.techinterview.org/post/3233474129/system-design-distributed-consensus-raft-paxos-leader-election-log-replication-split-brain-quorum-linearizability/)
- [The Performance Of Distributed System Protocols Under Byzantine Failure: PBFT vs. HotStuff](https://blog.lbenicio.dev/post/2024/10/12/the-performance-of-distributed-system-protocols-under-byzantine-failure-pbft-vs.-hotstuff/)
- [Byzantine Fault Tolerance, in depth](https://aicassindra.com/blogs/distributed/byzantine_fault_tolerance_when.html)
