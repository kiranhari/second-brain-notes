---
title: "Designing Data-Intensive Applications - Flashcards"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
tags: [book-notes, flashcards, ddia]
status: in-progress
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
