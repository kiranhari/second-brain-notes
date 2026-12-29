---
title: "Chapter 2 — Kafka cluster data architecture"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 2
tags: [book-notes, kafka, distributed-systems]
status: done
---

# Chapter 2 — Kafka cluster data architecture

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 2: "Kafka cluster data architecture." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A Kafka topic is a named, partitioned commit log — partitions give you parallelism and ordering-within-a-key, replication (leader + followers + ISR) gives you fault tolerance, and the same two knobs (partition count, replication factor) are nearly impossible to change safely later, so they deserve architectural-level thought up front.

## Why this matters
Chapter 1 introduced Kafka as an event-streaming backbone for a microservices ecosystem; this chapter opens the hood on *how* that backbone actually stores and moves data — topics, partitions, replicas, and messages — so that later chapters on client applications (chapter 3) and cluster metadata (chapter 9) have something concrete to build on. Every later architectural decision (ordering guarantees, scaling consumers, disaster recovery, state storage) traces back to the choices made here: partition count, partition key, replication factor, and retention/compaction policy.

## Direct quotes from the source
> [!quote] On what a topic is
> "Think of topics as destinations where events are sent. They contain individual records—keys, values, and optional headers—and require many configuration decisions, such as batching, offsets, on-disk layout, retention policies, and the number of partitions."

> [!quote] On Kafka not being a database
> "Eva, let's be clear—Kafka isn't a database; it's merely a commit log with sequential access... True, Rob, but it's a commit log with exceptionally fast sequential access, capable of serving as reliable storage."

> [!quote] On the in-sync replica concept
> "To identify which replicas are up to date and not substantially lagging behind the leader, Kafka introduced the concept of an in-sync replica (ISR), which is a replica that has successfully caught up with the leader."

> [!quote] On why partition count is a one-way door
> "One of the main reasons for choosing the number of partitions carefully is that changing the number of partitions after creating the topic is highly undesirable. If you use a key-based strategy for message distribution, altering the partition count can disrupt the order of messages."

> [!quote] On compacted topics
> "Compacted topics retain at least the most recent message for each unique key, but older messages may still exist in the log until they're cleaned up by Kafka's log cleaner."

## The chapter in full (so you never need to go back to the source)

### 2.1 Inside the Kafka cluster
Kafka's three core components are **topics** (logical destinations events are dispatched to), **partitions** (the scalability and redundancy unit each topic is split into), and **messages** (the carriers of event information — key, value, headers, timestamp). A cluster of **brokers** hosts topics; producers push ("P" arrow) data into topics, consumers pull ("C" arrow) data out — the book deliberately distinguishes "P" (producer pushes) and "C" (consumer *pulls*, but the arrow still points toward the consumer to show data direction) because Kafka diagrams are otherwise ambiguous about push vs. pull. Figure 2.1 shows a 3-broker cluster with `TransactionService` and `ProfileService` as producers into their own topics, and `Customer360Service` as a consumer of both.

The chapter's running example is a fictional **Customer 360 operational data store (ODS)** project, narrated through a "field notes" dialogue between architect Max Sellington, "Rob Routine," and data engineer Eva Catalyst. Their running decisions (carried through the whole chapter): two topics — `Transactions` and `Profiles` — feeding into `Customer360Service`; business-event topics need fewer partitions than high-volume log topics; related events (e.g., all events for one customer) must land in the same partition to preserve order, achieved by keying on customer ID; the partition count is a design-time choice because changing it later disrupts ordering; and replication factor is a cost/reliability tradeoff to research, not a default to leave alone. Figure 2.2 shows the initial sketch: `ProfileService` and `TransactionService` producing through Kafka to `Customer360Service`, which serves clients via an API.

### 2.2 Core concepts of data processing
The book treats "event" and "message" as interchangeable at the logical level, but uses "message" for the physical implementation. A **topic** groups messages of the same type, is identified by a case-sensitive unique name (plus an internal ID, rarely used directly by producers/consumers). Figure 2.3 shows the canonical example used throughout the chapter: `TransactionService` and `ProfileService` as producers into `Transactions` and `Profiles` topics respectively, with `Customer360Service` consuming both.

**2.2.1 Partitioning the topic.** A topic is split into partitions at creation time; partition count sets the maximum degree of parallelism (one reader instance per partition, at most). Each partition has an integer index starting at 0, so `(topic name, partition index)` uniquely identifies a partition. When a producer sends a message, it picks a specific partition; the message is appended to the end of that partition — an immutable, append-only commit log. Each message gets a monotonically increasing integer **offset** starting at 0, marking its exact position in the partition (figure 2.4). Partition selection is the producer's job (covered in depth in chapter 3). Key point: there is **no global ordering across an entire topic** — ordering is only guaranteed **within a single partition**.

