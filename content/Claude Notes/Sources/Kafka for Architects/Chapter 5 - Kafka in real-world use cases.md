---
title: "Chapter 5 — Kafka in real-world use cases"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 5
tags: [book-notes, kafka, use-cases, messaging-systems]
status: done
---

# Chapter 5 — Kafka in real-world use cases

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 5: "Kafka in real-world use cases." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Kafka is a pull-based, partitioned, append-only log with no broker-side logic — a profile that makes it excellent for event-driven microservices, data integration, log collection, and real-time stream processing, but a poor-to-mediocre fit for point-to-point delivery, content-based routing, global ordering, large messages, or strict batch jobs, which is exactly where RabbitMQ, Pulsar, or a cloud-native alternative should be considered instead.

## Why this matters
Chapters 1–4 built the mechanics: cluster/topic/partition/replication internals, producers, and consumers. This chapter opens Part 2 ("Solving problems with Kafka") by turning that mechanical knowledge into judgment — when Kafka is the right tool, when it isn't, and how to defend that decision against a real alternative rather than by default. It is the chapter an architect quotes in a design review.

## Direct quotes from the source
> [!quote] On the chapter's purpose
> "Now that you understand the basics of how Kafka works, it's time to put that knowledge to work so you can turn uncertain 'should we use Kafka?' conversations into confident, defensible decisions grounded in clear patterns and trade-offs."

> [!quote] On what Kafka-as-storage actually is
> "While Kafka can be used for event storage, it isn't a replacement for a database. It provides an append-only log with sequential access and lacks referential integrity, strong consistency, secondary indexes, and full SQL querying."

> [!quote] On the central architectural fork vs. RabbitMQ
> "Smart endpoints/dumb pipes (implemented in Kafka)—Kafka brokers do not perform any logic on the messages... Dumb endpoints/smart pipes (implemented in RabbitMQ)—Exchanges in RabbitMQ apply a set of rules for message routing, enabling complex routing scenarios."

> [!quote] On why point-to-point is hard in Kafka
> "Point-to-point communication is essential for use cases that require exactly-once processing semantics... Implementing this behavior in Kafka is challenging and typically requires explicit assignment of partitions to consumers."

> [!quote] On ordering's real guarantee
> "Partitioning data also leads to a lack of global ordering, since ordering is only guaranteed within a single partition... if messages are sent by different producers, they may arrive at the broker in different orders due to varying network latencies."

Note on source integrity: the extracted PDF text for pages 134–163 contained only ordinary prose, the recurring "Field notes" dialogue (Max/Eva/Rob), figure captions, bullet lists, and code-adjacent property names — no embedded text resembling an instruction directed at an AI assistant was found anywhere in this range.

## The chapter in full (so you never need to go back to the source)

### Opening frame: the "Field notes" conversation
The chapter opens with a dialogue among the book's recurring team (Max, Eva, Rob) debating Kafka's closest competitors before diving into use cases. Eva names Apache Pulsar as the closest technical competitor (multitenancy, geo-replication, smaller community); Rob names RabbitMQ for microservices communication (simplicity, reliability). They agree Kafka excels at log/metrics collection (high message rates), data integration (especially change data capture, CDC), and real-time processing as a broker — though the actual analytics happen outside Kafka. Eva also notes that RabbitMQ, ActiveMQ, or Redis Streams can serve as concurrent worker queues for parallelizing slow batch jobs, as an alternative to streaming.

### 5.1 Navigating real-world implementation
The author frames this section around a recurring observation from teaching Kafka to business consultants: people want to know *where* Kafka fits without wading through implementation detail — but a sound yes/no answer still requires understanding the architecture. Four use cases are walked through, each with the same structure: how it works, alternative approaches, implementation challenges, advantages, disadvantages.

#### 5.1.1 Event-driven microservices
Built on the running Customer 360 ODS case study, with two services: **ProfileService** (creates/updates/deletes customer profiles) and **Customer360Service** (aggregates data from multiple sources into one profile).

**Pattern 1 — event notification over a normal topic (Figure 5.1).** ProfileService publishes an updated customer state to a `PROFILES` topic keyed by customer ID (guaranteeing chronological order per customer). Customer360Service consumes these events into its own durable database, which becomes the actual long-term source of truth. Once a message's retention period expires it is deleted — so there is no audit trail or ability to replay history once data ages out of the topic.

**Pattern 2 — Kafka as source of truth via compaction (Figure 5.2).** The same flow but the topic uses a **compacted retention policy**: only the latest value per key is retained, older versions are removed. Customer360Service no longer needs its own durable store — it can hold an **in-memory database** and rebuild state from the compacted topic on startup, because Kafka itself is now the durable persistence layer.

**Pattern 3 — "forever" retention without compaction.** Set retention time/size to extremely high values (not compaction) to keep a full, ordered history of every change indefinitely (bounded only by available storage) — useful for auditing or regulatory compliance where losing history is unacceptable. Kafka's **tiered storage** feature complements this by offloading older segments to cheap, long-term object storage (e.g., cloud blob storage) while recent data stays on fast disks, so retaining everything stays cost-effective.

**The limit of "Kafka as storage":** it is an append-only log with sequential access, no referential integrity, no strong consistency guarantees, no secondary indexes, and no full SQL querying. Designs that lean on Kafka as storage must explicitly plan for the retention/compaction trade-off and for the latency of rebuilding state by replaying events; the system of record should stay in a database/read store, with Kafka as the change feed into it.

