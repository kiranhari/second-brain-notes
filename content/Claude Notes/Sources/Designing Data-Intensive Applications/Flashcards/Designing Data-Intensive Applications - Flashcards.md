---
title: "Designing Data-Intensive Applications - Flashcards"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
tags: [book-notes, flashcards, ddia]
status: complete
---

# Designing Data-Intensive Applications - Flashcards

One running spaced-repetition deck for the whole book, written in the markdown syntax of the community plugin **[Obsidian Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition)**. Install it yourself via Settings -> Community plugins -> browse -> "Spaced Repetition" to get an automated daily review queue; without it, this file still works fine as a plain reference.

Cards are tagged per chapter so you can review the whole book, or just one chapter's sub-deck, from the plugin's review queue.

## Chapter 1 - Trade-Offs in Data Systems Architecture
#flashcards/ddia/ch1

What does OLTP stand for, and what is its main access pattern?
?
Online transaction processing; point queries that look up or modify a small number of records by key.

What does OLAP stand for, and what is its main access pattern?
?
Online analytical processing; queries that scan a huge number of records to compute an aggregate (count, sum, average).

What is a data warehouse?
?
A separate, read-only copy of data from an organization's OLTP systems, transformed into an analysis-friendly schema, so analysts can query it without affecting operational performance.

What is ETL?
?
Extract-transform-load: the process of pulling data out of OLTP systems, reshaping it for analysis, and loading it into a data warehouse.

How does a data lake differ from a data warehouse?
?
A data lake holds raw data in any format, with no imposed schema or data model, while a warehouse holds transformed data in an analysis-friendly relational schema.

What is a "system of record"?::The authoritative, canonical copy of a piece of data; if another copy disagrees with it, the system of record is correct by definition.

What is "derived data"?::Data computed or copied from another source, which can always be re-created if lost; caches, indexes, and materialized views are examples.

What does HTAP stand for, and what's the catch the chapter raises about it?::Hybrid transactional/analytical processing; many HTAP systems still internally couple a separate OLTP engine and analytical engine behind one interface.

What is IaaS?::Infrastructure as a service: renting virtual machines you administer yourself, similar in responsibility to physical computers.

What does "cloud native" mean, per the chapter?::Architecture designed from the ground up to build on higher-level cloud services, not just software that happens to run on a cloud VM.

What is the "separation of storage and compute" idea?::Cloud-native systems treat storage and compute as independently scaled services (e.g. S3 for storage, separate instances for compute) rather than coupling them on one machine.

What is "vendor lock-in"?::A high cost of switching away from a cloud vendor, caused by relying on that vendor's non-standard, incompatible APIs.

Name three of the chapter's listed reasons to use a distributed system.::Any three of: inherent distribution, requests between cloud services, fault tolerance/high availability, scalability, latency, elasticity, specialized hardware, legal compliance, sustainability.

Why isn't "just retry a timed-out request" automatically safe?::A timeout doesn't tell you whether the operation actually completed on the server before the response was lost, so retrying risks applying it twice unless the operation is idempotent.

Per the chapter, what problem are microservices primarily a solution to?::A people problem: letting separate teams make progress independently without constantly coordinating with each other, not primarily a technical scaling problem.

What is "data minimization" (Datensparsamkeit)?::The principle of deliberately not storing data you don't have a clear, justified, ongoing purpose for, even if it might be useful someday.

What tension does GDPR's "right to be forgotten" create with append-only log-based systems?::Deleting one record from the middle of a structure designed to be immutable is a genuinely hard engineering problem.

## Chapter 2 - Defining Nonfunctional Requirements
#flashcards/ddia/ch2

What is the difference between response time and throughput?
?
Response time is the elapsed time to answer one request; throughput is the number of requests (or data volume) processed per second.

What is the difference between service time and queueing delay?
?
Service time is the duration a service is actively processing a request; queueing delay is time spent waiting before that processing starts.

Why is the median (p50) a better "typical experience" metric than the mean?::The median tells you the point where half of requests are faster and half slower; the mean can be skewed by a few slow outliers and doesn't reflect how many users experienced that delay.