**2.2.2 Processing data concurrently.** The Kafka client library opens network connections sized to the partition count (these can be multiplexed — one connection can carry multiple partitions' messages). Splitting a topic into partitions mainly helps *producer* throughput when producing concurrently, but has an even bigger effect on *consumer*-side performance: conceptually, each partition is processed by its own "thread" of work (not necessarily a literal OS/JVM thread — just a unit of concurrent work). To scale consumption, you deploy multiple consumer instances together as a **consumer group**; each instance in the group is assigned a subset of the partitions (figure 2.5). If high concurrency isn't needed, all partitions can go to a single consumer instance (figure 2.6) — perfectly valid.

**2.2.3 Ordering within a topic.** Because partitions are processed independently/concurrently, cross-partition ordering isn't guaranteed — so related messages must land in the *same* partition. The book's running example: customer balance updates must process in strict order, so Kafka routes all updates for the same customer to the same partition by key (figure 2.7, keyed by customer name: "Jane," "Ben"). When a consumer group has multiple instances, Kafka assigns each partition to exactly one consumer instance, so all of a given customer's updates are processed by the same instance (figure 2.8), preserving order and avoiding out-of-order balance application. This only holds if the **partition count stays fixed** — changing it later can break per-key ordering, because the same key may now map to a different partition.

**2.2.4 AsyncAPI: capturing the architecture of topics, partitions, and more.** The ODS team needs a durable, shareable way to document topic metadata (names, partition counts, etc.) rather than a wiki page that goes stale. **AsyncAPI** is an open specification for documenting event-driven interactions (not Kafka-specific — it abstracts events/messages/operations, then layers on protocol-specific *bindings* for Kafka, MQTT, AMQP, etc.), written in YAML/JSON and stored in version control (e.g., Git) so changes are tracked. Its key concept is the **channel** — in Kafka, a channel = a topic — with three attributes: **name** (identifier), **description** (business purpose), and **address** (the actual Kafka topic name). Kafka-specific settings (like partition count) go in the `bindings.kafka` section. The chapter's first AsyncAPI listing (Listing 2.1) defines two channels, `customerProfile` (address `CUSTOMER_PROFILES`) and `transactions` (address `TRANSACTIONS`), both with `partitions: 9` — chosen as a starting-point guess, to be tuned later.

### 2.3 Replicating partitions
Partitions are replicated across brokers for redundancy as well as parallelism. At topic creation you set the **replication factor** — the desired number of copies of each partition. A partition is the indivisible unit of replication; each copy lives on a *different* broker, so replication factor can never exceed the broker count. Replication factor is set **per topic** (figure 2.9 shows `Profiles` at RF=3 and `Statistics` at RF=2 in the same 3-broker cluster — when Broker 3 goes offline, `Profiles`' and `Statistics`' partitions are still available elsewhere). Important fact: **open-source Apache Kafka defaults both partition count and replication factor to 1** — you must explicitly raise both for real high availability.

**2.3.1 Replica leaders and followers.** Each partition replica set has exactly one **leader** and the rest are **followers**; Kafka spreads leaders across brokers and avoids placing two replicas of the same partition on the same broker (figure 2.10). Producers talk **only to the leader**; the leader asynchronously replicates to followers, who pull unreplicated messages from the leader (replication is a pull model on the follower side, with an inherent delay — so replicas can lag the leader by varying amounts). Kafka tracks which followers are caught up as **in-sync replicas (ISR)**. Strongest durability = acknowledgment only after the message is replicated to all **in-sync** replicas (not literally all replicas — just the current ISR set). The **`min.insync.replicas`** setting defines the minimum ISR count required for a successful write; if too few replicas are in sync, the producer gets an exception on write. As long as at least one broker holding a copy survives a failure, no data is lost. Producers discover the current leader via a cached metadata request (refreshed when a broker returns a stale-leader error after a leader election). Modern Kafka also lets **consumers** read from follower replicas (not just the leader) — useful for reducing cross-datacenter read costs in a multi-DC cluster.

**2.3.2 Choosing replication factor and minimal in-sync replicas.** RF defaults to 1 if unspecified — should be overridden at the cluster level, since RF=1 provides zero fault tolerance (any broker failure holding that one copy = data loss). `min.insync.replicas` (including the leader) specifies the minimum number of replicas that must be caught up before a write succeeds; under normal conditions ISR count = RF, but a failed/overloaded broker can cause lag, and if the live ISR count drops below `min.insync.replicas`, producer writes fail with an exception. `min.insync.replicas` is set at topic creation (or defaults to the broker-level setting, itself defaulting to 1). **The book's recommended baseline for robust fault tolerance: replication factor = 3, min.insync.replicas = 2** — tolerates one broker failure while remaining fully operational.

**2.3.3 Extending topic configuration with replication information.** Deployment choice matters here too: a managed cloud Kafka service simplifies setup but reduces control; on-premises gives full control at the cost of more ops work. The ODS team chooses on-prem with a 3-broker cluster, settling on RF=3 (tolerates up to 2 broker failures) and `min.insync.replicas=2` (at least 2 replicas must ack a write). This gets added to the AsyncAPI YAML under `bindings.kafka.replicas: 3` and `topicConfiguration.min.insync.replicas: 2`. An "Architecture notes" sidebar crystallizes the team's working rules: keep same-type events in one topic (though the same event type *can* go to multiple topics if needed); partition count set per-topic (team default: 9); ordering guaranteed only within a partition, so same-order messages must share a partition; replication factor per topic (team default: 3) to prevent data loss; min ISR = 2 is "sufficient for most use cases" since the leader itself counts as in-sync.

### 2.4 Inside the topic

**2.4.1 Messages: keys, values, and headers.** A Kafka message = key + value + headers + timestamp (+ other metadata). The **value** is the payload — e.g., an account balance, a customer's new address, a log record. The **key** exists specifically to pick a partition: messages sharing a key land in the same partition, preserving their relative order (figure 2.11: `Balances` topic keyed by account ID, e.g. `ACC-1234`, `ACC-1467`). This enables safe replay of a partition's history if a consumer loses its state. Keys are **not** about message uniqueness — many messages can share a key, each still stored/processed individually. Keys also drive **log compaction** (section 2.5). Picking the wrong key risks **partition skew**: the book's example is partitioning orders by region (East/Central/West) where 80% of volume is "East" — the East partition becomes a hotspot, overloading that partition/broker while others sit idle, which increases latency for consumers of the hot partition. Keys are **optional** — omit them when order doesn't matter (e.g., log entries carrying their own timestamp, letting a downstream aggregator reconstruct order later); unkeyed messages are distributed essentially randomly across partitions.

**Headers** are key-value pairs for system/technical metadata (schema/message version, trace IDs, digital signatures) kept deliberately separate from the value body. Benefits: (1) clean separation of metadata from payload simplifies producer/consumer logic; (2) new metadata can be appended without changing the payload's shape, preserving compatibility; (3) consumers can inspect headers to decide whether/how to process a message *without deserializing the body* — cheap selective routing. Figure 2.12 shows a worked example: key `ACC-1234`, value = transaction fields (ID, date, amount, description), header = `trace-id:234324df`.

**2.4.2 First draft for documenting messages in AsyncAPI.** Kafka itself enforces no message schema — but teams still need to agree on format across producers/consumers, and AsyncAPI lets you document message structure as part of channel documentation. The ODS team: keys `CUSTOMER_PROFILES` by customer ID (for per-customer ordering) and keys `TRANSACTIONS` by transaction ID (transactions don't need order, but a unique-ish key still spreads load evenly across partitions). The updated AsyncAPI YAML defines a `profile` message with a Kafka-specific `key` binding (`type: string`, described as "identifier of the customer") — keys are modeled under the Kafka *bindings* because they're a Kafka-specific concept, not a general AsyncAPI one.

**2.4.3 Message batches and offsets.** In practice messages are sent/received as **batches**, not individually — the batch is the actual unit of client-broker transfer (configurable parameters covered in chapter 3). On arrival, a message is appended to the partition and assigned an offset (integer, starting at 0 for the first message) — figure 2.13 shows a 5-message batch landing at offsets 0–4. A message is globally and uniquely identified by the triple **⟨topic, partition, offset⟩** — no separate generated ID exists. Offsets track consumer progress and are **never recycled** even after retention-based deletion — they keep increasing monotonically, so the triple stays a valid unique identifier even for messages already deleted.

**2.4.4 Physical representation of a topic.** Messages are always persisted to disk in a configurable broker directory (e.g., `/var/lib/kafka`), with one subdirectory per partition (e.g., `accounts-0`) — figure 2.14. Inside, data is split into **segments**: `.log` files hold the actual messages, `.index` files map offsets to physical byte positions, `.timeindex` files map timestamps to offsets (plus occasional `.snapshot` files, less relevant here). Only **one segment per partition is "active"** (currently being written) at a time; when a size or age limit is hit, the active segment closes and a new one opens. Controlling properties: **`segment.bytes`** (topic-level; broker-level equivalent `log.segment.bytes`) — max size of one segment file, default **1 GiB**; **`segment.ms`** (broker-level `log.roll.ms`) — max duration before a segment is force-closed regardless of size. Index files let brokers/clients jump straight to a record by offset or to the first record at/after a timestamp, without a full scan. Messages are first written to the **OS page cache**, not immediately flushed to disk — flush frequency is configurable, trading performance against durability risk (a crash before flush could lose unflushed data, though simultaneous all-broker crashes are considered unlikely); consumers only see a message once it's replicated to all in-sync followers. The utility `kafka-dump-log.sh` (ships with Apache Kafka) lets you inspect raw log file contents in human-readable form.

**2.4.5 Data retention.** Each topic has a **retention period** — default **7 days** — after which data is deleted regardless of whether it's been consumed; Kafka guarantees data is kept for *at least* that long (deletion timing isn't exact/immediate). Retention should exceed worst-case consumer downtime (e.g., if a consumer might be down for a day, retain for notably more than a day). Retention timing depends on which timestamp mode is used: **`CreateTime`** (set by the producer when the message is created) vs. **`LogAppendTime`** (set by the broker on receipt) — `LogAppendTime` makes deletion timing more predictable/stable; the book's recommended practice is to use `LogAppendTime` for retention purposes while still carrying the original client timestamp in the payload for business use. When `CreateTime` is used, the broker can enforce acceptable timestamp bounds via **`log.message.timestamp.after.max.ms`** and **`log.message.timestamp.before.max.ms`** — messages outside the range are rejected outright (producer gets an error, nothing is appended). Retention can alternatively (or additionally) be **size-based** (e.g., keep only the latest 1 GB) — risky for critical data because an unexpected traffic spike (e.g., a successful marketing campaign) could prematurely evict data a consumer still needs; size-based retention suits scenarios where only recent data matters (page views, personalization signals) and helps predict/cap storage cost, especially in the cloud. Time- and size-based retention can be combined.

**2.4.6 Selecting the number of partitions.** No hard upper limit exists, but more partitions cost more: each partition consumes broker resources, and cluster-wide metadata management can bottleneck — historically a **ZooKeeper-based controller topped out around ~200,000 partitions cluster-wide**, which is part of why the **KRaft (Kafka Raft) controller** was introduced, supporting clusters with **millions** of partitions (metadata management is covered further in chapter 9). Changing partition count after topic creation is "highly undesirable": with key-based routing, adding partitions changes the key→partition mapping for new messages (old messages stay where they are, new ones spread across the new, larger partition set) — if strict order matters, you must stop the producer, drain all consumption, increase the count, then restart. **Decreasing** partition count isn't supported at all (data-loss/ordering risk) — the only way to shrink is delete-and-recreate the topic. More partitions also mean **longer broker-failure recovery**: every leader partition on a failed broker needs re-election, and more leader partitions means a longer re-election process (worse for an *unclean* shutdown, since the broker can't gracefully hand off leadership first). **Avoid prime numbers as a partition count** — they distribute unevenly across a broker count that doesn't divide them cleanly. For a throughput-driven sizing approach, the book gives: **n = max(t/p, t/c)**, where *t* = target throughput, *p* = throughput per partition per producer, *c* = throughput per partition per consumer (approximate — real throughput depends on configuration, so benchmark). Absent firm throughput numbers, the book suggests **9, 12, or 15** as reasonable starting partition counts.