**Alternative approaches to event-driven microservices:**
- **Synchronous request-response** — the most common alternative; Customer360Service actively requests data and caches it locally, deciding its own refresh timing.
- **Shared database** — services read/write a common database (e.g., catalog and inventory services sharing one DB, or a shared configuration store). Less common in microservices due to tight coupling and scaling concerns, but workable if schema coupling is managed well.
- **GraphQL** — for complex, nested, highly interconnected data retrieval (e.g., LinkedIn/X-style social graphs), GraphQL avoids REST's over-/under-fetching and supports subscriptions for real-time updates.
- Event-driven microservices are **not inherently tied to Kafka** — the pattern predates Kafka and can run on any messaging system; **RabbitMQ** is named as the most prominent Kafka alternative here (compared in depth in 5.3.1).

**Implementation challenges:** Event-driven systems lose the request-response pattern's built-in feedback loop (every request ends with an observable success/failure, with trace IDs for correlation/auditing). Instead, Kafka offers delivery guarantees, but these are configuration-dependent (full treatment deferred to chapter 7), and once a message is deleted after retention expiry there's no way to verify it was ever delivered. Kafka also performs **no broker-side message validation** — malformed messages are stored and delivered as-is, which can crash an unprepared consumer (data contracts are chapter 6's subject). Event schema evolution has no REST-style "new endpoint" escape hatch (also chapter 6). Distributed, decoupled systems are inherently hard to trace for failures — especially bugs from network latency, timing, or ordering (quality monitoring is chapter 11's subject).

**Advantages:** continuous updates (a live stream of deltas/state transfers vs. a point-in-time snapshot); decoupling of services (add/update services without touching others, if contracts hold); optimized latency; resilience (replication tolerates broker failure, persistence tolerates consumer failure via replay); scalability and flexibility (independent service operation).

