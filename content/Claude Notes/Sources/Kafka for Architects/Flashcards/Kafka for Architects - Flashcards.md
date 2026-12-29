---
title: "Kafka for Architects - Flashcards"
tags: [book-notes, kafka, flashcards]
---

# Kafka for Architects — Flashcards

> [!note] Obsidian Spaced Repetition required
> These cards use the syntax of the community plugin **Obsidian Spaced Repetition** (`st3v3nmw/obsidian-spaced-repetition`). Install it yourself via Settings -> Community plugins -> Browse -> "Spaced Repetition" to get automated daily scheduling (FSRS or SM-2). The cards below work as plain Markdown even without the plugin.

## Chapter 1 — Getting to know Kafka as an architect

#flashcards/kafka-for-architects/ch1

What is event-driven architecture (EDA), per chapter 1?::A design pattern in which the production, detection, consumption, and reaction to events play a central role in the architecture.

In Kafka's pull-based model, who initiates message transfer between broker and consumer?::The consumer — it actively subscribes to topics and requests messages, rather than the broker pushing to it.

What are the two primary responsibilities of KRaft controllers?::(1) Storing and replicating cluster metadata, and (2) detecting broker failures via missed heartbeats.

What is the fictional company used as the book's running case study, and what is its flagship project introduced in chapter 1?::Northwind Insurance; its project is Customer 360, an operational data store (ODS) consolidating customer data.

What does a producer do if it doesn't receive a broker acknowledgment for a sent message?::It retransmits (resends) the message.

What is Kafka's "commit log" architecture, in one sentence?::An append-only log where every incoming message is appended to the end in arrival order, and messages are immutable once written.

Why do Kafka brokers not enforce message structure themselves?
?
Because they deliberately treat every message as an opaque array of bytes (no deserialization/interpretation) to stay fast and flexible — so structure must be managed separately, e.g. by a Schema Registry.

What is the difference between a Kafka Connect "connector plugin" and a "connector"?::A plugin is a Java library specific to an external system; a connector is a configured instance created from that plugin representing one specific data pipeline.

Name the three "supporting trio" technologies chapter 1 says round out Kafka's data-flow design.::Schema Registry, Kafka Connect, and streaming frameworks (e.g. Kafka Streams, Apache Flink).

Per section 1.5.3, what are the three options for where message-transformation logic can live, and which does the RoutingService example use?::In the producer, in each consumer, or in a processing layer — the RoutingService example uses a processing layer (a streaming application).

What key limitation of Kafka does section 1.7.2 highlight regarding ad hoc queries?::Kafka has no query engine over stored message content — clients must read, deserialize, and apply business logic themselves to answer queries like "addresses near a location."

List two of the four limitations of managed cloud Kafka named in section 1.6.2.::Any two of: locked to the provider's Kafka version; some components (e.g. Schema Registry) may be license-gated; limited low-level broker tuning; limited choice of management tooling.

Name three Kafka alternatives/competitors mentioned in section 1.6.3.::Any three of: Apache Pulsar, Amazon Kinesis, Google Pub/Sub, Azure Event Hubs.

What are Kafka's two main enterprise use cases described in section 1.7?::Message delivery (transient event notification) and state storage (event sourcing via indefinite retention).

What does the book's NOTE box say distinguishes a Kafka "commit" from a database "commit"?::A database commit finalizes and makes a transaction visible; in Kafka, "commit" means either the cluster confirms safe storage of sent messages, or a consumer has processed messages and moved past them.

## Chapter 2 — Kafka cluster data architecture

## Chapter 2 — Kafka cluster data architecture flashcards

What three values uniquely identify a specific Kafka message?::The `⟨topic, partition, offset⟩` tuple. #flashcards/kafka-for-architects/ch2

What is Kafka's default replication factor and default partition count if left unconfigured?::Both default to **1** in open-source Apache Kafka. #flashcards/kafka-for-architects/ch2

In Kafka replication, which replica does a producer always send messages to?::Only the partition's **leader** — followers replicate asynchronously by pulling from the leader. #flashcards/kafka-for-architects/ch2

What does `min.insync.replicas` control?::The minimum number of in-sync replicas (including the leader) that must acknowledge a write before it's considered successful. #flashcards/kafka-for-architects/ch2

What is the book's recommended baseline for robust fault tolerance?::Replication factor **3** and `min.insync.replicas` **2** — tolerates one broker failure while staying operational. #flashcards/kafka-for-architects/ch2

Why is a Kafka message **key** important beyond just "spreading load"?::It determines which partition the message lands in — messages with the same key land in the same partition, preserving their relative order. #flashcards/kafka-for-architects/ch2

What is the default topic data retention period in Kafka?::**7 days**. #flashcards/kafka-for-architects/ch2

What's the difference between `CreateTime` and `LogAppendTime`?::`CreateTime` is set by the producer when the message is created; `LogAppendTime` is set by the broker on receipt (recommended for more predictable retention/deletion timing). #flashcards/kafka-for-architects/ch2

Why is changing a topic's partition count after creation risky?::With key-based routing, the same key can hash to a different partition under the new count, while old messages stay in their original partitions — splitting a key's history and disrupting order. #flashcards/kafka-for-architects/ch2

Why does the book recommend avoiding prime numbers for partition count?::Prime partition counts can cause uneven data/load distribution across brokers when they don't divide evenly relative to the broker count. #flashcards/kafka-for-architects/ch2

What replaced ZooKeeper as Kafka's metadata controller, and why?::**KRaft** (Kafka Raft) — ZooKeeper-based controllers historically topped out around ~200,000 partitions; KRaft supports clusters with millions. #flashcards/kafka-for-architects/ch2

What does `cleanup.policy: compact` do to a topic?::Enables **log compaction** — Kafka retains only the latest message for each unique key instead of deleting by time/size. #flashcards/kafka-for-architects/ch2