**2.4.7 Configuring topic metadata.** For the ODS project, the architects deliberately tune only the "big three" — partition count, replication factor, min ISR — leaving finer-grained properties at their defaults early on. Retention needs more care: it must satisfy consumer SLAs, and the right value can legitimately differ across environments (e.g., a long 7-day retention is fine in dev, but may be unnecessary/costly in production given strict availability SLAs on the consumer side). The team settles on a **5-day, time-based retention** (`retention.ms: 432000000`), flagged as likely needing adjustment once in production. This is added to the AsyncAPI config under `topicConfiguration`. A closing "Architecture notes" sidebar reiterates: Kafka brokers never interpret key/value/headers (all serialization/deserialization happens client-side — "never assume any logic is performed on the server side"); keys drive partitioning and ordering; batching on the client side improves throughput by reducing per-message transfer overhead; retention defaults to time-based, and the team keeps mostly-default retention values, adjusting only as needed.

### 2.5 Compacted topics
Regular ("streaming") topics delete data after a time/size-based retention period expires. **Compacted topics** instead retain **at least the most recent message for each unique key**, turning Kafka into something closer to a key-value store for externalized/changelog-style state (e.g., configuration data, current profile data).

**2.5.1 The idea of compaction.** Worked example: `AccountService` emits the new balance whenever it changes; `DashboardService` only cares about each account's *latest* balance, reading the whole topic on startup into memory (figure 2.15 — older messages for `ACC-1234` can be skipped once a newer one for the same key exists). Enabled by setting **`cleanup.policy: compact`** on the topic — compaction is topic-level configuration only, requiring zero producer/consumer code changes. Even compacted, **Kafka never provides random/key-based lookup** — it's still a sequential commit log; to get "the latest value per key," a consumer must sequentially scan the whole log up to the newest entries (e.g., `DashboardService` reads from the beginning on startup). Compacted-topic constraints: **keys are mandatory** (never null); partitioning strategy is fixed to "by key" (a compacted topic cannot use any other partitioning strategy, since compaction correctness depends on same-key messages consistently landing in the same partition); and a **null value acts as a tombstone** — marking that key's record for deletion (e.g., `AccountService` sends `<account-id, null>` when an account is closed).