What is a "tail latency"?::A high-percentile (e.g. p95, p99, p999) response time, describing how bad the slow outliers are.

What is "tail latency amplification"?::When a request depends on multiple parallel backend calls, it only takes one of them to be slow for the whole request to be slow, so more dependencies raise the chance of a slow outcome.

What is the difference between a fault and a failure?
?
A fault is one part of the system not working correctly. A failure is the system as a whole no longer meeting its required service (its SLO).

What is a single point of failure (SPOF)?::A part of a system whose failure alone causes the whole system to fail.

What is chaos engineering?::Deliberately injecting faults (e.g. randomly killing processes) to build confidence that fault-tolerance mechanisms actually work.

Per the chapter, is "human error" usually the root cause of an incident?::No; the chapter argues it is a symptom of a flawed sociotechnical system, not the true root cause.

What is a blameless postmortem?::An incident review where people share full details without fear of punishment, so the organization can learn the real systemic causes.

What does "linear scalability" mean?::Doubling your resources lets you handle double the load at the same performance.

Name the three classic scaling architectures.::Shared-memory (vertical scaling), shared-disk, and shared-nothing (horizontal scaling).

What is a retry storm, and what can cause a metastable failure?::Timeouts causing clients to resend requests, which increases load further; this feedback loop can push a system into a metastable failure that persists even after the original load spike ends.

Name the three maintainability principles from this chapter.::Operability, simplicity, and evolvability.

