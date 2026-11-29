---
title: "Designing Data-Intensive Applications - Cheat Sheet"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
tags: [book-notes, cheat-sheet, ddia]
status: in-progress
---

# Designing Data-Intensive Applications - Cheat Sheet

One-page, dense quick reference for the whole book. Built incrementally per chapter, every entry links back to the chapter note where it's explained in full. Scan this, don't read it start to end.

## Chapter 1 - Trade-Offs in Data Systems Architecture

See [[Chapter 1 - Trade-Offs in Data Systems Architecture]] for full explanations.

| Term | One-line definition |
|---|---|
| OLTP | Point queries/writes, operational systems |
| OLAP | Aggregate scans, analytical systems |
| Data warehouse | Read-only, analysis-optimized OLTP copy, fed by ETL |
| Data lake | Schema-less raw-data store, any format |
| System of record | Authoritative copy; wins if others disagree |
| Derived data | Computed/copied, always re-creatable |
| IaaS | Raw rented VMs, you administer them |
| Cloud native | Built from the ground up on higher-level cloud services |
| Shared-nothing distributed system | Independent nodes, coordinate over network only |
| Microservices | Solves team-coordination, not primarily a technical problem |

**If you're trying to...** → see technique
- Decide OLTP vs. analytical design → "Operational Versus Analytical Systems" in Ch. 1
- Decide cloud vs. self-host → the three-question checklist in Ch. 1's Real-world implementation guide
- Decide whether to go distributed → the 9-reason checklist in Ch. 1

## Chapter 2 - Defining Nonfunctional Requirements

See [[Chapter 2 - Defining Nonfunctional Requirements]] for full explanations.

| Term | One-line definition |
|---|---|
| Response time | Elapsed time, request to answer, client-side |
| Throughput | Requests/data processed per second |
| Service time | Active processing duration only |
| Queueing delay | Time waiting, not being processed |
| p50 / p95 / p99 / p999 | Percentile response times; tail latency = high percentiles |
| Tail latency amplification | More parallel dependencies = higher chance one is slow |
| Fault | One part stops working correctly |
| Failure | Whole system stops meeting its SLO |
| SPOF | A part whose failure fails the whole system |
| Chaos engineering | Deliberately inject faults to test fault tolerance |
| Blameless postmortem | Investigate systemic causes, not individual blame |
| Linear scalability | 2x resources -> 2x load at same performance |
| Shared-memory / shared-disk / shared-nothing | Vertical scaling / disk-sharing cluster / independent nodes |
| Operability / Simplicity / Evolvability | Easy to run / easy to understand / easy to change |

**If you're trying to...** → see technique
- Pick a performance metric to track → use a percentile (p95/p99), not the mean, Ch. 2
- Diagnose "it's slow but metrics look fine" → check you're measuring client-side, Ch. 2
- Decide if an outage is a fault or failure → ask whether the whole system still met its SLO, Ch. 2
- Decide whether to scale now → write down your actual load number first, Ch. 2

## Chapter 3 - Data Models and Query Languages

See [[Chapter 3 - Data Models and Query Languages]] for full explanations.

| Term | One-line definition |
|---|---|
| Impedance mismatch | Awkward object-to-relational-table translation |
| Normalization / denormalization | Store a fact once by ID / duplicate it everywhere used |
| Schema-on-write / schema-on-read | Enforced at write / only assumed, implicit, at read |
| Star schema | Central fact table + surrounding dimension tables |
| Property graph | Vertices + edges, each with a label and key-value properties |
| Cypher | Declarative property-graph query language (arrow-pattern syntax) |
| Triple store / RDF | (subject, predicate, object) facts; SPARQL is its query language |
| Datalog | Rule-based, recursive relational query language |
| GraphQL | Restrictive, client-driven JSON query language for untrusted OLTP clients |
| Event sourcing | Immutable append-only event log as the source of truth |
| CQRS | Deriving read-optimized materialized views from a write-optimized log |
| DataFrame | Incrementally-manipulated tabular structure for data science/ML prep |
| One-hot encoding | One column per category, 1 in the matching column, 0 elsewhere |

**If you're trying to...** → see technique
- Decide document vs. relational → "when to use which model" checklist, Ch. 3
- Query an arbitrary-depth relationship chain → reach for Cypher/SPARQL/Datalog, not SQL, Ch. 3
- Model a complex, audit-sensitive workflow → consider event sourcing + CQRS, Ch. 3
- Feed relational data into an ML model → DataFrame → matrix, one-hot encode categories, Ch. 3

## Chapter 4 - Storage and Retrieval

See [[Chapter 4 - Storage and Retrieval]] for full explanations.