**2.5.2 How compaction works.** Since messages are immutable and Kafka can't delete at an arbitrary offset, compaction is done by background **cleaner threads** that rewrite closed segments, producing new segments containing only the latest value per key (figure 2.16 shows a before/after: of the original offsets 0–8 for keys like `ACC-1234`, `ACC-9012`, `ACC-8345`, `ACC-1447` (tombstoned via `null`), `ACC-7654`, after compaction only offsets 3, 5, 6, 7 survive — one per surviving key, each keeping its **original offset**). Key properties of the process: messages are **never reordered**, only removed; surviving messages **keep their original offsets**. Because a disconnected consumer might miss a tombstone, **`log.cleaner.delete.retention.ms`** (default **1 day**) keeps tombstones around uncompacted for that long, ensuring a reconnecting consumer still sees the deletion signal rather than silently losing track of a deleted key.

**2.5.3 When compaction happens.** Compaction cannot be triggered manually — it happens automatically when: **`log.cleaner.enable`** is `true` (the default); and the topic's "dirty ratio" (per **`log.cleaner.min.cleanable.ratio`**, default **0.5**) — dirty/uncompacted data vs. total log size for a partition — crosses the threshold. Two further timing knobs: **`log.cleaner.min.compaction.lag.ms`** (minimum time a message must sit uncompacted before it's eligible) and **`log.cleaner.max.compaction.lag.ms`** (maximum time before a message *must* become eligible, overriding the dirty-ratio check). A log becomes eligible for compaction when **either**: dirty ratio exceeds the threshold *and* has exceeded `min.compaction.lag.ms`, **or** uncompacted records have existed longer than `max.compaction.lag.ms`. Compaction only ever touches **closed segments** — the active segment is left alone, limiting performance impact.

