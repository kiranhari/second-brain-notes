---
title: "Where Does This Go - Quick Reference"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
tags: [book-notes, quick-reference, architecture, decision-guide, ddia]
status: complete
---

# Where Does This Go — Architecture Decision Quick Reference

> [!summary] How to use this guide
> When you're designing a system (for a project, at work, or in an interview) and asking *"Which database, storage engine, replication mode, or isolation level should I pick?"*, look up your situation in the tables below. Every row links back to the chapter where the trade-off is explained in full.

## 1. Workload & System Architecture (Ch. 1, 2, 13)

| If your situation is... | Reach for... | Avoid / Watch out for... | Source |
|---|---|---|---|
| Users clicking around, creating/updating individual records | **OLTP database** (e.g., PostgreSQL) | Running heavy `GROUP BY` analytics directly on it | [[Chapter 1 - Trade-Offs in Data Systems Architecture]] |
| Analysts scanning millions of rows for reports/dashboards | **Data warehouse (OLAP)** fed by ETL/CDC | Letting analysts query production OLTP directly | [[Chapter 1 - Trade-Offs in Data Systems Architecture]] |
| Raw text, images, logs, ML training data | **Data lake** on object storage (S3 + Parquet) | Forcing a rigid schema before you know how data will be used | [[Chapter 1 - Trade-Offs in Data Systems Architecture]] |
| Small team, data fits on 1 machine (< few TB) | **Single-node monolith** (PostgreSQL / SQLite) | Premature microservices or sharding | [[Chapter 1 - Trade-Offs in Data Systems Architecture]] |
| Multiple systems (DB + search + cache) must stay in sync | **1 System of Record + CDC** (unbundled) | Application-level dual writes (race conditions!) | [[Chapter 12 - Stream Processing]], [[Chapter 13 - A Philosophy of Streaming Systems]] |

## 2. Data Model & Storage Engine (Ch. 3, 4)

| If your data & queries look like... | Reach for... | Why | Source |
|---|---|---|---|
| Many-to-many relationships, joins, strict invariants | **Relational (SQL)** | Joins & constraints are first-class | [[Chapter 3 - Data Models and Query Languages]] |
| Self-contained tree/profile per ID, few cross-record joins | **Document** (or JSONB in Postgres) | Matches app objects; locality on disk | [[Chapter 3 - Data Models and Query Languages]] |
| Arbitrary-depth connections ("friends of friends", fraud rings) | **Graph** (Cypher / property graph) | Recursive traversals are 4 lines instead of 30+ | [[Chapter 3 - Data Models and Query Languages]] |
| Predictable read latency, balanced read/write OLTP | **B-tree** storage engine (Postgres, MySQL) | Predictable page lookups; no background compaction spikes | [[Chapter 4 - Storage and Retrieval]] |
| Very high write throughput (logs, time-series, IoT) | **LSM-tree** (RocksDB, Cassandra) | Sequential append-only writes; higher compression | [[Chapter 4 - Storage and Retrieval]] |
| Wide tables where queries aggregate a few columns | **Column-oriented** (ClickHouse, Parquet) | Reads only needed columns; compresses runs of values | [[Chapter 4 - Storage and Retrieval]] |
| Keyword search vs. "semantically similar" search | **Inverted index** vs. **Vector index (HNSW/IVF)** | Exact/BM25 term matching vs. embedding similarity | [[Chapter 4 - Storage and Retrieval]] |

## 3. Encoding & Service Communication (Ch. 5)

| If you are sending data... | Reach for... | Watch out for... | Source |
|---|---|---|---|
| Between internal microservices (gRPC) | **Protocol Buffers** | Never reuse or change a numeric **field tag** | [[Chapter 5 - Encoding and Evolution]] |
| Dynamic/evolving schemas in Hadoop/batch files | **Avro** | Always pair data with its **writer's schema** | [[Chapter 5 - Encoding and Evolution]] |
| Public web APIs / browser clients | **JSON** (or GraphQL for selective client queries) | Weak types, large payloads, 53-bit integer limit | [[Chapter 5 - Encoding and Evolution]] |
| Multi-step workflow that must survive crashes | **Durable execution** (e.g., Temporal) or **message broker** | Workflow code must be deterministic on replay | [[Chapter 5 - Encoding and Evolution]] |