What is a "tombstone" message in a compacted topic?::A message with a **null value** for a key, marking that key's record for deletion; retained uncompacted for `log.cleaner.delete.retention.ms` (default 1 day) so consumers don't miss it. #flashcards/kafka-for-architects/ch2

Can you perform a direct, key-based lookup on a compacted topic the way you would on a key-value database?::No — Kafka remains a sequential commit log even when compacted; finding "the latest value per key" requires sequentially scanning the log. #flashcards/kafka-for-architects/ch2

What is an AsyncAPI "channel," and what does it map to in Kafka?::A logical address for sending/receiving messages, with name/description/address attributes; in Kafka, a channel corresponds directly to a **topic**. #flashcards/kafka-for-architects/ch2

What two conditions make a Kafka log segment eligible for compaction?::Either its dirty (uncompacted) ratio exceeds `log.cleaner.min.cleanable.ratio` (default 0.5) and has exceeded `min.compaction.lag.ms`, **or** it has exceeded `max.compaction.lag.ms` regardless of ratio. #flashcards/kafka-for-architects/ch2

## Chapter 3 — Kafka clients and message production

## Chapter 3 — Kafka clients and message production flashcards
Source note: [[Chapter 3 - Kafka clients and message production]]

What is Kafka's default value for `linger.ms`?::0 ms (batch sent immediately when the sender thread is free) #flashcards/kafka-for-architects/ch3

What is Kafka's default `batch.size`?::16 KB #flashcards/kafka-for-architects/ch3

What does `acks=0` guarantee?::Nothing — the producer doesn't wait for any broker response and won't know if the write failed; fastest, least reliable option. #flashcards/kafka-for-architects/ch3

What is the key risk of `acks=1`?::The leader acknowledges before replicating to followers; if the leader crashes before replication completes, the message is physically lost despite being "delivered" from the producer's view. #flashcards/kafka-for-architects/ch3

Why can `acks=all` behave like `acks=1` in some configurations?::Because `min.insync.replicas` defaults to 1, meaning the leader alone can satisfy the in-sync-replica requirement before acknowledging. #flashcards/kafka-for-architects/ch3

What does the default `UniformStickyPartitioner` do when no key is provided?::Sends each whole batch to one partition, then rotates to a different partition for the next batch — no per-key ordering or co-location guaranteed. #flashcards/kafka-for-architects/ch3

What determines which partition a keyed message goes to by default?::hash(key) mod number of partitions #flashcards/kafka-for-architects/ch3

Difference between `acks` and `min.insync.replicas`?::`acks` is a producer-side setting for how much confirmation to wait for; `min.insync.replicas` is a broker/topic-side setting for how many in-sync replicas are required before any `acks=all` acknowledgment can be sent. #flashcards/kafka-for-architects/ch3

What combination of settings gives Kafka's exactly-once, in-order, no-duplicate producer guarantee?::`enable.idempotence=true` with `acks=all` and correctly configured `retries` / `max.in.flight.requests.per.connection`. #flashcards/kafka-for-architects/ch3

What does `metadata.max.age.ms` control, and what is its default?::How long a producer caches its broker-to-partition-leader metadata mapping before refreshing; default 5 minutes. #flashcards/kafka-for-architects/ch3

What happens if a producer sends to a broker that just lost partition leadership?::A temporary error occurs; the client library automatically fetches fresh metadata and resends the batch to the new leader — logged informationally, not thrown to the app. #flashcards/kafka-for-architects/ch3

What is the actual bound on how long a producer will keep retrying a failed send, given that `retries` defaults to ~2.1 billion?::`delivery.timeout.ms` — the hard ceiling on the entire send lifecycle including all retries, not the retry counter itself. #flashcards/kafka-for-architects/ch3

What is the difference between `listeners` and `advertised.listeners`?::`listeners` is what the broker binds to internally; `advertised.listeners` is what address set gets returned to a connecting client, chosen based on the port it connected through. #flashcards/kafka-for-architects/ch3

Why is `client.id` not recommended as the sole basis for assigning quotas?::It's an arbitrary, self-declared string (possibly auto-generated by a framework) rather than a verified identity; a user principal (post-authentication) is the preferred, more reliable identifier. #flashcards/kafka-for-architects/ch3

In the Customer 360 ODS case study, what key is used for the CUSTOMER_PROFILES topic, and why?::The customer identifier, because preserving the order of profile updates per customer is critical. #flashcards/kafka-for-architects/ch3

## Chapter 4 — Creating consumer applications

#flashcards/kafka-for-architects/ch4

What is the hard rule governing partition ownership within a Kafka consumer group? ::
Each partition is assigned to exactly one consumer instance within the group at any given time — never zero (while subscribed) and never two simultaneously.

What is the default Kafka partition assignment strategy, and is it eager or cooperative? ::
RangeAssignor — eager (stop-the-world: revokes and reassigns all partitions from scratch on every rebalance).

What does committing an offset actually guarantee? ::
Only that it records the consumer's resume position for the next fetch — it does not acknowledge that the message was successfully or fully processed.

In the classic (pre-KIP-848) rebalance protocol, who computes the actual partition assignment? ::
The group leader — one of the consumers in the group, not the broker. The group coordinator (a broker) only distributes the leader's computed assignment.

Why must `session.timeout.ms` typically be set to about 3x `heartbeat.interval.ms`? ::
To tolerate an occasional missed or delayed heartbeat without the coordinator falsely declaring a healthy consumer dead and triggering an unnecessary rebalance.

What does `max.poll.interval.ms` govern, and what is its default? ::
The maximum time allowed between poll() calls before the consumer self-exits the group and triggers a rebalance (assumed stuck processing); default is 5 minutes.