| Term | One-line definition |
|---|---|
| Memtable / SSTable | In-memory sorted recent writes / sorted on-disk file of key-value pairs |
| Compaction | Background merging of segment files, discarding stale/deleted values |
| Tombstone | Deletion marker telling compaction to discard a key's earlier values |
| Bloom filter | Fast probabilistic check: "definitely absent" or "probably present" |
| B-tree | Fixed-size pages, overwritten in place, standard relational OLTP index |
| Write-ahead log (WAL) | Append-only pending-change log, written before modifying real data |
| Write amplification | Ratio of actual disk bytes written vs. the logical minimum |
| Column-oriented storage | Store each column's values contiguously; query loads only needed columns |
| Bitmap / run-length encoding | Per-value bitmap, then compress runs of repeated 0s/1s |
| Materialized view / data cube | On-disk precomputed query result / precomputed aggregate grid |
| R-tree | Spatial index grouping nearby multidimensional points together |
| Inverted index / postings list | Term -> matching document IDs, the basis of full-text search |
| Vector embedding | Floating-point array marking a document's position in semantic space |
| IVF / HNSW index | Clustered-partition / multi-layer-graph approximate vector search |

**If you're trying to...** → see technique
- Pick a storage engine for a write-heavy workload → LSM-tree family (RocksDB, Cassandra), Ch. 4
- Pick a storage engine for predictable, fast reads → B-tree (Postgres/MySQL default), Ch. 4
- Speed up "does this key exist" checks → Bloom filter, Ch. 4
- Make an analytics query over a wide table fast → column-oriented storage, Ch. 4
- Build "find similar items" search → vector embeddings + IVF/HNSW index, Ch. 4

## Chapter 5 - Encoding and Evolution

See [[Chapter 5 - Encoding and Evolution]] for full explanations.

| Term | One-line definition |
|---|---|
| Backward / forward compatibility | Newer code reads old data / older code reads new data |
| Encoding / decoding | Converting in-memory data to bytes / converting bytes back to in-memory data |
| Protocol Buffers | Schema-required binary format using numeric field tags |
| Field tag | Compact numeric alias for a field; never changed or reused |
| Avro | Schema-required binary format with no field tags; needs writer+reader schema |
| Writer's / reader's schema | The schema used to encode / the schema the decoder currently expects |
| Data outlives code | A database holds values written under many historical schema versions at once |
| RPC | Making a network call resemble an ordinary local function call |
| Idempotence | A request can be safely retried without duplicating its effect |
| Service mesh | Combined load balancing + service discovery, deployed as a sidecar |
| Durable execution | Exactly-once workflow effects via logging and replaying RPCs/state changes |
| Message broker | Intermediary holding/forwarding messages between senders and receivers |
| Queue vs. topic | One consumer gets the message / every subscriber gets a copy |

**If you're trying to...** → see technique
- Pick an encoding format for a changing database export → Avro (no manual tag bookkeeping), Ch. 5
- Pick an encoding format for a gRPC service → Protocol Buffers, Ch. 5
- Avoid losing unknown fields on a read-modify-write cycle → check your decoder preserves them, Ch. 5
- Guarantee a multi-service process completes exactly once → durable execution (e.g. Temporal), Ch. 5

## Chapter 6 - Replication

See [[Chapter 6 - Replication]] for full explanations.

| Term | One-line definition |
|---|---|
| Leader / follower | Only replica accepting writes / read-only replicas applying its change stream |
| Synchronous / asynchronous replication | Leader waits for follower ack / doesn't wait |
| Failover | Promoting a follower to leader after the old leader fails |
| Split brain | Two nodes both believing they are the leader |
| Read-your-writes / monotonic reads / consistent prefix reads | See your own writes / no time going backward / causal order preserved |
| Multi-leader replication | More than one node accepts writes, replicating to each other |
| Concurrent writes | Neither write was aware of the other when made |
| Last write wins (LWW) | Highest-timestamp write kept; the other concurrent write silently discarded |
| CRDT / OT | Two families of automatic, lossless conflict-merge algorithms |
| Leaderless replication | Any replica accepts writes directly; no leader, no failover |
| Quorum (n, w, r) | w + r > n guarantees read/write set overlap with the latest write |
| Version vector | Per-replica, per-key version numbers; detects concurrency across replicas |

**If you're trying to...** → see technique
- Enforce a cross-record invariant (unique username, non-negative balance) → single-leader only, Ch. 6
- Support offline editing or real-time collaboration → sync engine with CRDT or OT, Ch. 6
- Guarantee a user sees their own just-made write → read-your-writes consistency, Ch. 6
- Maximize resilience to gray failures and network partitions → leaderless + quorum reads/writes, Ch. 6

## Cross-chapter patterns worth noticing

- The OLTP/OLAP split (Ch. 1) and the percentile-vs-mean distinction (Ch. 2) are both instances of the same deeper idea: a single summary number (one database design, one average) hides exactly the information that matters for real decisions (the tail, the minority access pattern).
- "Don't build for load/scale/complexity you don't have yet" recurs in both chapters (cloud vs. self-host in Ch. 1, premature scalability in Ch. 2), and will likely keep recurring, flag it if it shows up again in later chapters.
