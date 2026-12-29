---
title: "Chapter 7 — Kafka interaction patterns"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 7
tags: [book-notes, kafka, microservices, kafka-connect, transactions]
status: done
---

# Chapter 7 — Kafka interaction patterns

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 7: "Kafka interaction patterns." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Kafka is excellent at asynchronous, decoupled patterns — smart-endpoints/dumb-pipes, CQRS, event sourcing, data mesh, Connect-based integration — but it is a poor fit for request-response, provides no 2PC across external systems, and every delivery-guarantee mechanism (idempotence, transactions, the outbox pattern) exists specifically to compensate for that missing cross-system atomicity.

## Why this matters
Chapters 1–6 built the mechanics of producing, consuming, and contracting data on Kafka around the Customer 360 ODS case study. Chapter 7 steps back to architecture: which microservice interaction patterns Kafka actually supports well, how to decentralize analytical ownership with a data mesh, how to wire up non-Kafka systems with Kafka Connect without writing custom clients, and — the sharpest edge of the whole book so far — how far Kafka's delivery guarantees really reach, and where the architect must build the rest (idempotence, transactions, the transactional outbox).

## Direct quotes from the source
> [!quote] On why Kafka is the wrong tool for request-response
> "Trying to implement request-response using Kafka is not a pattern—it's an antipattern."

> [!quote] On what a "command" and a "query" mean in CQRS
> "a command refers to an operation that changes the state (e.g., creating or updating data), while a query refers to an operation that retrieves data."

> [!quote] On the real purpose of Kafka transactions
> "Kafka's transactions are designed specifically for stream processing applications in a read-process-write pipeline... Kafka transactions guarantee exactly-once semantics in this pipeline, meaning each input event is processed exactly once, with outputs produced only once, even in the event of retries or failures."

> [!quote] On why the transactional outbox doesn't actually eliminate the dual-write problem
> "this pattern shifts the dual-write problem to the outbox cleanup process, which lacks an inherent guarantee that event deletion and publishing to Kafka will be atomic."

> [!quote] On the current state of Kafka and distributed transactions
> "Currently, Kafka does not support the 2PC protocol. However, support for distributed transactions is proposed in KIP-939... which aims to introduce 2PC capabilities in Kafka."

Note on extraction: the raw text for pages 204–244 contained only normal prose, the book's "Field notes" dialogue sections, figure captions, and code/config listings. No embedded text resembling an instruction directed at an AI assistant was found anywhere in this chapter's pages.

## The chapter in full (so you never need to go back to the source)

### 7.1 Using Kafka in microservices

**7.1.1 Smart endpoints and dumb pipes.** In a Kafka architecture, brokers only transport bytes — they never interpret message content — so all processing logic is forced to live at the endpoints (the producing/consuming services), not in the pipe. This is the **smart endpoints, dumb pipes** pattern (Figure 7.1), and it is the only viable model Kafka supports. It contrasts with the **enterprise service bus (ESB)** pattern (Figure 7.2), where middleware also performs validation, authorization, encryption, routing, and auditing — i.e., the pipe itself is smart. Modern architecture treats ESB as an antipattern for two reasons: it centralizes logic into a development bottleneck, and a monolithic ESB product is a logical single point of failure even when clustered.

Rejecting the ESB doesn't make the cross-cutting concerns (encryption, auditing, retries, observability) disappear — they're integration-related, need enterprise-wide standardization, and shouldn't be hardcoded per endpoint. The answer is a **service mesh**: an infrastructure layer that splits each microservice into a *business logic* component and a *system* component handling cross-cutting concerns, reusable and configurable across services. The mesh implements this via the **sidecar pattern** (Figure 7.3) — each microservice runs as two containers, business logic plus a sidecar proxy, with all network traffic routed through the sidecar before reaching the business-logic container. Envoy (envoyproxy.io) is the most widely adopted sidecar proxy implementation. Sidecars are configured centrally by a **service mesh control plane** (Figure 7.4) — e.g., Istio's or Linkerd's control plane — which defines traffic policy, security, load balancing, and observability rules mesh-wide, the same role a service catalog plays for an ESB.

Kafka-enabled services sit awkwardly inside this model: functionality a service mesh sidecar would normally own (batching, retry-on-no-ack) is already implemented inside the Kafka *client library* itself, not the service. This overlap makes Kafka services less naturally compatible with a traditional service mesh. Experimental efforts like Envoy's **Kafka mesh filter** are trying to bridge the gap, but as of this writing there's no definitive, widely adopted solution — it remains a live area of microservices architecture.

**7.1.2 Request-response pattern.** Everything so far in the book has been pub/sub: producers don't know their consumers, and multiple independent consumer groups can read the same data. Request-response — one service sends a request and expects the reply routed back to the *same instance* that sent it — is structurally different and awkward on Kafka. Two hard problems: (1) pairing a request with its response (solved with a **correlation ID** header carried on both), and (2) routing the response back to the *specific instance* that issued the request, not just any member of a consumer group. Frameworks like Spring Kafka (spring.io/projects/spring-kafka) implement this pattern so you don't hand-roll it (flow in Figure 7.5).

The core failure mode (Figure 7.6): in an ordinary consumer group, if an instance dies its partitions are reassigned to a healthy sibling — but that sibling has no memory of the original request, so it cannot correctly process the response. Three mitigation strategies, each with trade-offs:
- **Manual partition assignment** (Figure 7.7) — requests carry the response topic *and partition* explicitly; assignment is fixed by hand, so there's no automatic failover; custom recovery logic is mandatory.
- **Broadcasting via per-instance consumer groups** (Figure 7.8) — each service instance runs its own `group.id` so it receives *every* response and filters for its own correlation IDs; improves availability (a restarted instance under the same group ID can keep reading) at the cost of extra filtering work.
- **Dedicated reply topic per instance** (Figure 7.9) — cleanest isolation, but topic count scales with instance count and becomes an operational burden at fleet scale.

All three variants share two unsolved structural problems: **recovery when the requester fails** (the request context is gone; storing it in external storage helps but costs performance) and **handling unpaired requests** (a response that never arrives within a timeout — resend with idempotence, or route to a dead-letter topic for investigation). The chapter's verdict is blunt: implementing request-response on Kafka is complexity-heavy and widely regarded as an antipattern, because Kafka makes **no guarantee the responder will ever reply** — if it crashes or errors before replying, the requester waits forever unless the application builds its own timeout/retry layer on top. For genuine synchronous request-response, RabbitMQ, gRPC, or plain HTTP are a better natural fit.