How does static group membership (`group.instance.id`) change rebalance behavior? ::
A consumer that leaves and rejoins within `session.timeout.ms` using the same `group.instance.id` gets its previous partition assignment back, with no rebalance triggered at all.

What is the key difference between StickyAssignor and CooperativeStickyAssignor? ::
Both minimize partition movement across rebalances, but StickyAssignor still does one atomic revoke-and-reassign round; CooperativeStickyAssignor performs the handoff incrementally so unaffected partitions never pause.

What problem does the compacted-topic reading caveat describe? ::
Compacted topics only guarantee at least the latest message per key is retained — if compaction hasn't fully run, a consumer may see more than one message for the same key, not a clean single-version stream.

What two failure modes bracket the "commit offset vs. write to external database" ordering problem? ::
Commit-then-write risks silent data loss if the DB write fails (Kafka already considers it processed); write-then-commit risks message duplication if the commit fails afterward (message gets reprocessed).

What is the Customer 360 ODS team's fix for two independent consumers overwriting the same aggregated record? ::
Optimistic locking: each aggregate carries a version number; an update only applies if the read version still matches the database version at write time (checked in one transaction); mismatches trigger a retry.

Where is compression recommended to happen by default, producer-side or broker-side, and why? ::
Producer-side (`compression.type` on the producer) — the whole batch is compressed before sending, which compresses well since batches have repeated structure; the broker just stores and forwards it compressed, and the consumer decompresses transparently.

Why does compressing already-encrypted data provide little to no benefit? ::
Encryption removes the statistical redundancy/patterns that compression algorithms rely on to shrink data, so compressing encrypted data mostly just adds CPU cost for negligible size reduction.

What does the next-generation (KIP-848) consumer rebalance protocol eliminate that the classic protocol has? ::
The concept of a group leader — assignment computation moves entirely to the broker via server-side assignors and the combined ConsumerHeartBeat API; it is KRaft-only.

How is consumer lag approximated, and why is the book's own formula called "approximate"? ::
`latest produced offset − latest committed offset` per partition per group; it's approximate because offsets can be non-contiguous (e.g., due to log compaction), so raw subtraction doesn't exactly equal the count of unprocessed messages.

## Chapter 5 — Kafka in real-world use cases

#flashcards/kafka-for-architects/ch5

What are the four real-world use case categories this chapter names for Kafka?::Event-driven microservices, data integration, collecting logs, and real-time data processing.

What does a compacted Kafka topic retain per key?::Only the most recent value for each key; older versions are removed.

What is Kafka's "forever retention" pattern used for?::Setting retention time/size extremely high (not compaction) to keep a full, indefinite history of every change, useful for auditing/compliance.

What does Kafka's tiered storage feature do?::Offloads older message segments to cheaper long-term storage (e.g. cloud object storage) while keeping recent data on fast disks.

Change data capture (CDC) captures what, as events?::Every insert, update, and deletion from a source system's change log, using a uniform event representation.

What is Kafka Connect?::A config-only, no-custom-code data integration tool built from source connectors (pull from sources) and sink connectors (push to destinations).

What CDC tool does the book name for use with Kafka Connect?::Debezium.

What two ways can an application send a log event to Kafka?::Direct invocation of a producer's send() method, or integration with a logging framework (log4j/logback/SLF4J) via a Kafka appender.

Why does the book recommend a separate Kafka cluster for logs vs. business data?::Logs prioritize throughput over latency and tolerate more loss than business data, so isolating them protects latency-sensitive workloads.

What Java library does the book name as the best-known framework for real-time stream processing on Kafka?::Kafka Streams.

What is Kafka's default maximum message size (`message.max.bytes`)?::1,048,588 bytes (slightly over 1 MiB).

What is the "preferred" solution pattern for sending large payloads through Kafka?::Store the content in an external system and send only a reference/pointer through Kafka (referenced messages pattern).

What risk does the referenced-messages pattern introduce?::If the Kafka reference message expires before being consumed, the external store can retain orphaned data with no valid pointer left.

What does "smart endpoints / dumb pipes" describe, and which system is it?::Kafka's design — brokers do no content logic; all intelligence lives in producers/consumers.

What does "dumb endpoints / smart pipes" describe, and which system is it?::RabbitMQ's design — exchanges apply routing rules and do real work inside the broker.

What three messaging patterns does RabbitMQ support natively?::Point-to-point (queues), publish-subscribe (topics via exchanges/bindings), and request-reply.

What is RabbitMQ Streams?::A RabbitMQ extension providing Kafka-like append-only, replicated, offset-managed persistent log semantics.

What is the core architectural difference between Kafka and Apache Pulsar?::Pulsar separates stateless message-processing brokers from storage, which is handled by Apache Bookkeeper; Kafka brokers are stateful and store partitions directly.

What does Apache Bookkeeper store data in, and who stores it?::Ledgers, distributed into fragments stored by bookies.

What does Pulsar's exclusive subscription mode guarantee, vs. shared?::Exclusive ensures only one consumer in the subscription processes messages; shared load-balances across multiple consumers.

What metadata store does Apache Pulsar use?::Apache Zookeeper.

How does an Amazon Kinesis shard map to a Kafka concept?::A Kinesis shard maps to a Kafka partition; ordering is guaranteed within a shard, same as within a partition.

What is Kinesis's maximum retention period?::7 days.

What delivery guarantee does Google Pub/Sub provide?::Exactly-once delivery semantics, with push or pull consumption modes.

What Azure Event Hubs feature archives streaming data automatically for long-term retention?::Capture — archives to Azure Blob Storage or Azure Data Lake.

Why is point-to-point (exactly-once-to-one-consumer) delivery "challenging" in Kafka?::Kafka tracks offsets per partition per consumer group, not per-message delivery state, so true point-to-point requires manual partition assignment rather than native queue semantics.

