---
title: "Chapter 12 — Stream Processing"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 12
tags: [book-notes, stream-processing, kafka, cdc, ddia]
status: done
---

# Chapter 12 — Stream Processing

> [!cite] Book reference
> *Designing Data-Intensive Applications*, 2nd Edition — Martin Kleppmann & Chris Riccomini. Chapter 12: "Stream Processing." Source: the user's uploaded file.

> [!summary] One-line takeaway
> A stream is the unbounded, continuously-arriving counterpart to a batch job's bounded input; the two big ideas this chapter builds toward are that a durable, replayable log (not a transient, delete-on-ack queue) is the right foundation for messaging at scale, and that every database write is itself an event, so capturing a database's own change stream (CDC) lets you treat mutable state and an append-only event log as two equivalent views of the same underlying data.

## Prerequisite concepts (read this first if you are new to this topic)

Before reading about stream processing, keep these three ideas clear:

- **Unbounded stream.** Unlike a batch file with a fixed end, a stream is a never-ending flow of events (user clicks, sensor pings, bank transfers) arriving continuously.
- **Append-only log (Ch. 4, 6).** A sequence of records where new events are only added at the end, numbered 0, 1, 2, 3...
- **Pub/Sub (Publish/Subscribe).** A pattern where a *producer* emits messages to a topic without knowing who is listening, and multiple *consumers* can subscribe independently.

## Why this chapter matters

Chapter 11 assumed a bounded, known-size input that a batch job could fully read before producing output. This chapter removes that assumption: real data (user activity, sensor readings, database writes) arrives continuously and never "completes." It builds the vocabulary (producers, consumers, topics, partitions, offsets) and mechanisms (message brokers, log-based brokers, CDC, event sourcing) needed to process that continuous arrival, and closes the book's distributed-systems arc by connecting streams directly back to the replication logs (Chapter 6), consensus (Chapter 10), and derived-data (Chapter 1) ideas from earlier chapters.

## Direct quotes from the book

> [!quote] On why streams exist
> "In reality, a lot of data is unbounded because it arrives gradually over time... Unless you go out of business, this process never ends, so the dataset is never 'complete' in any meaningful way."

> [!quote] On the deep connection between databases and streams
> "There is no fundamental need to keep a database at all; the log contains all the information there is. The only reason for storing the database (i.e., the current end-of-the-log) is performance of retrieval operations." — Jim Gray and Andreas Reuter, 1992

> [!quote] On why dual writes are dangerous
> "The two systems are now permanently inconsistent with each other, even though no error occurred."

> [!quote] On the honest name for "exactly-once" semantics
> "This principle is known as exactly-once semantics, although effectively-once would be a more descriptive term."

## The chapter in full (so you never need to re-read it)

### From batch to stream: why unbounded data needs a different model

Batch processing (Chapter 11) assumes bounded input — MapReduce's central sorting step literally cannot start producing output until it has seen every record, since the very last record read could turn out to need to be the very first one written. Real-world data mostly isn't bounded at all: it keeps arriving as long as the business keeps operating. Batch systems cope by artificially chopping an endless stream into fixed-duration slices (a day, an hour), but this introduces an unavoidable trade-off between freshness and overhead — daily batches mean a full day's delay before changes show up anywhere. Pushing the slice duration down (seconds, or abandoning fixed slices altogether and processing each event the moment it happens) is exactly the idea behind stream processing.

### Transmitting event streams

An **event** is a stream's unit of data — the same concept as a batch "record," just incrementally arriving rather than sitting in a finished file: a small, immutable, timestamped fact about something that happened. An event is **generated once by a producer** and **potentially processed by multiple consumers**, grouped into a **topic** (the streaming analogue of a filename). The naive approach — a producer writes to a datastore, consumers poll it periodically — is essentially what a daily batch job already does, and polling becomes expensive precisely because of the tension the book names directly: the more often you poll, the lower the fraction of polls that actually find anything new, so overhead rises as latency falls. This motivates **push-based notification**, which is what dedicated messaging systems exist to provide; ordinary databases have historically supported this poorly (relational triggers are limited and were "somewhat of an afterthought").

**Messaging systems** generalize a Unix pipe or TCP connection (strictly one producer, one consumer) to allow many producers and many consumers on a shared topic. Two questions distinguish different systems' designs:
- **What happens if producers outpace consumers?** Three options: drop messages, buffer them in a queue (and if so, what happens when the queue outgrows memory — does it spill to disk, and what's the performance/durability trade-off of that?), or apply **backpressure** (block the producer, as TCP and Unix pipes do with their small fixed buffers).
- **What happens if a node crashes?** As with databases, durability generally costs something (disk writes, replication), and whether that cost is worth paying depends entirely on the application — an occasional dropped sensor reading is usually harmless (a fresh reading follows shortly), but a dropped event in a counting pipeline directly corrupts a count, and worse, large-scale message loss in a metrics pipeline can go unnoticed for a long time.

**Direct producer-to-consumer messaging** (UDP multicast for low-latency stock feeds, brokerless libraries like ZeroMQ, unreliable-by-design metrics agents like StatsD, or webhooks) works well in its narrow niche but pushes fault-tolerance entirely onto application code, and generally assumes both producer and consumer are continuously online — an offline consumer simply misses whatever was sent while it was down.

**Message brokers** (RabbitMQ, ActiveMQ, Google Cloud Pub/Sub, standardized by JMS/AMQP) centralize durability and client churn-tolerance into a server, essentially "a kind of database optimized for message streams." Despite some genuine overlap with databases (some brokers even support two-phase commit via XA/JTA), the book highlights real practical differences: brokers typically delete a message once delivered (unsuitable for long-term storage), assume short queues (a long backlog degrades per-message latency and overall throughput), support only coarse topic-matching rather than rich queries, and notify clients of new data rather than requiring clients to re-poll for a changed query result.

**Multiple-consumer patterns**: **load balancing** (each message goes to exactly one of several consumers sharing the work — useful when messages are individually expensive to process) versus **fan-out** (every message goes to every consumer independently, the streaming analogue of several batch jobs reading the same input file). Kafka's **consumer groups** combine both: load-balanced within a group, fanned-out across groups. **Acknowledgments** let a broker know a message was fully processed so it can be safely removed; an unacknowledged message (timeout, crashed consumer) gets redelivered — but combined with load balancing, this redelivery can genuinely reorder messages relative to how they were sent (Figure 12-2: a crashed consumer's unacknowledged message gets redelivered to a different consumer later, out of order with subsequent messages that consumer already processed). A **poison message** (e.g. malformed JSON missing a required key) that reliably crashes whichever consumer receives it can loop forever under strict-ordering redelivery, or waste resources under reordering-permitted redelivery — **dead letter queues (DLQs)** exist specifically to move such permanently-failing messages aside so the rest of the stream keeps flowing, with monitoring on the DLQ itself treating any arrival there as an error worth investigating.

