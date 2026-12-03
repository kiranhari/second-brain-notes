---
title: "Designing Data-Intensive Applications - Cheat Sheet"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
tags: [book-notes, cheat-sheet, ddia]
status: complete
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

## Chapter 7 - Sharding

See [[Chapter 7 - Sharding]] for full explanations.

| Term | One-line definition |
|---|---|
| Sharding (partitioning) | Splitting a dataset across nodes to scale beyond one node's capacity |
| Partition key | The field that determines which shard a record belongs to |
| Hot shard | A shard with disproportionately high load relative to other shards |
| Key-range sharding | Shards own contiguous key ranges; supports range queries, risks hot spots |
| Hash-mod-N sharding | `hash(key) % N`; simple, but rebalances most keys whenever N changes |
| Fixed number of shards | Key-to-shard mapping is fixed forever; only shard-to-node mapping changes |
| Consistent hashing | Keys tend to stay mapped to the same shard as the shard count changes (not ACID/replica consistency) |
| Automatic vs. manual rebalancing | System-triggered vs. human-triggered shard reassignment |
| Local secondary index | Index scoped to one shard's own records; cheap writes, scatter-gather reads |
| Global secondary index | Index partitioned by indexed value across all shards; cheap reads, multi-shard writes |
| Coordination service (ZooKeeper, etcd) | Tracks the authoritative shard-to-node mapping and notifies routing components |

**If you're trying to...** → see technique
- Scale a dataset past one node's disk or write-throughput limit → shard it, Ch. 7
- Support efficient range scans (e.g. by timestamp) → key-range sharding, Ch. 7
- Avoid most keys moving every time you add/remove a node → fixed number of shards, Ch. 7
- Search by a field that isn't the partition key → secondary index, local (write-cheap) or global (read-cheap), Ch. 7
- Avoid a rebalance storm from a flapping node → separate automatic failure detection from automatic rebalancing, Ch. 7

## Chapter 8 - Transactions

See [[Chapter 8 - Transactions]] for full explanations.

| Term | One-line definition |
|---|---|
| ACID | Atomicity, consistency, isolation, durability; consistency depends on the application, not the database |
| Dirty read / dirty write | Reading / overwriting another transaction's uncommitted data |
| Read committed | Prevents dirty reads and dirty writes only |
| Snapshot isolation | Each transaction reads one consistent point-in-time view; prevents read skew |
| MVCC | Keeping multiple committed row versions side by side to implement snapshot isolation |
| Lost update | Two concurrent read-modify-write cycles; one write clobbers the other |
| Write skew | Two transactions read overlapping data, write to different objects, break a cross-object invariant |
| Phantom | A write changes the result of another transaction's earlier search query |
| Serializability | Strongest isolation; result equivalent to transactions run one at a time |
| Two-phase locking (2PL) | Pessimistic serializability via shared/exclusive locks held until commit |
| Serializable snapshot isolation (SSI) | Optimistic serializability; checks and aborts only at commit time |
| Two-phase commit (2PC) | Coordinator-driven prepare-then-commit protocol for atomic cross-node commit |
| In doubt | A prepared participant waiting on a crashed coordinator's final decision |

**If you're trying to...** → see technique
- Enforce a cross-row invariant (balance sum, uniqueness, "at least one of N") → explicit row locks or serializable isolation, Ch. 8
- Avoid losing a concurrent counter increment → atomic database operation, not a read-modify-write cycle, Ch. 8
- Guarantee a message is processed exactly once → idempotent processed-ID table in the same database transaction, Ch. 8
- Get serializability without 2PL's blocking cost → serializable snapshot isolation (SSI), if contention is low, Ch. 8

## Chapter 9 - The Trouble with Distributed Systems

See [[Chapter 9 - The Trouble with Distributed Systems]] for full explanations.

| Term | One-line definition |
|---|---|
| Partial failure | Some parts of a distributed system break unpredictably while the rest keeps working |
| Asynchronous packet network | A network giving no guarantee about when, or whether, a message arrives |
| Time-of-day clock | Wall-clock time, NTP-synchronized, can jump forward or backward |
| Monotonic clock | Only moves forward; good for elapsed time, meaningless across machines |
| Clock confidence interval | A clock reading treated as a range (earliest/latest), not a single point |
| Process pause | An unbounded, unannounced suspension of a node's execution (GC, VM pause, swap, etc.) |
| Quorum | Majority-vote decision so no single unreliable node is trusted alone |
| Zombie | A client that lost its lease without realizing it and still acts as the holder |
| Fencing token | A monotonically increasing number used to reject writes from a superseded lease holder |
| Byzantine fault | A node that actively lies, not just fails or slows down; out of scope for most server systems |
| Safety property | Must always hold; a violation is permanent once it happens |
| Liveness property | "Eventually" something good happens; allowed caveats |
| Deterministic simulation testing (DST) | Running real code through many randomized, fully replayable simulated executions |