Why can a message sent earlier by one producer arrive at the Kafka broker after a message sent later by another producer?::Kafka's ordering guarantee is about broker-arrival order within a partition, not original send time across independent producers — differing network latency can reverse the practical arrival order.

What trade-off does forcing a topic to a single partition (for global ordering) create?::It sacrifices the parallelism and scalability benefits that multiple partitions provide.

Why can't Kafka brokers do content-based routing natively?::Brokers never deserialize or inspect message content ("dumb pipes"); content-based routing requires an intermediate stream-processing service (e.g., Kafka Streams, Apache Flink).

Why is Kafka not a replacement for a database, according to this chapter?::It's an append-only log with sequential access, lacking referential integrity, strong consistency, secondary indexes, and full SQL querying.

## Chapter 6 — Defining data contracts

#flashcards/kafka-for-architects/ch6

What does a fact event (Event-Carried State Transfer) always carry? ::
The entity's complete current state, regardless of which specific attribute changed.

What does a delta event carry, and what's the main cost of using them? ::
Only the entity's identifier and the changed attributes; consumers must replay deltas in sequence to reconstruct current state, since no single event is self-sufficient.

Why are atomic events riskier than composite events for a dependent set of changes? ::
Atomic events may be delivered on different channels/out of order (e.g. SocialAccountCreated arriving before the UserProfileCreated it references), complicating consumer-side correlation; composite events bundle related changes into one event to avoid this.

In Kafka, where does all schema/message validation actually happen? ::
Entirely client-side. Kafka brokers never inspect message contents — they store raw byte arrays and do not validate against any schema.

What is a Schema Registry "subject"? ::
The versioned domain-type identity of an event's schema — decoupled from any specific Kafka topic, since the mapping between event types and topics can vary by strategy.

What's the default subject-naming strategy, and what does it tie together? ::
TopicNameStrategy — ties one subject (and one evolving schema lineage, named `<topic>-value`) to exactly one Kafka topic.

Which subject-naming strategy enables a single topic to hold multiple distinct event types ("polyglot topics")? ::
RecordNameStrategy (subject = fully-qualified schema name, independent of topic) — or TopicRecordNameStrategy for topic-scoped versions of the same idea.

Under BACKWARD compatibility (the Schema Registry default), which side is upgraded first, and what changes are allowed? ::
Consumers upgrade first; allowed changes are deleting fields and adding optional fields (with a default value).

Under FORWARD compatibility, which side is upgraded first, and what changes are allowed? ::
Producers upgrade first; allowed changes are adding fields and deleting optional fields.

What does FULL compatibility guarantee that BACKWARD or FORWARD alone do not? ::
Both backward and forward compatibility simultaneously — producers and consumers can upgrade in any order without breaking.

What's the difference between default BACKWARD/FORWARD checks and their `_TRANSITIVE` variants? ::
Default modes only check the new schema against the immediately previous version; transitive modes check against every prior version in the subject's history.

What is a "poison pill" in Kafka terminology? ::
A message that a consumer fails to deserialize because it doesn't match the schema it's being read against.

Why does a poison pill cause an infinite crash loop if the consumer doesn't handle the exception? ::
The failed message's offset is never committed, so on restart the consumer re-reads and re-fails on the exact same message indefinitely — the standard fix is routing it to a dead-letter topic instead.

What does the Schema Registry message wire format consist of? ::
A 1-byte magic byte (0 = schema-associated), a 4-byte schema ID, then n bytes of the actual serialized message — the schema itself is never sent inline.

Why is `auto.register.schemas=false` generally recommended for production? ::
Automatic registration lets an unreviewed schema become the live contract the moment the first producer sends a message; manual registration via the REST API enables a controlled release process instead.

## Chapter 7 — Kafka interaction patterns

#flashcards/kafka-for-architects/ch7

Why does the book call implementing request-response on Kafka an antipattern? ::
Kafka provides no guarantee the responder will ever reply, requires manual correlation-ID pairing, has no clean way to route a reply back to a specific failed-then-recovered instance, and fights Kafka's natural asynchronous/broadcast design.

What are the three strategies for routing Kafka request-response replies back to the right instance? ::
Manual partition assignment (no automatic failover), broadcasting to all instances via separate consumer groups per instance (filtering required), and dedicated reply topics per instance (isolation, but topic count grows with instance count).

What does CQRS stand for and what does it separate? ::
Command Query Responsibility Segregation — separates write operations (commands, which change state) from read operations (queries, which retrieve data), potentially into different models/services.

When does the chapter say CQRS is worth the added complexity? ::
When the query model is much more complex than the update model, or when reads are far more frequent than writes and need independent scaling — not for plain CRUD services.

What are CQRS's three named drawbacks? ::
Eventual consistency (read views lag writes), data duplication (same data stored multiple times), and model synchronization burden (every change must propagate to the write model and every read model).

What problem does event sourcing with snapshotting solve, and how? ::
Replaying a full event history on every restart becomes slow as history grows; a periodic snapshot of current state plus its exact <topic,partition,offset> lets a service restore from the snapshot and replay only events since.

How is Kafka's tiered storage (3.6+) split, and what config enables it cluster-wide? ::
Hot data on local broker disk, cold data offloaded to cheaper remote storage (S3/Azure/GCS); enabled cluster-wide via remote.log.storage.system.enable=true, or per-topic via remote.storage.enable.

What are the four principles of a data mesh? ::
Domain ownership, data as a product, federated governance, and self-serve platform.

In a data mesh built on Kafka, does Kafka need to be the system of record? ::
No — the producing system remains the actual source of truth; Kafka's role is to expose that data through governed, well-defined event-stream interfaces.

What are the two connector types in Kafka Connect, and which Kafka client role does each play internally? ::
Source connectors pull data into Kafka and act as producers; sink connectors push data out of Kafka and act as consumers (with their own group.id).