**2.5.4 Making decisions about the compaction policy.** The ODS team initially leans toward a plain delete policy for both topics (fits `Transactions`, which is naturally immutable/append-style data). `Profiles` is a better fit for compaction, since it behaves like a key-value store of current customer state — the team plans to validate this experimentally (multiple updates to the same key, tombstones for deletion, and monitoring latency/server performance/disk usage under that workload) before committing. The resulting AsyncAPI config adds `cleanup.policy: ["compact"]` alongside the existing `retention.ms` and `min.insync.replicas`. A closing "Architecture notes" sidebar: compacted topics suit "only the latest value per key matters" use cases; access stays sequential (no random access, ever); compaction timing is never manual, driven by broker config and data volume; typical real-world uses are latest-state user profiles, current product-price caches, and evolving configuration data.

### 2.6 Online resources
The chapter closes with five curated external links (reproduced under "Sources" below): Confluent's design doc on replication/committed messages; Confluent's blog on choosing topic/partition counts; New Relic's partitioning strategy article; a blog post on understanding Kafka compaction; and a Strimzi deep-dive on segment/retention internals, plus Confluent's topic-configuration reference.

## Core concepts (quick-scan version)

| Concept | What it means | Key config / numbers |
|---|---|---|
| Topic | Named, logical destination for messages of one type | Case-sensitive unique name + internal ID |
| Partition | Ordered, append-only, immutable commit log; the unit of parallelism | Index starts at 0; count set at topic creation |
| Offset | Message's position within a partition | Integer from 0, monotonic, never recycled |
| Message identity | `⟨topic, partition, offset⟩` tuple | No separate generated ID |
| Key | Picks the partition; same key → same partition → preserved order | Optional; mandatory for compacted topics |
| Value | The actual payload/event data | Opaque to the broker |
| Headers | System metadata separate from payload (version, trace ID, signature) | Enables routing without deserializing body |
| Consumer group | Set of consumer instances sharing partition assignment | Max useful parallelism = partition count |
| Replication factor | Number of copies of each partition, on different brokers | Default **1** (OSS); recommended **3** |
| Leader / follower | One leader services all reads/writes for a partition; followers pull-replicate async | Leader election on broker failure |
| In-sync replica (ISR) | A replica caught up with the leader | `min.insync.replicas` default **1**; recommended **2** |
| Segment | On-disk file holding part of a partition's log | `segment.bytes` default **1 GiB**; `segment.ms` |
| Retention | How long messages are kept before deletion | Default **7 days**; `CreateTime` vs `LogAppendTime`; size-based option |
| Partition-count formula | Throughput-driven sizing | `n = max(t/p, t/c)` |
| Starting partition counts | Reasonable defaults absent benchmarks | **9, 12, or 15** |
| Compaction | Keep only latest value per key | `cleanup.policy: compact` |
| Tombstone | Null value marking a key for deletion | `log.cleaner.delete.retention.ms` default **1 day** |
| Dirty ratio | Trigger for compaction eligibility | `log.cleaner.min.cleanable.ratio` default **0.5** |
| Controller | Cluster metadata manager | ZooKeeper (~200k partition ceiling) → KRaft (millions) |

## Explain it simply (the Feynman test)
**Partitioning** is like splitting one very long to-do list into several shorter lists so several people can each work through their own list at the same time — faster overall, but if two tasks on *different* lists depend on each other happening in order, you're out of luck unless you make sure related tasks always go on the *same* list. That's what a Kafka "key" does: it's the rule for which list (partition) a task (message) goes on.

**Replication leader/follower** is like one person keeping the official master copy of a notebook (the leader) while a couple of friends keep their own copies that they update by peeking over the leader's shoulder a moment later (the followers). If the person with the master copy gets hit by a bus, one of the friends with an up-to-date copy takes over as the new "official" keeper — but only a friend who was *actually caught up* (an in-sync replica) is trustworthy enough to take over.

