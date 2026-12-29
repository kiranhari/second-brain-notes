---
title: "Chapter 11 — Operating Kafka"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 11
tags: [book-notes, kafka, operations, monitoring, disaster-recovery]
status: done
---

# Chapter 11 — Operating Kafka

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 11: "Operating Kafka." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Running Kafka on-premises is a continuous operational discipline — careful version upgrades, broker-count changes, layered monitoring (host/JVM/Kafka-specific), deliberate throughput-vs-latency and durability-vs-availability trade-offs, and a disaster recovery architecture chosen explicitly for the RTO/RPO numbers it buys you — none of which a managed cloud service forces you to think about, but all of which bite you if you don't.

## Why this matters
Chapters 1–10 built the mental model, the client code, the data contracts, and the deployment/security/testing discipline for a Kafka-based system. Chapter 11 is where that system meets Tuesday-afternoon reality: brokers need replacing, clients fall behind on versions, a consumer group silently starts lagging, and someone eventually asks "what happens if the data center burns down?" This chapter gives you the vocabulary and the levers — partition reassignment, the three metric layers, the two tuning tables, and RTO/RPO — to answer those questions with a plan instead of a guess.

## Direct quotes from the source
> [!quote] On why upgrades can't be indefinitely postponed
> "While carefully staging an upgrade is a prudent approach, delaying upgrades for too long can be harmful. Clusters that fall behind may miss critical security patches, remain vulnerable to known bugs, or lack performance improvements which could enhance reliability and efficiency."

> [!quote] On what happens when you add a broker
> "When a new topic is created, the new broker may be assigned partitions for that topic. Existing partitions from previously created topics will not be automatically moved to the new broker. To take advantage of the new capacity, you must manually redistribute partitions."

> [!quote] On why there's no such thing as a free Kafka backup
> "However, none of these approaches offers a true point-in-time snapshot with a clearly defined and foolproof restore path. ... No matter which solution you adopt, always ensure you have a tested and documented restore process. Backups are only as valuable as your ability to recover from them when it matters."

> [!quote] On the throughput/latency tension
> "Sometimes, increasing throughput can also increase latency. While parallel processing (using more partitions and consumers) can deliver data faster and reduce per-message latency, batching (sending larger batches or waiting for a batch to fill) can add extra delay before sending messages."

> [!quote] On RTO/RPO as the governing metrics of disaster recovery
> "Recovery Time Objective (RTO)—Measures the period that the service is unavailable after a failure, and the goal is to recover as soon as possible. Recovery Point Objective (RPO)—Indicates how much data might be lost after a failure, and the goal is to lose as little data as possible."

Note: the extracted PDF text for pages 349–368 contained only normal prose, bulleted lists, two configuration tables, and figure captions/labels — no embedded text resembling an instruction directed at an AI assistant was found.

## The chapter in full (so you never need to go back to the source)

### 11.1 Cluster evolution and upgrades
Kafka clusters are upgraded for three reasons: critical bug fixes, new features, and performance/stability improvements. Some upgrades are trivial (new package, minor config tweaks); others are architectural — the book singles out the move to version 4.0, which introduces **KRaft mode** and requires fully removing ZooKeeper, fundamentally changing how metadata is managed. Because Kafka is rarely deployed alone (Kafka Connect, Schema Registry, client libraries all ride along), upgrades are approached cautiously — but caution has a cost: the longer a cluster falls behind, the more exposed it is to known bugs and missing security patches, and the harder the eventual catch-up becomes.