### Log-based message brokers

Traditional JMS/AMQP brokers inherited a "transient messaging" mindset — a message is deleted once acknowledged, so you cannot rerun a consumer and expect the same result, and a newly added consumer only sees messages sent after it registered. This is the opposite of how databases and files behave, where data is retained until explicitly deleted and a new client can read arbitrarily far back in history. **Log-based message brokers** (Kafka, Amazon Kinesis) deliberately hybridize the two: a **log** is simply an append-only sequence of records on disk (the same structural idea as Chapter 4's log-structured storage, Chapter 6's replication logs, and Chapter 10's consensus logs); a producer appends, a consumer reads sequentially and waits for new appends once caught up (conceptually `tail -f`). To scale past one disk's throughput, the log is **sharded** (Kafka calls a shard a **partition**), with a monotonically increasing **offset** assigned per-message within each partition — messages within one partition are totally ordered; there is **no ordering guarantee across partitions** at all, so anything requiring strict ordering (e.g. all events for one user) must be routed to the same partition via a chosen partition key.

Compared to traditional brokers: fan-out is essentially free, since reading doesn't delete anything, so independent consumers never interfere with each other; load balancing becomes coarse-grained (whole partitions assigned to consumer nodes, rather than individual messages), which caps parallelism at the partition count and risks **head-of-line blocking** (one slow message held up by nothing, but holding up everything behind it in its partition) — the book's own trade-off framing: when messages are expensive to process individually and ordering doesn't matter much, prefer JMS/AMQP-style load balancing; when throughput is high, each message is cheap, and ordering matters, the log-based approach wins (though Kafka's own consumer-groups feature has since blurred this distinction by supporting both patterns). **Consumer offsets** mirror a database's own replication log sequence number exactly: the broker only needs to periodically persist "how far has this consumer gotten," not acknowledge every single message individually, which is a major source of log-based brokers' throughput advantage — the trade-off is that a crashed-and-restarted consumer resumes from its last *persisted* offset, potentially reprocessing a few already-seen messages.

Since disk space is finite, old log **segments** eventually get deleted or archived, making the log a very large (but still bounded) **circular buffer**: a back-of-the-envelope calculation in the book shows a single modern 20 TB drive at full sequential write speed (~250 MB/s) still buffers roughly 22 hours of data before anything needs deleting — and real deployments, running well under peak write bandwidth, typically retain days or weeks. A consumer that falls behind far enough to point at an already-deleted segment simply misses those messages — this is the log-based approach's specific variant of "buffering," distinct from the drop/buffer/backpressure taxonomy introduced earlier. Because that buffer is so large, operators generally have ample time to notice and fix a lagging consumer before data is actually lost, and — crucially — one badly-behaving consumer falling behind doesn't disrupt any other consumer, a genuine operational advantage over traditional brokers (where forgotten, abandoned queues silently accumulate and consume broker memory). Because reading a log-based broker is non-destructive, **replaying old messages** is trivial and safe: just start a new consumer copy at an older offset and reprocess into a different output location, as many times as you like with different processing logic — which is exactly what makes log-based messaging feel much more like Chapter 11's batch processing (repeatable, experimentation-friendly) than traditional message queues.

### Databases and streams: CDC

Every database write is itself an event. A replication log (Chapter 6) is literally a stream of write events the leader produces as it processes transactions, and followers apply that same stream deterministically — directly reusing the state-machine-replication principle from Chapter 10's shared logs.

**The problem this chapter sets up to solve**: most nontrivial applications combine several specialized systems (an OLTP database, a cache, a search index, a data warehouse), each holding its own copy of roughly the same data, optimized differently. Keeping these copies in sync is traditionally done via periodic batch ETL dumps (slow) or **dual writes** — application code explicitly writing to each system on every change. Dual writes have two serious, distinct problems: a genuine **race condition** (Figure 12-4: two concurrent updates to the same item can be applied in opposite orders by two independently-leadered systems, leaving them permanently, silently inconsistent with each other, with no error ever raised) and an ordinary **fault-tolerance problem** (one write succeeds, the other fails, and reconciling them is the expensive atomic-commit problem from Chapter 8). The root cause in both cases: there isn't really a single leader determining a single, globally-agreed write order across the two systems.