**Compaction** is like a messy diary where you've written your bank balance every single day for a year, but you really only care what your balance is *today*. Compaction is someone going through the diary and tearing out every old page except the most recent entry for each day's balance — the diary gets thinner, but you never lose "what's true right now."

## First-principles breakdown
The chapter's central architectural claim is: *splitting a topic into partitions and replicating each partition gives you both throughput and fault tolerance, without the two goals conflicting.* Stripped of Kafka's own vocabulary, this depends on a few more basic truths. First, a single append-only sequential file on one disk is extremely fast to write and read (sequential I/O vastly outperforms random I/O on both spinning and solid-state media) — so a partition's value as a "commit log" is really exploiting a disk-physics fact, not a Kafka-specific trick. Second, independent, keyless parallel work streams on different machines genuinely can run concurrently without coordination overhead — but *only* for work that doesn't depend on cross-stream ordering; the moment two pieces of data must be seen in a fixed relative order, you must force them onto the same stream (partition), which is exactly why key selection is an ordering decision disguised as a load-balancing decision. Third, fault tolerance through replication assumes failures are largely independent across machines — multiple brokers rarely die at exactly the same instant — which is why "N copies on N different brokers" meaningfully reduces data-loss probability, but only if the replicas are genuinely on different failure domains (different disks, racks, power); the book's "different broker" rule is a proxy for this, not a guarantee, if all brokers sit in a single rack with shared power.

What's empirically solid here (hardware/queueing-theory grounded): sequential disk I/O being fast, and N-way replication reducing joint failure probability. What's more a design heuristic than a law: the specific numbers (RF=3/min-ISR=2, "9, 12, or 15" partitions, 1-day tombstone retention) — these are *good defaults observed to work across many real deployments*, not derivations from first principles, and the book is honest about this (e.g., explicitly flags the partition-count formula as approximate). The hidden boundary condition: partitioning and replication both have a cost that *grows with count* (more partitions = more file handles, more metadata, longer leader-election storms; more replicas = more network/disk write amplification), so the "more parallelism/more copies is always better" framing silently assumes you're nowhere near that boundary — which is exactly where the ZooKeeper 200k-partition ceiling and "avoid prime-number partition counts" advice come from: real, measurable costs that the simple "partitions=parallelism, replicas=safety" mental model doesn't surface on its own.

## Visual representation

![Figure 2.1 — Kafka cluster overview: brokers, topics, partitions, producers, consumers, message structure](Images/Ch2-Figure-2.1-cluster-overview.png)
*Figure 2.1 (book original) — a 3-broker cluster, two producer services sending into topics, a consumer reading from Kafka, and the anatomy of a message (key/value/headers/timestamp).*

```mermaid
flowchart LR
    subgraph Cluster["Kafka cluster (3 brokers)"]
        subgraph T1["Topic: Transactions"]
            P0["Partition 0"]
            P1["Partition 1"]
            P2["Partition 2"]
        end
    end
    TS["TransactionService (producer)"] -- "P" --> T1
    PS["ProfileService (producer)"] -- "P" --> T2["Topic: Profiles"]
    T1 -- "C" --> C360["Customer360Service (consumer)"]
    T2 -- "C" --> C360
```

![Figure 2.9 / 2.10 (book original) — replication factor distribution and leader/follower roles per partition](Images/Ch2-Figure-2.9-2.10-replication-leader-follower.png)
*Figure 2.9 (replication factor per topic, surviving a broker failure) and Figure 2.10 (leader/follower assignment per partition), from the source.*

```mermaid
flowchart TD
    Producer -->|writes| Leader["Partition 0 — Leader (Broker 1)"]
    Leader -->|async pull-replicate| F1["Partition 0 — Follower (Broker 2)"]
    Leader -->|async pull-replicate| F2["Partition 0 — Follower (Broker 3)"]
    F1 -.->|ISR, caught up| ISR["In-Sync Replica set"]
    Leader -.->|always in ISR| ISR
    F2 -.->|lagging = dropped from ISR| ISR
    Consumer -->|reads, default: leader only| Leader
```

![Figure 2.16 (book original) — compaction before/after, same keys, tombstone removed](Images/Ch2-Figure-2.16-compaction-before-after.png)
*Figure 2.16 — before compaction (9 messages, offsets 0–8, including a null tombstone for `ACC-1447`) and after compaction (only the latest surviving value per key, original offsets preserved).*

```mermaid
flowchart LR
    subgraph Before["Before compaction (offsets 0-8)"]
        direction LR
        B0["0: ACC-1234=2400"] --> B1["1: ACC-9012=1132"] --> B2["2: ACC-1234=2348"] --> B3["3: ACC-8345=11234"] --> B4["4: ACC-1447=2200"] --> B5["5: ACC-7654=2566"] --> B6["6: ACC-9012=1130"] --> B7["7: ACC-1234=2312"] --> B8["8: ACC-1447=null (tombstone)"]
    end
    subgraph After["After compaction (same offsets kept)"]
        direction LR
        A3["3: ACC-8345=11234"] --> A5["5: ACC-7654=2566"] --> A6["6: ACC-9012=1130"] --> A7["7: ACC-1234=2312"]
    end
    Before -.->|cleaner thread rewrites segment| After
```