**7.1.3 CQRS pattern.** Command Query Responsibility Segregation (CQRS) separates **commands** (state-changing operations) from **queries** (read operations), potentially using entirely different object models, storage technologies, and even separate services (Figure 7.10). CQRS doesn't require splitting into separate microservices — it's a spectrum choice driven by complexity, performance needs, and architecture, and for simple CRUD services it can just be unnecessary overhead. It earns its keep specifically when the query model is meaningfully more complex than the write model, or when reads vastly outnumber writes and need independent scaling.

CQRS fits the Kafka ecosystem naturally and is commonly paired with event sourcing (Figure 7.11): a **command service** (e.g., `OrderService`) writes to its own storage and emits events to Kafka; multiple independent **query services** consume those events and build their own read-optimized views — one holding an in-memory image (`CustomerService`), one denormalizing into a NoSQL store (`InventoryService`), one into Elasticsearch (`AnalyticalService`). This is an excellent fit when you need a complete history of every data change. Trade-offs: **eventual consistency** (read views lag the write side, not updated transactionally), **data duplication** (same data stored multiple times across read models, raising storage cost), and **model synchronization burden** (every business-requirements change must be propagated to the write model *and* every read model independently).

**7.1.4 Event sourcing with snapshotting.** Rebuilding a service's state purely by replaying its full event history is conceptually clean but gets expensive at startup as history grows. Kafka's own compacted topics solve a *related* but different problem (only the latest value per key is guaranteed retained) — not suitable when you need the full audit history. The chapter's answer is **event sourcing with snapshotting**: periodically persist the current materialized state (a snapshot) to external storage (e.g., MongoDB), alongside the exact `<topic, partition, offset>` position in the Kafka log where that snapshot was taken (Figure 7.12). Snapshot triggers can be time-based (daily), count-based (every 100,000 events), or business-event-based (end-of-day in banking). On startup, a service loads the latest snapshot, then replays only the events *after* that recorded offset — dramatically cutting recovery time versus full replay. The cost: snapshotting adds processing/storage overhead, and keeping snapshot state consistent under concurrent updates or mid-snapshot failures is genuinely hard.

**7.1.5 Having "hot" and "cold" data.** Retaining large volumes of Kafka data for a long time, on local broker disks, gets expensive — and most access is skewed toward recent ("hot") data anyway. **Tiered storage** (Kafka 3.6.0+) splits storage into a hot tier (local broker disk, low latency) and a cold tier (cheaper cloud storage — S3, Azure Blob, GCS, or custom), letting Kafka retain data indefinitely without being capped by local disk size (Figure 7.13). Enable it cluster-wide with `remote.log.storage.system.enable=true`, or per-topic with `remote.storage.enable`. Access stays transparent to consumers regardless of tier; if remote storage is briefly unreachable, local-only operations keep working and Kafka surfaces a clear error for operations that genuinely need the unreachable remote segment. Kafka never deletes local segments until they're confirmed copied remotely, even past local retention limits — this guarantees no gap between local and remote data. Tiered storage also changes follower behavior: followers must copy local data from the leader *and* replicate remote log metadata from the remote log manager to reconstruct any auxiliary state they need. Offload cadence isn't manual — the **Remote Log Manager** automatically moves closed/inactive segments (plus their index files) after a segment roll, tunable indirectly via `segment.bytes`, `segment.ms`, and `remote.log.manager.task.interval.ms`; use `remote.log.manager.copy.max.bytes.per.second` and related quota settings to avoid overloading infrastructure during offload. Compacted-topic tiering specifically needs Confluent Tiered Storage (Confluent Platform 7.6+) — vanilla open-source Kafka tiered storage doesn't cover compacted topics as of this writing.

### 7.2 Decentralizing analytical data with a data mesh
Operational data (produced continuously by microservices doing their job) is different from **analytical data** — data aggregated for long-term analysis, traditionally centralized into a data warehouse (structured, BI-optimized) or data lake (raw, flexible-format). Centralizing works for comprehensive cross-domain analysis, but it overwhelms the central analytics team, who can't realistically keep up with every domain's evolving model. The **data mesh** paradigm (datamesh-architecture.com) applies microservice-style decomposition to analytical data via four principles:

- **Domain ownership (7.2.1)** — responsibility for analytical data moves to the domain teams who actually understand it, away from a central analytics team. This aligns naturally with event-driven ownership (chapter 6): the *producer* owns the domain knowledge and decides what to expose and how to structure it; topics and schemas (via Schema Registry) become the natural domain boundary. The real friction appears when a use case needs data spanning *multiple* domains — that requires deliberate cross-team collaboration processes, since no central authority can just mandate interoperability.
- **Data as a product (7.2.2)** — exposed data must meet the bar of a public interface: documented, contract-governed, quality-guaranteed. Kafka supports this directly — events are data products whose structure is defined by data contracts (Schema Registry), and Kafka's schema-compatibility rules let those contracts evolve without breaking consumers. The chapter flags a real, recurring gap: analytical/business models and the technical Schema Registry contracts often drift apart, requiring deliberate alignment work (same tension raised in chapter 6).
- **Federated governance (7.2.3)** — decentralization doesn't exempt domains from enterprise-wide legal/security/business policy: personal-data protection (GDPR/CCPA — access control, anonymization), standardized data structures (e.g., are IDs integers or strings, enforced for cross-system compatibility), logging/profiling guidelines (to catch errors proactively), and access policies (who can touch which data product). Kafka as the integration layer supports this *style* of governance but provides limited built-in enforcement — regular audits/reviews are needed to keep the decentralized model compliant.
- **Self-serve platform (7.2.4)** — without tooling, "every domain owns its own data" just recreates bottlenecks at smaller scale. A self-serve platform needs: lifecycle tooling for creating/monitoring/publishing data products; discovery (so consumers can find what exists); a request process for changes; and automated policy enforcement (compliance without manual gatekeeping). This is technically supported through DataOps practices (expanded in chapter 10).

A key clarifying point closes the section: even with full data-mesh alignment, Kafka does **not** need to be the system of record — the producing system remains the actual source of truth; Kafka's job is exposing that data through governed, well-defined interfaces (event streams), not owning it.

### 7.3 Using Kafka Connect
**Kafka Connect** is a standalone framework for moving data between external systems (databases, filesystems, cloud storage, business apps) and Kafka with minimal/no custom code. You configure a **connector** via a JSON configuration file; the actual technology integration logic lives in installable **plugins** (Java libraries). Two connector types: **source connectors** pull data from an external system into Kafka topics; **sink connectors** push data from Kafka topics into an external system — and each is independently optional (you can run just a source, just a sink, or both). Propagation is real-time but its speed depends on connector config, source/sink system performance, network bandwidth, and Connect instance capacity. Benefits: a marketplace of ready-made plugins (fast time-to-market), a customizable API for writing your own plugin when none exists or licensing is a blocker, centralized REST API management (create/start/stop/manage connectors), and native scalability with automatic failover built into the framework (Figure 7.14).