**If you're trying to...** → see technique
- Decide how long a timeout should be → measure real round-trip variability experimentally, there is no universal correct value, Ch. 9
- Order events across nodes correctly → prefer logical clocks over physical clock timestamps, Ch. 9
- Protect shared storage from a paused or delayed lease holder → fencing tokens, Ch. 9
- Find distributed-systems bugs before production → fault injection (Jepsen) or deterministic simulation testing, Ch. 9

## Chapter 10 - Consistency and Consensus

See [[Chapter 10 - Consistency and Consensus]] for full explanations.

| Term | One-line definition |
|---|---|
| Linearizability | A recency guarantee: behaves as if there is one copy of the data, operations are atomic |
| Register | The abstract single object (key, row, document) linearizability is defined over |
| Serializability vs. linearizability | Serial transaction order (no recency requirement) vs. single-object recency (no transaction grouping) |
| Strict serializability | Serializability + linearizability together |
| CAP theorem | Consistent (CP) or available (AP) during a partition; narrow scope, mostly historical today |
| Lamport clock | (counter, node ID); total order consistent with causality, not linearizable |
| Hybrid logical clock | Physical time + Lamport-style forward jump; used by CockroachDB |
| Vector clock | Per-node counters; can detect true concurrency unlike Lamport/hybrid clocks |
| Consensus | Multiple nodes agreeing on one value despite faults; requires a majority |
| FLP impossibility result | No guaranteed termination in pure async model if a node may crash; timeouts/randomness fix this in practice |
| Epoch / ballot / term number | Ensures only one leader is valid per epoch in Raft/Paxos/VR/Zab |
| Coordination service | Consensus-backed service (ZooKeeper, etcd, Consul) for locks, leases, fencing, discovery |

**If you're trying to...** → see technique
- Decide whether quorum reads/writes alone give you strong consistency → no, per Figure 10-6; add synchronous read repair or use consensus, Ch. 10
- Generate ordered, causally-consistent IDs across nodes without a single point of failure → Lamport or hybrid logical clocks, Ch. 10
- Implement a fault-tolerant lock, lease, or uniqueness constraint → consensus (not logical clocks alone), Ch. 10
- Decide whether to pay for consensus → use it for locks/fencing, prefer a cache with TTL for service discovery, Ch. 10

## Chapter 11 - Batch Processing

See [[Chapter 11 - Batch Processing]] for full explanations.

| Term | One-line definition |
|---|---|
| Batch vs. online vs. stream | Bounded-input-run-once vs. request/response vs. never-finishing continuous processing |
| Human fault tolerance | Bugs are cheap to fix because batch output is regenerated from scratch each run |
| Working set | The number of distinct keys needing random access, not the total record count |
| Distributed filesystem (DFS) | Large, replicated blocks spread across machines (HDFS, GlusterFS) |
| Object store | Bucket + key storage (S3, GCS); immutable objects, no true directories |
| Mapper / reducer | Extract key-value per record, independently / process all values sharing one key |
| Shuffle | Distributed sort that groups same-key records together (not random, despite the name) |
| Sort-merge join | Joining two pre-sorted-by-key streams via merge, no network requests mid-join |
| Secondary sort | Ordering records within one key's group (e.g., profile before events) |
| Dataflow engine | Spark/Flink-style engine treating a whole workflow as one job, more flexible than MapReduce |
| Workflow / DAG | A dependency graph of batch jobs (Airflow, Dagster, Prefect) |

**If you're trying to...** → see technique
- Count or group values too large to fit in memory → sort first (spills to disk gracefully), don't rely on an in-memory hash table, Ch. 11
- Join two large, sharded datasets → shuffle both by join key, sort-merge at the reducer, Ch. 11
- Get a batch job's output into a live production system → push to a stream (Kafka), not direct per-record writes, Ch. 11
- Speed up a slow chain of MapReduce jobs → migrate to a dataflow engine (Spark, Flink) for operator fusion and locality, Ch. 11

## Chapter 12 - Stream Processing

See [[Chapter 12 - Stream Processing]] for full explanations.

| Term | One-line definition |
|---|---|
| Event | A small, immutable, timestamped record of something that happened |
| Load balancing vs. fan-out | One consumer per message, splitting work / every consumer gets every message |
| Log-based broker | Kafka/Kinesis-style durable, append-only, offset-tracked, replayable broker |
| Offset | Monotonically increasing per-partition sequence number, tracked per consumer |
| Change data capture (CDC) | Streaming a database's own change log to keep other systems in sync |
| Outbox pattern | A dedicated, stable table exposed to CDC, decoupling internal schema from the change stream |
| Log compaction | Keeping only the latest event per key; disk usage tracks current size, not full history |
| Event time vs. processing time | When an event happened vs. when it was actually processed |
| Straggler event | An event arriving after its time window was declared complete |
| Stream-stream / stream-table / table-table join | Window join / table-enriched stream / materialized view maintenance |
| Effectively-once | The honest name for "exactly-once": effect looks singular even if processing retried |