What three internal Kafka topics does Kafka Connect use, and what does each store? ::
connect-configs (connector configuration), connect-offsets (source connector offset tracking), connect-statuses (running connector status).

What is a Kafka Connect task, and what is it the unit of? ::
A task is the unit of parallelism inside a connector — each runs in its own thread, and the connector config caps the maximum number of tasks.

What does a Converter do in Kafka Connect, and why is it reusable across connectors? ::
It serializes/deserializes between Kafka Connect's internal ConnectRecord format and Kafka's wire format (e.g., AvroConverter); it's reusable because it only touches the Kafka/ConnectRecord boundary, never the external system.

What is a Single Message Transformation (SMT), and what is its key constraint? ::
A stateless, pluggable transform (cast, filter, rename) chained in connector config; it processes exactly one message in and produces at most one modified message out — never batches.

Name the five JDBC source connector tracking modes. ::
Bulk, Incrementing, Timestamp, Incrementing+Timestamp, and Query.

Can a JDBC source connector detect hard deletes? ::
No — it has no signal when a row is removed; soft deletes via a dedicated "deleted" flag column are the supported workaround.

What is the key difference between JDBC connectors and Debezium-style log-based CDC for database integration? ::
JDBC connectors poll via SELECT queries and cannot see hard deletes; CDC connectors read the transaction log directly, capturing all change types including deletes, but require exposing the transaction log (a security consideration).

What does producer idempotence (enable.idempotence=true, default since 0.11.0) guarantee, and what is its scope? ::
Each message is written exactly once to a partition even across retries, via a unique producer ID + monotonically increasing per-partition sequence number — scoped to one producer writing to one partition.

What does Kafka's transaction mechanism add on top of producer idempotence? ::
Atomicity across multiple writes to different topics/partitions (including the __consumer_offsets write) in a read-process-write pipeline — all become visible together or none do, which idempotence alone cannot provide since it only governs one producer-partition pair.

What do the two Kafka consumer isolation.level settings control? ::
read_committed (default) returns only committed transactional messages, filtering out aborted ones; read_uncommitted returns everything, committed or aborted.

What is the dual-write problem, and why can't Kafka solve it directly? ::
The inability to atomically write to an external system (e.g., a database) and publish to Kafka in one unit, because Kafka doesn't support two-phase commit (2PC) across independent systems (KIP-939 proposes adding it).

How does the transactional outbox pattern work, and what does it NOT make atomic? ::
An event row is inserted into an outbox table in the same DB transaction as the business write, guaranteeing both or neither commit; a separate relay then publishes outbox rows to Kafka — but the relay's publish-and-cleanup step is itself not atomic, so duplicates/orphaned rows remain possible, requiring idempotent downstream consumers.

## Chapter 8 — Designing streaming applications

#flashcards/kafka-for-architects/ch8

What is the primary architectural difference between stream processing and traditional ETL, per the chapter? ::
Latency, not the underlying steps — both extract, transform, and load, but stream processing does so per-event as data arrives, while ETL processes periodic batches.

What are Kafka Streams' two core DSL abstractions, and what does each represent? ::
KStream — a continuous, unbounded event stream (1:1 with a Kafka topic); KTable — a stateful, table-like view of current state per key, backed by a changelog topic.

What default storage engine backs a Kafka Streams local state store, and what backs it up for fault tolerance? ::
RocksDB locally; a Kafka changelog topic (compacted, latest value per key) for backup and recovery.

What is a Kafka Streams "task," and what three things does it bundle together as one atomic, immutable unit? ::
The unit of distribution in a Kafka Streams app: an input partition assignment, the state stores needed for that partition, and an instance of the topology — reassigned together wholesale on failure.

What are the four Kafka Streams window types, and which one is specific to join operations? ::
Tumbling (fixed, non-overlapping), hopping (fixed + overlapping advance interval), session (inactivity-gap-based, no fixed size), and sliding (join-specific, based on timestamp difference between two events).

What must be true of two topics before Kafka Streams can join them, and who is responsible for verifying it? ::
They must be copartitioned — same partition count and same key/partitioning strategy; the partition-count check is enforced at runtime, but correct key selection is entirely the developer's responsibility (not validated by Kafka Streams).

What is the critical behavioral difference between a stream-table join and a table-table join? ::
Stream-table join only produces output when a new stream event arrives and matches an existing table key — table-only updates don't retrigger. Table-table join needs no window, and an update on either side triggers a fresh output.

Why did the book reject a direct Transactions-stream-to-Profiles-table join for the Customer 360 ODS? ::
Because profile updates alone wouldn't trigger a new output — a changed address would never propagate to the aggregate unless a new transaction happened to arrive, violating the "always current" requirement.

What is the final CustomerJoinService design that solves this? ::
Aggregate Transactions per customer into an intermediate topic, treat that as a KTable, then perform a table-to-table join against the Profiles KTable — so either side's update produces a fresh result.

What does a GlobalKTable let you avoid, and at what cost? ::
It bypasses the copartitioning requirement by fully replicating the table to every task, trading storage/network cost for simpler, unconstrained lookups.

What are "interactive queries," and what does Kafka Streams NOT provide for them? ::
Direct querying of a Kafka Streams state store via QueryableStoreType; Kafka Streams exposes metadata on which instance owns a key but does not implement the actual remote-query mechanism — the application must build that layer itself.

What is the key structural difference between ksqlDB query isolation and standalone Kafka Streams app isolation? ::
All ksqlDB queries on a server share that server's CPU/memory (weaker isolation); each Kafka Streams app is its own deployed process with its own dedicated resources.

What is the key architectural difference between Kafka Streams and Apache Flink regarding partitioning? ::
Kafka Streams' partitioning IS Kafka's partitioning; Flink's partitioning is a purely logical, in-memory concept entirely independent of Kafka.