**7.3.1 Kafka Connect at a glance.** After installing a plugin and writing a connector config (JSON), you deploy it via the REST API and the connector starts running on a Connect server. Kafka Connect needs no dedicated external database for its own bookkeeping — it stores everything in Kafka topics (Figure 7.15): `connect-configs` (connector configuration), `connect-offsets` (source connector offset tracking, detailed in 7.3.5), and `connect-statuses` (running connector status). Connectors behave as ordinary Kafka clients: **source connectors act as producers** (all producer config from chapter 3 applies), **sink connectors act as consumers** (standard consumer config from chapter 4 applies, including an auto-assigned or explicit per-connector `group.id` governing its partition assignment and offset tracking). When serialization format requires it, connectors talk to the Schema Registry directly. Kafka Connect is scoped to a *single* Kafka cluster — all its connectors and internal topics live inside that one cluster.

**7.3.2 Internal Kafka Connect architecture.** Connect servers form a cluster for scaling and fault tolerance; each running process is a **Kafka Connect worker**, responsible for the full lifecycle (start/stop/monitor) of the connectors assigned to it — typically one worker per container (Figure 7.16). Inside a worker, a connector's copy-logic is split into **tasks**, which run in parallel (one thread each); the connector config caps the maximum task count, and tasks can be configured differently (e.g., one task per database table). All workers in a cluster share one `group.id` — even for source connectors that act as producers — purely to coordinate worker membership: workers heartbeat to a group coordinator, and if one stops heartbeating its tasks get redistributed to surviving workers. This Connect-worker-level `group.id` is distinct from a source connector's own internal consumer `group.id` (if it embeds a consumer) — two unrelated coordination layers. If a *task* itself fails (e.g., a sink write violates a database constraint), it enters a **FAILED** state and does **not** auto-restart — this requires active monitoring and a manual restart after fixing the root cause.

**7.3.3 Converters.** Three distinct data representations exist across a Connect pipeline: the external system's native format (e.g., DB rows), Kafka Connect's internal `ConnectRecord` format (with `SourceRecord`/`SinkRecord` subclasses, Figure 7.17), and Kafka's own wire format (commonly Avro/JSON/Protobuf). **Converters** translate between `ConnectRecord` and Kafka's on-wire bytes — every connector configures one. For a source connector (Figure 7.18): the connector reads native-format records, converts them to `ConnectRecord`, and the converter (e.g., `AvroConverter`, pulling the schema from Schema Registry) serializes that into Kafka. For a sink connector (Figure 7.19) the flow reverses: the converter deserializes Kafka bytes into `ConnectRecord`, and the sink connector converts that into the external system's native format. Because converters only ever touch the Kafka/`ConnectRecord` boundary, they're fully decoupled from any specific external system and are reusable across every connector type.