**Change data capture (CDC)** fixes this by making one system (the database) the genuine, sole leader, and turning every other system into a follower of it — Figure 12-5 shows this directly resolving Figure 12-4's race: the database itself decides the true order of the two concurrent writes, records that order in its own replication log, and every downstream consumer (search index, data warehouse, anything else) applies changes in that same, now-unambiguous order. Historically, replication logs were treated as a private implementation detail, not a documented public interface — CDC is the name for the more recent practice of deliberately observing and exposing that change stream so other systems can consume it. The Debezium project (with connectors for MySQL, PostgreSQL, Oracle, SQL Server, Cassandra, and more) is the book's named reference implementation; a log-based broker is a natural transport layer for CDC events specifically because it preserves ordering, unlike a reordering-capable traditional queue. CDC is normally asynchronous (the source database doesn't wait on consumers before committing), which is operationally convenient (a slow downstream consumer doesn't slow the system of record) but inherits every replication-lag problem from Chapter 6.

Two practical wrinkles the chapter addresses directly: (1) **initial snapshots** — a bounded change log alone can't rebuild a *brand-new* derived system like a fresh full-text index, since it's missing everything that predates the log's retention window, so you need a point-in-time consistent snapshot tied to a specific log offset, then apply changes from that offset forward (Debezium uses Netflix's DBLog watermarking algorithm for this); and (2) **log compaction**, reusing the exact same idea from Chapter 4's log-structured storage engines — if every CDC event carries a full replacement value for a primary key, a background process can discard all but the most recent event per key, so a compacted CDC topic's disk footprint depends only on current database size, not total historical write volume, and a brand-new consumer can rebuild a full copy of the database by scanning the compacted log from offset 0, with no separate snapshot step required at all. Even eventually-consistent, quorum-based databases like Cassandra have grown CDC support, though it's architecturally awkward there precisely because there's no single leader/log to subscribe to — Cassandra sidesteps this by exposing each node's own raw log segments and leaving stream-merging to the consumer.

**CDC vs. event sourcing**: closely related but operating at different abstraction levels. CDC extracts a low-level change log from a database the application still treats as ordinarily mutable — the order of extracted writes faithfully matches the order they actually happened, which is exactly what avoids Figure 12-4's race. **Event sourcing** instead makes immutable, application-level events (reflecting *user intent*, not low-level row mutations) the primary system of record from the start, with updates/deletes to the event log itself discouraged or forbidden. CDC is far easier to retrofit onto an existing mutable-database application; event sourcing is a bigger, more deliberate architectural commitment, discussed fully back in Chapter 3.

**CDC and schema ownership**: in a microservices architecture, a service's database is normally a private implementation detail — only that service's own public API is a contract other teams depend on. CDC breaks this isolation by turning the *database schema itself* into an implicit, shared public contract: dropping a column can silently break every downstream CDC consumer, risking a customer-facing outage, not merely an internal data-warehouse hiccup. The **outbox pattern** — writing to a dedicated, deliberately-stable outbox table (with its own schema, decoupled from the internal domain model) inside the same transaction as the real write, and exposing only the outbox table to CDC — is the chapter's named fix. It is, frankly, still a form of dual write, but a safe one, because both writes land in the *same* database, inside one atomic transaction, sidestepping the original dual-write race and fault-tolerance problems entirely. The trade-off: developers must maintain an explicit internal-to-outbox transformation, and the outbox adds extra write volume to the database.

### State, streams, and immutability

The chapter frames mutable state and an append-only changelog as "two sides of the same coin": any piece of state that changes is, definitionally, the accumulated result of some sequence of events, whether or not you ever bothered to record that sequence explicitly. The book even offers a (admittedly limited) calculus analogy: application state is what you get by *integrating* an event stream over time, and a changelog is what you get by *differentiating* state over time (Figure 12-7) — Jim Gray and Andreas Reuter's 1992 observation, quoted directly, makes the strong version of this claim: a database isn't fundamentally necessary at all, only convenient, since the log already contains everything; the "database" is just a performance-optimized cache of "the current end of the log."

This immutability framing isn't new — double-entry bookkeeping has worked this way for centuries: accountants never erase a mistaken ledger entry, they append a compensating correction, preserving the full, honest history for audit purposes. The chapter draws out several concrete advantages of treating events as the true source of record: easier post-incident diagnosis (an append-only audit trail of exactly what happened, versus destructively-overwritten data that's lost once overwritten); capturing more information than current-state snapshots alone would (a shopping-cart add-then-remove is invisible to order fulfillment but can be genuinely valuable for analytics); and the ability to **derive multiple independent read-optimized views from one shared event log** — directly reusing Chapter 3's event-sourcing/CQRS idea, and explicitly dissolving the traditional normalization-vs-denormalization debate, since a write-optimized log can feed as many differently-denormalized read views as you need, each kept consistent by its own translation process (the book's own earlier social-network-timeline fan-out example, from Chapter 2, is one instance of exactly this pattern). This multi-view flexibility also smooths schema evolution: a new feature's read-optimized view can be built fresh, alongside existing systems, rather than requiring a risky in-place migration — and old views can simply be retired once nothing reads them anymore.

**CQRS's real cost**: consumers of the event log are normally asynchronous, so a user can write, then immediately read a derived view and not yet see their own write — the same "reading your own writes" problem from Chapter 6's replication-lag discussion. On the upside, event sourcing genuinely simplifies some concurrency control: if a user action is modeled as one self-contained event, the only required write is a single atomic log append, and if the log and derived state are sharded identically, a single-threaded log consumer processes events strictly serially with zero concurrency control needed at all — the log itself has already defined the one true serial order, directly reusing Chapter 8's "actual serial execution" idea.