## 4. Replication & Sharding (Ch. 6, 7)

| If you need... | Reach for... | Watch out for... | Source |
|---|---|---|---|
| Strong invariants (unique usernames, balances) + simple mental model | **Single-leader replication** | Leader failover risk (**split brain**); replication lag on followers | [[Chapter 6 - Replication]] |
| Offline-first mobile/collab app or multi-datacenter local writes | **Multi-leader + CRDTs / OT** | Cannot enforce global uniqueness; **never use LWW** if data loss hurts | [[Chapter 6 - Replication]] |
| Maximum uptime through gray failures & network partitions | **Leaderless + Quorums ($w + r > n$)** | Quorum overlap alone does **not** give linearizability (Fig. 10-6) | [[Chapter 6 - Replication]], [[Chapter 10 - Consistency and Consensus]] |
| Efficient range scans (e.g., `WHERE date BETWEEN ...`) | **Key-range sharding** | Sequential keys (like `timestamp`) create **hot shards** | [[Chapter 7 - Sharding]] |
| Even write spread + easy node additions | **Hash sharding with fixed shard count** | Never use `hash(key) % N` directly if $N$ will grow | [[Chapter 7 - Sharding]] |

## 5. Transactions, Distributed Guarantees & Consistency (Ch. 8, 9, 10)

| If your correctness requirement is... | Reach for... | Why | Source |
|---|---|---|---|
| Simple single-row counter increment | **Atomic update** (`SET x = x + 1`) | No read-modify-write race | [[Chapter 8 - Transactions]] |
| Backups, reports, reading multiple rows consistently | **Snapshot isolation (MVCC)** | Prevents **read skew** without blocking writers | [[Chapter 8 - Transactions]] |
| Cross-row invariants ("at least 1 doctor on call", room booking) | **Serializable (SSI or 2PL)** or `SELECT FOR UPDATE` | Snapshot isolation allows **write skew** & **phantoms** | [[Chapter 8 - Transactions]] |
| Preventing a paused ("zombie") worker from corrupting storage | **Lease + Fencing tokens** | Distributed locks alone fail under GC/VM pauses | [[Chapter 9 - The Trouble with Distributed Systems]] |
| Ordering events across nodes without a central coordinator | **Lamport / Hybrid Logical Clocks** | Wall-clock (`NTP`) timestamps can jump backward | [[Chapter 9 - The Trouble with Distributed Systems]], [[Chapter 10 - Consistency and Consensus]] |
| Leader election, global lock, linearizable unique constraint | **Consensus (Raft / Paxos via etcd/ZooKeeper)** | Requires majority ($2f+1$) nodes reachable | [[Chapter 10 - Consistency and Consensus]] |
| Exactly-once user payment / form submit | **End-to-end idempotency key** + DB unique constraint | 2PC cannot see if the user's browser timed out | [[Chapter 13 - A Philosophy of Streaming Systems]] |

## 6. Batch vs. Stream Processing (Ch. 11, 12, 13)

| If your processing job is... | Reach for... | Why | Source |
|---|---|---|---|
| Bounded dataset, periodic recomputation, ML training | **Batch / Dataflow** (Spark, DuckDB) | **Human fault tolerance** — fix bugs and rerun | [[Chapter 11 - Batch Processing]] |
| Unbounded events, sub-second to minute reaction | **Stream processing** (Kafka + Flink) | Window by **event time**, not processing time | [[Chapter 12 - Stream Processing]] |
| Unifying historical replay + live updates in one codebase | **Kappa architecture** (log-based broker + stream engine) | Avoids maintaining two separate batch + stream codebases | [[Chapter 13 - A Philosophy of Streaming Systems]] |

## Related
- Hub: [[Designing Data-Intensive Applications - MOC]]
- Foundations: [[00 - Amateur's Foundation & Mental Models]]
- Term Lookup: [[Designing Data-Intensive Applications - Cheat Sheet]]