What is a materialized view, in the home-timeline case study?::A precomputed, stored result of a query (the user's timeline) that is updated on writes so reads become fast lookups.

What is "fan-out" in the home-timeline example?::The factor by which one post triggers many downstream writes, one per follower's timeline.

## Chapter 3 - Data Models and Query Languages
#flashcards/ddia/ch3

What does it mean for a query language to be declarative?::You specify the result/pattern you want, not the algorithm to compute it; the database optimizer decides how.

What is the "impedance mismatch"?::The awkward translation layer between object-oriented application code and relational tables/rows/columns.

What is the N+1 query problem?::Running one query to fetch N rows, then N more separate queries to fetch related data for each row, instead of one join.

What is normalization, vs. denormalization?
?
Normalization: storing a fact once, referenced by ID elsewhere. Denormalization: duplicating that fact directly into every record that needs it.

Why is "schemaless" a misleading term for document databases?::There is still an implicit schema the application code assumes, it's just enforced on read (schema-on-read), not on write.

What is a star schema's fact table vs. a dimension table?
?
The fact table holds one row per event (e.g. a sale); dimension tables hold the surrounding context (who/what/where/when) referenced by foreign key.

What are the parts of a property graph vertex?::A unique ID, a label, outgoing edges, incoming edges, and key-value properties.

What is a triple store's basic unit of data?::A (subject, predicate, object) statement, e.g. (Jim, likes, bananas).

How is Datalog different from Cypher/SPARQL/SQL?::It builds queries from composable, even recursive, rules that derive virtual tables, rather than direct pattern-matching.

Why is GraphQL more restrictive than Cypher, SPARQL, or SQL?::Its queries come from untrusted client devices, so it deliberately disallows recursive queries and arbitrary search conditions to prevent denial-of-service.

What is event sourcing?::Treating an immutable, append-only log of events as the actual source of truth for a system's state.

What is CQRS?::Command query responsibility segregation: deriving separate, read-optimized materialized views from a write-optimized event log.

Why should event names be in the past tense?::Because an event is a record of something that has already happened and can never be changed, only superseded by a later event.

What is crypto-shredding?::Deleting personal data by destroying the encryption key that protects it, rather than deleting the data itself.

What is one-hot encoding?::Representing a category as one column per possible value, with a 1 in the matching column and 0 everywhere else.

Why does the book say graph data in SQL (31 lines) vs. Cypher (4 lines) matters?::It shows data-model/query-language choice is not just style, it changes how expressible some questions genuinely are.

## Chapter 4 - Storage and Retrieval
#flashcards/ddia/ch4

What is a memtable?::An in-memory, sorted structure holding a storage engine's most recent writes, before they're flushed to disk.

What is an SSTable?::A file of key-value pairs sorted by key, with each key appearing only once.

What is a sparse index?::An index that stores only some keys (e.g. one per block), relying on sort order to locate the rest by scanning nearby.

What is compaction, in an LSM storage engine?::A background process that merges segment files, discarding overwritten or deleted values.

What is a tombstone?::A special deletion record telling compaction to discard a key's earlier values.

What does a Bloom filter tell you, and what can it get wrong?
?
It gives a fast check of whether a key might be in an SSTable. A "definitely absent" result is always correct; a "probably present" result can be a false positive.

What is the core design difference between a B-tree and an LSM-tree?::B-trees overwrite fixed-size pages in place; LSM-trees write immutable, append-only segments that get merged later.

What is a write-ahead log (WAL) for?::An append-only log of pending changes, written before modifying the real B-tree pages, used to recover after a crash.

Why do LSM-trees generally handle higher write throughput than B-trees?::They write large, sequential chunks of data, which disks handle faster than the small, scattered random writes B-trees make when overwriting pages.

What is write amplification?::The ratio of actual bytes written to disk versus the minimum an append-only log alone would require.

What is the core idea of column-oriented storage?::Storing all values of each column contiguously, so a query loads only the columns it actually needs.

What is a data cube (OLAP cube)?::A precomputed grid of aggregates across combinations of dimension values, speeding up common aggregate queries.

What is an inverted index?::A key-value structure mapping each term to a postings list of document IDs that contain it.

What is a vector embedding?::A floating-point array representing a document's position in a semantic similarity space, generated by an embedding model.

What's the difference between an IVF and an HNSW vector index?
?
IVF clusters vectors into partitions and searches only nearby partitions. HNSW uses stacked graph layers, descending from sparse to dense layers toward the nearest match. Both are approximate.

Why is "column-oriented" different from the "wide-column" (column-family) data model?::Wide-column databases (like Bigtable) are actually row-oriented internally; the shared name is a coincidence, not a shared storage mechanism.

## Chapter 5 - Encoding and Evolution
#flashcards/ddia/ch5

What is the difference between backward and forward compatibility?
?
Backward: newer code can read data written by older code. Forward: older code can read data written by newer code.

Why is forward compatibility usually harder to achieve than backward compatibility?::Old code must correctly handle a future format it has never seen, so it can only follow a general "ignore what you don't recognize" rule, not specific handling.

What is a field tag in Protocol Buffers?::A compact numeric alias for a field, used instead of its name in the encoded data; it can never be changed or reused once assigned.

Why can't Avro-encoded data be decoded without the exact writer's schema?::Avro's encoding has no field names, tags, or type markers at all, just concatenated values, so only the exact schema used to write it tells you what each value means.

What is the "data outlives code" principle?::A database can hold values written under many different, older schema/code versions simultaneously, while application code gets fully replaced on each deploy.

Why does the chapter say RPC's "location transparency" goal is fundamentally flawed?::A network call has failure modes (timeouts, unknown outcomes, variable latency) that a local function call simply doesn't have, so disguising it as local hides information the caller needs.

What is idempotence, and why does it matter for retrying network requests?::An idempotent request can be safely retried without duplicating its effect; without it, retrying after a timeout risks performing an action twice.

What is a service mesh?::A combined load-balancing and service-discovery system, deployed as a local sidecar alongside both client and server.

What is durable execution, and what mechanism provides it?::A workflow guarantee of exactly-once effects, achieved by logging every RPC/state change and replaying only the steps not yet completed after a failure.

Why must workflow code in a durable execution framework be deterministic?::Replay assumes identical inputs always produce identical outputs; nondeterministic code (like raw random calls) could diverge from what was originally logged.

What is the difference between a message queue and a topic?::A queue delivers a message to one of its consumers; a topic delivers a copy of the message to every subscriber.

Name one real advantage a message broker has over direct RPC.::Any one of: buffers against an unavailable recipient, auto-redelivers to a crashed consumer, removes the need for service discovery, fans out to multiple recipients, or decouples sender from receiver.

What is the actor model, and why does location transparency work better in it than in RPC?::A concurrency model of isolated actors with private state, communicating via async messages; it already assumes messages can be lost even locally, so remote messaging isn't hiding a difference that doesn't otherwise exist.

## Chapter 6 - Replication
#flashcards/ddia/ch6

What is the difference between the leader and followers in single-leader replication?
?
The leader is the only replica that accepts writes. Followers apply the leader's replication stream and are read-only from the client's point of view.

What is the difference between synchronous and asynchronous replication?::Synchronous: the leader waits for follower confirmation before reporting success. Asynchronous: the leader doesn't wait.

Why does full synchronous replication to all followers not scale?::Any one follower becoming slow or unavailable would block every write, since the leader must wait for all of them to confirm.

What is split brain, and why is it dangerous?::Two nodes both believing they are the leader at once; if both accept writes with no conflict resolution, data is likely to be lost or corrupted.

What is eventual consistency?::The property that replicas converge to the same state if writes stop and enough time passes; "eventually" has no fixed bound.

Name the three consistency guarantees the chapter uses to describe replication-lag anomalies.::Read-your-writes consistency, monotonic reads, and consistent prefix reads.

What makes two writes "concurrent," per the chapter's precise definition?::Neither write was aware of, or built upon, the other at the time it was made; wall-clock timing doesn't matter.

What does "last write wins" actually do when writes are concurrent?::Randomly picks one write as the winner (by timestamp) and silently discards the other, even though both were successfully processed.

What is the biggest downside of multi-leader replication, per the chapter?::It cannot enforce cross-record invariants, like global uniqueness or a non-negative balance, since independent leaders can't coordinate before accepting writes.

What is a sync engine?::A library that captures local edits, sends them to collaborators (or stores them offline), and merges incoming changes into the local copy.

What is the key difference between CRDTs and operational transformation (OT) for merging concurrent edits?
?
OT tracks numeric positions and must transform later operations' indexes to account for earlier concurrent ones. CRDTs anchor operations to unique, immutable IDs, so no transformation step is needed.

What is the quorum condition for leaderless replication, and what does it guarantee?::w + r > n; it guarantees every read overlaps with at least one replica that has seen the most recent successful write.

Name the three mechanisms a leaderless datastore uses to catch a replica back up.::Read repair, hinted handoff, and anti-entropy.

Why is a leaderless system often more resilient to gray failures than a single-leader system?::It doesn't distinguish the normal case from the failure case; querying multiple replicas in parallel already handles a slow node the same way it handles a healthy one.

What is a version vector, and why is it needed with multiple replicas?::A per-replica, per-key set of version numbers; a single shared counter can't tell which replica's writes a value reflects once multiple replicas accept writes concurrently.

## Chapter 7 - Sharding
#flashcards/ddia/ch7

What is the main reason to shard a dataset?::To scale beyond what one node can handle in data volume or write throughput.

What is a partition key?::The field that determines which shard a record belongs to.

What is a hot shard?::A shard carrying disproportionately high load compared to the other shards.

What is the main weakness of key-range sharding?::Writes clustered around nearby keys, like sequential timestamps, all land on the same shard, creating a hot spot.

Why does `hash(key) % N` rebalance poorly?
?
Changing N changes the modulo result for nearly every key at once, forcing most keys to move between nodes whenever a node is added or removed.

How does the fixed-number-of-shards approach avoid the `hash(key) % N` rebalancing problem?
?
It fixes the key-to-shard mapping forever and only changes which node owns which shard, so only whole shards move, never individual keys.

What does "consistent" mean in "consistent hashing"?::A key tends to stay mapped to the same shard, or nearly so, even when the number of shards changes. It has nothing to do with ACID or replica consistency.

Does consistent hashing guarantee even load across shards?::No. It only distributes keys evenly on average; it says nothing about how often any individual key is read or written, so one hot key can still overload its shard.

What specific risk arises from combining automatic rebalancing with automatic failure detection?::An overloaded-but-alive node can be misdiagnosed as failed, triggering a rebalance that overloads other nodes, risking a cascading failure.

What is the difference between a local and a global secondary index?::A local index covers only its own shard's records (cheap writes, scatter-gather reads). A global index is partitioned by indexed value and covers all shards (cheap reads, multi-shard writes).

Name three approaches to request routing described in the chapter.::(1) Contact any node, which forwards to the right one; (2) route all requests through a dedicated routing tier; (3) require clients to know the partitioning scheme themselves.

What role does a coordination service like ZooKeeper play in sharded systems?::It tracks the authoritative mapping of shards to nodes and notifies routing components when that mapping changes.

## Chapter 8 - Transactions
#flashcards/ddia/ch8

What does atomicity actually describe in ACID?::What happens if a fault interrupts a multi-write transaction; the database discards any partial writes so it can safely be retried.

Why is the "C" in ACID not really a database property alone?::It refers to an application-defined invariant, and the database can only enforce invariants declared as schema constraints.

What is a dirty read?::Seeing another transaction's write before that transaction has committed.

What is the difference between a dirty write and a lost update?
?
A dirty write overwrites an uncommitted value from another transaction. A lost update overwrites an already-committed value from a completed read-modify-write cycle, clobbering it without incorporating its change.

What does snapshot isolation guarantee, and what does it use to implement it?::Every transaction reads from one consistent point-in-time view of the database; usually implemented with multiversion concurrency control (MVCC).

What is write skew?::Two transactions read overlapping data and each write to a different object, violating a cross-object invariant neither write alone would break.

Why can't `SELECT FOR UPDATE` prevent a phantom like a meeting-room double-booking?::The search for overlapping bookings returns zero existing rows, so there is nothing yet in the database to attach a lock to.

What is the difference between pessimistic and optimistic concurrency control?
?
Pessimistic (2PL) blocks a transaction the moment a conflict becomes possible. Optimistic (SSI) lets transactions run freely and checks for real conflicts only at commit time, aborting and retrying if one is found.

What must a participant do before it is allowed to vote "yes" in two-phase commit?::Durably write all transaction data to disk and confirm it can commit under any future circumstance; voting yes surrenders its right to unilaterally abort.

Why does a coordinator crash leave a prepared participant "in doubt"?::The participant can no longer abort unilaterally (it voted yes) and cannot safely commit either (another participant may have voted no), so it must wait for the coordinator to recover.

Why does exactly-once message processing not require a distributed transaction across broker and database?::Recording the processed message ID inside the same database transaction as the other writes makes processing idempotent entirely within one system; the broker is only acknowledged after that transaction commits.

## Chapter 9 - The Trouble with Distributed Systems
#flashcards/ddia/ch9

What is a partial failure?::Some parts of a distributed system breaking unpredictably while other parts keep working; the defining difference from a single computer.

Why can't a sender tell whether its request was delivered in an asynchronous network?::The only observation available is "no response yet," which is equally consistent with a lost request, a lost response, a dead node, or a merely slow node.

What is the difference between a time-of-day clock and a monotonic clock?
?
A time-of-day clock reports wall-clock time and can jump forward or backward (NTP resync, leap seconds). A monotonic clock only ever moves forward and is meant for measuring elapsed time, not for comparison across machines.

Why is a clock reading better treated as a confidence interval than a single point in time?::Drift since last sync, NTP server uncertainty, and network round-trip time all contribute error; most clock APIs just don't expose how large that error actually is.

What does Spanner's TrueTime API expose that most clock APIs do not?::An explicit confidence interval (earliest and latest possible time), which Spanner uses to wait out clock uncertainty before committing cross-datacenter transactions.

What is a "zombie" in the context of distributed locks?::A client that lost its lease without realizing it, and still believes it is the current holder.

What is a fencing token, and what does it fix?::A monotonically increasing number issued with each lease; the storage service rejects any write carrying an older token than one already accepted, blocking a zombie's stale write.

Why doesn't STONITH (shooting a suspected zombie node) reliably prevent corruption?::It cannot retract a write the zombie already sent that is merely delayed in the network and arrives after the shutdown.

Why is Byzantine fault tolerance considered out of scope for most systems this book discusses?::In a company-controlled datacenter, nodes aren't expected to lie maliciously, and Byzantine fault tolerance is expensive, needing a supermajority of correctly functioning nodes.

What is the difference between a safety property and a liveness property?
?
A safety property ("nothing bad happens") must hold in every situation the system model allows, and a violation is permanent. A liveness property ("something good eventually happens") is allowed caveats and can still be satisfied later.

Why can't improving clock synchronization alone ever fully solve timestamp-based event ordering?::Synchronization itself depends on network round-trip time, the same unbounded-delay problem the clocks are trying to overcome, so clock error has a floor it cannot be engineered below.

## Chapter 10 - Consistency and Consensus
#flashcards/ddia/ch10

What does linearizability guarantee?::A recency guarantee: once a write completes, every subsequent read, by any client, must see that value or something newer.

What is the key difference between linearizability and serializability?
?
Linearizability is a recency guarantee on a single register (object). Serializability is a transaction isolation guarantee across potentially many objects, matching some valid serial order, but not necessarily matching real-time order.

Does satisfying a quorum condition (w + r > n) guarantee linearizability on a leaderless database?::No. Figure 10-6 shows a concrete execution where quorum overlap holds but a later-starting read still returns an older value than an earlier-completing one.

What does the Attiya-Welch result prove about linearizable operations?::Their response time is provably bounded below by the network's own delay uncertainty; no faster linearizable algorithm can exist, it's a mathematical limit, not an engineering gap.

What is the CAP theorem's actual scope, per the chapter?::Only one consistency model (linearizability) and one fault type (network partitions), which cause under 8% of real incidents; the book calls it of mostly historical interest today.

What is a Lamport clock's timestamp made of, and what does it guarantee?::A (counter, node ID) pair; it gives a total order consistent with causality, but it is not linearizable and cannot by itself determine concurrency.

Why can't Lamport clocks alone implement a fault-tolerant distributed lock?::A node can't be sure its own timestamp is the lowest without hearing from every other node that might propose one; an unreachable node stalls the decision entirely.

Name the four properties a consensus algorithm must satisfy.::Uniform agreement, integrity, validity, and termination (the one liveness property; the other three are safety properties).

Why does fetch-and-add have "a consensus number of 2"?::With two nodes, the one reading the incremented value can safely infer the other won. With three or more, the winner must notify everyone else, and a crash before that notification leaves the rest stuck.

What does the FLP impossibility result actually say?::No deterministic algorithm in the pure asynchronous model (no clocks, no timeouts) can guarantee consensus termination if a node might crash; allowing timeouts or randomness makes consensus solvable in practice.

What is the role of an epoch/ballot/term number in leader-based consensus algorithms?::It ensures only one leader is valid within a given epoch; a higher-epoch leader always prevails over an earlier one, resolving conflicts after a leader election.

Why is service discovery often a poor fit for a coordination service's consensus guarantees?::It mainly needs speed and availability, not linearizability, so a TTL-refreshed cache is usually preferable to paying consensus's cost.

## Chapter 11 - Batch Processing
#flashcards/ddia/ch11

What is "human fault tolerance," per the chapter?::The ability to cheaply fix a buggy batch job by rolling back code and rerunning it, since output is always regenerated from scratch.

What is the primary performance metric for a batch job, as opposed to an online system?::Throughput (how much data processed per unit time), not response time.

Why is the term "shuffle" potentially confusing, per the chapter?::A card shuffle produces randomness; the batch-processing shuffle produces a sorted, grouped order, the opposite effect.

What does a mapper do in MapReduce?::Extracts a key and value from each input record, independently of other records, which is what lets mappers run in parallel.

What does a reducer do in MapReduce?::Processes all values sharing one key, once the shuffle (sort) has grouped them together, needing only local memory for that one key's state.

What is the main architectural difference between a DFS like HDFS and an object store like S3?
?
HDFS can run computation on the node already storing the relevant data block, saving network bandwidth. Object stores generally separate storage from compute, trading bandwidth for independently scalable CPU/memory.

Why can't object stores atomically rename a directory?::There is no real directory concept, only a flat key with slashes as a naming convention; renaming means individually copying and deleting every object under that prefix.

Name three reasons the chapter gives against writing batch output directly into a production database, one record at a time.::Per-record network overhead is far slower than batch throughput; concurrent tasks can overwhelm the database; the all-or-nothing output guarantee is lost once external writes become visible mid-job.

What is a secondary sort, per the chapter?::Arranging records within one key's group in a chosen order (e.g., a user's profile record before their activity events), reusing the shuffle's existing sort mechanism.