**7.3.4 Single message transformations (SMTs).** Beyond pure one-to-one data transfer, Kafka Connect supports pluggable, stateless transformations — casting types, filtering messages, renaming fields — built in (Confluent's transforms docs) or custom-written by implementing `org.apache.kafka.connect.transforms.Transformation`. SMTs process exactly one message in, at most one modified message out (Figure 7.20) — never batched, hence "single message." They operate on the internal `ConnectRecord` format (sitting between the converter and the connector in the pipeline), can be chained, and the chain is statically defined in connector config — any change requires redeploying the connector. For genuinely complex transformations (joins, aggregations, stateful logic), a streaming framework like Kafka Streams or Flink (chapter 8) is the right tool, not SMTs.

**7.3.5 Source connectors.** Source connectors poll external systems at a configured interval, acting as a client to them. They face two system-specific challenges with no generic solution: **parallel loading** (the unit of parallelism is the task; e.g., assign one database table per task, Figure 7.21) and **detecting what's new** (the connector needs some notion of an offset *in the source system* — e.g., an `updated_time` column — stored in the `connect-offsets` topic; each poll queries for rows newer than the last stored offset, Figure 7.22). Because connectors are ordinary Java applications, they can also spawn extra background threads (e.g., to prefetch data asynchronously ahead of the next `poll()` call) beyond the basic poll-per-task model.

**7.3.6 Sink connectors.** Sink connectors read from Kafka, so they get native partitioning and offset tracking for free, acting as a standard Kafka consumer group internally — partitions are distributed across tasks the same way partitions are distributed across consumer instances (Figure 7.23; a topic with fewer partitions than tasks leaves some tasks with no assignment for that topic). Error handling for non-retriable failures (e.g., a database constraint violation) is configurable: **fail the connector entirely** (requires active monitoring to notice and fix), or **route to a dead-letter topic (DLT)** and keep processing everything else (the DLT itself then needs monitoring/alerting).

**7.3.7 Changes in the incoming data structure.** Connectors are meant to adapt dynamically: a source connector loading "all tables in a schema" should detect newly added tables and spin up tasks for them; when the input schema itself changes (e.g., a new DB column), `auto.register.schemas` controls whether the serializer auto-registers the new schema (subject to Schema Registry compatibility rules). An incompatible schema registration simply fails the connector — recovery requires stopping it, fixing the mismatch, and potentially resetting its offsets, which is inherently disruptive. Sink connectors face the mirror problem on the Kafka side: adding partitions triggers an ordinary consumer rebalance reassigning tasks, and adding new topics may require provisioning matching resources (e.g., new tables) in the target system.

**7.3.8 Integrating Kafka and databases.** The most common Connect use case. **JDBC source/sink connectors** (community-licensed) work via the JDBC protocol against any database with a compatible driver.
- *JDBC source connector*: one task per table, dynamically adapting to added/removed tables; each table maps to one topic. Four tracking modes: **Bulk** (reload the whole table each poll — duplicate-prone, unsuitable for large tables), **Incrementing** (track via an incrementing sequence/primary-key column — detects inserts only, not updates, ideal for immutable data), **Timestamp** (track via a last-modified timestamp column — catches updates), **Incrementing + Timestamp** (combine both for more precise tracking), and **Query** (a custom SQL query replaces full-table polling, can join multiple tables for enrichment, and must manage its own offset tracking or compose with incrementing/timestamp). It cannot detect **hard deletes** at all (no row = no signal); soft deletes via a "deleted" flag column work fine.
- *JDBC sink connector*: one task per subset of Kafka partitions; each topic maps to one table. Two write modes: **Insert** (plain `INSERT`) and **Upsert** (idempotent — insert if the primary key is new, update if it exists). A **tombstone** message (null value) is interpreted as a delete of the matching key's row.
- *Limitation of JDBC connectors generally*: they need specific table structures (dedicated tracking columns) and cannot do hard deletes.
- *Alternative — log-based CDC (e.g., Debezium)*: reads the database's transaction log directly instead of issuing `SELECT`s, capturing every change type including deletes, with no schema prerequisites on the source tables. Trade-off: the transaction log itself must be exposed to the connector, which is a real security consideration.

**7.3.9 Creating a connector for the Customer 360 ODS.** Config-only integration is attractive — minimal dev time, "just a few well-placed scripts" nostalgia — but raises a real data-engineering concern: a JDBC source connector reads the raw database model directly, bypassing the data-contract layer entirely, essentially exposing internal schema to the integration tier. The book's mitigation: run Kafka Connect on an isolated cluster dedicated to this purpose, rather than embedding it in a shared production cluster. For the ODS, instead of the usual `TransactionService` producing explicitly, the architects can use a JDBC source connector to load straight from the transactions table into the `TRANSACTIONS` topic (Listing 7.1, reproduced in `Examples/Ch7-connect-config-example.json`): `connector.class: JdbcSource`, `tasks.max: 1` (one table), `topic.prefix: connect-` (final topic name = prefix + table name), a Postgres `connection.url`, `mode: incrementing` with `incrementing.column.name: ID` (transactions are immutable, so incrementing-only tracking is sufficient and simpler than timestamp tracking), an `AvroConverter` pointed at the Schema Registry, and `table.whitelist: public.transactions`. Deploying this config via the REST API starts the transfer immediately.

**7.3.10 Common Kafka Connect problems.** Six recurring operational pain points:
- *Data type mismatches* — external types (enums, geospatial data, arrays/structs, inconsistent boolean encodings like 0/1 vs Y/N vs true/false) often have no direct Kafka-format equivalent, forcing custom serializers or SMTs.
- *Defining offsets in the source system* — some systems expose only current state, with no change-tracking mechanism at all, forcing a resource-intensive full dump that risks duplicate records in Kafka.
- *Parallelizing loading of data* — systems lacking natural partitioning (e.g., one giant CSV file) can't be split across tasks without manual preprocessing, capping throughput to a single task.
- *Imbalance in task distribution* — Connect balances by *task count*, not by actual workload; tables (or files) varying wildly in size/update frequency create lopsided real load even with an "even" task split.
- *Calculating memory requirements* — highly variable by connector type, data volume, task parallelism, and transformation complexity; needs ongoing monitoring/tuning rather than a one-time sizing pass.
- *Schema evolution and poison pill messages* — a source-side schema change that breaks Avro compatibility causes write failures and **stops the connector outright**, since source connectors have no DLT support; a sink-side schema mismatch, by contrast, *can* be routed to a DLT without halting the connector. Because Connect replicates data field-by-field (not as an opaque blob), every participating system must independently stay schema-aware, making coordinated schema change a genuine cross-team challenge.
- *Management of the DLT* — Kafka provides zero built-in DLT tooling; monitoring, alerting, and reprocessing are entirely custom. Messages landing in a DLT are *lost from the main flow* until manually reconciled — once the target schema is fixed, resuming correct event order is hard, sometimes forcing a full data reload.

### 7.4 Ensuring delivery guarantees
Undetected data loss is one of the most serious risks in asynchronous messaging, and it can enter at any of five points: the producer never sent the message; it was never actually written to the broker and the missing ack went unhandled; it was written and ack'd by the leader but the leader died before replicating to followers; retention deleted it before it was consumed; or it was consumed and the offset committed, but processing threw an unhandled exception afterward. End-to-end tracing (logging every hop) is the general answer but is resource-intensive at volume. The mirror-image risk is **duplication**: a producer may resend an already-delivered-but-unacknowledged batch, or a consumer may reprocess data if it crashes before committing an offset for already-processed messages.

**7.4.1 Producer idempotence.** Enabled by default since Kafka 0.11.0 (`enable.idempotence=true`), idempotence guarantees each message is written to a partition exactly once even across retries, fixing two specific failure modes: **duplicate messages** (an acked-but-lost-ack batch getting resent) and **out-of-order messages** (a failed-then-retried earlier batch landing after a later, successfully-acked one). The mechanism: each producer gets a unique ID, and each batch per partition gets a monotonically increasing sequence number; a broker only writes a batch whose sequence number matches its expectation, and rejects (with a retriable exception, prompting correct-order retry) anything out of sequence. Before idempotence existed, setting `max.in.flight.requests.per.connection=1` was the manual workaround (only one unacknowledged batch per partition at a time) — idempotence supersedes this and allows up to 5 in-flight requests safely. Required companion settings: `max.in.flight.requests.per.connection` ≤ 5, `retries` > 0, and `acks=all` (full in-sync-replica acknowledgment). Sequence numbers and producer IDs are entirely internal — not exposed via the Kafka API.

**7.4.2 Understanding Kafka transactions.** Database transactions are judged by **ACID**: Atomicity (all-or-nothing), Consistency (valid-state-to-valid-state), Isolation (no visibility into in-flight transactions), Durability (committed = permanent). Kafka's transactions are a different, narrower thing: built specifically for the **read-process-write** pipeline of stream-processing applications (read from a topic, process, write to one or more output topics), guaranteeing **exactly-once semantics** — each input event is processed exactly once and its outputs are produced exactly once, surviving retries/failures. Worked example (Figure 7.24): `OrderService` reads from `ORDERS` and must write exactly one `Shipment`, one `Billing`, and one `Inventory` event per order — duplicating or dropping any of the three would corrupt downstream state. The atomicity spans *four* writes treated as one unit (Figure 7.25): the `__consumer_offsets` write marking the input as read/processed, plus the writes to `SHIPMENTS`, `BILLING`, and `INVENTORY` — all four succeed together or none are visible at all; a pre-commit failure makes the input get reprocessed with nothing downstream visible from the failed attempt.

Although designed for stream-processing frameworks (which manage transactions automatically), **any** producer can use the transaction API directly — `initTransaction`, `beginTransaction`, `send()` (any number of times), then `commitTransaction` or `abortTransaction` (Figure 7.26) — to group arbitrary multi-topic writes atomically, independent of stream processing. On the read side, the consumer's `isolation.level` controls visibility: **`read_committed`** (default) returns only committed transactional messages, filtering out aborted ones; **`read_uncommitted`** returns everything, committed or aborted (Figure 7.27). Non-transactional messages are visible under both settings regardless. A practical hazard: a transaction that's opened but never committed or aborted blocks `read_committed` consumers on that partition until it resolves — Kafka eventually force-aborts it via timeout, but a chronically slow/stuck producer app can create real consumer-side stalls in the meantime.

**7.4.3 Transactional outbox pattern.** Kafka has no support for **distributed transactions** spanning independent systems — the standard protocol for that, **two-phase commit (2PC)** (a "prepare" round where every participant votes ready/fail, then a "commit" or "abort" round applied to all), is not implemented in Kafka today, though **KIP-939** proposes adding 2PC participation. This surfaces concretely as the **dual-write problem**: e.g., `ProfileService` must both save an updated profile to its own transactional database *and* emit a Kafka event notifying the rest of the system — two independent writes with no way to make them atomic together. Whichever order you pick has a failure mode: DB-succeeds-then-Kafka-fails leaves other systems unaware of a real change; Kafka-succeeds-then-DB-fails announces a change that never actually happened.

The **transactional outbox pattern** (Figure 7.28) resolves this by converting the problem into a single-database transaction: an **outbox table** (e.g., `ProfileEvents`) receives the event row in the *same* local DB transaction as the actual profile update — so both either commit together or roll back together, inside one system's native ACID guarantees. A separate **message relay** process then polls the outbox table for new rows and publishes them to Kafka, retrying until successful, then either deleting published rows or tracking the last-sent event ID. Crucially, this doesn't eliminate the dual-write problem — it **relocates** it to the relay's cleanup step: deleting the outbox row and publishing to Kafka are still two separate operations with no inherent atomicity between them, so imperfect synchronization there can still produce duplicate Kafka messages (if a publish is retried) or orphaned outbox rows (if cleanup fails after a successful publish). The practical mitigation is the same one used throughout the chapter: design consumers to be idempotent, and fall back to reconciliation processes or a full data reload when things drift. The relay is commonly built as its own microservice, but the book notes it may be cleaner to implement it as a Kafka Connect source connector that monitors the outbox table directly, reusing Connect's operational machinery instead of hand-rolling a poller.

### 7.5 Online resources
The chapter closes with links to: Kong's "What is a Service Mesh?" explainer; Envoy's Kafka mesh filter documentation; a DZone guide to synchronous request-reply with Spring Kafka; the Confluent Hub connector marketplace; Confluent's Kafka Connect architecture documentation; a Confluent blog deep-dive on converters and serialization; a Confluent blog on Kafka transactions; and the official KIP-939 proposal for 2PC participation.

## Core concepts (quick-scan version)

| Concept / term | One-line definition |
|---|---|
| Smart endpoints, dumb pipes | Kafka brokers only transport bytes; all logic must live at producer/consumer endpoints |
| Enterprise service bus (ESB) | Middleware that both transports *and* processes messages; considered an antipattern (bottleneck + SPOF) |
| Service mesh | Infrastructure layer splitting a microservice into business logic + a sidecar handling cross-cutting concerns |
| Sidecar pattern | Two containers per service: business logic + sidecar proxy; all traffic routes through the sidecar |
| Service mesh control plane | Central component (Istio, Linkerd) configuring all sidecars' traffic/security/LB rules |
| Kafka mesh filter | Experimental Envoy feature attempting to reconcile Kafka client libraries with service mesh sidecars |
| Correlation ID | Header pairing a request with its response in the Kafka request-response pattern |
| Request-response on Kafka | Antipattern; no guarantee a responder ever replies; needs manual correlation + instance-routing logic |
| CQRS | Command Query Responsibility Segregation — separate models/paths for writes (commands) vs. reads (queries) |
| Event sourcing with snapshotting | Periodically persist materialized state + its `<topic,partition,offset>` to avoid full replay on restart |
| Tiered storage | Kafka 3.6+ feature splitting hot (local disk) vs. cold (S3/Azure/GCS) data tiers |
| Remote Log Manager | Component automatically offloading closed/inactive segments to remote tiered storage |
| Data mesh | Decentralized analytical-data paradigm: domain ownership, data as a product, federated governance, self-serve platform |
| Domain ownership | Analytical data responsibility sits with the domain/producer team, not a central analytics team |
| Data as a product | Exposed data meets public-interface standards: documented, contract-governed, quality-guaranteed |
| Federated governance | Enterprise-wide compliance (privacy, structure, logging, access) enforced consistently across decentralized domains |
| Self-serve platform | Tooling for data product lifecycle, discovery, change requests, and automated policy enforcement |
| Kafka Connect | Framework for integrating external systems with Kafka via configured connectors, minimal/no code |
| Source connector | Pulls data from an external system into Kafka; acts as a producer |
| Sink connector | Pushes data from Kafka into an external system; acts as a consumer |
| Kafka Connect worker | A running process managing the lifecycle of assigned connectors/tasks; workers form a cluster |
| Task | Unit of parallelism inside a connector; runs in its own thread |
| `connect-configs` / `connect-offsets` / `connect-statuses` | Internal Kafka topics storing connector config / source offsets / status |
| ConnectRecord / SourceRecord / SinkRecord | Kafka Connect's internal data representation and its source/sink subclasses |
| Converter | Serializes/deserializes between ConnectRecord and Kafka's wire format (e.g., AvroConverter) |
| Single Message Transformation (SMT) | Stateless, one-message-in/one-message-out transform chained in connector config |
| JDBC source connector modes | Bulk, Incrementing, Timestamp, Incrementing+Timestamp, Query |
| JDBC sink connector modes | Insert, Upsert; tombstone (null value) = delete |
| Debezium / log-based CDC | Reads DB transaction logs directly; captures all change types incl. deletes; exposes the log (security concern) |
| Dead-letter topic (DLT) | Destination for non-retriable error messages; no built-in Kafka management — custom monitoring required |
| Poison pill message | A message incompatible with a downstream system/schema, breaking a connector or routing to a DLT |
| Producer idempotence | `enable.idempotence=true` (default since 0.11.0); unique producer ID + per-partition sequence numbers prevent dup/out-of-order writes |
| ACID | Atomicity, Consistency, Isolation, Durability — the classic database transaction properties |
| Kafka transactions / exactly-once semantics | Atomic read-process-write across `__consumer_offsets` + output topic writes, for stream-processing pipelines |
| `isolation.level` | Consumer setting: `read_committed` (default, filters aborted) vs. `read_uncommitted` (sees everything) |
| Two-phase commit (2PC) | Prepare-then-commit/abort protocol for distributed transactions; not supported by Kafka today (KIP-939 proposes it) |
| Dual-write problem | No atomicity between an external-system write and a Kafka write when 2PC isn't available |
| Transactional outbox pattern | Write event to a local outbox table in the same DB transaction as the business write; a relay publishes it to Kafka later |
| Message relay | Separate process (or Kafka Connect source connector) polling the outbox table and publishing to Kafka |

## Explain it simply (the Feynman test)
**CQRS** is like a restaurant that uses two totally different systems for taking orders versus restocking the pantry: the waiter's order pad (write/command side) is optimized for speed and simplicity, while the kitchen's inventory spreadsheet (read/query side) is optimized for "what do we have, where, and how much" — they're connected (an order eventually updates inventory) but they don't have to be the same document, and in fact keeping them separate lets each one be good at its own job. The catch is that the inventory sheet is always a little behind what the waiter just wrote down — that lag is "eventual consistency."

**Event sourcing with snapshotting** is like keeping a diary of your bank account: "+$50 on Monday, −$20 on Tuesday, +$100 on Wednesday..." If you want to know your balance today, you could re-read the *entire* diary from day one every single time — technically correct, but absurd once the diary is years long. Snapshotting is just writing "balance as of last Sunday: $340" in the front of the diary every week, so next time you only replay the few entries *since* that Sunday instead of your whole financial history.

**The transactional outbox pattern** is like mailing a letter and keeping a carbon copy in your own filing cabinet, at the same moment you write it — both happen as one physical act (you can't accidentally keep the copy but fail to write the original). A mail carrier (the relay) then regularly checks your filing cabinet for un-mailed copies and takes them to the post office, retrying if a pickup fails. The pattern doesn't make the *mail carrier's* trip atomic with anything — if the carrier's truck breaks down after leaving your house but before reaching the post office, you still have to figure out whether that letter actually got mailed or not. That's exactly why outbox cleanup can still produce duplicates or orphaned rows.

## First-principles breakdown
Why does exactly-once semantics require *both* idempotent producers *and* transactions, rather than either alone? Idempotence solves a narrow, single-producer, single-partition problem: "did my own retried write land twice?" It cannot, by construction, reason about a *multi-step, multi-topic* operation — it has no concept of "this write to topic A and that write to topic B are one unit." A read-process-write pipeline, though, needs exactly that: one input offset commit (itself a write, to `__consumer_offsets`) plus N output writes (to N different topics/partitions) must all become visible together or not at all. That's a cross-partition atomicity problem, which idempotence — scoped to one producer-partition pair — structurally cannot provide. Transactions add the missing piece: a transaction coordinator that tracks every partition touched by a transactional ID and only marks them all "committed" (visible to `read_committed` consumers) simultaneously. Idempotence is still required *underneath* transactions because a transaction can internally retry individual sends, and without idempotence those retries could themselves duplicate records inside an otherwise-correct transaction. So the pairing isn't redundant — it's layered: idempotence guarantees correctness of each individual write-with-retries; transactions guarantee correctness of the *set* of writes as one all-or-nothing unit.

The deeper ground truth the outbox pattern responds to: **atomicity is a property one storage system can offer across its own writes, but no protocol-free way exists to extend it across two independent systems without a shared coordinator (2PC) or a trick that collapses two writes into one.** The outbox pattern is exactly that trick — it doesn't give Kafka and the database a joint transaction; it makes the *second* write (to Kafka) unnecessary at commit time by replacing it with a *first* write (to a plain table) inside the database's own existing transaction boundary, then deferring the actual cross-system hop to an asynchronous step that's allowed to be eventually consistent and retried freely. Where this hits its boundary: the pattern only fully works because "retry until it lands, and tolerate duplicates downstream" is an acceptable failure mode for the *relay-to-Kafka* hop — which is true here because Kafka consumers can be made idempotent. If the second system in a dual-write problem couldn't tolerate retried-duplicate delivery (e.g., a payment gateway that charges a card on each call with no idempotency key of its own), the outbox pattern's "just retry" fallback stops being safe, and you're back to needing either real 2PC (KIP-939, not yet available) or a system-specific idempotency mechanism on that second system.

## Visual representation

![Smart endpoints, dumb pipes](Images/Ch7-Figure-7.1-smart-endpoints-dumb-pipes.png)
*Figure 7.1 (book's original). All processing logic sits at Service A/B; the Kafka broker in the middle is a pure, dumb transport pipe.*

![Service mesh sidecar pattern](Images/Ch7-Figure-7.3-service-mesh-sidecar.png)
*Figure 7.3 (book's original). Business logic and integration logic split into separate containers; all traffic flows through the sidecar proxy.*

![Request-response pattern over Kafka](Images/Ch7-Figure-7.5-request-response-pattern.png)
*Figure 7.5 (book's original). RequestResponseService and ResponderService each run a producer+consumer pair; correlation ID pairs request and response.*

![CQRS: separate write and read models](Images/Ch7-Figure-7.10-cqrs-write-read-split.png)
*Figure 7.10 (book's original). Separate write API/command model/write database vs. read API/query model/read database, asynchronously replicated.*

![CQRS implemented with Kafka](Images/Ch7-Figure-7.11-cqrs-with-kafka.png)
*Figure 7.11 (book's original). OrderService (command) emits to the Orders topic; CustomerService, InventoryService, and AnalyticalService (query services) each build their own read model.*

![Event sourcing with snapshotting](Images/Ch7-Figure-7.12-event-sourcing-snapshotting.png)
*Figure 7.12 (book's original). A periodic snapshot is uploaded to MongoDB; on restart, state restores from the snapshot plus only the events after it.*

![Tiered storage: hot and cold data](Images/Ch7-Figure-7.13-tiered-storage-hot-cold.png)
*Figure 7.13 (book's original). Hot data on local broker disk; cold data periodically offloaded to remote cloud storage (e.g., Amazon S3).*

![Kafka Connect plugins](Images/Ch7-Figure-7.14-kafka-connect-plugins.png)
*Figure 7.14 (book's original). A DB source connector and an Azure sink connector running independently inside Kafka Connect, each requiring its own plugin.*

![Kafka Connect in the Kafka ecosystem](Images/Ch7-Figure-7.15-kafka-connect-ecosystem.png)
*Figure 7.15 (book's original). Kafka Connect's internal topics (connect-configs/offsets/statuses), REST API, and its relationship to source/sink systems and Schema Registry.*

![Kafka Connect cluster: workers and tasks](Images/Ch7-Figure-7.16-connect-cluster-workers-tasks.png)
*Figure 7.16 (book's original). Connector tasks distributed across three Kafka Connect workers.*

![Converters in source and sink connector flows](Images/Ch7-Figure-7.18-7.19-converters-source-sink.png)
*Figures 7.18–7.19 (book's original). Source flow: DB → ConnectRecord → AvroConverter → Kafka. Sink flow: Kafka → AvroConverter → ConnectRecord → DB.*

![Single message transformations](Images/Ch7-Figure-7.20-single-message-transformations.png)
*Figure 7.20 (book's original). Chained, stateless SMTs (Filter, Cast, Rename) sitting between the converter and the connector on both source and sink sides.*

![Exactly-once read-process-write](Images/Ch7-Figure-7.24-exactly-once-read-process-write.png)
*Figure 7.24 (book's original). OrderService reads one Order event and atomically produces one Shipment, one Billing, and one Inventory event.*

![Atomic multi-topic transaction](Images/Ch7-Figure-7.25-atomic-multi-topic-transaction.png)
*Figure 7.25 (book's original). A single transaction atomically writes to __consumer_offsets plus the Shipments, Billing, and Inventory topics.*

![Transactional outbox pattern](Images/Ch7-Figure-7.28-transactional-outbox-pattern.png)
*Figure 7.28 (book's original). ProfileService writes Profiles and ProfileEvents in one DB transaction; a message relay process polls ProfileEvents and publishes to Kafka.*

```mermaid
flowchart LR
    subgraph Write side
    U1[UI / client] --> W[Write API] --> CM[Command model] --> WDB[(Write database)]
    end
    WDB -. async replication .-> RDB[(Read database)]
    subgraph Read side
    RDB --> QM[Query model] --> R[Read API] --> U2[UI / client]
    end
```

```mermaid
flowchart TD
    A[ProfileService: update profile] --> B[(DB transaction)]
    B --> C[Write Profiles row]
    B --> D[Write ProfileEvents row]
    C & D --> E{Transaction commits}
    E --> F[Message relay polls ProfileEvents]
    F --> G[Publish event to Kafka]
    G --> H{Publish succeeded?}
    H -- yes --> I[Delete row / advance last-sent ID]
    H -- no --> F
```

## Worked example — built directly in your vault
The chapter's JDBC source connector configuration for the Customer 360 ODS (Listing 7.1) is concrete and directly runnable as a Kafka Connect REST payload; reproduced at `Claude Notes/Sources/Kafka for Architects/Examples/Ch7-connect-config-example.json`. It mirrors the book's exact setup: `JdbcSource` connector class, one task, `connect-` topic prefix, Postgres connection to `trans_db`, `incrementing` mode keyed on the `ID` column (transactions are immutable, so this is sufficient without timestamp tracking), an `AvroConverter` pointed at the Schema Registry, and `table.whitelist: public.transactions`.

The chapter's transactional outbox pattern (Figure 7.28) is also concretely specified as a database schema; reproduced as a runnable DDL sketch at `Claude Notes/Sources/Kafka for Architects/Examples/Ch7-outbox-schema.sql`, modeling the `Profiles` business table and the `ProfileEvents` outbox table written in the same transaction, plus the columns a message relay needs (event payload, created timestamp, and a published/sent marker for safe polling and cleanup).

## Real-world implementation guide
Checklist for choosing between request-response, CQRS, and event sourcing on a Kafka-based architecture:
1. **Default to pub/sub.** If a service genuinely needs synchronous request-response semantics, first ask whether gRPC, HTTP, or a queue like RabbitMQ would serve better — only reach for Kafka's request-response workarounds (correlation ID + one of the three routing strategies) if the message must travel through the same durable, replayable log as everything else.
2. **Reach for CQRS specifically when the read and write models genuinely diverge** — different complexity, different scaling needs, different storage technology per read view — not as a default for every service. For plain CRUD, skip it; the eventual-consistency and model-synchronization costs aren't worth paying.
3. **Reach for event sourcing when you need a true historical audit trail of every state change**, not just the current state. If you adopt it, budget for snapshotting from day one — don't wait until replay time becomes a production incident to add it.
4. **Decide your hot/cold data policy explicitly** if retention needs stretch past what's comfortable on local broker disk — tiered storage (3.6+) is the native answer; know it doesn't yet cover compacted topics outside Confluent's commercial tiered storage.
5. **If you're evaluating a data mesh**, map your organization against all four principles (domain ownership, data as a product, federated governance, self-serve platform) before adopting Kafka as the mesh's technical backbone — Kafka supports the *pattern* well but enforces none of the governance automatically.

Checklist for standing up a Kafka Connect pipeline:
1. **Decide source vs. sink vs. both** — they're fully independent; you don't need a matching sink for every source.
2. **Isolate Kafka Connect on its own cluster** if connectors will read raw database tables directly, to avoid quietly bypassing your data-contract layer in production.
3. **Pick the right tracking mode for a JDBC source** — `incrementing` for immutable insert-only data (transactions, events); `timestamp` or `incrementing+timestamp` when updates matter; `query` mode when you need joins or custom offset logic.
4. **Plan for schema evolution before it happens** — know whether `auto.register.schemas` is safe for your compatibility mode, and have a runbook for the "connector stopped because of an incompatible schema" incident.
5. **Configure DLT routing on every sink connector you can** (source connectors can't use one) and put real monitoring/alerting on the DLT itself — an unmonitored DLT is silent data loss with extra steps.
6. **Size tasks and memory with real production data volumes**, not table counts — imbalanced task distribution and memory sizing both bite hardest with skewed table/file sizes.

Checklist for delivery guarantees:
1. **Confirm `enable.idempotence=true`, `acks=all`, and `max.in.flight.requests.per.connection` ≤ 5** on every producer where duplicate or out-of-order writes would be a real problem (this is the default in modern Kafka — verify it hasn't been overridden).
2. **Use Kafka transactions only where you actually have a read-process-write pipeline** spanning multiple topics/partitions that must be atomic together — not as a blanket "turn on exactly-once" switch.
3. **Set consumer `isolation.level=read_committed`** (the default) anywhere a consumer must never see data from an aborted transaction.
4. **If you have a dual-write problem** (a service writing to its own DB and emitting to Kafka), implement the transactional outbox pattern rather than picking an ad hoc write order — and make the downstream consumer idempotent regardless, since the outbox's own relay step is not itself atomic.
5. **Track KIP-939** if your architecture has a genuine, recurring need for true 2PC across Kafka and an external system — until it ships, the outbox pattern (or a system-specific idempotency key) is the production answer.

## What the source doesn't tell you — community perspective
A web search was run for current community guidance on Kafka transactions/exactly-once semantics and the transactional outbox pattern.

- Community discussion (Confluent engineering blog and conference talks on Kafka transactions) consistently flags that transactions carry a real latency/throughput cost that this chapter doesn't quantify: transaction markers and the two-phase-commit-like coordinator protocol *within* Kafka's own transaction API add overhead per transaction, so teams are advised to batch multiple records per transaction rather than opening a transaction per message — exactly-once semantics is not "free" once enabled.
- A recurring, widely discussed pitfall with the transactional outbox pattern in the broader (non-Kafka-specific) microservices community is the **outbox table becoming a hidden bottleneck**: if the relay polls too aggressively or the table isn't indexed/pruned properly, the outbox table itself becomes a write-contention hotspot on the primary database — the same database the business logic is also writing to. The commonly recommended mitigation (matching the book's own suggestion to use CDC/Debezium or a Kafka Connect source connector instead of a custom poller) is to read the outbox via log-based CDC rather than polling, since CDC avoids adding read load to the hot table entirely.
- Community guidance also generally reinforces the book's framing that the outbox pattern guarantees *at-least-once* delivery to Kafka, not exactly-once end-to-end — "exactly-once" language applied loosely to outbox implementations is flagged repeatedly as a common source of false confidence; the correctness burden still lands on idempotent consumers downstream.
- (Web search was available and used for the above; if you want the exact current source links added and cited directly, say so and they can be fetched.)

## Deeper commentary — how this applies to your setup specifically
Open question for you: does your own architecture currently have any service doing a dual write (its own database plus a Kafka event) without an outbox table, a CDC connector, or an idempotency key downstream? That's the single highest-value thing to check after reading this chapter, since it's the exact failure mode section 7.4.3 exists to prevent. Separately — do any of your services currently implement request-response *over* Kafka (rather than over HTTP/gRPC)? If so, which of the three mitigation strategies (manual partition assignment, per-instance broadcast groups, or dedicated per-instance topics) are they using, and does your team already have an answer for what happens when a requester instance dies mid-flight? Tell me either of these and this section can be filled in with a concrete recommendation for your actual services.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is stronger for retention than re-reading.

## Practical / actionable takeaways
- [ ] Be able to state why request-response on Kafka is considered an antipattern, and name the three workaround strategies and their trade-offs.
- [ ] Be able to distinguish CQRS (separate read/write models) from event sourcing (reconstructing state from an event log) and explain how they compose together.
- [ ] Know what a Kafka Connect task is, how parallelism is achieved, and the five JDBC source connector tracking modes.
- [ ] Know the difference between what producer idempotence guarantees (no dup/out-of-order writes, single producer-partition scope) and what Kafka transactions add (atomicity across multiple topic writes).
- [ ] Check whether any service in your own architecture has an unguarded dual-write problem, and if so, plan an outbox-pattern or CDC-based fix.
- [ ] Confirm your sink connectors have DLT routing configured and that the DLT itself is monitored, not silently accumulating.

## Questions / things to decide for your own vault
- Do you want a dedicated comparison note mapping this chapter's three microservice interaction patterns (request-response workarounds, CQRS, event sourcing+snapshotting) against concrete services in your own architecture?
- Should the JDBC connector config and outbox schema in `Examples/` be extended into a runnable local demo (e.g., Docker Compose with Postgres + Kafka Connect) once you know your target environment?
- Do you want KIP-939 tracked as a standing watch-item (e.g., a dated note) so you're notified once native 2PC support actually ships in a Kafka release?

## Practice
- Exercises: [[Chapter 7 - Exercises]] · Answers: [[Chapter 7 - Exercises - Answers]]
- Quiz: [[Chapter 7 - Quiz]] · Answers: [[Chapter 7 - Quiz - Answers]]
- First-principles assignments: [[Chapter 7 - First-Principles Assignments]] · Answers: [[Chapter 7 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
No single video was verified as a direct, current match for this chapter's specific combination of topics (microservice patterns, data mesh, Kafka Connect internals, and transactions) strongly enough to cite with confidence — omitted rather than guessed.

## Sources (external, beyond the original material)
- Kong, "What is a Service Mesh?": https://konghq.com/blog/learning-center/what-is-a-service-mesh
- Envoy Kafka mesh filter documentation: https://www.envoyproxy.io/docs/envoy/latest/configuration/listeners/network_filters/kafka_mesh_filter
- DZone, "Synchronous Kafka: Using Spring Request-Reply": https://dzone.com/articles/synchronous-kafka-using-spring-request-reply-1
- Confluent Hub connector marketplace: https://www.confluent.io/hub
- Confluent, Kafka Connect architecture documentation: https://docs.confluent.io/platform/current/connect/design.html
- Confluent blog, "Kafka Connect Deep Dive — Converters and Serialization Explained": https://www.confluent.io/blog/kafka-connect-deep-dive-converters-serialization-explained
- Confluent blog, "Transactions in Apache Kafka": https://www.confluent.io/blog/transactions-apache-kafka
- KIP-939: Support Participation in 2PC: https://cwiki.apache.org/confluence/display/KAFKA/KIP-939%3A+Support+Participation+in+2PC
- Data mesh architecture reference: https://www.datamesh-architecture.com

## Footnotes
No formal citations beyond the book's own named sources (KIP-939, the data mesh reference site, Confluent/Envoy/DZone/Kong documentation) were present in the extracted chapter text.

## Claude's pick — what I'd flag as most important
- The single idea that reframes everything else in 7.1–7.4: Kafka's entire value proposition is being *asynchronous and decoupled* — every pattern that fights that (request-response, naive dual writes without an outbox) is fighting the tool itself, not just adding complexity.
- Section 7.4's three-layer stack — idempotence (per-producer-partition correctness) → transactions (cross-topic atomicity within Kafka) → the transactional outbox (atomicity between Kafka and an external system, via relocation not resolution) — is the clearest hierarchy in the book so far for reasoning about "how much delivery guarantee do I actually have," and it's easy to conflate the three if you don't hold them separately.
- The data mesh section's closing point — Kafka doesn't need to be the system of record, the producing system still is — is a small sentence with large architectural consequences; it's the thing that keeps a data mesh from quietly turning Kafka into an accidental, under-governed data warehouse.

## Related
- Previous: [[Chapter 6 - Defining data contracts]]
- Next: [[Chapter 8 - Designing streaming applications]]
- MOC: [[Kafka for Architects - MOC]]