Additional original figures extracted for reference (see `Images/` folder): Figure 2.2 (ODS draft architecture), 2.3 (topics/producers/consumer), 2.4 (topic/partition/offset structure), 2.5–2.6 (consumer-group parallelism), 2.7–2.8 (ordering by key), 2.11 (key selection for Balances), 2.12 (message key/value/headers example), 2.13 (batch assembly and offset assignment), 2.15 (compacted-topic dashboard scenario). Figure 2.14 (the `/var/lib/kafka` directory/segment-file layout) is reproduced only as the Mermaid tree below — the source page renders it as plain monospace text with no extractable vector graphic.

```mermaid
flowchart TD
    Root["/var/lib/kafka"] --> P0["accounts-0/ (partition 0 subdirectory)"]
    P0 --> S1["00000000000000000000.log (segment, closed)"]
    P0 --> I1["00000000000000000000.index (offset→position)"]
    P0 --> TI1["00000000000000000000.timeindex (timestamp→offset)"]
    P0 --> S2["00000000000000000239.log (active segment)"]
    P0 --> I2["00000000000000000239.index"]
    P0 --> TI2["00000000000000000239.timeindex"]
    P0 --> SN["00000000000000000239.snapshot"]
```

## Worked example — built directly in your vault
The chapter's running artifact is an **AsyncAPI YAML spec** documenting the Customer 360 ODS project's topics, evolving across the chapter (bare channels → + replication → + message key schema → + retention → + compaction policy). Reproduced as a single, final, annotated file combining every increment from the chapter: `Examples/Ch2-asyncapi-customer360.yaml`. This is directly runnable/validatable with any AsyncAPI 3.0-compatible tool (e.g., `@asyncapi/cli validate`) and is a faithful reproduction of the book's own worked example, not an invented one.