Name three reasons dataflow engines (Spark, Flink) outperform chained MapReduce jobs.::Sorting only where needed (not by default every stage); fusing consecutive same-sharding operators into one task; scheduler locality optimizations placing a consuming task on the same machine as its data.

Why does streaming a batch job's output through Kafka not automatically restore its all-or-nothing guarantee?::Consumers must still hide not-yet-finalized data until an explicit "job complete" signal, conceptually like an uncommitted transaction under read-committed isolation.

## Chapter 12 - Stream Processing
#flashcards/ddia/ch12

What is the difference between load balancing and fan-out in messaging?
?
Load balancing delivers each message to exactly one of several consumers, splitting the work. Fan-out delivers each message to every consumer independently, like several batch jobs reading the same file.

Why can't a traditional AMQP/JMS broker support replaying old messages?::Messages are deleted once acknowledged, so there is nothing left on the broker to replay later.

What is an offset in a log-based message broker like Kafka?::A monotonically increasing sequence number per partition; the broker only needs to persist how far each consumer has read, not acknowledge every message individually.

What are the two distinct problems with dual writes to two independently-ordered systems?::A race condition (concurrent writes can land in opposite orders at each system, leaving them silently inconsistent) and a fault-tolerance problem (one write can fail while the other succeeds).

How does change data capture (CDC) fix the dual-write race condition?::The database itself decides the one true write order and records it in its own replication log; every downstream consumer applies changes in that same order.