Before any upgrade, verify compatibility across three layers: the **operating system** (kernel/library dependencies for the new release), the **JRE** (Kafka versions can drop support for older JDKs), and the **Kafka broker and ecosystem versions** (Connect, Schema Registry, REST Proxy — checked against Kafka's own compatibility matrix). Pay particular attention to `inter.broker.protocol.version`, message format changes, and client compatibility. Because the correct procedure depends on the specific current→target version pair, always consult the release-specific migration guide, and in production, automate the rollout with tools like Ansible or Terraform to ensure consistency and reduce human error.

Preparation: back up all configuration files (Kafka and ZooKeeper/KRaft controllers) before touching anything — small config changes in a new version can produce unexpected behavior, and a backup lets you revert quickly. Kafka supports **rolling upgrades** (one node at a time, no full cluster downtime), which is a major operational advantage but requires a well-sequenced plan. Always validate first in a staging/dev environment that mirrors production closely enough to be meaningful — this surfaces deprecated settings, behavioral changes, and performance regressions before they hit production.

The correct upgrade order is: (1) KRaft controllers (or ZooKeeper nodes in legacy mode), (2) Kafka brokers, (3) supporting components (Connect, Schema Registry, REST Proxy) — validating each step before moving to the next, especially in large/production clusters.

**11.1.1 Adding brokers and distributing the load.** Expanding a cluster means configuring a new broker with a unique broker ID; existing brokers' configs don't need to change. As long as cluster metadata, security settings, and network access are correct, starting the new broker is enough — it joins automatically by contacting the controller quorum. After adding it, update clients' `bootstrap.servers` to include its address, improving fault tolerance and giving clients more options during metadata retrieval.

Critically: a new broker only gets partitions for *newly created* topics automatically. Partitions from existing topics are **not** automatically rebalanced onto it — you must manually redistribute them to use the new capacity. This is done with the **partition reassignment tool** (`kafka-reassign-partitions.sh`, included in the Kafka distribution), which can: (a) take a list of topics and generate a JSON distribution plan across available brokers; (b) take a JSON plan (generated or hand-crafted) and execute the actual reassignment; (c) check/report the status of an in-progress reassignment. The same tool can also change a topic's replication factor, modify preferred replica assignments, or move partition data to a different log directory on the same broker.

**11.1.2 Removing a broker from the cluster.** Naively shutting a broker down risks under-replicated partitions if there aren't enough in-sync replicas (ISRs) left to maintain the desired replication factor. The safe sequence: (1) **reassign partition leadership away from the broker being removed** — using the reassignment tool, but note it does *not* auto-generate a plan for this scenario; you must manually craft a reassignment JSON that excludes the broker being decommissioned; (2) **shut down the broker** gracefully once leadership/replicas have migrated, avoiding unnecessary controller activity or leadership flapping; (3) **clean up metadata** — remove the broker's metadata from the controller quorum (KRaft) or ZooKeeper (legacy), and update client `bootstrap.servers` to exclude it.

For more automated cluster operations, the book points to **Cruise Control** (LinkedIn's open source tool, https://github.com/linkedin/cruise-control), which can automate broker add/remove, partition rebalancing, and decommissioning — adding operational complexity but significantly reducing manual effort for keeping the cluster balanced over time.

**11.1.3 Upgrading clients.** Kafka has strong bidirectional compatibility — old clients work with new brokers, and new clients work with old brokers. This is a genuine safety net, but it breeds a false sense of security: client upgrades get postponed indefinitely, leaving applications stuck on outdated libraries missing new features, security patches, and performance gains. Upgrading a client means rebuilding and redeploying the application with the new library version — more effort than a broker upgrade, but necessary for long-term stability and access to improvements.

**11.1.4 Data mobility.** Kafka has no built-in backup mechanism — its fault-tolerance strategy is **replication**: multiple copies of a partition spread across brokers (and ideally across data centers) make total data loss extremely unlikely. For an actual point-in-time snapshot/backup, organizations layer on additional measures: sink connectors copying data to external storage (Azure Blob Storage, AWS S3, Google Cloud Storage); passive replication to another Kafka cluster (the subject of 11.4); or filesystem-level backups via storage snapshots or custom scripts. None of these gives a clean, foolproof restore path for human-error scenarios (wrong data sent to a topic, a topic deleted, retention accidentally lowered) — they can still leave you with irrecoverable loss. Commercial vendors like Kannika Armory offer dedicated Kafka backup solutions providing consistent snapshots in cold storage; the book's bar for a good one is reliable protection, simple/verifiable restoration, and cost efficiency. The underlying discipline, regardless of tooling: always have a *tested and documented* restore process — an untested backup is not a backup.

### 11.2 Monitoring a Kafka cluster
Once deployed, systems must be watched not just for crashes but for how efficiently they use CPU, memory, disk, and network. This requires continuously collecting **metrics** — technical parameters reflecting system state — so you can tell normal behavior from emerging degradation. When something breaks (service failure, resource exhaustion, unexpected behavior), monitoring must generate an **alert** routed immediately to operations/DevOps so they can diagnose and fix it fast; speed and accuracy of alerting directly protects your SLOs. Monitoring isn't just a troubleshooting tool — it's foundational to running production-grade systems: it enables proactive maintenance, performance tuning, and higher reliability generally.

**11.2.1 Types of metrics.** Four categories of *technical* metrics: **error metrics** (failures needing immediate attention — broker-side: leader election failures, offline partitions, out-of-sync replicas; client-side: (de)serialization errors, send timeouts, commit failures); **saturation metrics** (how close the system is to its capacity limits — high network I/O relative to bandwidth, long poll durations, buffer exhaustion, poor compression efficiency under load); **resource utilization metrics** (CPU, disk I/O, memory, active/open connection counts); **performance metrics** (message processing latency, in/out byte rates, average batch sizes, throughput per topic/consumer group). These are typically exposed via JMX, Prometheus, or custom instrumentation, and consumed by SREs, DevOps, and backend developers.

Separately, **business metrics** look at the application from a product/operational angle rather than a system-health one — these require custom instrumentation and aren't available out of the box. Examples: volume of domain-specific messages per type in a time window (e.g., payment requests/minute); message quality indicators (dropped, delayed, duplicated counts); enrichment/correlation success rates (events that failed to match/join during processing). These serve product teams, analysts, and business stakeholders evaluating correctness, SLAs, and user-experience impact, and usually require extra dev work — interceptors, custom logs, Kafka Streams aggregations.

**11.2.2 Kafka monitoring objects.** Metrics are classified by the layer of the stack they come from — three categories:

- **Host-level metrics** — relevant when Kafka runs on bare metal/VMs: free disk space, disk I/O throughput/latency, CPU utilization (overall and per-core), network traffic (in/out), page cache hit ratio. **Free disk space is the single most critical one** — Kafka stores every incoming message as an immutable log on disk, and running out of disk causes complete broker failure; alert at a hard threshold (the book's example: below 15% remaining).
- **JVM-level metrics** — relevant because Kafka brokers, Connect workers, and Streams apps are all Java: garbage collection (GC) frequency and pause duration, heap/non-heap memory usage, active thread count, class loading/unloading. **GC pause duration is the most critical** — long pauses directly hurt responsiveness and can cascade into producer timeouts, ISR shrinkage, and consumer lag.
- **Kafka-specific metrics** — visibility into the internal behavior of brokers, producers, consumers, and Streams apps: number of under-replicated/offline partitions, request latencies (produce/fetch/metadata APIs), consumer lag (group and partition level), leader election rates and controller activity, throughput (bytes in/out per topic/broker), producer batch sizes/compression ratios/record rates. At the broker level, **under-replicated and offline partitions** are the key replication-health/durability-risk signals; for producers/consumers, **request latencies and consumer lag** are the earliest signs of overload or inefficiency; in Connect, **task failure counts and state transitions** (e.g., RUNNING → FAILED) track pipeline reliability. Together, these metrics surface partition-leadership imbalance, network saturation, data skew, and consumer backpressure.

A special case the book calls out: **monitoring dead-letter topics (DLT)**. If a DLT pattern is used (unprocessable messages redirected so the consumer can keep going), the DLT itself needs close monitoring — messages landing there usually signal deserialization errors, business-rule violations, or downstream unavailability. An alert should fire immediately on any message written to the DLT; otherwise message loss becomes silent, since unprocessed events can sit indefinitely unnoticed if the topic isn't regularly reviewed.

**11.2.3 Ownership of monitoring responsibilities.** In practice, ownership is murky: application developers often assume monitoring is DevOps/platform engineering's job; DevOps often treats Kafka clients as generic Java apps, watching standard JVM health without instrumenting Kafka-specific behavior. This gap is dangerous — e.g., unmonitored consumer lag lets an application silently fall behind, causing processing delays or SLA violations with no one noticing. The fix is organizational, not technical: development and operations must collaboratively own the observability strategy, with Kafka-specific metrics explicitly someone's responsibility, not an assumed default. In cloud-native deployments, host- and JVM-level metrics are often auto-collected by the provider's own monitoring stack (AWS/GCP/Azure integrate deeply with container orchestration and runtime environments) — this removes the burden of low-level metric collection from application teams, letting them focus on Kafka-specific and business-level metrics instead.

**11.2.4 Monitoring stacks and tools.** The most widely adopted open source stack is **Prometheus + Grafana + Alertmanager**: Prometheus collects and stores metrics as time-series data; Grafana builds dashboards to visualize what Prometheus collected; Alertmanager routes alerts to email, Slack, PagerDuty, or other channels. Kafka brokers, Connect workers, and Java clients expose metrics via **JMX** by default, with zero special configuration needed — but Prometheus doesn't natively understand JMX. A **JMX exporter** (a lightweight Java agent, run as a sidecar or embedded agent) bridges this gap by translating JMX metrics into the Prometheus exposition format. Prometheus then pulls (scrapes) metrics from the exporter over HTTP on a schedule, stores them in its time-series database, and makes them queryable via **PromQL** for Grafana dashboards. Prometheus also supports rule-based alerting: when a metric crosses a threshold (the book's example — a spike in dead-letter-topic message count), Prometheus fires an alert to Alertmanager, which routes it to the right team/escalation channel. This stack's flexibility and ecosystem support make it common in both on-prem and Kubernetes-based Kafka deployments.

### 11.3 Performance tuning clinic
Kafka is scalable and fault-tolerant out of the box, but not pre-tuned for *your* workload. Tuning goals vary: meeting SLAs under peak load, improving latency, maximizing throughput, reducing resource usage, minimizing downtime after a crash, and avoiding data loss under heavy load or hardware failure. The core discipline: know exactly what you're optimizing for, because improving one characteristic usually degrades another (bigger batches raise throughput but add latency; prioritizing fast recovery after a shutdown can cost you some data) — and you need the ability to actually *measure* the characteristics you care about, not just guess.

**11.3.1 Balancing throughput and latency.** "High performance" usually means one of two things: **minimal latency** (fast delivery between producers/brokers, brokers/consumers, or end-to-end — the priority for microservice-to-microservice notifications) or **maximal throughput** (maximize messages/bytes processed per unit time — the priority for log collection). Kafka's defaults for both clients and brokers favor low latency. Two fundamental throughput strategies: make more partitions (parallelism) and use bigger batches with compression (fewer, denser network/disk operations). The corresponding latency strategies: send batches as soon as ready (don't wait to fill them) and skip extra processing like compression. The two goals can conflict in either direction — more partitions/consumers (parallelism) can *reduce* per-message latency while also raising throughput, but waiting for bigger batches to fill *adds* delay even as it raises throughput — so the net effect on latency depends on exactly which lever you pull.

Table 11.1 (reconstructed below) is the reference for which setting to tune and in which direction:

| Setting | For lower latency | For higher throughput | Why | Layer |
|---|---|---|---|---|
| `batch.size` | Smaller batches | Larger batches | Batching improves throughput but delays individual messages | Producer |
| `linger.ms` | 0 (send immediately) | Higher (wait for more data) | Controls how long to wait for more data before sending | Producer |
| `acks` | `acks=1` (faster ack) | `acks=1` or `0` (wait for fewer acks) | `acks=all` ensures durability; `1`/`0` reduce latency | Producer |
| `compression.type` | Disabled (less CPU overhead) | Enabled (less network usage) | Compression saves bandwidth but adds CPU cost | Producer |
| `buffer.memory` | Sufficient memory for fast processing | Increase to buffer more before sending | Limits how much data can wait to be sent | Producer |
| `fetch.max.wait.ms` | Reduce (fetch faster) | Increase (more data per fetch) | Controls how long the broker waits to fill a fetch request | Consumer |
| `fetch.min.bytes` | Reduce (don't wait for more data) | Increase (fetch larger batches) | Minimum amount of data to fetch per request | Consumer |
| `enable.auto.commit` | `false` (faster offset updates) | `true` (avoid explicit commit overhead) | Manual commits give more control but add coordination cost | Consumer |
| `max.poll.records` | Reduce (smaller, faster batches) | Increase (larger batches, more throughput) | Too high can overload the consumer with long processing cycles | Consumer |
| `max.poll.interval.ms` | Reduce (detect slow consumers faster) | Increase (allow longer processing for large batches) | Lower forces rebalancing sooner if a consumer is slow; higher allows more time but increases failure-recovery time | Consumer |
| `num.io.threads` | Tune for optimal load | Increase to handle more I/O in parallel | More threads may reduce bottlenecks | Broker |
| `num.replica.fetchers` | Not directly related | Increase to replicate data faster | Controls replication parallelism | Broker |
| `num.partitions` | More partitions reduce latency (more concurrent reads/writes) | Increase for more parallel processing | More partitions add coordination cost | Broker |
| `replication.factor` | Reduce (may reduce durability) | Not directly related | More replicas improve durability but impact latency | Broker |
| `socket.send.buffer.bytes` | Increase for faster transmission | Increase for higher throughput (larger frames) | Larger buffers queue more data before transmission | Broker |
| `socket.receive.buffer.bytes` | Increase for faster reception | Increase for higher throughput (larger frames) | Larger buffers reduce backpressure on incoming data | Broker |
| `num.network.threads` | Tune for optimal load | Increase to handle more requests in parallel | More threads process more requests concurrently | Broker |

**11.3.2 Balancing data safety and uptime.** When too few brokers are up to maintain the required ISR count, the affected partition goes **offline** — producers can't write to it, and the system experiences downtime. This is correct behavior for most use cases (avoiding data loss/corruption), but not all: sometimes staying available matters more than perfect consistency. This is the classic **durability vs. availability** trade-off: durability-focused systems (financial transactions, payment processing) accept downtime over data-loss risk; availability-focused systems (log collection, real-time analytics dashboards) accept a small amount of lost data to stay online. Optimizing for **durability** means keeping several ISRs per partition, waiting for acknowledgments from all replicas before considering data committed, and committing consumer offsets manually only after full processing. Optimizing for **availability** means recovering as fast as possible after failure, accepting that some data may be lost.

Table 11.2 (reconstructed below) is the reference:

| Setting | For durability | For availability | Layer |
|---|---|---|---|
| `acks` | `acks=all` (written to all ISRs) | `acks=1` or `0` (keep sending even if some replicas are briefly down) | Producer |
| `enable.idempotence` | Enable (avoid duplicates, improve reliability) | Enable (avoid duplicates/retries on the producer side) | Producer |
| `enable.auto.commit` | Disable, manually commit after processing (avoid data loss) | Enable (consumer progresses without waiting on manual commit logic) | Consumer |
| `isolation.level` | `read_committed` (only committed data) | `read_uncommitted` (faster reads of all data) | Consumer |
| `max.poll.records` | Smaller batches (less memory pressure, less risk on failure) | Larger batches (higher throughput, avoid stalling, but bigger reprocess on failure) | Consumer |
| `max.poll.interval.ms` | Reduce (catch slow consumers, avoid stale offsets) | Increase (let slower consumers stay in the group longer) | Consumer |
| `session.timeout.ms` | Reduce (detect dead consumers quickly, maintain ISRs) | Increase (avoid unnecessary rebalances) | Consumer |
| `replication.factor` | Higher (better redundancy) | Lower (faster recovery, but risks data loss) | Broker |
| `min.insync.replicas` | Higher (more replicas must be in sync before commit) | Lower (allow writes with fewer in-sync replicas) | Broker |
| `unclean.leader.election.enable` | Disable (avoid data loss from unclean election) | Enable (faster leader election, even with some data loss) | Broker |
| `broker.rack` | Distribute replicas across racks (avoid rack-level data loss) | Set for rack awareness, faster recovery if a rack fails | Broker |
| `log.flush.interval.messages` | Reduce (flush more often, minimize potential loss) | Increase (flush less often, better throughput) | Broker |
| `log.flush.interval.ms` | Reduce (flush to disk more frequently) | Increase (flush less often, improve throughput) | Broker |
| `num.recovery.threads.per.data.dir` | Increase (shrink the window of weakened durability) | Increase (speed up broker recovery after a crash) | Broker |
| `num.standby.replicas` | Increase (reduce data-loss risk during failover) | Increase (maintain availability during maintenance/failures) | Broker |
| `replica.lag.time.max.ms` | Reduce (quickly detect and exclude lagging replicas) | Increase (tolerate more lag, avoid unnecessary ISR churn) | Broker |
| `auto.leader.rebalance.enable` | Disable (keep leaders stable, avoid consistency-affecting changes) | Enable (automatic leader rebalancing improves availability during failures) | Broker |

Ultimately, there's no universally "correct" setting here — balancing durability and availability requires understanding your application's actual requirements and deliberately tuning toward the trade-off that fits them.

### 11.4 Disaster recovery and failover
On-premises Kafka makes disaster recovery the operational team's job. Replication (multiple copies of each partition across brokers) already handles routine failures — a broker or controller going down temporarily — seamlessly. But a genuine disaster (fire, flood, or worse) that takes out an entire data center is a different order of problem: one data center may simply not be enough. Whether you need multisite replication depends on your requirements and your appetite for the extra infrastructure/operational cost — but surviving a true disaster means distributing data across multiple data centers, so that losing one still leaves your data and services running elsewhere.

**11.4.1 RTO/RPO engineering.** Disaster recovery is measured by two metrics: **Recovery Time Objective (RTO)** — how long the service is unavailable after a failure (goal: as close to zero as possible) — and **Recovery Point Objective (RPO)** — how much data could be lost after a failure (goal: as close to zero as possible). The book walks through three architectures, each with a different RTO/RPO profile:

- **Stretched cluster** — brokers spread across multiple data centers (the book's example: three regions, each with two brokers and one KRaft controller; see figure 11.2). Setting the `broker.rack` property (originally meant for identifying racks within one data center) lets you define logical groups across data centers — when set, Kafka distributes replicas of a partition across different racks/data centers automatically, so you avoid the mistake of co-locating all replicas in one place. Because the KRaft quorum needs a *majority* of controllers operational, you need **at least three data centers** for true high availability. A stretched cluster gives the best possible numbers: **RTO = 0, RPO = 0** — at the cost of additional latency requirements to keep data consistent across locations.
- **Active-passive** — only two data centers needed (figure 11.3). One handles all producers/consumers; data is mirrored **asynchronously** to a passive cluster in the second data center. On failure, clients switch over to the passive cluster. Because replication is async, some data can be lost (**RPO > 0**), and because the client switchover itself takes time, there is some downtime (**RTO > 0**).
- **Active-active** — both data centers fully operational simultaneously, both handling producers/consumers (figure 11.4), typically via cross-cluster replication keeping data synchronized. Because there's no failover step (clients can be redirected automatically between live centers), this gives **RTO = 0**. But because replication is still asynchronous and *both* sites accept writes, there's a possibility of data conflicts or loss on an unplanned outage (**RPO > 0**). This architecture suits global services prioritizing low latency and high availability for geographically distributed users.

### 11.5 Online resources
The book lists four references: "Monitoring Distributed Systems" (a chapter of the Google SRE book, https://sre.google/sre-book/monitoring-distributed-systems/); Confluent's JMX Monitoring Stacks open source repo (https://github.com/confluentinc/jmx-monitoring-stacks) providing ready-to-run JMX monitoring stacks for Kafka; the official Apache Kafka "Upgrading Kafka" documentation section (https://kafka.apache.org/documentation/#upgrade); and Confluent's "Supported Versions and Interoperability for Confluent Platform" page (https://docs.confluent.io/platform/current/installation/versions-interoperability.html) covering version compatibility across Confluent Platform components.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Rolling upgrade | Upgrading one broker at a time without full-cluster downtime |
| KRaft mode | Kafka 4.0+ metadata management, removes ZooKeeper entirely |
| Partition reassignment tool | `kafka-reassign-partitions.sh`; generates/executes partition distribution plans, reports status |
| Cruise Control | LinkedIn's open source tool automating broker add/remove and rebalancing |
| Data mobility | Kafka's replication-based fault tolerance; no built-in backup mechanism |
| Error metrics | Failures needing immediate attention (leader election failures, offline partitions, send timeouts) |
| Saturation metrics | How close the system is to capacity limits (I/O near bandwidth, buffer exhaustion) |
| Resource utilization metrics | CPU, disk I/O, memory, connection counts |
| Performance metrics | Latency, byte rates, batch sizes, throughput |
| Business metrics | Domain-specific volume/quality/correlation metrics, custom-instrumented |
| Free disk space | Most critical host-level metric — exhaustion causes complete broker failure |
| GC pause duration | Most critical JVM-level metric — long pauses cascade into timeouts, ISR shrinkage, lag |
| Under-replicated / offline partitions | Key broker-level indicators of replication health and durability risk |
| Consumer lag | Key early-warning signal of overload or application inefficiency |
| Dead-letter topic (DLT) monitoring | Alert immediately on any message written to a DLT to avoid silent loss |
| Prometheus | Pull-based metrics collection and time-series storage |
| Grafana | Dashboarding/visualization layer on top of Prometheus |
| Alertmanager | Alert routing/notification (email, Slack, PagerDuty) |
| JMX exporter | Translates JMX metrics into Prometheus exposition format |
| Throughput vs. latency | Bigger batches/compression raise throughput but add latency; smaller/immediate sends do the reverse |
| Durability vs. availability | `acks=all` + high ISR counts protect data at the cost of uptime; relaxed settings favor uptime over data safety |
| RTO | Recovery Time Objective — how long the service stays down after a failure |
| RPO | Recovery Point Objective — how much data could be lost after a failure |
| Stretched cluster | Brokers spread across ≥3 data centers; RTO = 0, RPO = 0 |
| Active-passive | One live + one async-mirrored standby cluster; RTO > 0, RPO > 0 |
| Active-active | Both data centers live simultaneously; RTO = 0, RPO > 0 |
| `broker.rack` | Property distributing partition replicas across racks/data centers |

## Explain it simply (the Feynman test)
**RTO and RPO** are the two questions you ask after a car crash: "how long until I have a working car again?" (RTO) and "how much of my luggage got left behind in the wreck?" (RPO). A stretched cluster is like having three identical cars already running in parallel at all times, so a crash in one changes nothing — zero wait, zero lost luggage. Active-passive is like keeping a spare car in the garage that's updated with your stuff every so often — when the main car dies, you grab the spare, but you lose whatever didn't make it into the last update, and it takes a minute to get moving. Active-active is like driving two cars at once, synced in real time — you never stop moving if one breaks down, but because both cars are being packed independently at the same time, occasionally they disagree about what's actually in the trunk.

**The throughput-vs-latency tradeoff** is like a bus versus a taxi. A taxi (low latency) leaves the moment you're in it — fast for you, but it only carries a few passengers per trip, so it moves fewer people per hour overall. A bus (high throughput) waits a few extra minutes to fill up more seats — annoying if you're the first person aboard, but it moves far more people per hour across the whole system. Kafka's `linger.ms` and `batch.size` are literally "how long does the bus wait before it leaves."

## First-principles breakdown
Why can't a single Kafka configuration simultaneously maximize throughput, minimize latency, and guarantee zero data loss? Because each goal spends a *different* physical resource, and those resources compete for the same finite thing: time before the next action happens.

Throughput is fundamentally about amortizing fixed overhead (network round-trips, disk seeks, per-request CPU cost) across as much data as possible — which only works if you accumulate data into a batch before paying that overhead. But accumulating data *requires waiting*, and waiting is the literal definition of added latency. There is no way to "wait to batch more data" and "send data the instant it exists" at the same time; `linger.ms` and `batch.size` are just explicit knobs on how much waiting you're willing to do. This is why the chapter's throughput strategies (bigger batches, compression) and latency strategies (send immediately, skip compression) are mirror images of each other rather than independent dials.

Data safety (durability) spends a third resource: redundant, confirmed writes. `acks=all` means the producer doesn't consider a write "done" until every in-sync replica has physically durable copies of it — which means waiting for the slowest replica in the ISR set, every single time. `min.insync.replicas` and `replication.factor` set how many of those confirmations you require. Reducing those numbers (or using `acks=1`/`0`) removes the wait, which simultaneously lowers latency *and* removes the safety net — the same event that would have been caught by a replica's slow confirmation is now accepted, and gone, before anyone can catch it. Similarly, `log.flush.interval.*` trades the cost of synchronous `fsync` calls (durability against an OS-level crash, not just a broker crash) against raw write throughput, since every forced flush is a disk operation you weren't otherwise going to pay for yet.

So the "boundary" for each failure mode is really: throughput's boundary is how much batching delay the use case can tolerate before "real-time" stops being true; latency's boundary is how small a batch (and how few replica confirmations) you can get away with before losing the throughput or durability a workload actually needs; durability's boundary is how many physically independent failures (disk, broker, rack, data center) you're willing to pay replication and fsync cost to survive. None of these are solved by better code — they're solved by deciding, explicitly, which resource (time waited, or replicas confirmed, or disk fsyncs paid) you're willing to spend for this specific workload, which is exactly why the chapter frames tuning as "know what you're optimizing for" rather than "find the best settings."

## Visual representation

![Prometheus-Grafana-Alertmanager monitoring stack](Images/Ch11-Figure-11.1-prometheus-grafana-monitoring-stack.png)
*Figure 11.1 (book's original). JMX exporters on each broker translate JMX metrics into Prometheus format; Prometheus scrapes them, Grafana visualizes them, Alertmanager fires notifications when metrics cross thresholds.*

![Stretched cluster across three data centers](Images/Ch11-Figure-11.2-stretched-cluster-three-datacenters.png)
*Figure 11.2 (book's original). Three regions, each with a KRaft controller and two brokers; `broker.rack` ensures partition replicas (T1-0) are distributed across all three regions — RTO = 0, RPO = 0.*

![Active-passive replication](Images/Ch11-Figure-11.3-active-passive-replication.png)
*Figure 11.3 (book's original). An active cluster (region-1) serves all producers/consumers while data is asynchronously mirrored to a passive cluster (region-2); clients redirect to the passive cluster on failure — RTO > 0, RPO > 0.*

![Active-active replication](Images/Ch11-Figure-11.4-active-active-replication.png)
*Figure 11.4 (book's original). Two fully active clusters (region-1, region-2) each serving their own producers/consumers, kept in sync via asynchronous cross-cluster replication; either region can absorb the other's clients on failure — RTO = 0, RPO > 0.*

```mermaid
flowchart LR
    subgraph Cluster["Kafka cluster"]
        B1[Broker 1 + JMX exporter]
        B2[Broker 2 + JMX exporter]
        B3[Broker 3 + JMX exporter]
    end
    B1 -- scrape --> P[Prometheus]
    B2 -- scrape --> P
    B3 -- scrape --> P
    P --> G[Grafana dashboards]
    P -- threshold crossed --> A[Alertmanager]
    A --> N[Email / Slack / PagerDuty]
```

```mermaid
timeline
    title RTO/RPO comparison across DR architectures
    Stretched cluster : RTO = 0 : RPO = 0
    Active-active : RTO = 0 : RPO > 0
    Active-passive : RTO > 0 : RPO > 0
```

## Worked example — built directly in your vault
The chapter names a concrete, runnable artifact — the partition reassignment tool's JSON plan format — used both for adding capacity (11.1.1) and for safely removing a broker (11.1.2). A worked, broker-removal-shaped example (the harder of the two cases, since the book notes the tool doesn't auto-generate a plan for it) is written out at:
`Claude Notes/Sources/Kafka for Architects/Examples/Ch11-reassignment-example.json`

A matching set of Prometheus alerting rules for the specific metrics the chapter calls out as most critical (disk space, GC pause time, under-replicated partitions, consumer lag, dead-letter topic writes) is written out at:
`Claude Notes/Sources/Kafka for Architects/Examples/Ch11-monitoring-alerts.md`

## Real-world implementation guide

**Setting up a monitoring stack:**
- [ ] Confirm JMX is exposed on every broker, Connect worker, and Java client (default, no config needed) — then deploy a JMX exporter per component to bridge to Prometheus format.
- [ ] Stand up Prometheus to scrape all exporters on a schedule; verify metrics land in its time-series store via a PromQL query before building dashboards.
- [ ] Build Grafana dashboards split by the three monitoring-object layers (host, JVM, Kafka-specific) so an on-call engineer can narrow down a problem by layer, not by guesswork.
- [ ] Wire Alertmanager to your actual escalation channel (PagerDuty/Slack/email) and set thresholds on the metrics the chapter flags as most critical: free disk space (<15%), GC pause duration, under-replicated/offline partitions, consumer lag, and any dead-letter-topic write.
- [ ] Explicitly assign ownership of Kafka-specific metrics (not just generic JVM/host metrics) to a named team — the chapter's biggest warning is that this falls through the cracks between app and platform teams by default.

**Defining RTO/RPO targets:**
- [ ] State your acceptable RTO and RPO *before* picking an architecture, in business terms ("can we tolerate 5 minutes down? can we tolerate losing the last 30 seconds of events?") — then match to stretched cluster (RTO=0/RPO=0), active-active (RTO=0/RPO>0), or active-passive (RTO>0/RPO>0).
- [ ] If you need true RTO=0/RPO=0, budget for at least 3 data centers (KRaft quorum majority requirement) and the added cross-site latency this implies for every write.
- [ ] If asynchronous replication is acceptable, decide explicitly how you'll handle potential data conflicts (active-active) or data loss on failover (active-passive) — this is a design decision, not something the replication layer resolves for you.

**Planning a broker-count change:**
- [ ] Adding a broker: provision it with a unique broker ID and correct metadata/security/network config, start it, add it to clients' `bootstrap.servers`, then explicitly run the partition reassignment tool to rebalance *existing* topics onto it — new topics alone will not use the new capacity for old data.
- [ ] Removing a broker: manually build a reassignment JSON excluding the target broker, execute it to move leadership/replicas off first, shut the broker down gracefully, then clean up its metadata and client configs — skipping the reassignment step risks under-replicated partitions.
- [ ] For either operation at scale, evaluate Cruise Control to automate the rebalancing rather than hand-crafting reassignment JSON repeatedly.

## What the source doesn't tell you — community perspective
The book presents the JMX-exporter-into-Prometheus pipeline as a solved, two-step bridge, but current community guidance surfaces sharper pitfalls than the chapter lets on:
1. **JMX metrics alone don't give you consumer lag.** Multiple current write-ups (OneUptime's Kafka/Prometheus guides, the Strimzi monitoring guide) are explicit that broker-side JMX/JMX-exporter metrics tell you about brokers, not about how far behind a consumer group actually is — that requires a dedicated exporter (Kafka Exporter, `kafka-lag-exporter`, or the older Burrow), deployed as a separate component from the JMX exporter the book describes.
2. **A real Kafka 4.0 interaction the book doesn't mention:** a Strimzi GitHub issue (opened Jan 2025, "Explicitly add JmxReporter to metric.reporters when JMX Exporter is enabled," strimzi/strimzi-kafka-operator#11019) documents that in Kafka 4.0.0, if you set any custom `metric.reporters` (which Cruise Control integrations do), the default `JmxReporter` is no longer implicitly included — so a cluster running both Cruise Control (11.1.2's automation tool) and a JMX Prometheus exporter can silently stop exporting metrics after an upgrade unless `JmxReporter` is added back explicitly.
3. **Exporter defaults over-collect.** The Strimzi Kubernetes monitoring guide (klogic.io) warns that default JMX exporter rules (including Strimzi's own example rules) export many per-topic and per-partition series by default, which can overwhelm Prometheus on larger clusters — the practical advice is to start from known-good example rules, then deliberately trim low-value per-partition series rather than scraping everything.

Source links: Strimzi/strimzi-kafka-operator issue #11019, https://github.com/strimzi/strimzi-kafka-operator/issues/11019; Strimzi Kubernetes monitoring guide, https://klogic.io/blog/strimzi-kafka-monitoring/; OneUptime, "How to Monitor Kafka Metrics with Prometheus," https://oneuptime.com/blog/post/2026-01-26-kafka-prometheus-monitoring/view.

## Deeper commentary — how this applies to your setup specifically
Open question for you: is your current (or planned) Kafka deployment self-managed/on-prem, where every practice in this chapter is your team's direct responsibility — or a managed cloud service (Confluent Cloud, MSK, etc.), where the book's own framing ("many operational concerns are abstracted away") means most of 11.1 and parts of 11.2 are someone else's problem? And separately: have you actually stated a target RTO/RPO for your Kafka workloads in business terms, or is disaster recovery currently an assumed "replication handles it" without an explicit architecture (stretched/active-passive/active-active) chosen for it?

## In your own words (fill this in yourself)


## Practical / actionable takeaways
- [ ] Never let client library upgrades lag indefinitely just because backward/forward compatibility makes it "safe" to postpone — treat it as a scheduled maintenance item, not an optional one.
- [ ] Always generate a fresh partition reassignment plan after adding a broker — new capacity sits unused for existing topics until you explicitly rebalance.
- [ ] Alert on free disk space, GC pause duration, under-replicated/offline partitions, consumer lag, and any dead-letter-topic write — the chapter calls these out as the highest-signal metrics across the host/JVM/Kafka layers.
- [ ] Assign explicit ownership of Kafka-specific monitoring to a named team; don't let it fall into the gap between "app team assumes platform owns it" and "platform team treats it as a generic JVM app."
- [ ] Pick your throughput/latency and durability/availability settings deliberately per use case (Tables 11.1/11.2), and document *why* — don't leave Kafka on its low-latency-biased defaults by accident for a throughput-bound workload, or vice versa.
- [ ] Choose a DR architecture (stretched cluster, active-passive, or active-active) based on your actual RTO/RPO requirements stated in business terms, not by default inheritance of "replication exists so we're covered."
- [ ] Treat every backup/replication approach as unverified until you've tested the actual restore path — an untested backup is not a backup, per the chapter's own framing.

## Questions / things to decide for your own vault
- What are your organization's actual RTO/RPO targets for Kafka-backed services, and have they ever been tested with a real failover drill rather than just architected on paper?
- Who, by name or team, owns Kafka-specific metrics (consumer lag, under-replicated partitions, DLT writes) in your current setup — and is that ownership actually documented anywhere?
- For your highest-value topics, would you lean toward durability (`acks=all`, high `min.insync.replicas`) or availability (relaxed acks, lower replication factor) if forced to choose, and does that choice match what's currently configured?

## Practice
- Exercises: [[Chapter 11 - Exercises]] · Answers: [[Chapter 11 - Exercises - Answers]]
- Quiz: [[Chapter 11 - Quiz]] · Answers: [[Chapter 11 - Quiz - Answers]]
- First-principles assignments: [[Chapter 11 - First-Principles Assignments]] · Answers: [[Chapter 11 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
(Omitted — no specific video verified for this chapter's content.)

## Sources (external, beyond the original material)
- Confluent, "JMX Monitoring Stacks" repository: https://github.com/confluentinc/jmx-monitoring-stacks (cited by the book itself in 11.5)
- Strimzi, GitHub issue #11019, "Explicitly add JmxReporter to metric.reporters when JMX Exporter is enabled": https://github.com/strimzi/strimzi-kafka-operator/issues/11019
- Strimzi Kubernetes monitoring guide: https://klogic.io/blog/strimzi-kafka-monitoring/
- OneUptime, "How to Monitor Kafka Metrics with Prometheus": https://oneuptime.com/blog/post/2026-01-26-kafka-prometheus-monitoring/view

## Footnotes
(None beyond the sources listed above.)

## Claude's pick — what I'd flag as most important
- The **RTO/RPO-to-architecture mapping** (11.4.1) is the single most actionable model in the chapter — stretched cluster (0/0) vs. active-passive (>0/>0) vs. active-active (0/>0) turns a vague "we need disaster recovery" conversation into a concrete, costed architectural decision.
- The **"new broker doesn't get old partitions automatically"** fact (11.1.1) is a trap that's easy to miss in practice — teams add capacity, see no improvement, and don't realize the reassignment step was never run.
- **Dead-letter topic monitoring** (11.2.2) deserves outsized attention relative to its brief treatment in the book — it's the one piece of this chapter where the failure mode (silent, indefinite message loss) is both easy to prevent and easy to accidentally ship without.

## Related
- Previous: [[Chapter 10 - Organizing a Kafka project]]
- Next: [[Chapter 12 - What's next for Kafka]]
- MOC: [[Kafka for Architects - MOC]]