**If you're trying to...** → see technique
- Keep a search index or cache in sync with a database, without dual writes → change data capture (CDC), Ch. 12
- Decouple your internal schema from a CDC consumer's public contract → outbox pattern, Ch. 12
- Rebuild a derived system's full state from a bounded-size topic → log compaction, Ch. 12
- Avoid a restart looking like a traffic spike in your metrics → window by event time, not processing time, Ch. 12

## Chapter 13 - A Philosophy of Streaming Systems

See [[Chapter 13 - A Philosophy of Streaming Systems]] for full explanations.

| Term | One-line definition |
|---|---|
| System of record | The single authoritative source every derived system traces back to |
| Total order broadcast | Deciding one global event order; formally equivalent to consensus |
| Kappa architecture | Batch and stream unified in one engine (replay + exactly-once + event-time windows) |
| Federated database (polystore) | Unifying reads across many storage engines via one query interface |
| Unbundled database | Unifying writes across systems via CDC/event logs, Unix-style composition |
| Write path / read path | Eager precomputed derivation / lazy on-demand querying; they meet at the derived dataset |
| End-to-end argument | A function is only fully, correctly implemented by the application at the true endpoints |
| Timeliness vs. integrity | Up-to-date-ness (self-correcting) vs. absence of corruption (permanent until repaired) |
| Compensating transaction | A later corrective fix-up after a constraint was optimistically violated |
| Coordination-avoiding system | Strong integrity, deliberately weak timeliness, no synchronous cross-region coordination |
| Auditing | Actively checking data for corruption rather than assuming correctness |

**If you're trying to...** → see technique
- Keep several derived systems (index, cache, warehouse) consistent without distributed transactions → one system of record + CDC, Ch. 13
- Prevent a user's duplicate form submission from double-charging them → end-to-end request ID with a uniqueness constraint, Ch. 13
- Decide whether a guarantee can be relaxed → ask if it's timeliness (often yes) or integrity (usually no), Ch. 13
- Enforce a constraint without synchronous cross-shard coordination → compensating transaction (apologize and fix up), if the business accepts it, Ch. 13

## Chapter 14 - Doing the Right Thing

See [[Chapter 14 - Doing the Right Thing]] for full explanations.

| Term | One-line definition |
|---|---|
| Algorithmic prison | Systematic exclusion from jobs/housing/insurance by automated "no" decisions, little appeal |
| "ML is money laundering for bias" | Biased historical data in, falsely "objective" discriminatory output out |
| Feedback loop (predictive analytics) | A decision that worsens the very conditions influencing its own future decisions |
| Systems thinking | Reasoning about the whole system, including the humans in it, not just the code |
| Surveillance (reframing of data collection) | Tracking people as a side effect, serving the collector's interests over the user's |
| Privacy as a decision right | Freedom to choose what to reveal, to whom, in what context; not the same as secrecy |
| Data exhaust | Misleading framing of tracking data as worthless byproduct rather than a valuable asset |
| Data as a toxic asset | Holding personal data is a liability to actively minimize, not just a benefit to maximize |
| GDPR consent standard | Freely given, specific, informed, unambiguous; silence/pre-ticked boxes don't count |
| Data minimization | Collect, retain, and process only what is actually necessary for a stated purpose |

**If you're trying to...** → see technique
- Check whether a predictive/scoring system is ethically sound → ask if there's a real appeal path and whether inputs correlate with protected traits, Ch. 14
- Decide whether tracking is ethically justified → ask whether it serves the user directly or primarily serves an advertiser, Ch. 14
- Evaluate whether a privacy policy's consent is meaningful → check for genuine understanding, real alternatives, and real negotiation, Ch. 14
- Decide what data to collect and retain → minimize collection, purge when no longer needed, consider all possible future governments, Ch. 14

## Cross-chapter patterns worth noticing

- **A single summary number hides what matters:** OLTP vs. OLAP (Ch. 1), percentile vs. mean (Ch. 2), and timeliness vs. integrity (Ch. 13) all show why collapsing distinct guarantees into one average or one tool fails under real-world edge cases.
- **Don't build for scale you don't have yet:** Cloud vs. self-host (Ch. 1), premature scalability (Ch. 2), manual sharding (Ch. 7), and unbundling databases (Ch. 13) all repeat the same advice: start with the simplest single-node design until a concrete bottleneck forces complexity.
- **Asynchrony & determinism beat fragile synchronous locks:** Replication lag (Ch. 6), fencing tokens (Ch. 9), Lamport clocks (Ch. 10), and CDC over 2PC/dual-writes (Ch. 12–13) show how append-only logs and deterministic replay make fault tolerance tractable.
- Need to pick a tool for a real scenario? See [[Where Does This Go - Quick Reference]].