What is log compaction, and why can CDC use it but event sourcing usually cannot?
?
Log compaction keeps only the latest event per key. CDC events typically carry a full replacement value per key, so this works. Event-sourced events typically express intent, not a full value, so the full history is needed to reconstruct state.

What is the outbox pattern, and why does it avoid dual-write problems?::Writing to a dedicated table exposed to CDC, inside the same transaction as the real write; both writes land in one database under one atomic transaction, not two independently-ordered systems.

What is the difference between event time and processing time?::Event time is when something actually happened (from the event's own timestamp); processing time is when the stream processor happens to handle it, which can lag unpredictably.

Name the three types of stream joins the chapter defines.::Stream-stream (window) join, stream-table join (enrichment), and table-table join (materialized view maintenance).

Why is "effectively-once" a more honest term than "exactly-once" for stream fault tolerance?::A message may genuinely be processed more than once (e.g., after a retry), but the externally visible effect is made indistinguishable from processing it only once.

What hidden assumptions does relying on idempotence for fault tolerance require?::A retry replays the exact same messages in the exact same order; processing is deterministic; no other node concurrently mutates the same state.

## Chapter 13 - A Philosophy of Streaming Systems
#flashcards/ddia/ch13

What is a system of record, per the chapter?::The single authoritative source that every other derived data system (search index, cache, warehouse) traces back to.

How does routing all writes through one system of record, derived via CDC, avoid the dual-write race condition?::That one system alone decides the true write order; every downstream consumer applies changes in that same order, so no two systems can ever disagree about which write came first.

What is the kappa architecture, and how does it differ from the lambda architecture?
?
Kappa runs both historical reprocessing and live event processing through the same engine. Lambda (now mostly abandoned) maintained separate batch and streaming pipelines with duplicated logic.

What is the difference between a federated database and an unbundled database?::Federated databases unify reads across systems via one query interface. Unbundled databases unify writes across systems via CDC/event logs.

What is the end-to-end argument (Saltzer, Reed, Clark 1984)?::A function (like duplicate suppression) can only be completely and correctly implemented by the application at the true endpoints of communication; lower-layer versions are useful only as performance optimizations.

Why can't two-phase commit prevent a duplicate request after an HTTP timeout?::2PC operates between a database and its coordinator; it has no visibility into whether the end user's own client actually received a response, so a client-side retry is invisible to it.

What is the chapter's actual fix for end-to-end duplicate request suppression?::A unique request ID generated in the client itself, passed through every layer, and enforced via a uniqueness constraint at the database.

What is the difference between timeliness and integrity?
?
Timeliness means observing up-to-date state; violations are temporary and self-correcting (just wait and retry). Integrity means absence of corruption; violations are permanent until explicitly detected and repaired.

Why does enforcing a strict uniqueness constraint in a distributed setting require consensus?::When several concurrent requests claim the same value, something must decide which one is accepted and reject the rest, which is exactly the consensus problem.

What is a compensating transaction, and why do airlines overbook flights?::A later corrective fix-up after a constraint was optimistically violated. Airlines accept occasional overbooking (weak timeliness) because the apology cost is cheap, while still preserving integrity (no seat is ever double-assigned without resolution).

Why does the book recommend auditing even mature databases rather than trusting their guarantees blindly?::Even widely-used databases like MySQL and PostgreSQL have shipped real bugs affecting uniqueness constraints and isolation levels; correctness guarantees are probabilistic, not absolute.

## Chapter 14 - Doing the Right Thing
#flashcards/ddia/ch14

What does "algorithmic prison" refer to, per the chapter?::Being systematically excluded from jobs, housing, insurance, and other key aspects of society by automated "no" decisions, with little or no chance to appeal.

Why can a predictive system amplify bias even without being explicitly programmed to?::It infers its own rules from historical data; if that data reflects past discrimination, the system learns and reproduces the same pattern as if it were objective.

Why doesn't removing a protected trait (like race) from a model's input guarantee it's free of discrimination?::Other, seemingly neutral features (like postal code) can correlate strongly with the protected trait, letting the model reconstruct its effect indirectly.

What is the chapter's "data to surveillance" thought experiment?::Substituting the word "surveillance" for "data" in ordinary industry language, to reveal how much less benign the same activity sounds once its real implications are stated plainly.

What is the difference between privacy and secrecy, per the chapter?
?
Privacy is a decision right: the freedom to choose what to reveal, to whom, and in what context. Secrecy means keeping everything hidden; privacy allows selective, context-dependent openness.

What three conditions does genuine consent require, per the chapter's critique?::Genuine understanding, a genuine alternative to agreeing, and genuine negotiation, not a unilaterally imposed term.

What does the GDPR require for consent to count as "freely given"?::Specific, informed, unambiguous consent, refusable without detriment; silence or pre-ticked boxes do not count.

Why does the chapter call "data exhaust" a misleading term?::It implies the data is worthless byproduct, when it is better understood as a valuable asset, or even a form of user labor.

What is a self-reinforcing feedback loop in predictive analytics, per the chapter's credit-score example?::A low score reduces employability, joblessness worsens finances, which further lowers the score, each step making the next one worse.

What is the chapter's Industrial Revolution analogy about?::Both eras delivered real benefits alongside serious, initially unregulated harms; safeguards took time to establish but ultimately benefited society as a whole.

Why does the chapter say organizations must consider all possible future governments, not just today's, when collecting data?::Data collected today could later be compelled, stolen, or exploited by a future regime with different values; installing surveillance-capable infrastructure carries risk beyond the current political context.