Why is late-arriving data beyond a window's grace period considered an especially dangerous failure mode? ::
It is silently discarded with no exception raised, unlike typical errors — making the resulting data loss very hard to detect without deliberate monitoring.

What three mitigations does the book suggest for slow state store initialization/restoration on failover? ::
Plan partition counts to spread restoration load; tune RocksDB settings (buffer sizes, block cache, write buffers); use standby tasks to preload state on another instance so failover avoids a full rebuild.

## Chapter 9 — Managing Kafka within the enterprise

#flashcards/kafka-for-architects/ch9

What are the two primary server roles in a Kafka cluster, and which plane does each belong to? ::
Broker (data plane — stores/serves messages) and Controller (control plane — manages metadata, detects failures).

Where does the authoritative cluster metadata live in KRaft mode, and what's the one exception for brokers? ::
Exclusively in the Raft log (`__cluster_metadata`) managed by the controller quorum; brokers may keep a local read-only copy for faster startup but never commit updates to it.

What is the 2N+1 rule, and what does N represent? ::
To tolerate N simultaneous controller failures, you need 2N+1 controllers total, since the remaining N+1 still form a majority; N is the number of failures the cluster must survive.

Why must a KRaft cluster span at least three data centers to survive a full data-center outage? ::
With only two data centers, losing one can take out half (or more) of the voters, losing the majority outright; three data centers means losing any one still leaves a majority among the other two.

What three places does controller metadata exist in simultaneously? ::
The appended log (durability), the periodic snapshot (compacted durability for faster recovery), and the in-memory cache (fast reads).

What does leaving `process.roles` unset on a Kafka server cause? ::
The server defaults to legacy ZooKeeper mode instead of KRaft mode.

What happens when a follower controller doesn't receive a leader response within `controller.quorum.fetch.timeout.ms`? ::
It assumes the leader is unavailable, transitions to candidate state, and requests votes from other controllers to trigger a new election.

What must a newly-elected leader controller verify before serving requests? ::
That it has all previously committed log entries — fetching any missing ones from other controllers first — before accepting metadata requests.

How does ZooKeeper's ZAB protocol differ from KRaft's Raft replication in commit ordering? ::
ZAB commits changes only after replication completes (leader-follower model); KRaft replicates entries as uncommitted first, then commits only once a majority acknowledges.

What are the three hybrid Kafka deployment variants the chapter describes? ::
(1) Dual on-prem/cloud clusters synced by a replication tool (MirrorMaker/Replicator); (2) on-prem cluster + Kafka Connect bridge pushing to cloud analytics with no cloud Kafka cluster; (3) all Kafka infrastructure in the cloud, with on-prem Connect/clients pushing directly to it.

Why is Kafka's scaling fundamentally different from scaling a stateless microservice? ::
Kafka is stateful — each broker owns specific partitions, and adding a broker doesn't automatically rebalance data onto it; partition movement must be triggered explicitly and costs CPU, disk I/O, network, and time.

What are Kafka's four security protocols, and which two provide encryption? ::
PLAINTEXT (no encryption, no auth), SASL_PLAINTEXT (SASL auth, no encryption), SSL (TLS encryption + TLS auth), SASL_SSL (SASL auth over TLS encryption) — SSL and SASL_SSL provide encryption.

What is the difference between a keystore and a truststore? ::
A keystore holds a party's own private/public key and certificate (its identity); a truststore holds the certificates of parties it trusts (CA and intermediate CA certs).

What does `ssl.client.auth=required` enable, and what must clients then do? ::
It enables mutual TLS (mTLS); clients must then generate their own keys, obtain certificates, and configure their own keystore.

What four SASL mechanisms does Kafka support for authentication? ::
PLAIN (username/password, needs TLS), SCRAM (hashed password, SHA-256/512), GSSAPI (Kerberos), OAUTHBEARER (OAuth 2.0 tokens).

What is a Kafka ACL statement's structure? ::
"Principal P is [Allowed/Denied] Operation O From Host H On Resource R" — and deny rules take precedence over allow rules.

Beyond Read access on a topic, what else does a consumer need permissions for? ::
Committing offsets (write to `__consumer_offsets`), operating within its consumer group, and the Describe operation for metadata.

Why doesn't `kafka-acls --producer` fully cover a transactional/idempotent producer's needs? ::
It doesn't grant `IdempotentWrite` or transactional-ID permissions, which are required for exactly-once semantics.

Does Kafka natively encrypt data at rest? What actually happens on disk? ::
No — Kafka only encrypts data in motion. A broker decrypts incoming TLS traffic and stores the plaintext on disk, re-encrypting only when serving it back out.

What are the two main ways to protect Kafka data at rest, and what does each require? ::
(1) OS/filesystem-level disk encryption (e.g., Linux LUKS) or managed cloud storage encryption — transparent to Kafka; (2) application-level end-to-end encryption (E2EE) — producer encrypts before sending, consumer decrypts after receiving, requiring a KMS and full participant buy-in.

What security setup did the Customer 360 ODS team choose, and why that split? ::
mTLS for client-to-broker traffic (most exposed/cross-boundary, justifying the overhead); SASL_PLAINTEXT for broker-to-controller and inter-broker traffic (protected by network segmentation, avoiding unneeded TLS overhead).

## Chapter 10 — Organizing a Kafka project

#flashcards/kafka-for-architects/ch10

What strategic question should a team answer before designing events, schemas, or brokers for a new Kafka use case? ::
What business outcomes are we trying to achieve — business discovery first, not jumping straight to technical modeling.

What eight attributes does the chapter's event catalogue capture for each event? ::
Event name (past tense), producer, consumer(s), business meaning, trigger condition, expected reaction, business owner, and event data requirements.