**Limitations of immutability**: keeping every change forever is far more tractable for append-heavy, rarely-updated workloads than for high-churn ones, where history can balloon and compaction/garbage-collection performance becomes operationally critical. More fundamentally, legal and regulatory requirements (GDPR's right to erasure) sometimes demand true deletion, not just "appending a tombstone event" — and genuinely deleting data that may have been copied to backups, replicas, or even just left behind by copy-on-write storage internals is, per the book, "surprisingly hard." **Crypto-shredding** (encrypt data you might need to delete later, then simply discard the encryption key when the time comes) is one practical workaround, though it really just relocates the mutability problem from the bulk data itself to the (much smaller) key store, and forces an upfront design decision about which records share an encryption key, since shredding is all-or-nothing per key.

### Processing streams

Once you have a stream, there are three broad things you can do with it: write it into a queryable storage system (the streaming analogue of Chapter 11's batch use cases); push it to a human (alerts, dashboards); or feed it through one or more **stream processors** (also called operators or jobs) to produce further derived streams, closely paralleling Unix pipelines and MapReduce jobs — read-only input, append-only output, similar sharding/parallelization patterns. **The one fundamental difference**: a stream never ends. This single fact cascades into real consequences: sort-merge joins (Chapter 11) become meaningless, since sorting requires seeing the entire input first; and fault tolerance can no longer rely on "just restart the whole job from the beginning," since a stream job may have already run for years.

**Uses of stream processing** span a spectrum: **complex event processing (CEP)** (fraud detection, algorithmic trading, factory-floor monitoring, military threat detection) searches for specific, often sophisticated *patterns of events*, inverting the normal database relationship — instead of transient queries searching persistent data, CEP engines store *queries* long-term and check each incoming event against all of them. **Stream analytics** leans less toward specific event-sequence detection and more toward aggregate statistics (event rates, rolling averages, trend/anomaly comparisons against prior periods) computed over fixed **windows**; it sometimes uses genuinely approximate algorithms (Bloom filters, HyperLogLog cardinality estimation, streaming percentile estimators) purely as a memory/performance optimization — the book is explicit that this is an optional implementation choice, not an inherent property of stream processing itself ("there is nothing inherently approximate about stream processing"). **Maintaining materialized views** differs from the first two in a crucial way: it usually needs a window stretching back to "the beginning of time," not a limited recent window, which runs counter to many analytics-oriented frameworks' built-in assumptions (Kafka Streams and ksqlDB, building on log compaction, are named as well suited for this specific pattern). This motivates **incremental view maintenance (IVM)**: rather than a database periodically, wastefully recomputing an entire materialized view from scratch (poor efficiency, poor freshness), IVM systems (Materialize, RisingWave, ClickHouse, Feldera) translate a SQL query into incrementally-updatable operators that only recompute what actually changed when new events arrive, buffering recent events in memory and periodically folding them into on-disk state. Related niche uses include **stream search** (continually matching a stream of documents against many stored queries, inverting conventional search-engine indexing, as in Elasticsearch's percolator feature) and the relationship (and real differences) between event-driven/actor-style message passing and genuine stream processing: actor frameworks are primarily a concurrency-management mechanism, their messages are typically ephemeral and one-to-one rather than durable and multi-subscriber, and actors can form arbitrary (even cyclic) communication graphs, whereas stream processors are normally wired into well-defined, acyclic pipelines.

### Reasoning about time

A batch job naturally uses each event's own embedded timestamp, never the processing machine's wall clock, since a year of history might be crunched in minutes — processing-machine time is simply irrelevant to the data's own timeline, and using embedded timestamps keeps reprocessing deterministic. Many stream frameworks instead default to **processing time** (the local system clock at the moment of processing), which is simple and fine when processing lag is negligible, but actively misleading once it isn't. **Event time vs. processing time** is the chapter's central distinction here: processing can be delayed for all sorts of reasons (queueing, network faults, broker/processor contention, a consumer restart, deliberate reprocessing after a bugfix), and message arrival order across different producers is not guaranteed to match the true order events occurred in — the book's own analogy: watching the *Star Wars* films in release order (IV, V, VI, then I, II, III, then VII-IX) gives you a viewing order that doesn't match the story's internal chronological order; humans adapt to this instinctively, but stream-processing code has to be deliberately written to handle the equivalent timing/ordering mismatch. Confusing the two concretely corrupts data: Figure 12-8 shows that measuring request rate by *processing* time, rather than event time, makes a brief stream-processor restart (which queues up a backlog, then rapidly drains it) look like a genuine traffic spike, even though the true, event-time request rate never actually changed.

**Straggler events** are the event-time model's own hard problem: you can never be fully certain you've seen every event belonging to a given time window, since some may simply still be in flight. Declaring a window "done" after a timeout risks missing genuinely-delayed stragglers; the two named options are to simply drop stragglers (tracking the drop rate as a metric worth alerting on) or to publish an explicit **correction** (an updated, and possibly retracted, value for that window once stragglers do arrive). **Whose clock, exactly?** compounds this further for client-originated events (e.g. a mobile app that buffers locally while offline and sends hours or days later): the user's own device clock is the *meaningful* timestamp but can't be trusted (easily, even deliberately, misconfigured), while the server's own receipt-time clock is reliable but describes the wrong moment entirely. The book's practical fix: log three distinct timestamps (device-clock event time, device-clock send time, server-clock receive time), then estimate device-clock skew as (server receive time − device send time) and apply that estimated offset back onto the event's own claimed timestamp — assuming negligible network delay and a device clock offset that stays constant between the event and its eventual send.

**Window types**, all used for aggregations like counting or averaging: **tumbling** (fixed-length, non-overlapping — every event belongs to exactly one window, found by simply rounding its timestamp down); **hopping** (fixed-length but overlapping, for smoothing — implementable as an aggregation over several adjacent tumbling windows); **sliding** (all events within some fixed interval of *each other*, not aligned to any fixed boundary — requires buffering a time-sorted window of events and evicting expired ones); and **session windows** (no fixed duration at all — grouped per-user by activity proximity, closing after some period of inactivity, the standard mechanism for web-analytics sessionization). Fixed-size aggregation state (a single running counter) costs nothing extra as a window grows, but sliding windows and stream joins (next section) require buffering actual events until a window closes, so large windows or high-throughput streams can genuinely strain a stream processor's memory/disk capacity.

### Stream joins

Streaming generalizes Chapter 11's batch joins to the incremental, never-finished case, split into three distinct patterns:
- **Stream–stream (window) join**: both inputs are activity-event streams connected by a shared key (e.g. a session ID linking a search event to a later click event), within some bounded time window (the click might never come, or might come days later — the book's own example picks a one-hour join window). The processor must maintain an index of recent events per key on *both* sides, since a match might arrive from either direction first (click-before-search is possible under variable network delay). Critically, embedding search details directly inside the click event is explicitly *not* equivalent to a true join — that approach only captures clicked results, silently losing the no-click cases needed for an honest click-through-rate calculation.
- **Stream–table join (stream enrichment)**: one input is an activity-event stream, the other a (CDC-fed) database changelog kept as a local, continuously-updated copy inside the stream processor — a **hash join**, since the local copy is typically an in-memory hash table (or local-disk index, if too large for memory). This avoids the slow, database-overloading remote-lookup-per-event problem the chapter already flagged for batch joins in Chapter 11. The key structural difference from a stream-stream join: the table side's "window" conceptually reaches all the way back to the beginning of time (any historical profile update is still relevant), whereas the activity-event side typically has no window requirement at all.
- **Table–table join (materialized view maintenance)**: both inputs are changelogs (e.g. posts and follow-relationships, in the book's own social-timeline example), and the processor maintains the join's *result* as a continuously-updated materialized view (a per-user timeline "inbox"), equivalent to incrementally maintaining the SQL query `SELECT ... FROM posts JOIN follows ... GROUP BY follower_id`. The chapter offers a genuinely elegant mathematical framing here: if a stream is the derivative of a table (per Figure 12-7), and a join of two tables u and v is their product u·v, then the *stream of changes to the materialized join* follows the ordinary product rule (u·v)′ = u′v + uv′ — every post change gets joined against the *current* set of followers, and every follow-relationship change gets joined against the *current* set of posts.

**Time dependence of joins** is the cross-cutting hard problem all three share: event ordering is only guaranteed within a single Kafka partition, never across different streams or partitions, so if a profile update and a dependent activity event happen to arrive "around the same time" from different streams, which version of the state do you actually join against? This is nondeterminism in the strict sense — rerunning the identical job on identical input is not guaranteed to produce the identical result, since interleaving order can differ between runs. Data warehouses have a long-standing name and fix for exactly this problem: a **slowly changing dimension (SCD)**, where each version of a joined record (e.g. a given historical tax rate) gets its own unique, immutable identifier that the dependent record (e.g. an invoice) explicitly references at creation time, making the join fully deterministic — at the cost of losing log compaction's ability to discard old versions, since every historical version must now be retained. Denormalizing the needed value directly into each event at write time (e.g. baking the applicable tax rate straight into each sale event) is the chapter's named alternative.

### Fault tolerance

Batch processing's fault-tolerance trick — silently discard a failed task's partial output, retry it, and make the final result indistinguishable from a run with no failures at all (**exactly-once semantics**, which the chapter is careful to relabel as the more honest **"effectively-once"**) — doesn't translate directly to streams, since "wait until the whole job finishes, then reveal output" isn't an option for a job that, by definition, never finishes.

Two structurally different approaches reproduce the same effect within a stream processing framework's own boundaries: **microbatching** (Spark Streaming's approach — chop the stream into small, roughly one-second batches and treat each like a miniature batch job, trading smaller batches' higher scheduling overhead against larger batches' added end-to-end latency; this also implicitly imposes a processing-time tumbling window equal to the batch size, unless the job explicitly carries state across batch boundaries) and **periodic checkpointing** (Flink's approach — durably snapshot operator state at intervals marked by barriers flowing through the stream, without forcing any particular fixed window size; on crash, restart from the last checkpoint and discard whatever was produced since). Both genuinely achieve exactly-once *within* the processing framework's own boundary — but the instant output crosses that boundary (a database write, an externally-published message, a sent email), the framework can no longer transparently discard a failed attempt's side effect, since that side effect has already, irrevocably, happened in the outside world.

Two concrete fixes for that boundary-crossing problem: **atomic commit** (the same distributed-transaction idea from Chapter 8, but implemented far more cheaply than general-purpose XA precisely because the transaction stays entirely internal to one stream-processing framework's own state changes and messaging, rather than spanning arbitrary heterogeneous external systems — Google Cloud Dataflow, VoltDB, and Kafka all use variants of this restricted-but-efficient approach); and **idempotence** — designing (or retrofitting, via extra metadata like a persistent message offset attached to every downstream write) an operation so that applying it twice has the same observable effect as applying it once. Idempotence, however, carries real hidden assumptions: a retried task must replay the *exact same* messages in the *exact same* order (which a log-based broker, but not every broker, naturally guarantees), the processing logic itself must be fully deterministic, and no other node may concurrently mutate the same piece of state — and failing over between processing nodes may still require fencing (Chapter 9) to keep a zombie node, mistakenly still believing itself active, from corrupting state out from under its own replacement.

**Rebuilding state after a failure** is the final piece: any stateful stream operation (windowed aggregates, join indexes) needs its accumulated state to survive a crash somehow. Options include a remote, replicated datastore (simple, but a per-event remote query can be slow); periodic replication of local state to durable storage (Flink's own snapshot-to-DFS approach, or Kafka Streams' trick of replicating state changes into a dedicated, log-compacted Kafka topic — essentially self-applied CDC); fully redundant processing of every input on multiple nodes simultaneously (VoltDB's deterministic-replication approach, reusing Chapter 8's "actual serial execution" idea); or, in some cases, no explicit replication at all, if the state itself can simply be cheaply rebuilt by replaying the relevant portion of the input stream (a short aggregation window, or a CDC-fed local database replica rebuildable from a log-compacted changelog). Which of these is actually fastest and most practical is explicitly framework- and infrastructure-dependent, and the book notes the trade-off may well keep shifting as storage and networking hardware continue to evolve.

### Summary

The chapter's own closing framing is worth internalizing directly: stream processing is "very much like" Chapter 11's batch processing, just applied continuously to unbounded data rather than once to a fixed input — message brokers and event logs are the streaming world's equivalent of a filesystem. Two broker architectures were compared in depth (AMQP/JMS-style individual-message assignment-and-deletion vs. Kafka-style sharded, offset-tracked, retained logs), three distinct sources of streams were discussed (raw activity/sensor events, and database writes captured via CDC or event sourcing), three distinct join patterns were defined (stream-stream, stream-table, table-table), and the event-time/processing-time distinction plus several concrete fault-tolerance mechanisms (microbatching, checkpointing, atomic commit, idempotence) were all developed to make continuous, never-ending processing behave as reliably as its bounded batch counterpart.

## Core concepts (quick-scan version)

| Term | One-line definition |
|---|---|
| Event | A small, immutable, timestamped record of something that happened; the streaming analogue of a batch "record" |
| Topic | A named grouping of related events (the streaming analogue of a filename) |
| Backpressure | Blocking a producer from sending more until the consumer catches up |
| Load balancing (messaging) | Each message delivered to exactly one of several consumers sharing the work |
| Fan-out (messaging) | Each message delivered to every consumer independently |
| Dead letter queue (DLQ) | A side queue for messages that repeatedly fail processing, to unblock the main stream |
| Log-based message broker | Kafka/Kinesis-style durable, append-only, offset-tracked, replayable broker |
| Partition (shard) | A single append-only log within a topic; total order within it, none across partitions |
| Offset | A monotonically increasing per-partition sequence number, tracked per consumer |
| Change data capture (CDC) | Observing and streaming a database's own change log to keep other systems in sync |
| Outbox pattern | A dedicated, stable table exposed to CDC, decoupling internal schema from the public change stream |
| Log compaction | Keeping only the latest event per key, letting disk usage track current data size, not total history |
| Event sourcing | Modeling application state as derived from an immutable, application-level event log |
| Complex event processing (CEP) | Searching a stream for specific patterns of events, using long-lived stored queries |
| Stream analytics | Aggregating/statistics over windows of a stream (rates, rolling averages, trend detection) |
| Incremental view maintenance (IVM) | Recomputing only what changed in a materialized view, not the whole view, on each update |
| Event time vs. processing time | When an event actually happened vs. when it happened to be processed |
| Straggler event | An event arriving after its time window was already declared complete |
| Tumbling / hopping / sliding / session window | Four distinct ways of grouping events by time for aggregation |
| Exactly-once ("effectively-once") semantics | Output as if every event were processed exactly once, despite retries |
| Idempotence | An operation that has the same effect whether applied once or many times |

## Explain it simply (the Feynman test)

Think of **traditional message queues** like a post office that shreds each letter the second you sign for it: great for handing out tasks, useless if you realize your code had a bug yesterday and want to re-read yesterday's mail. A **log-based broker** (like Kafka) is like a **DVR or security camera tape**: every event is written to a numbered slot (`offset`), and reading it just moves your personal bookmark forward. Want to test a brand-new analytics service on last week's events? Just rewind the bookmark to offset 0 and replay!

**Dual writes** are like trying to write the exact same sentence simultaneously in two notebooks with two pens: if someone bumps your arm (network delay) or you drop one pen (crash), the notebooks end up out of sync forever. **Change Data Capture (CDC)** fixes this: write *only* to Notebook 1 (your database), and have a photocopier automatically mirror every new line from Notebook 1's log into Notebook 2 (search index, cache, warehouse) in the exact same order.

## First-principles breakdown

**Claim: "CDC and event sourcing are basically the same idea."** Decompose what each actually commits to as its *primary* representation of truth. CDC's primary representation remains the ordinary, mutable database — the event stream is a faithfully-extracted *side effect* of that database's own internal write order, derived after the fact from its replication log. Event sourcing inverts this entirely: the immutable event log *is* the primary representation, and the mutable "current state" view is the derived, secondary artifact, rebuildable at will. This distinction has a concrete, load-bearing consequence the chapter names directly: because a CDC event typically carries a full replacement value per key, log compaction can safely discard everything but the latest event per key, recovering disk space proportional to current data size. Event-sourced events, by contrast, usually encode *intent* ("user clicked follow"), not a full replacement state, so no single later event supersedes an earlier one the way a CDC update does — you generally need the complete history to reconstruct current state, and ordinary key-based log compaction simply doesn't apply. The deeper principle: whether compaction is even possible depends entirely on whether your events are "idempotent snapshots of the full current value" or "deltas/intents requiring the full history to interpret" — a genuinely different design decision wearing a similar-looking "append-only log" costume.

**Claim: "Exactly-once processing means a message is processed exactly one time."** This is literally false by the book's own admission, and worth rebuilding carefully rather than taken at face value. What is actually achievable, mechanically, is this: a message may genuinely be processed more than once (a retried task after a crash, a replayed microbatch), but the *externally visible effect* of that reprocessing is made indistinguishable from single processing — either by discarding a failed attempt's output before it ever becomes externally visible (checkpointing, atomic commit), or by making the operation itself idempotent so a second application is a harmless no-op. Neither mechanism actually prevents the underlying *attempt* from happening twice; both only control whether that double attempt is *observable* downstream. This is exactly why the book insists "effectively-once" is the more honest name: the guarantee being provided is about observable effect, not about literal execution count, and conflating the two leads directly to the false intuition that "exactly-once" could ever mean "runs only once, guaranteed" — a guarantee that, per the FLP-adjacent reasoning from Chapter 9's network-uncertainty discussion, cannot actually be made in an asynchronous system where you can never be fully certain whether a prior attempt's result already escaped to the outside world.

## Visual representation

![Figure 12-1: load balancing vs. fan-out](Images/Ch12-Figure-12-1-load-balancing-fanout.png)
*The book's own Figure 12-1 — load balancing splits messages across consumers; fan-out delivers every message to every consumer independently.*

![Figure 12-3: a log-based message broker's partitions and offsets](Images/Ch12-Figure-12-3-log-based-broker.png)
*The book's own Figure 12-3 — producers append to a topic's partition files; consumer groups track their own per-partition offsets.*

![Figure 12-4: the dual-write race condition](Images/Ch12-Figure-12-4-dual-write-race.png)
*The book's own Figure 12-4 — two concurrent writes land in opposite orders at two independently-leadered systems, leaving them silently, permanently inconsistent.*

![Figure 12-5: CDC resolving the dual-write race](Images/Ch12-Figure-12-5-cdc.png)
*The book's own Figure 12-5 — the database itself decides the true write order and propagates it, in that order, to every downstream consumer.*

![Figure 12-8: processing-time windowing artifact](Images/Ch12-Figure-12-8-processing-time-artifact.png)
*The book's own Figure 12-8 — a brief stream-processor restart makes the true, steady request rate look like a sudden spike, purely because the window was measured by processing time instead of event time.*

```mermaid
flowchart TD
    A["Database write happens"] --> B["Captured in the database's own replication log"]
    B --> C["CDC connector (e.g. Debezium) streams it out"]
    C --> D["Log-based broker (Kafka), ordering preserved"]
    D --> E["Search index consumer"]
    D --> F["Data warehouse consumer"]
    D --> G["Cache invalidation consumer"]
    D --> H["Stream processor (joins, aggregates)"]
```

```mermaid
flowchart LR
    A["Stream-stream join"] -->|"Bounded time window,\nboth sides are event streams"| A1["e.g. search + click,\nclick-through rate"]
    B["Stream-table join"] -->|"Window reaches 'beginning of time'\non the table side"| B1["e.g. activity events\nenriched with user profile"]
    C["Table-table join"] -->|"Both sides are changelogs,\nmaintains a materialized view"| C1["e.g. posts join follows\n= home timeline cache"]
```

## Worked example — built directly in your vault

See [[Chapter 12 - CDC Dual-Write Race Simulation]] for a small, runnable Python simulation reproducing the exact dual-write race condition Figure 12-4 describes (two concurrent writes landing in opposite orders at two independently-ordered systems), and showing how routing both writes through a single ordered log (the CDC fix in Figure 12-5) makes every downstream consumer agree on the same final value.

## Real-world implementation guide

When building event-driven or streaming pipelines:

1. **Replace dual writes with CDC or the Outbox Pattern.** Never do `await db.save(user); await search.index(user);` in application code if consistency matters. Write to an `outbox` table in the same DB transaction, and stream it out with Debezium (or poll it).
2. **Always window metrics by `event_time`, not `processing_time`.** Otherwise, restarting a crashed consumer will create a fake traffic spike in your charts.
3. **Choose your broker by access pattern:** use a task queue (RabbitMQ / SQS) for independent background jobs ("send this email"), and a log-based broker (Kafka / Redpanda) when you need ordering, fan-out to multiple consumers, or replay.

## What the book doesn't tell you — community perspective (2026)

- **The "CDC breaks encapsulation" critique the book itself cites has a direct, substantive rebuttal.** The book's own footnote cites Chris Riccomini's 2018 post arguing CDC turns a database's internal schema into an accidental public API. [Gunnar Morling's rebuttal](https://www.morling.dev/blog/change-data-capture-breaks-encapsulation-does-it-though/) (also the book's own cited source for the outbox pattern) argues this gets the outbox pattern specifically backward: when CDC is applied to a dedicated outbox table rather than the raw internal tables, "the contract of the outbox events is kept separate from the internal data model," so encapsulation is actually *preserved*, not broken — the critique applies to naive CDC-on-raw-tables, not to the outbox pattern the book itself recommends as the fix.
- **Practitioners in 2026 have largely abandoned "exactly-once" as an achievable production target, favoring the book's own "effectively-once" framing explicitly.** Community discussion from 2026 on CDC/outbox deployments describes a now-common, explicit position: "exactly-once delivery is a myth worth abandoning — at-least-once with a robust idempotency key is the production-proven contract," which is a stronger, more operational restatement of exactly the distinction this chapter draws between true exactly-once and effectively-once via idempotence.

## Deeper commentary — how this applies to your setup specifically

If your systems currently rely on dual writes anywhere (writing to a database, then separately updating a cache or search index in application code), this chapter's Figure 12-4 race condition is worth checking for directly: does anything make the two writes' order deterministic across both systems, or could a sufficiently unlucky interleaving silently leave them permanently disagreeing, with no error ever surfacing? If you're evaluating CDC for the first time, the outbox-pattern distinction is worth treating as load-bearing rather than optional: CDC straight off your main tables makes your internal schema a public contract whether you intend that or not, while CDC off a dedicated outbox table keeps that boundary explicit and deliberate.

## In your own words (fill this in yourself)

Without looking above, explain in 2–4 sentences: why do **dual writes** to a database and a search index cause silent data inconsistency, and how does **CDC** solve it?

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Audit any dual-write code path (database + cache, database + search index) for the exact race condition Figure 12-4 describes, and consider CDC or an outbox-based approach instead.
- [ ] Before adopting CDC against an existing database's raw tables, evaluate whether an outbox table would better decouple your internal schema from the resulting public change stream.
- [ ] For any stream job computing rates or windowed aggregates, confirm it's windowing by event time, not processing time, especially around deploys/restarts.
- [ ] When claiming "exactly-once" for a stream pipeline, verify which mechanism actually provides it (atomic commit vs. idempotent writes) and what assumptions that mechanism depends on (deterministic replay, no concurrent mutation).

## Questions / things to decide for your own vault

- Does any system you operate still perform dual writes to two independently-ordered stores? Would CDC meaningfully reduce the inconsistency risk there?
- Have you ever debugged a "mysterious spike" that turned out to be a processing-time artifact from a restart or backlog, rather than a real change in event rate?

## Glossary (chapter-specific, beginner-oriented)

- **Producer / Consumer**, the service emitting events vs. a service reading and reacting to them.
- **Partition (Kafka)**, one independent ordered log inside a topic, allowing parallelism across consumers.
- **Watermark**, a stream processor's estimate of "we've probably seen all events up to timestamp T, so close that time window."
- **Microbatching**, processing a stream in tiny slices (e.g., every 100 ms) rather than literally one event at a time.

## Practice

- Exercises: [[Chapter 12 - Exercises]] · Answers: [[Chapter 12 - Exercises - Answers]]
- Quiz: [[Chapter 12 - Quiz]] · Answers: [[Chapter 12 - Quiz - Answers]]
- First-principles assignments: [[Chapter 12 - First-Principles Assignments]] · Answers: [[Chapter 12 - First-Principles Assignments - Answers]]
- Flashcards for this chapter: tagged `#flashcards/ddia/ch12` in [[Designing Data-Intensive Applications - Flashcards]]

## Video

- ["Turning the database inside out with Apache Samza" — Martin Kleppmann, Strange Loop 2014 (YouTube)](https://www.youtube.com/watch?v=fU9hR3kiOK0) — a talk by the book's own co-author directly covering this chapter's central theme (databases and streams as two views of the same data); confirmed as a real, correctly titled video before including it.

## Sources (external, beyond the book)

- ["'Change Data Capture Breaks Encapsulation'. Does it, though?" — Gunnar Morling](https://www.morling.dev/blog/change-data-capture-breaks-encapsulation-does-it-though/) — the book's own cited rebuttal to the encapsulation critique, arguing the outbox pattern specifically preserves encapsulation

## Footnotes

[^1]: The straggler-events handling options and the broader event-time/out-of-order-processing framing are attributed in the book's own references to: Tyler Akidau et al., "The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing," *Proceedings of the VLDB Endowment*, volume 8, issue 12, August 2015.

## Claude's pick — what I'd flag as most important

- The single most load-bearing idea in this chapter is that a database write *is* an event, and a replication log *is* a stream — once that equivalence clicks, CDC, event sourcing, and state-machine replication all stop looking like three separate techniques and start looking like one idea applied at different layers.
- The dual-writes race condition (Figure 12-4) deserves to be recognized by name in any architecture review, since it produces silent, permanent inconsistency with zero errors raised, exactly the kind of bug that's invisible until it's already caused real damage.
- "Effectively-once," not "exactly-once," is the more honest and more useful mental model to carry forward — it correctly shifts the question from "did this run exactly once?" (unanswerable in an asynchronous system) to "is the externally-visible effect indistinguishable from running exactly once?" (achievable, and precisely what idempotence and atomic commit actually deliver).

## Related

- Previous: [[Chapter 11 - Batch Processing]]
- Next: [[Chapter 13 - A Philosophy of Streaming Systems]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Worked example: [[Chapter 12 - CDC Dual-Write Race Simulation]]
- Practice: [[Chapter 12 - Exercises]], [[Chapter 12 - Quiz]], [[Chapter 12 - First-Principles Assignments]]