## Real-world implementation guide
1. **Name topics around event types, not services** — one topic per distinct type of business event (the book's own rule: keep same-type events in one topic, but allow the same type to also be duplicated into another topic if a second consumer genuinely needs a different view).
2. **Pick the partitioning key *before* the partition count.** Ask: "which messages must stay in relative order?" The answer is your key. Only after the key is settled does the partition-count question become safe to answer, because the count interacts with the key via hashing.
3. **Size partitions with the formula as a floor, not gospel**: estimate `n = max(t/p, t/c)` from a load test, then round up to a non-prime number near that estimate (the book suggests 9/12/15 as sane starting points absent hard numbers).
4. **Set replication factor and min ISR together, never separately**: the book's baseline (RF=3, min.insync.replicas=2) is a reasonable organization-wide default for anything beyond a throwaway dev topic — treat RF=1 as a red flag anywhere outside local dev.
5. **Decide retention by consumer SLA, not by default.** Set retention ≥ worst-case consumer downtime + margin; prefer `LogAppendTime` for predictable deletion while still carrying the original client timestamp in the payload for business logic.
6. **Only compact topics that are genuinely "latest value per key" state** (profiles, prices, config) — never a naturally immutable event stream (transactions, orders) where history itself is the point.
7. **Treat partition-count changes as a migration, not a config tweak** — if you must grow a key-ordered topic's partition count, plan a stop-producer / drain-consumers / resize / restart sequence; never attempt to shrink it (delete+recreate only).

Checklist for standing up a new topic this week:
- [ ] Chosen partition key based on required ordering scope
- [ ] Partition count sized from throughput estimate (or 9/12/15 default), avoiding primes
- [ ] Replication factor and `min.insync.replicas` set explicitly (not left at OSS defaults of 1/1)
- [ ] Retention policy (time and/or size) matched to real consumer SLA
- [ ] Decided compacted vs. streaming topic, deliberately
- [ ] Topic documented in AsyncAPI (or equivalent) and checked into version control

## What the source doesn't tell you — community perspective
A live web search was not available in this session (the connector was disconnected), so this section relies on the book's own cited, real external resources from section 2.6 rather than invented or unverifiable claims:
- Confluent's own guidance ("How to Choose the Number of Topics/Partitions in a Kafka Cluster?") goes further than this chapter by quantifying per-broker practical ceilings (historically recommending roughly a few thousand partitions per broker and 20,000 per cluster as a conservative OSS/ZooKeeper-era rule of thumb) — a more concrete number than this chapter's "no strict limit, but be careful" framing.
- New Relic's partitioning best-practices article highlights a failure mode this chapter only gestures at: *uneven consumer lag* across partitions even when partition *count* looks fine, caused by skewed keys — reinforcing this chapter's East/Central/West hotspot example but from an operations/monitoring angle (watch per-partition consumer lag, not just aggregate lag).
- The Strimzi deep-dive on segment/retention internals goes one level deeper than this chapter's `segment.bytes`/`segment.ms` summary, covering how segment rolling interacts with the index files and disk I/O patterns during compaction — useful follow-up reading if tuning for very high-throughput topics.
- The naleid.com compaction explainer covers the same mechanics as section 2.5 but with a live walkthrough — useful as a second explanation if the "dirty ratio" / lag-ms properties in 2.5.3 don't click on first read.

(Flag to the user: if you want current 2026-dated community pitfalls — e.g., KRaft-era partition ceilings, which have moved well past the historical ZooKeeper numbers cited above — ask again once web search is reconnected, and this section can be updated.)

## Deeper commentary — how this applies to your setup specifically
Open question for you: what does *your* current or planned Kafka usage look like — are you closer to the ODS project's pattern (a handful of well-defined business-event topics feeding an aggregation service) or closer to a high-volume logging/telemetry use case (many producers, loose ordering requirements)? That distinction changes nearly every number in this chapter (partition count, key choice, retention, compacted vs. streaming) — worth pinning down before the Chapter 3 client-application patterns build on top of this chapter's topic design.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Audit any existing/planned topics against the "big three": partition count, replication factor, min ISR — are any still at OSS defaults (1/1/1) outside of local dev?
- [ ] For each topic, write down explicitly what the partitioning key is and *why* (which ordering guarantee it protects).
- [ ] For each topic, decide explicitly: streaming (time/size retention) or compacted (`cleanup.policy: compact`) — don't leave it implicit.
- [ ] Set up (or confirm) an AsyncAPI document (or equivalent) in version control recording topic name, partitions, replication factor, min ISR, retention/compaction policy, and key schema.
- [ ] If any topic uses a geographic/categorical key (region, customer tier, etc.), check for partition skew the way the book's East/Central/West example describes.

## Questions / things to decide for your own vault
- Do you want a running "topic registry" note/table in this vault (topic name → key → partitions → RF → min ISR → retention/compaction) that gets updated as you design real topics, separate from this book-notes chapter?
- Should the AsyncAPI worked example in `Examples/` become a living template you copy for new topics, or stay purely illustrative of the book's example?

## Practice
- Exercises: [[Chapter 2 - Exercises]] · Answers: [[Chapter 2 - Exercises - Answers]]
- Quiz: [[Chapter 2 - Quiz]] · Answers: [[Chapter 2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 2 - First-Principles Assignments]] · Answers: [[Chapter 2 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
Omitted — no live web/video search was available this session to verify a real, relevant link, and the skill's rule is to never fabricate a video URL. Revisit once search access is restored.

## Sources (external, beyond the original material)
- [Kafka Replication and Committed Messages (Confluent design docs)](https://docs.confluent.io/kafka/design/replication.html) — cited by the book (section 2.6); explains leader-follower synchronization and durability guarantees in depth.
- [How to Choose the Number of Topics/Partitions in a Kafka Cluster? (Confluent blog)](https://www.confluent.io/blog/how-choose-number-topics-partitions-kafka-cluster/) — cited by the book; guidance and trade-offs for topic/partition sizing.
- [Kafka topic partitioning: Strategies and best practices (New Relic)](https://newrelic.com/blog/best-practices/effective-strategies-kafka-topic-partitioning) — cited by the book; partitioning strategies for parallelism and even distribution.
- [Understanding Kafka Compaction (naleid.com)](https://www.naleid.com/2023/07/30/understanding-kafka-compaction.html) — cited by the book; approachable walkthrough of log compaction timing/mechanics.
- [Deep dive into Apache Kafka storage internals: segments, rolling and retention (Strimzi)](https://strimzi.io/blog/2021/12/17/kafka-segment-retention/) — cited by the book; on-disk storage structure, segment rolling, retention internals.
- [Kafka Topic Configuration Reference for Confluent Platform](https://docs.confluent.io/platform/current/installation/configuration/topic-configs.html) — cited by the book; official reference for topic-level configuration properties.

## Footnotes
No numbered endnotes were found attached to this chapter in the extracted text (the book uses inline "Online resources" links at the end of the chapter — see Sources above — rather than footnote markers within the body text).

## Claude's pick — what I'd flag as most important
- **Partition key choice is really an ordering decision wearing a load-balancing costume.** Everything downstream (consumer-group assignment, replay safety, skew risk) flows from this one choice, and it's the one thing you genuinely cannot change later without a disruptive migration.
- **`min.insync.replicas` is the setting that actually delivers Kafka's durability promise** — replication factor alone just creates copies; min ISR is what turns "copies exist" into "writes are acknowledged only once they're safely redundant." The book's RF=3/min-ISR=2 pairing is worth treating as closer to a default than a suggestion.
- **Compaction is not a replacement for a database and the book is careful to say so twice** — it's still a sequential log, full-scan-to-latest-state, no random access. Reach for it only when "latest value per key" is truly the complete access pattern you need.

## Related
- Previous: [[Chapter 1 - Getting to know Kafka as an architect]]
- Next: [[Chapter 3 - Kafka clients and message production]]
- MOC: [[Kafka for Architects - MOC]]