What ordering guarantee does Kafka actually provide, and what design implication follows from it? ::
Only per-partition ordering, never global ordering — if order matters, you must choose a partitioning key that routes related events to the same partition.

What do `auto.create.topics.enable` and `auto.register.schemas` default to, and why should they be disabled on shared production clusters? ::
Both default to `true`; leaving them enabled lets any producer silently create under-specified, unaudited topics/schemas on first use — disable both to enforce controlled provisioning.

What is the single most important advantage of GitOps, per the chapter? ::
It forces you to store the desired final state of the target system (a declarative topic definition), not scripts that create it — enabling diff-based reconciliation and drift detection.

Who owns a Kafka topic's schema and configuration artifacts in the chapter's model, and how do other teams request changes? ::
The producer team, because it determines the data's structure; consumer teams request changes via pull requests that the producer team reviews, approves, or rejects.

What are the three steps of a typical open-source Kafka GitOps pipeline? ::
Validation (policy rules like partition minimums and naming conventions), change planning (preview before applying), and applying changes.

How does a Kubernetes-based Kafka GitOps setup differ structurally from a non-Kubernetes one? ::
Kafka resources are defined as CRDs in Git; a GitOps tool (Argo CD/Flux) pull-syncs changes into CRs, and a Kubernetes operator (Strimzi/CFK) translates those CRs into a running Kafka cluster.

What is required to safely share one Kafka cluster across Dev and UAT instead of using separate clusters? ::
Topic name prefixes per environment, separate Schema Registries per environment, strict per-environment credentials/ACLs, environment-based configuration, and quota enforcement.

How does the chapter define "unit testing" for Kafka-facing code, given that producer/consumer logic inherently touches external infrastructure? ::
Verifying that a component responds correctly to input (e.g., calls the producer correctly, or handles a deserialized message correctly) using mocks — not verifying actual delivery to/from Kafka, which is integration testing.

What does the Kafka Streams `TopologyTestDriver` let you test, and what does it NOT require? ::
An entire topology's behavior via TestInputTopic/TestOutputTopic objects, including simulated time progression — without requiring a running Kafka cluster or manual mocks.

What is the key trade-off between EmbeddedKafkaBroker and Testcontainers for integration testing? ::
EmbeddedKafkaBroker is lightweight and Spring-only but may miss edge-case Kafka features; Testcontainers runs a real Dockerized broker across languages with higher fidelity, at the cost of Docker overhead and slower tests.

Why does the chapter recommend against a dedicated shared real cluster for routine integration testing? ::
It requires the full ecosystem (controllers, Schema Registry, Connect), creates cross-team coordination/collision problems, needs a clean state per test run, and produces inconsistent results under fluctuating load.

What three built-in Kafka CLI tools does the chapter name for performance testing, and what does each measure? ::
`kafka-producer-perf-test.sh` (producer performance), `kafka-consumer-perf-test.sh` (consumer throughput), and `kafka.tools.EndToEndLatency` via `kafka-run-class.sh` (production-to-consumption latency).

What does Kafka's Trogdor framework add beyond standard load-testing tools? ::
Fault injection — simulating broker failures or network partitions — to evaluate resilience and recovery behavior under stress, not just throughput/latency.

Why does the chapter prefer percentile-based latency metrics (P95/P99) over averages when defining latency requirements? ::
Averages can mask spikes and outliers; percentiles better represent real-world tail performance.

## Chapter 11 — Operating Kafka

#flashcards/kafka-for-architects/ch11

What is the correct order for upgrading components in a Kafka cluster? ::
KRaft controllers (or ZooKeeper nodes), then Kafka brokers, then supporting components (Kafka Connect, Schema Registry, REST Proxy) — each step validated before the next.

What happens to existing topics' partitions when you add a new broker to a cluster? ::
Nothing automatic — only newly created topics may get assigned to the new broker. Existing partitions must be manually redistributed using the partition reassignment tool (kafka-reassign-partitions.sh).