**Disadvantages:** added complexity not worth it for simple, direct-interaction use cases (e.g., a web form needing an immediate response, or real-time stock trading needing an immediate buy/sell confirmation); weaker fit for strongly consistent transactional flows (e.g., e-commerce order processing that must atomically handle payment + inventory + confirmation — an async implementation risks charging a customer for an item whose inventory update failed; consistency strategies are chapter 7's subject).

#### 5.1.2 Data integration
Some data doesn't belong in hand-written event code — reference tables like marital status, occupation, education level, or country codes change rarely and are typically updated directly at the source, not through application logic. Writing a bespoke service for this is overkill; a generic data-transfer tool is a better fit.

**Two broad replication strategies:**
- **Snapshot-based replication** — read the current state of the source.
- **Change data capture (CDC)** — capture every insert/update/delete as an event straight from the source system's change log, using one uniform event representation instead of custom events per change type.

**Kafka Connect** (part of the Confluent platform) is the book's recommended tool for both: a config-only, no-custom-code integration layer built from **source connectors** (pull from source systems, e.g., JDBC Source Connector for snapshots) and **sink connectors** (push into destination systems), fully decoupled from each other. Figure 5.3 shows PostgreSQL and MongoDB as sources feeding `Transactions` and `Clients` topics, with sink connectors fanning the same topics out to both an MS SQL operational datastore and Amazon S3 for client insights. For CDC specifically, Kafka Connect integrates with a dedicated CDC tool like **Debezium**. Figures 5.4/5.5 show the generic source-connector loop (poll source → return records → send to Kafka) and sink-connector loop (poll Kafka → return records → send to sink) as near-mirror images of each other.

**Alternative approaches:**
- **Direct application-level produce/consume** — fine when Kafka clients exist for your languages, harder for systems like mainframes with no native integration path.
- **Database-native sync tools** (Debezium for CDC, Oracle GoldenGate for database replication) — offer stronger consistency guarantees than Kafka Connect but emit raw row-level change events rather than enriched domain events; Kafka Connect's advantage is funneling everything into Kafka, where stream processing can enrich/transform/fan-out to many consumers.
- **Traditional ETL tools** — visual-interface pipelines with strong transformation capability, but typically weaker real-time support than Kafka Connect; Kafka's open-source licensing is also often more cost-effective.

**Implementation challenges:** standing up and operating an *additional* Kafka Connect cluster is itself a real operational cost, especially for teams without deep Kafka ops experience. Kafka Connect's built-in transformations are basic (e.g., masking a credit card number) — multi-message combination or advanced logic needs a real streaming framework (chapter 8). Error handling (transient network failures, source/target errors) must be managed carefully to avoid data loss.

**Advantages:** a large marketplace of ready-made connectors; reliable, scalable handling of common tasks like data-type conversion; continuous/real-time flow vs. ETL's typical scheduled-batch model.

**Disadvantages:** many connectors are commercially licensed (and even open-source ones carry real operational cost at scale); low-level replication exposes raw data directly, raising security/masking concerns; pipelines are fragile to upstream schema changes, since there's often no systematic way to notify dependent systems when a source table's structure changes — a connector built for an old schema can fail unpredictably.

#### 5.1.3 Collecting logs
Centralized logging exists because plain local log files stopped scaling once systems became distributed microservices — tracking events and pinpointing failures across many services needed a unified, real-time view.

**Reference architecture (Figure 5.6):** Application → Kafka cluster → Elasticsearch (or the open-source fork **OpenSearch**) → Kibana (or **OpenSearch Dashboards**) for visualization. Elasticsearch indexes new data within seconds and supports complex search; Kibana offers an SQL-like query interface and real-time dashboards.

**Two ways applications get log events into Kafka:**
1. **Direct producer invocation** — the application calls the Kafka producer's `send()` method itself (e.g., an auth service directly publishing login events).
2. **Logging-framework integration** (the more common, preferred route) — the app logs through a standard framework (log4j, logback, SLF4J) with a **Kafka appender** configured externally; this decouples the app's logging code entirely from Kafka, so transport can be changed via config alone.

**A concrete implementation (Figure 5.7):** using the open-source collector **Fluentd** — (1) the application logs via a generic framework, staying independent of the underlying logging system; (2) Fluentd agents collect log data from files and forward it to Kafka as log events; (3) a **Kafka Connect** sink connector for Elasticsearch moves the data from Kafka into Elasticsearch.

**Alternative approaches:** a **syslog server** (the Syslog protocol — timestamp, severity, app identifier, event detail) is a classic alternative; **Logstash** (ingests, transforms, and ships to destinations like Elasticsearch); **Fluentd/Fluent Bit** (can also skip Kafka and ship straight to Elasticsearch); **direct integration** via Elasticsearch's own REST API, bypassing any broker; and cloud-based observability platforms like **Datadog** or **New Relic**.

**Implementation challenges:**
- **Resource intensity** — Kafka needs real memory/CPU/ops investment to run well at log volumes.
- **Distinct nonfunctional requirements** — logging optimizes for *throughput*, not *latency*, and tolerates some message loss far more readily than financial transaction data does; this usually justifies a **separate, dedicated logging Kafka cluster** tuned for disk I/O throughput, memory, and network bandwidth rather than low latency.
- **Resource isolation** — a separate cluster prevents log traffic from degrading latency-sensitive business topics.

**Advantages:** decoupling of applications from the downstream logging system (apps don't need to know or care what analyzes their logs); reliability/durability via replication and retention (the logging backend can go down without losing data — it's replayed once restored); high throughput; buffering against load spikes so downstream systems aren't overwhelmed.

**Disadvantages:** overkill for small, low-volume systems (direct file logging or a lightweight agent like Fluentd alone is simpler); Kafka has no built-in log analysis — Elasticsearch (or equivalent) is still a required extra dependency and extra point of failure.

#### 5.1.4 Real-time data processing
Traditional batch analysis collects data, then periodically queries a slice of it — but use cases like fraud detection, equipment-failure prediction, anomaly detection, and timely alerting need minimal-delay reaction, where delay itself causes financial/operational harm. The Customer 360 ODS dashboard (personalized recommendations from browsing/social/purchase activity) and travel-industry rebooking chains (a cancellation triggering hotel/insurance/upgrade cascades) are both named as real-time-critical examples.

Kafka itself does not interpret data or do analytics — it is the broker that real-time processing frameworks sit on top of, consuming from Kafka, processing, and publishing results back to Kafka for downstream consumption. **Figure 5.8 (fraud detection)** is the worked example: a fraud-detection app consumes from `Transactions`, checks each transaction, and produces flagged results to `Fraudulent Transactions`.

**Kafka Streams** (`kafka.apache.org/documentation/streams`) is named as the best-known framework: a Java library offering both stateless operations (filter, transform) and stateful operations (real-time aggregation), with exactly-once semantics — detailed further in chapter 8.

**Alternative approach — batch (ETL):** extract → transform → load on a schedule (e.g., daily). Simpler and more cost-effective when immediate analysis isn't required, and often the right fit for collecting training datasets for machine learning.

**Implementation challenges:** a steep learning curve for a relatively new paradigm; debugging distributed Kafka Streams applications is hard; performance tuning requires real care; **state management** for stateful processing (correctness and recovery after failure) is genuinely complex.

**Advantages:** fits naturally into a microservices architecture (independently deployable/scalable logic units); immediate insight/decision-making; better responsiveness and customer-facing adaptiveness.

**Disadvantages:** a smaller talent pool than batch processing; many frameworks are Java-centric, limiting polyglot teams; running a microservice per processing task adds organizational overhead; weaker tooling maturity (IDE support, test frameworks, code generators) than the batch-processing ecosystem.

### 5.2 Differences from other messaging platforms
Ten named characteristics where Kafka's design differs from — and sometimes loses to — other messaging systems:

1. **Publish-subscribe model (5.2.1)** — Kafka is built around pub-sub; it has no native point-to-point (one-message-to-exactly-one-consumer, remove-on-ack) queue semantics. Point-to-point is essential for exactly-once task-style delivery (push notifications, assigning work to a specific worker); replicating it in Kafka needs explicit partition assignment to consumers and is "challenging."
2. **Partitioned data (5.2.2)** — messages in different partitions can't be assumed to land with the same consumer instance, so whole-topic aggregate computation (e.g., top 10 most expensive orders per day across a customer-orders topic) is awkward. Forcing a single partition fixes it but kills parallelism/scalability.
3. **Lack of broker-side logic (5.2.3)** — brokers never deserialize or inspect message content, so **content-based routing** and **message validation** cannot happen at the broker. Content-based routing needs an intermediate stream-processing service (Kafka Streams, Apache Flink) to read, deserialize, and re-route by content. Validation can only happen client-side — unexpected message structure can break an unprepared consumer (chapter 6 covers mitigations).
4. **Sequential data access (5.2.4)** — consumers read in partition order; you can seek by offset or timestamp, but never by message *content* (content isn't indexed). Content-addressable access needs an external datastore (relational DB, NoSQL/Elasticsearch, etc.) fed from Kafka.
5. **Message persistence (5.2.5)** — Kafka has no in-memory-only topic option; everything is written to disk, retained by time/size config, and deleted on schedule *regardless of whether it was consumed* — unlike ack-based removal in traditional queues. This makes storage capacity planning and retention-vs-client-downtime alignment a real operational concern.
6. **Limitations handling large messages (5.2.6)** — default `message.max.bytes` is 1,048,588 bytes (~1 MiB); oversized messages are rejected. Reasons: producer/consumer memory pressure from larger batches, and replication cost (followers pull as clients too), plus general network inefficiency. Fixes: (a) split + sequence-number messages across parts sent to the same partition (with failure-handling for partially received parts), or (b) the **preferred** pattern — store the payload externally and send only a reference through Kafka (Figure 5.9) — with the caveat that if the Kafka message expires before consumption, the external store can end up holding orphaned, unreferenced data. Or (c) actually raise the size limits: broker-side `message.max.bytes` (also settable per-topic as `max.message.bytes`) and `replica.fetch.max.bytes`; consumer-side `max.partition.fetch.bytes` and `fetch.max.bytes`; producer-side `buffer.memory`.
7. **Scalability and high throughput (5.2.7)** — Kafka is built for and benchmarks well at high-throughput, low-latency, small-message workloads (e.g., streaming-platform interaction/recommendation/delivery events at scale). But if latency isn't critical (e.g., a small e-commerce platform with low daily order volume), the question becomes whether Kafka's operational/expertise cost is worth it versus a simpler system — fault tolerance and scalability can still justify it even without a latency requirement.
8. **Fault tolerance (5.2.8)** — financial, healthcare, and e-commerce systems generally cannot tolerate data loss; Kafka achieves this via **partition replication across brokers**, built in, with no extra product required, guaranteeing at least one surviving copy when correctly configured.
9. **Batch processing (5.2.9)** — Kafka is streaming-native, but many real workflows (e.g., a `DWHUploadService` doing a once-daily bulk warehouse load, Figure 5.10) are still batch-shaped. Challenges: (a) **data partitioning** — a batch job must aggregate across *all* partitions, which is complex/resource-intensive; (b) **streaming nature** — there's no natural batch boundary; a timestamp can mark a batch's start, but late-arriving events make defining its *end* hard; (c) **handling failed records** — Kafka has no native "retrieve just the failed records" mechanism (it reads sequentially), so partial-failure retry logic must be built by the application.
10. **Lack of global ordering (5.2.10)** — ordering is guaranteed only *within* a partition. True global ordering needs a single partition (sacrificing parallelism) — relevant e.g. for flash-sale fairness, where all orders platform-wide must process in strict sequence. An alternative is attaching sequence numbers/ordering metadata to messages so downstream consumers can reconstruct order themselves, without Kafka-level coordination — more flexible than one partition, but requires careful design. Separately, **even within a single partition, arrival order is broker-arrival order, not send order**: Figure 5.11 shows two producers where a message sent earlier (10:00, 5s network latency) arrives *after* one sent later (10:01, 1s latency) — so strict-ordering use cases need a streaming component that re-sorts by timestamp, not just assumes send order.

### 5.3 Kafka alternatives
Three categories of competitor, each compared directly against Kafka.

#### 5.3.1 RabbitMQ (5.3.1)
RabbitMQ supports three messaging patterns Kafka does not natively offer the same way: **point-to-point (queues)** — one consumer per message, removed on consumption; **publish-subscribe (topics)** — via exchanges and bindings, delivered to every subscriber; and **request-reply** — correlation-ID-tagged request/response over a reply queue. It speaks multiple protocols: AMQP, STOMP, MQTT.

**Architecture (Figure 5.12):** producers never talk to a queue directly — they send to an **Exchange**, which uses **bindings** to route messages into the correct **queues** based on routing rules/content; consumers then push- or pull-retrieve from those queues. This routing layer is the structural opposite of Kafka's direct producer-to-topic model.

**The central architectural fork, in the book's own terms:**
- **Smart endpoints / dumb pipes (Kafka)** — brokers do zero content logic; they just store and dispatch bytes; all intelligence lives in clients; this is exactly what buys Kafka its throughput.
- **Dumb endpoints / smart pipes (RabbitMQ)** — exchanges apply routing rules and can do sophisticated in-flight routing/processing.

**Decision criteria named by the book:** throughput/latency (Kafka typically preferred for high-throughput/low-latency); message-routing complexity (RabbitMQ preferred when routing rules and message transformation are genuinely complex). **RabbitMQ Streams** is flagged as a newer RabbitMQ extension bringing Kafka-like append-only persistent, replicated, offset-managed log semantics into the RabbitMQ world — narrowing the gap for real-time use cases. Both systems are described as mature, well-documented, strongly supported.

#### 5.3.2 Apache Pulsar
Named as the functionally closest Kafka competitor, released after Kafka specifically to address some of Kafka's user-friendliness/optimization limitations. Like Kafka, Pulsar implements pub-sub with producers, consumers, and partitioned topics.

**Architecture (Figure 5.13):** the headline difference is **separation of storage and compute**. Pulsar **brokers are stateless** — they only receive from producers, talk to Apache Bookkeeper for persistence, dispatch to consumers, and do admin/cluster-maintenance tasks; they hold no state themselves. **Apache Bookkeeper** is the storage layer: data lives in distributed **ledgers**, each **bookie** storing ledger fragments, optimized for write-ahead logging, real-time stream storage, and replication. Pulsar additionally uses **Apache Zookeeper** for cluster metadata (the same mechanism older Kafka versions used, before KRaft).

Because brokers are stateless, scaling compute and scaling storage are independent operations — and failover/load-balancing is simpler since a stateless broker holds nothing that must be recovered. Kafka's brokers, by contrast, are stateful: each partition is stored *in full* on one node (leader or follower) and cannot be split across nodes.

**Pulsar features named as built-in advantages over Kafka:**
- **Message queues out of the box** — a topic plus a single consumer group implements queue semantics; **exclusive** subscriptions give single-consumer processing, **shared** subscriptions give load-balanced multi-consumer processing.
- **Built-in geo-replication** — Kafka needs a separate product for this; Pulsar ships it natively, useful for disaster recovery and low-latency global serving.
- **Ephemeral, non-persistent message storage** — an option Kafka does not offer (Kafka is always disk-persistent).
- **Multitenancy** — secure resource isolation for multiple tenants sharing one cluster.
- **Dead letter topics** — built-in routing for unprocessable messages.

Pulsar even supports a **Kafka protocol handler** on its brokers, letting unmodified Kafka clients talk to Pulsar, plus client-side wrapper libraries for existing Kafka code. The book's one clear point in Kafka's favor here: **ecosystem maturity** — larger community, more active forums/conferences, more managed-service providers, and a deeper library/tooling ecosystem.

#### 5.3.3 Solutions from cloud providers
All three are fully managed (no self-hosting option):
- **Amazon Kinesis** — publish-subscribe; a **stream** maps to a Kafka **topic**, a **shard** maps to a **partition** (ordering guaranteed within a shard, keyed distribution like Kafka). Persistent with a **maximum 7-day retention**. Always 3 replicas, with fixed (non-configurable) fault-tolerance settings. **On-Demand mode** auto-scales capacity to traffic.
- **Google Pub/Sub** — serverless; automatic scaling to load; persistent messages; guarantees **exactly-once delivery**; supports both push and pull consumption. A message becomes unavailable only once all subscribers have acknowledged it — but acknowledgments can be modified, allowing bulk replay of already-acked messages.
- **Azure Event Hubs** — built for high event volumes; speaks the **Kafka protocol** directly (existing Kafka clients work unmodified) as well as AMQP and HTTP. An **Event Hub** maps conceptually to a Kafka topic, partitioned the same way. Dynamically scales to incoming load. Offers **Capture**, which automatically archives streaming data to Azure Blob Storage or Azure Data Lake for long-term retention/batch use, plus configurable built-in event retention.

### 5.4 Online resources
The book lists seven external reading links (reproduced in full in the Links fragment and the "Sources" section below): a "Top 5 Kafka use cases" roundup, Confluent's event-sourcing-with-Kafka overview, Kai Waehner's "When NOT to use Apache Kafka?", Conduktor's large-record guidance, Aiven's and Baeldung's pieces on Kafka message ordering, and a Quix "Kafka vs. Pulsar" comparison.

### Chapter summary (as given in the book)
- Event-driven microservices communicating via Kafka get decoupled communication, scalability, and fault tolerance.
- Kafka's high-throughput event handling makes it well suited to collecting logs and metrics.
- Kafka Connect provides flexible, scalable data replication without extensive custom development.

## Core concepts (quick-scan version)

| Dimension | Kafka | RabbitMQ | Apache Pulsar | Cloud-native (Kinesis / Pub/Sub / Event Hubs) |
|---|---|---|---|---|
| Core pattern | Pub-sub only (native); point-to-point hard | Queues (point-to-point), topics (pub-sub), request-reply | Pub-sub, with queue semantics via exclusive/shared subscriptions | Pub-sub (stream/topic ≈ Kafka topic) |
| Broker logic | None — "smart endpoints / dumb pipes"; no content routing, no validation | Exchanges + bindings do real routing — "dumb endpoints / smart pipes" | Brokers are stateless dispatchers; routing is subscription-type driven | Managed, provider-specific routing/scaling logic |
| Storage model | Stateful brokers; each partition fully on one node; disk-persistent always | Queue-based; in-memory or persistent depending on config | Storage separated into Apache Bookkeeper (stateless brokers, separate storage tier) | Fully managed; fixed retention windows (e.g., Kinesis ≤ 7 days) |
| Ordering | Per-partition only; no global ordering without 1 partition; arrival ≠ send order across producers | Per-queue FIFO (typically) | Per-partition, similar to Kafka | Per-shard/partition (Kinesis); not a universal guarantee |
| Max message size | ~1 MiB default (`message.max.bytes`), tunable | Generally more permissive, broker/config-dependent | Config-dependent, generally more flexible than Kafka's 1 MiB default | Provider-specific limits (often smaller, e.g., Kinesis 1 MB/record) |
| Geo-replication | Needs a separate product | Not a core built-in feature | Built in | Built in (managed) |
| Multitenancy | Not a first-class feature | Partial, via vhosts | Built in | Managed via cloud account/project isolation |
| Exactly-once point-to-point delivery | Hard — needs manual partition assignment | Native (ack + remove from queue) | Native via exclusive subscription | Native (e.g., Pub/Sub guarantees exactly-once) |
| Ecosystem maturity | Largest community, most tooling/managed-service options | Mature, long-established | Smaller than Kafka's, growing | Mature within each cloud, but provider-locked |
| Best-fit use case | High-throughput streaming, event sourcing, log/CDC pipelines | Complex routing, task queues, simpler ops | Multi-tenant, geo-distributed, Kafka-like needs with less legacy baggage | Teams already committed to one cloud, wanting zero ops |

**The 4 use cases, condensed:**

| Use case | Pattern | Key risk/limit |
|---|---|---|
| Event-driven microservices | Producer→topic→consumer, keyed by entity ID; optional compaction for "Kafka as source of truth" | No broker validation; no REST-style versioned endpoints; weak fit for strongly consistent multi-step transactions |
| Data integration | Kafka Connect: source connectors (CDC or snapshot) → topics → sink connectors | Extra cluster to run; fragile to upstream schema drift; limited built-in transforms |
| Collecting logs | App/logging framework → (Fluentd) → Kafka → Kafka Connect sink → Elasticsearch/OpenSearch → Kibana | Resource-heavy; usually needs its own dedicated cluster (throughput not latency) |
| Real-time processing | Kafka Streams (or similar) consumes → processes → republishes to Kafka | Java-centric tooling; hard state management; steep learning curve |

## Explain it simply (the Feynman test)
Imagine three ways to run a company mailroom.

**Kafka** is a mailroom with a giant wall of numbered, permanently-filed pigeonholes (the log). Anyone can drop a letter into a slot; anyone who's registered to watch that slot can come read every letter in order, at their own pace, as many times as they want until the letter gets shredded on its schedule. The mailroom clerk never opens a letter, never checks who it's "really" for, and never reroutes it — that's each reader's own job. This is why it's fast: the clerk does almost no work.

**RabbitMQ** is a mailroom with a smart sorting clerk (the Exchange). You hand the clerk a letter, the clerk reads the address rules on it, and physically walks it to exactly the right mailbox (a queue) — maybe splitting copies to several mailboxes, maybe routing by content. Once someone picks up the letter from their mailbox, it's gone — no one else can also read it from that box. This is more work per letter, but it buys flexible, conditional delivery that Kafka's dumb-pipe design can't do without an extra service in front.

**Pulsar** is like Kafka's pigeonhole wall, except the wall (storage) and the clerk (broker) are two completely separate companies that just happen to work together — so you can hire more clerks or rent more wall space independently, whichever is running short.

**Cloud-native services** (Kinesis/Pub-Sub/Event Hubs) are the same pigeonhole-wall idea, except you don't own the building — the cloud provider owns, maintains, and scales it, and you just rent slots.

The "no global ordering" idea, simply: if two people mail letters to the same pigeonhole from two different cities, the letter that left *later* from the closer city can physically arrive *before* the letter that left earlier from the farther city. The mailroom only promises it won't shuffle letters that land in the *same* pigeonhole — it makes no promise across different pigeonholes, and no promise about which truck gets there first.

## First-principles breakdown
**Claim:** "Kafka is a great fit for event-driven microservices, data integration, logging, and real-time processing, but a poor fit for point-to-point task queues, content-based routing, strict global ordering, or large/ad-hoc-batch messages."

**Decomposed to ground truths:**
1. **An append-only, partitioned, replicated log is a storage primitive, not a routing primitive.** A log can only guarantee order *within itself* (one partition). The moment you need order *across* independently-written streams, you need either a single shared stream (one partition — no parallelism) or external reconciliation (timestamps, sequence numbers) — this isn't a Kafka deficiency, it's what "partitioned for parallelism" *means* at the physics/CAP level: you cannot have both independent concurrent writers and a single global sequence without serializing somewhere.
2. **"No broker-side logic" is a direct trade for throughput, not a missing feature.** Every CPU cycle a broker spends deserializing/inspecting/routing content is a cycle it isn't spending moving bytes. Kafka's "dumb pipe" design is why it can sustain very high per-broker throughput; RabbitMQ's exchange/binding model spends that same CPU budget on flexibility instead. This is a real zero-sum resource trade, not an oversight on either side.
3. **Point-to-point (queue) semantics require a broker that tracks per-message consumption state** (which specific consumer got this specific message, remove on ack). Kafka's consumer-group model tracks *offsets per partition per group*, not *per-message delivery state* — that's a coarser-grained, cheaper-to-maintain bookkeeping structure, which is exactly why it scales to huge consumer counts but can't natively do "exactly one consumer gets this exact message" without manually pinning partitions.
4. **Where this is empirically grounded vs. merely asserted:** the throughput/scalability claims rest on widely reproduced, verifiable mechanisms (log-structured sequential disk I/O, batching, zero-copy transfer) — not just marketing. The "Kafka for small e-commerce is maybe overkill" claim (5.2.7) is presented as judgment/experience, not a benchmark — reasonable, but softer than the throughput claim.
5. **Hidden boundary this rebuild surfaces:** the book frames Pulsar's stateless-broker/Bookkeeper split as a pure win for "scalability," but decoupling storage from compute is itself a trade — it adds a network hop (broker→bookie) and an extra consensus/metadata layer (ZooKeeper) that Kafka's newer KRaft-based, no-ZooKeeper architecture has been actively removing. "More separable" is not unconditionally "better" — it depends on whether your bottleneck is actually compute-vs-storage scaling or whether it's operational surface area (number of moving systems to run).

**Rebuilt plainly:** Kafka's whole shape — stateful brokers, per-partition ordering, no content inspection, coarse per-partition-per-group tracking — is one coherent design optimized for *maximum throughput of ordered, independently-partitionable streams read by many parallel consumers*. Every use case in 5.1 (microservices events, CDC/data integration, log collection, stream processing) fits that shape. Every limitation in 5.2 is the same shape viewed from the side where it doesn't fit: exactly-once single-consumer delivery, cross-partition ordering, broker-side content logic, and ad-hoc whole-dataset batch jobs all require bookkeeping or logic Kafka deliberately doesn't carry.

## Visual representation

![Figure 5.1 — ProfileService notifying Customer360Service through Kafka](Images/Ch5-Figure-5.1-profileservice-to-customer360service.png)
*Figure 5.1 (source). ProfileService publishes profile-change events keyed by customer ID to the `PROFILES` topic; Customer360Service consumes and persists them to its own database.*

```mermaid
flowchart LR
    PS[ProfileService] -->|produce, key=customerId| T[(PROFILES topic)]
    T -->|consume| C360[Customer360Service]
    C360 --> DB[(Database)]
```

![Figure 5.3 — Kafka Connect source/sink data integration](Images/Ch5-Figure-5.3-kafka-connect-source-sink.png)
*Figure 5.3 (source). PostgreSQL and MongoDB source connectors feed Kafka topics; sink connectors fan the same topics out to an MS SQL operational datastore and Amazon S3.*

![Figure 5.6 — Log collection conceptual flow](Images/Ch5-Figure-5.6-log-collection-flow.png)
*Figure 5.6 (source). Application → Kafka cluster → Elasticsearch → Kibana.*

![Figure 5.8 — Fraud detection as producer+consumer](Images/Ch5-Figure-5.8-fraud-detection-app.png)
*Figure 5.8 (source). The fraud-detection app consumes `Transactions`, checks each record, and produces flagged results to `Fraudulent Transactions`.*

![Figure 5.12 — RabbitMQ architecture](Images/Ch5-Figure-5.12-rabbitmq-architecture.png)
*Figure 5.12 (source). Producers send to an Exchange; bindings route messages into queues; consumers push/pull from queues.*

![Figure 5.13 — Apache Pulsar architecture](Images/Ch5-Figure-5.13-apache-pulsar-architecture.png)
*Figure 5.13 (source). Stateless Pulsar brokers dispatch to consumers; Apache Bookkeeper (bookies) stores data in ledgers; Zookeeper holds cluster metadata.*

```mermaid
flowchart TB
    subgraph Kafka["Kafka — smart endpoints / dumb pipes"]
        P1[Producer] --> KB[Broker: no content logic,\njust stores + dispatches]
        KB --> C1[Consumer: all logic here]
    end
    subgraph RabbitMQ["RabbitMQ — dumb endpoints / smart pipes"]
        P2[Producer] --> EX{Exchange:\napplies routing rules}
        EX -->|binding| Q1[Queue A]
        EX -->|binding| Q2[Queue B]
        Q1 --> C2[Consumer A]
        Q2 --> C3[Consumer B]
    end
```

## Worked example — built directly in your vault
This is a mostly conceptual, decision-framing chapter — it names no new runnable code or configuration beyond property names already introduced in earlier chapters (e.g., `message.max.bytes`, `buffer.memory`). Nothing new is built in `Examples/` for this chapter; the existing Chapter 1–4 examples already cover the producer/consumer mechanics this chapter's use cases are built on.

## Real-world implementation guide
A practical sequence for deciding Kafka vs. an alternative for a new integration, based directly on this chapter's criteria:

1. **Classify the delivery semantics you actually need.** If a message must go to exactly one of several possible workers, and you need native remove-on-ack queue behavior, default toward RabbitMQ (or Pulsar's exclusive subscriptions) rather than fighting Kafka's partition-assignment workaround.
2. **Classify the ordering requirement.** If you need order within a natural partition key (customer, order, device), Kafka fits as-is. If you need *global* order across all producers, budget for either a single-partition bottleneck or a downstream reordering component — don't assume Kafka gives this for free.
3. **Check for broker-side routing/validation needs.** If you need content-based routing or payload validation *before* delivery, that logic has to live in an intermediate Kafka Streams/Flink service (Kafka) or can live natively in the broker (RabbitMQ) — factor that extra service into the cost comparison.
4. **Check message size and persistence needs.** Payloads regularly over ~1 MiB push you toward the reference-pattern (store externally, pass a pointer) or toward raising Kafka's size limits deliberately — don't discover the 1,048,588-byte default in production.
5. **Match the workload's throughput/latency/consistency profile** against section 5.2's ten differences (this chapter) before defaulting to "we already use Kafka elsewhere."
6. **If going cloud-managed, map features explicitly**: Kinesis shard = Kafka partition (7-day retention cap); Pub/Sub for exactly-once + serverless scaling; Event Hubs if you want Kafka-protocol compatibility with a fully managed backend.

Checklist for this week:
- [ ] For any in-flight or planned Kafka integration, write down which of the 4 use cases (5.1.1–5.1.4) it actually is.
- [ ] For that use case, check it against the 10 differences in 5.2 — flag any hard mismatch (e.g., needing true point-to-point or global ordering).
- [ ] If a mismatch is flagged, name the specific alternative (RabbitMQ / Pulsar / cloud-native) that resolves it, and the reason, before building further.

## What the source doesn't tell you — community perspective
Web search tools were not reachable in this session (the connector returned "disconnected"), so no live community research could be run for this chapter. Rather than fabricate sources, this section is intentionally left as a placeholder: a reasonable next step is to search current comparisons of Kafka vs. Pulsar throughput/latency benchmarks and Kafka vs. RabbitMQ operational-cost discussions (e.g., on Hacker News, r/apachekafka, or vendor engineering blogs) and have them added here with real citations.

## Deeper commentary — how this applies to your setup specifically
Open question for you: does your current or planned Kafka usage map onto any of this chapter's four use cases as described, or are you using Kafka for something closer to a point-to-point task queue (5.2.1) or a true batch pipeline (5.2.9) — the two patterns this chapter flags as the weakest structural fits? If you can name the actual use case, this section can be filled in with a specific recommendation (stay on Kafka with named mitigations, or evaluate RabbitMQ/Pulsar/a cloud-native service directly).

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to name all four of Kafka's named "excels at" use cases (event-driven microservices, data integration/CDC, log collection, real-time processing) and one concrete example of each.
- [ ] Be able to list all 10 named differences from other messaging platforms (5.2.1–5.2.10) without looking them up.
- [ ] Know the default large-message limit (1,048,588 bytes) and both mitigation patterns (split-with-sequence-numbers vs. external-reference).
- [ ] Be able to state the "smart endpoints/dumb pipes" vs. "dumb endpoints/smart pipes" distinction and which system is which.
- [ ] Know Pulsar's core architectural difference from Kafka (stateless brokers + separate Bookkeeper storage tier) and one concrete benefit it buys.
- [ ] Know which cloud-native service concept maps to which Kafka concept (Kinesis shard, Pub/Sub, Event Hubs) for at least one provider you're likely to use.

## Questions / things to decide for your own vault
- Do you want a dedicated "Kafka alternatives" quick-reference note (separate from this chapter) mapping RabbitMQ/Pulsar/cloud-native features against Kafka feature-by-feature, for faster lookup during a real design decision?
- Should the community-research gap above be filled in a follow-up pass once web search access is restored?

## Practice
- Exercises: [[Chapter 5 - Exercises]] · Answers: [[Chapter 5 - Exercises - Answers]]
- Quiz: [[Chapter 5 - Quiz]] · Answers: [[Chapter 5 - Quiz - Answers]]
- First-principles assignments: [[Chapter 5 - First-Principles Assignments]] · Answers: [[Chapter 5 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
No video was verified as a real, current, directly relevant match for this chapter's specific content (Kafka use-case selection, Kafka vs. RabbitMQ/Pulsar) with web search unavailable in this session — omitted rather than guessed.

## Sources (external, beyond the original material)
- "Top 5 Kafka use cases": https://blog.bytebytego.com/p/ep92-top-5-kafka-use-cases
- "Event Sourcing using Apache Kafka": https://www.confluent.io/blog/event-sourcing-using-apache-kafka/
- "When NOT to use Apache Kafka?": https://www.kai-waehner.de/blog/2022/01/04/when-not-to-use-apache-kafka/
- "Beyond Limits: Produce large records without undermining Apache Kafka": https://conduktor.io/blog/beyond-limits-produce-large-records-without-undermining-apache-kafka
- "Does Apache Kafka really preserve message ordering?": https://aiven.io/blog/kafka-real-ordering
- "Ensuring Message Ordering in Kafka: Strategies and Configurations": https://www.baeldung.com/kafka-message-ordering
- "Kafka vs. Pulsar: Streaming data platforms compared": https://quix.io/blog/kafka-vs-pulsar-comparison

## Footnotes
No numbered endnotes were present in this chapter's extracted text; the links above are the book's own inline "Online resources" (5.4), reproduced as given rather than invented.

## Claude's pick — what I'd flag as most important
- The "smart endpoints/dumb pipes vs. dumb endpoints/smart pipes" framing (5.3.1) is the single cleanest mental model in the chapter — nearly every other difference in 5.2 (no broker validation, no content routing, no native point-to-point) is a direct consequence of that one design choice, not an independent limitation.
- Section 5.2.10's ordering nuance is the most likely to cause a real production bug if missed: Kafka guarantees order *within a partition as written to the broker* — not send order across producers, and not anything across partitions. Teams that assume "Kafka preserves my order" without checking which order are the ones who get surprised.
- The "Kafka isn't a database" callout in 5.1.1 (append-only, no referential integrity, no secondary indexes, no SQL) is easy to skim past but is the architectural guardrail that prevents the compacted-topic pattern from quietly becoming an unplanned, undersupported production database.

## Related
- Previous: [[Chapter 4 - Creating consumer applications]]
- Next: [[Chapter 6 - Defining data contracts]]
- MOC: [[Kafka for Architects - MOC]]