What are the three ordered steps for safely removing a broker from a cluster? ::
1) Reassign partition leadership away from it (manually crafted reassignment JSON, since the tool doesn't auto-generate this plan); 2) shut it down gracefully; 3) clean up its metadata from the controller quorum/ZooKeeper and update client bootstrap.servers.

What does Cruise Control automate, and what's the trade-off of using it? ::
Broker add/remove, partition rebalancing, and decommissioning automation (LinkedIn open source tool); adds operational complexity but significantly reduces manual effort for keeping the cluster balanced.

Why does Kafka's strong client/broker bidirectional compatibility create a risk? ::
It creates a false sense of safety that leads teams to indefinitely postpone client library upgrades, missing new features, security patches, and performance improvements.

Why does Kafka have no built-in backup mechanism, and what does it rely on instead? ::
It relies on data replication (multiple copies of a partition across brokers/locations) as its fault-tolerance strategy; true point-in-time backup/restore requires additional measures (sink connectors to external storage, passive replication to another cluster, or filesystem snapshots), none of which alone guarantees a foolproof restore path.

What are the four types of technical metrics in Kafka monitoring? ::
Error metrics (failures needing attention), saturation metrics (how close to capacity limits), resource utilization metrics (CPU/disk/memory/connections), and performance metrics (latency, byte rates, batch sizes, throughput).

Which host-level and JVM-level metrics does the chapter call most critical, and why? ::
Free disk space (host-level) — exhaustion causes complete broker failure since Kafka stores messages as immutable logs; GC pause duration (JVM-level) — long pauses cascade into producer timeouts, ISR shrinkage, and consumer lag.

What are the key Kafka-specific metrics for detecting replication health, producer/consumer overload, and Connect pipeline reliability? ::
Under-replicated/offline partitions (replication health); request latencies and consumer lag (overload/inefficiency); Connect task failure counts and state transitions (pipeline reliability).

Why is monitoring a dead-letter topic (DLT) critical, and what's the risk of not doing it? ::
Messages in a DLT indicate processing failures (deserialization errors, business rule violations, downstream unavailability); without an immediate alert on any DLT write, unprocessed events can be silently lost or forgotten indefinitely.

What does a JMX exporter do, and why is it needed? ::
Translates Kafka's JMX metrics (exposed by default) into the Prometheus exposition format, since Prometheus does not natively understand JMX; runs as a sidecar/embedded Java agent, scraped by Prometheus over HTTP.

What are the two fundamental strategies for increasing Kafka throughput, and their latency-focused opposites? ::
Throughput: more partitions (parallelism) and bigger batches with compression. Latency: send batches immediately (don't wait to fill) and avoid extra processing like compression.

What's the key difference between acks=all and acks=1/0 in the durability-vs-availability trade-off? ::
acks=all waits for all in-sync replicas to confirm a write (durable, but risks downtime if too few replicas are in sync); acks=1/0 lets the producer keep sending even with fewer replicas confirmed (available, but risks data loss).

What do RTO and RPO measure, and what's the ideal value for each? ::
RTO (Recovery Time Objective) measures how long the service is unavailable after a failure; RPO (Recovery Point Objective) measures how much data might be lost. Ideal for both is as close to zero as possible.

What RTO/RPO profile does a stretched cluster achieve, and what does it require? ::
RTO = 0, RPO = 0 — the best possible outcome — but requires brokers spread across at least three data centers, since the KRaft quorum needs a majority of controllers operational.

What RTO/RPO profiles do active-passive and active-active DR architectures have, and why do they differ from a stretched cluster? ::
Active-passive: RTO > 0 (client switchover takes time), RPO > 0 (asynchronous replication can lose data). Active-active: RTO = 0 (no failover needed, clients redirect automatically) but still RPO > 0 (asynchronous bidirectional replication risks conflicts/loss).

What does the broker.rack property do, and why does it matter for disaster recovery? ::
When set, Kafka distributes a partition's replicas across different racks or data centers (not just arbitrarily), avoiding the mistake of co-locating all replicas in one failure domain.

## Chapter 12 — What's next for Kafka

#flashcards/kafka-for-architects/ch12

What does the book identify as the main pain point of most current, handcrafted Kafka implementations? ::
Developers must reimplement message consumption, correlation, retries, error handling, and schema management from scratch for every new application — slow, costly, and operationally risky.

What two named platforms use Kafka directly as their integration backbone for low-code streaming workflows? ::
Nussknacker and Quix.

Why can't a WASM module compiled for the browser connect to Kafka using a standard client library? ::
Kafka communicates over a binary protocol on raw TCP, and browsers cannot open raw TCP connections — only HTTP and WebSocket. Compiling the client to WASM doesn't remove this browser-level restriction.

What two Kafka-with-WASM workarounds does the chapter mention, both still experimental? ::
The REST Proxy (HTTP-based interface to Kafka) and WebSocket-based Kafka proxies allowing browser clients to send/receive events.

What is the key cost difference between a provisioned Kafka cluster and serverless Kafka? ::
Provisioned clusters are usually cheaper for steady, high-throughput workloads (you pay for the cluster regardless of use); serverless is more cost-effective for bursty or many small workloads, billed by actual usage.

Why is serverless (FaaS) event processing "generally unsuitable for core Kafka consumption"? ::
Kafka's model depends on long-lived consumers with stable partition ownership and offset management; serverless functions are short-lived and stateless, causing coordination overhead and requiring external state stores for anything stateful.

What are the defining characteristics of "Kafka at the edge"? ::
Deployed outside centralized infrastructure near sensors/devices, runs under constrained resources, designed for resilience under unreliable networks, supports local real-time processing, and forwards data centrally when connectivity allows.

What is the core idea of diskless Kafka under KIP-1150? ::
Topic data is stored exclusively in remote object storage instead of broker local disk, while the Kafka client API stays unchanged — producers/consumers interact with diskless topics exactly as with traditional ones.

What replaces the local sequential log's ordering role in diskless Kafka, and what does it do? ::
The batch coordinator — it tracks where each batch is stored in remote storage and assigns offsets, building a consistent offset stream that consumers query to resolve batch locations.

Why does diskless Kafka eliminate the need for partition leaders and Kafka's traditional replication layer? ::
Because storage is now shared and accessible to all brokers via object storage, any broker can serve reads, and durability/availability are handled by the object store itself rather than by inter-broker replication.

What is the stated trade-off of diskless Kafka's architecture? ::
Reduced storage cost and improved elasticity, at the cost of increased read latency, since data must be fetched from remote storage rather than local disk.

What is incremental (online) learning, and what risk does the chapter flag for it? ::
A model that continuously updates its own parameters from small streaming batches instead of periodic batch retraining; the chapter flags concept drift, accumulation of bias/noise, and reduced auditability of past decisions as risks.

How does the chapter describe Kafka's role as a feature store? ::
Computed feature values are published to a Kafka topic; compacted topics in particular hold the latest feature value per entity key, giving low-latency access for real-time inference.

What pattern does the chapter map an AI agent's behavior onto to argue Kafka fits naturally as its coordination layer? ::
The classic consume-process-produce flow underlying streaming applications: the agent subscribes to observe events, maintains state by processing them, and emits new events representing its decisions/actions.

As of the most recent community research, what is the real-world status of KIP-1150 (diskless Kafka)? ::
Accepted as a directional KIP in March 2026, but the implementation KIPs (1163 Diskless Core, 1164 Diskless Coordinator) are still under discussion — not yet GA in upstream Apache Kafka. Production use today is via vendor forks like Aiven Inkless, WarpStream, and AutoMQ.

