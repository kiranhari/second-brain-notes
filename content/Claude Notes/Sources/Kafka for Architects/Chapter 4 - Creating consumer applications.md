---
title: "Chapter 4 — Creating consumer applications"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 4
tags: [book-notes, kafka, consumers]
status: done
---

# Chapter 4 — Creating consumer applications

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 4: "Creating consumer applications." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A Kafka consumer is a pull-based loop wrapped in a consumer group: the group coordinator and group leader divide partitions one-to-one across member instances, a rebalance re-divides them whenever membership changes, and almost every "consumer problem" in practice — duplicates, lost messages, lag, rebalance storms — traces back to how you tuned offset commits, batch size, and timeouts around that one hard rule.

## Why this matters
Chapter 3 covered the producer half of the pipeline: how a client serializes, batches, and sends records, and how the Customer 360 ODS project configured its producers for the `CUSTOMER_PROFILES` and `TRANSACTIONS` topics. This chapter is the mirror image on the read side — and it is considerably more involved, because reading introduces a problem producing never had: coordinating *multiple* consumer instances so each partition is read by exactly one of them, and recovering cleanly when that coordination breaks (a consumer crashes, a new instance joins, a poll takes too long).

## Direct quotes from the source
> [!quote] On what "pull-based" really means
> "Kafka operates on a pull basis, meaning that the server doesn't autonomously send messages to the client. Instead, the client actively queries the server in a loop to check for the availability of new messages."

> [!quote] On what committing an offset actually asserts
> "A commit just records your place in the stream (where to start next time); it does not acknowledge each message individually."

> [!quote] On why client-side rebalancing has problems
> "Troubleshooting and bug fixes—When a misbehavior occurs, client-side logs must be examined to diagnose the issue... Inconsistent views of metadata—Clients are responsible for monitoring metadata changes and triggering rebalances. However, this can lead to inconsistencies, as different clients might have different views of the metadata."

> [!quote] On the two-sided risk of coordinating Kafka with an external system
> "Committing offsets before the database update means potential data loss if the database operation fails, as Kafka would consider those messages processed. Conversely, updating the database first but failing to commit the offsets afterward could result in message duplication."

> [!quote] On the default, and recommended, place to compress
> "Let's start with the scenario where compression is applied at the producer level but not at the broker level, which is generally the recommended approach."

Note: the extracted PDF text for this chapter contained only normal prose, dialogue ("Field notes"), code listings, and figure captions — no embedded text resembling an instruction directed at an AI assistant was found.

## The chapter in full (so you never need to go back to the source)

### 4.1 Organizing consumer applications
Kafka consumers *pull* — the broker never pushes data on its own; the client loops, asking for new messages. The simplified consumer cycle is: (1) subscribe to one or more topics, (2) poll and receive a batch when enough data is available or a timeout expires, (3) deserialize the batch, (4) process each message per application logic, (5) commit the offset marking the message as read (not necessarily as *fully processed*). Figure 4.1 depicts this loop end to end.

The key differentiator that makes parallel reading possible is the **consumer group**: a named set of collaborating consumer instances (identified by `group.id`) that collectively receive every message in a topic, with each partition assigned to exactly one instance within the group at any time. A service can run multiple consumer groups, and a group can span multiple service instances — thinking "one service = one consumer group" is a useful mental model but not a hard rule. Different consumer groups reading the same topic are fully independent of each other (classic pub/sub): e.g., `Customer360Service` (`group.id=cust360`) and `ReportingService` (`group.id=report`) can both read the Profiles topic without interfering. A consumer can also subscribe to multiple topics (explicitly or via regex), in which case it is assigned partitions across all of them.

### 4.2 Receiving a message
The detailed workflow: (1) consumer requests partition assignment from the cluster, (2) it loops polling the broker — the broker batches and returns messages when available, or waits up to a timeout, (3) the consumer deserializes bytes into objects, (4) it processes each record, (5) it commits its position (the offset of the *next* record to read), stored by default in the internal `__consumer_offsets` topic.

**4.2.1 Reading data in parallel.** The book narrows "consumer" to mean a consumer *component* (think: thread) inside a consumer application, as distinct from the whole application. The consumer group collectively owns all messages in the topic; each message is processed by exactly one group member. `Customer360Service` is the running example: it defines a consumer group for address-change notifications, and the number of partitions caps how many instances can usefully run in parallel — more consumers than partitions leaves some idle; fewer consumers than partitions means some instances own more than one partition.

**4.2.2 Setting initial consumer configuration for the Customer 360 project.** Mirroring the producer, consumers need `bootstrap.servers` (e.g., `kafka1.ex.com:9092,kafka2.ex.com:9092,kafka3.ex.com:9092`), and because the team's producers send JSON, the consumer sets `key.deserializer` and `value.deserializer` to `StringDeserializer`. `group.id=cust360` is set once for the whole `Customer360Service`. Two independent sets of consumers exist inside that one service — one reading `CUSTOMER_PROFILES`, one reading `TRANSACTIONS` — both under the same `group.id`, each with its own `client.id.prefix` (`cust360-profile` and `cust360-trans` respectively) purely for monitoring/debugging. The team documents this in AsyncAPI (Listing 4.1): an `onUpdateCustomerProfile` operation (`action: receive`) and `onNewTransaction` operation, each referencing a channel and carrying `groupId`/`clientId` as Kafka bindings.

**4.2.3 Group leader and group coordinator.** Two distinct broker-side/client-side roles. The **group coordinator** is one broker in the cluster, dynamically assigned per consumer group, responsible for orchestrating membership and partition assignment for that group; if it goes down, a new one is elected. The **group leader** is one of the *consumers* in the group (not a broker), responsible for computing the actual partition assignment on the client side. Startup sequence: (1) each consumer asks any broker "who is my coordinator?" (`FindCoordinator`, Figure 4.7); (2) each consumer sends a `JoinGroupRequest` to that coordinator; the coordinator picks one of them as leader and gives *only the leader* the full member list and subscriptions (Figure 4.8); (3) the leader computes the assignment using the configured `partition.assignment.strategy` (or a custom `PartitionAssignor`) and returns it to the coordinator; (4) consumers send `SyncGroupRequest` and get back their individual assignment (Figure 4.9). After that, consumers never talk to each other directly — only to the coordinator for control, and directly to partition leaders for data. The group leader also periodically health-checks the group.

**4.2.4 Committing the offsets.** Offsets track "what's been read" per consumer group, stored in `__consumer_offsets`. Commits can be automatic (background thread, periodic, controlled by `enable.auto.commit`) or explicit in code. If a message isn't committed due to an error, it is simply re-read on the next poll. If a group has no committed offset yet (first-time read, or expired offsets), behavior is governed by `auto.offset.reset` — default `latest`, with `earliest` (read from the start) and "throw an exception" also available.

**4.2.5 Specifying the strategy for committing offsets for an ODS.** The ODS team leaves `partition.assignment.strategy` at its default but deliberately sets `enable.auto.commit=false` (manual commits in code) because losing business-critical dashboard data is unacceptable, and sets `auto.offset.reset=earliest` so a consumer with no committed offset replays the whole topic rather than silently skipping history. The trade-off: this can reread already-processed events if offsets are missing or cleared, so **consumers must be idempotent**.

**4.2.6 Creating batches.** Batch size is primarily consumer-controlled via five properties that interact and must be set coherently: `fetch.min.bytes` (minimum data the broker should accumulate before replying; default `1` favors low latency over throughput), `fetch.max.wait.ms` (how long the broker waits for that minimum before replying anyway), `fetch.max.bytes` (cap on bytes per fetch response — though at least one message is always returned even if it exceeds this), `max.poll.records` (cap on *message count* per poll, useful when message size is fairly uniform), and `max.partition.fetch.bytes` (cap on bytes returned per partition per fetch — again, at least the first record batch in a partition is always returned even if oversized). The broker effectively waits per `fetch.max.wait.ms` to gather at least `fetch.min.bytes`, but never exceeds `fetch.max.bytes` or `max.poll.records`, whichever limit hits first.

**4.2.7 Timeouts and partition rebalance.** A **rebalance** re-divides partitions among healthy consumers whenever group membership changes: a consumer joins, a consumer leaves gracefully (shutdown notifies the coordinator), or a consumer fails/stalls (self-detected leave, or coordinator-detected removal). Figures 4.10–4.11 show partitions redistributed after an instance fails. Two rebalance *families*: **eager** ("stop-the-world") — all consumers pause, all partitions are revoked and reassigned from scratch, processing resumes only after; this is what the **default** `RangeAssignor` does. **Cooperative** rebalances are incremental — only partitions that actually need a new owner move; everything else keeps processing uninterrupted. Failure detection relies on three timeout properties: `heartbeat.interval.ms` (how often a consumer pings the coordinator), `session.timeout.ms` (max time without a heartbeat before the coordinator calls a consumer dead and rebalances — conventionally set ~3x `heartbeat.interval.ms` so one or two missed heartbeats don't trigger a false rebalance), and `max.poll.interval.ms` (max time allowed between polls, default **5 minutes** — exceeding it makes the consumer itself leave the group and trigger a rebalance, since it's assumed stuck processing).

**4.2.8 Static group membership.** Setting `group.instance.id` to a stable unique value turns a consumer into a "static member." If it leaves and rejoins within `session.timeout.ms` (e.g., a routine restart), the coordinator recognizes the same `group.instance.id` and hands back its *previous* partition assignment — no rebalance at all. This avoids rebalance churn purely from short, expected restarts.

**4.2.9 Partition assignment strategies.** Set via `partition.assignment.strategy`, with a `ConsumerPartitionAssignor` interface available for custom logic. Built-in strategies:
- **RangeAssignor** (default) — orders consumers by member ID, assigns contiguous partition ranges starting from the first consumer; across multiple topics with the same partition count, same-index partitions land on the same consumer — useful for correlating data across topics keyed the same way (e.g., Invoices and Profiles both keyed by customer ID). Figure 4.12.
- **RoundRobinAssignor** — distributes partitions evenly across all consumers regardless of topic, ignoring keys; even load, but a rebalance can move many assignments at once since it reassigns everything from scratch. Figure 4.13.
- **StickyAssignor** — same even-distribution target as round-robin when all consumers are healthy, but on rebalance it *preserves* as many existing assignments as possible instead of starting over — only the partitions actually orphaned by a failure move. Figure 4.14 contrasts this against RoundRobinAssignor's full reshuffle.
- **CooperativeStickyAssignor** — StickyAssignor's logical extension: instead of one atomic revoke-and-reassign round, it performs the handoff incrementally, so partitions that aren't moving are never paused at all.

Choice heuristic given in the chapter: RangeAssignor when you need cross-topic correlation by partition index; RoundRobinAssignor for unrelated topics where even spread matters more than locality; (Cooperative)StickyAssignor when minimizing rebalance churn/downtime is the priority.

**4.2.10 The next-gen consumer rebalance protocol (KIP-848, preview at time of writing).** Client-side assignment (everything in 4.2.9) has three real drawbacks: troubleshooting requires digging through distributed client logs; clients can hold **inconsistent views of metadata**, causing coordination bugs; and even cooperative rebalances block some operations (e.g., committing offsets) mid-rebalance. The fix: move assignment computation to the broker via **server-side assignors**. The new protocol merges assignment and heartbeating into one `ConsumerHeartBeat` API call, which a consumer sends carrying: member info (group ID, member ID, rack ID), subscription info, currently-owned partitions, a rebalance timeout, and its preferred server-side assignor. The coordinator replies with a target assignment and a heartbeat interval — most fields are only populated when something changed, so a stable group's "heartbeat" is effectively a no-op request/response (Figure 4.15 walks a new member joining step by step). A new timeout governs revocation: if a consumer doesn't give up a partition within `max.poll.interval.ms`, it's forcibly removed. Server-side assignor strategies: **Uniform** (even spread) and **Range** (co-partition by index, like the old RangeAssignor). Broker-side properties introduced: `group.consumer.assignors`, `group.consumer.max.session.timeout.ms`, `group.consumer.heartbeat.interval.ms`, `group.consumer.max.heartbeat.interval.ms`. There is **no group leader concept** in this protocol — assignment is purely broker-computed. It only works on **KRaft** clusters, not ZooKeeper-based ones.

**4.2.11 Subscriptions and assignment.** The normal mode is *subscription*: the consumer asks for new data continuing from its last committed offset. Kafka also supports *explicit assignment*, positioning a consumer at a precise point programmatically (never via configuration) in two ways: an exact offset per partition (Figure 4.16), or the earliest offset after a given timestamp. Explicit assignment is used when, e.g., a service needs to rebuild a local store from the entire topic, or manages offsets externally (its own database) rather than in Kafka — and in this mode `group.id` isn't used, since the application itself drives positioning.

**4.2.12 Reading data from compacted topics.** Client-side API usage is identical to reading a normal topic — no code changes. The caveat is semantic: compaction only guarantees *at least* the latest message per key is retained; if the log cleaner hasn't finished compacting yet, a consumer may see more than one message for the same key (older versions still present), so you don't get a clean single-message-per-key stream automatically. Because compaction hinges entirely on keys, producers must design keys carefully for this to work as intended.

**4.2.13 Consumer considerations for the ODS project.** Final Customer 360 consumer setup (Figure 4.17): string key/value deserializers to match the producers; one `group.id` coordinating two consumer sets (`CUSTOMER_PROFILES` via `client.id=cust360-profile`, `TRANSACTIONS` via `client.id=cust360-trans`); `enable.autocommit=false`; `auto.offset.reset=earliest`. This setup creates a concrete concurrency hazard: independent consumers from the two topics both update the *same* aggregated customer record. A naive read-modify-write (Figure 4.18) lets Consumer Y's write silently clobber Consumer X's: both read the same old aggregate, both update it, the second write wins and the first is lost. The team's fix is **optimistic locking** (Figure 4.19): each aggregate carries a version number; an update is only applied (and the version incremented) if the version read still matches the version in the database at write time, inside one DB transaction; a mismatch fails the write and the consumer retries. The chapter also flags a structural alternative — funnel all updates through a single streaming-framework application instead of independent consumers — noting the trade-off (a central bottleneck, more scaling/maintenance complexity), deferred to chapter 8.

### 4.3 Common consumer problems
**4.3.1 Consumer scalability challenges.** Parallelism is capped by partition count — one partition, one consumer, period — so picking partition count matters more than it first appears (revisited in chapter 10). **Consumer lag** (how many produced-but-unprocessed messages exist per partition per group) is the key health metric: read via the Kafka JMX metric, or approximated as `latest produced offset − latest committed offset` per partition (approximate because compaction and other factors can make offsets non-contiguous). Figure 4.20 works a concrete example: for `group.id=cust360`, partition 0 lag = 27−23 = 4, partition 1 lag = 26−21 = 5; for `group.id=report`, lag is 2 and 0 respectively. A further scaling pattern: dispatch records to a bounded worker pool sharded by key (same key → same worker), preserving per-key ordering while parallelizing across keys — but because workers finish out of order, offset commits can only advance to the highest *contiguous* fully-completed offset (the "watermark"), not simply the highest offset seen.

**4.3.2 Optimizing batch size configuration.** `max.poll.records` caps message count, but because message size varies, count doesn't reliably predict actual batch *size* in bytes — so memory sizing from count alone is risky. Larger batches raise throughput but also raise latency (accumulation delay); the ideal size drifts as workload changes, so it needs ongoing monitoring (detailed in chapter 11), not a one-time tuning pass.

**4.3.3 Timeout management strategies.** When message processing involves slow external calls, `max.poll.interval.ms` and `max.poll.records` need joint tuning so normal processing never accidentally trips a rebalance. `heartbeat.interval.ms` / `session.timeout.ms` balance fast failure detection against false-positive rebalances; misconfiguring any of these causes avoidable rebalances, processing stalls, and extra cluster load.

**4.3.4 Error-proof deserialization processes.** Brokers never deserialize or validate message content — a consumer must simply trust the producer sent the agreed format. An unhandled malformed message can crash the whole consumer and halt processing; client frameworks provide customizable deserialization error handlers for this. The schema registry (chapter 6) addresses the root cause by centrally enforcing a shared, compatibility-checked schema contract between producers and consumers.

**4.3.5 Offset initialization strategies for new consumers.** A brand-new consumer group must decide: replay all existing history, or only see messages from here forward? The default `auto.offset.reset=latest` means "forward only" — easy to get wrong if the use case actually needs full history (Figure 4.21 contrasts `earliest` vs. `latest` against the same offset range). Separately, committed offsets themselves expire after `offset.retention.minutes` (default **7 days**) of group inactivity; an inactive group reconnecting after that window hits `auto.offset.reset` again as if it were brand-new. Recommendation: set `offset.retention.minutes` to cover your worst-case expected downtime.

**4.3.6 Accurate offset commitment practices.** `enable.auto.commit=true` is the default — simple, but risky: if a periodic auto-commit fires before processing actually finishes and the consumer then crashes, the next consumer (post-restart or post-rebalance) resumes *after* that committed offset, silently skipping genuinely unprocessed messages. Critical applications should manually commit only after processing is verifiably complete.

**4.3.7 Coordinating transactions across external systems.** Kafka has no distributed-transaction mechanism spanning Kafka + an external system (e.g., a database). A consumer that both commits offsets and writes to a DB must pick an order, and either order has a failure mode: commit-offset-then-write-DB risks silent data loss if the DB write fails (Kafka already considers the message "done"); write-DB-then-commit-offset risks duplicate processing if the commit fails afterward (the message gets reprocessed on restart). Chapter 6 covers mitigation strategies.

### 4.4 Data compression
Kafka compresses at two independent levels. **Producer-level** compression (set via `compression.type` = `gzip`, `snappy`, `lz4`, `zstd`, or `none`) happens before sending: the producer compresses the *entire batch* at once (more effective than per-message, because a batch has more repeated structure to exploit), the broker stores and transmits the data still compressed, and the consumer decompresses it transparently with zero consumer-side configuration (Figure 4.22). This producer-side approach is the chapter's recommended default. **Broker-level** compression (`compression.type` on the broker, overridable per topic) accepts `uncompressed`, `producer` (keep whatever codec the producer used — the default, and recommended), or an explicit codec (`zstd`/`lz4`/`snappy`/`gzip`) — forcing a different codec than the producer used means the broker must decompress and recompress, adding real overhead. Practical guidance: text formats like JSON compress well (repetitive structure); already size-optimized binary formats like Avro benefit less; compressing already-encrypted data is actively pointless (encryption removes the statistical patterns compression relies on) and adds CPU cost for nothing; aggregated/log-style data benefits strongly, especially when optimizing for throughput over latency.

### 4.5 Accessing Kafka through the Confluent REST Proxy
When no native Kafka client library exists for your language (rare, but real), the **Confluent REST Proxy** sits between clients and Kafka, translating HTTP(S) REST calls into Kafka's native binary protocol and back (Figure 4.23) — clients produce/consume and manage topics/brokers/configs over plain HTTP, never touching the Kafka wire protocol directly. **Strimzi's Kafka Bridge** offers equivalent functionality, oriented specifically toward cloud-native/Kubernetes deployments. REST Proxy composes well with cloud API gateways — e.g., pairing it with Amazon API Gateway brings AWS IAM-based auth/authz and standard API publishing to Kafka access. Best-fit scenarios: languages without a native Kafka client, quick prototyping, and latency-insensitive use cases like administrative operations — not a replacement for native clients where throughput/latency matter, since HTTP overhead costs both relative to the native protocol.

### 4.6 Online resources
The chapter closes with links to: the Confluent Kafka consumer configuration reference; a Medium deep-dive on partition assignment strategies and writing a custom assignor; Confluent's "Consumer Group Protocol" course; a Confluent blog post on Kafka message compression; Confluent REST Proxy official docs; Strimzi Kafka Bridge official docs; a Confluent blog post comparing dynamic vs. static consumer rebalancing; and the official KIP-848 proposal for the next-generation consumer rebalance protocol.

## Core concepts (quick-scan version)

| Concept / property | One-line definition |
|---|---|
| Consumer group (`group.id`) | Named set of consumer instances that collectively own a topic's partitions, one partition per instance |
| Group coordinator | A broker; manages one group's membership and orchestrates its rebalances |
| Group leader | A client-side consumer within the group; computes the partition assignment |
| `partition.assignment.strategy` | Client property selecting the assignor (Range/RoundRobin/Sticky/CooperativeSticky/custom) |
| RangeAssignor | Default; contiguous ranges by member order; co-partitions same-index partitions across topics |
| RoundRobinAssignor | Even spread ignoring keys; full reshuffle on rebalance |
| StickyAssignor | Even spread, but preserves existing assignments across a rebalance |
| CooperativeStickyAssignor | Sticky + incremental handoff; unaffected partitions never pause |
| Eager rebalance | Stop-the-world: revoke everything, reassign from scratch |
| Cooperative rebalance | Incremental: only partitions needing a new owner move |
| `enable.auto.commit` | Whether offsets commit automatically on a timer (default `true`) |
| `auto.offset.reset` | Where to start with no valid committed offset: `latest` (default), `earliest`, or exception |
| `offset.retention.minutes` | How long committed offsets survive group inactivity (default 7 days) |
| `fetch.min.bytes` | Minimum bytes broker waits to accumulate before replying (default 1) |
| `fetch.max.wait.ms` | Max wait for `fetch.min.bytes` before replying anyway |
| `fetch.max.bytes` | Max bytes per fetch response |
| `max.partition.fetch.bytes` | Max bytes per partition per fetch |
| `max.poll.records` | Max message count per poll |
| `heartbeat.interval.ms` | How often a consumer pings the coordinator |
| `session.timeout.ms` | Max silence before coordinator declares a consumer dead (≈3× heartbeat interval) |
| `max.poll.interval.ms` | Max time between polls before the consumer self-exits the group (default 5 min) |
| `group.instance.id` | Static membership ID; survives short restarts without triggering a rebalance |
| Consumer lag | `latest produced offset − latest committed offset`, per partition per group |
| `__consumer_offsets` | Internal topic storing committed offsets per group |
| KIP-848 / next-gen rebalance protocol | Broker-computed (server-side) assignment via the `ConsumerHeartBeat` API; KRaft-only, no group leader |
| `compression.type` (producer) | `gzip`/`snappy`/`lz4`/`zstd`/`none`; compresses whole batch before sending |
| `compression.type` (broker) | `uncompressed`/`producer` (default)/explicit codec; mismatched codec forces decompress+recompress |
| Confluent REST Proxy / Kafka Bridge | HTTP(S) gateway translating REST calls to/from Kafka's native protocol |

## Explain it simply (the Feynman test)
A **consumer group** is like a group of friends splitting a restaurant's tables to wait on: each table (partition) gets exactly one waiter (consumer) at a time, no table gets double-staffed, and no table gets skipped as long as there are enough waiters. If a waiter calls in sick, the manager (coordinator) hands their tables to the remaining waiters — that's a **rebalance**. If the restaurant uses **static membership**, a waiter who steps out for five minutes and comes right back gets their *same* tables back instead of the manager reshuffling everyone the moment they left.

**Committing an offset** is like leaving a bookmark in a book you're reading aloud to someone — it says "I've read up to here," not "the listener has understood and remembered everything up to here." If you put the bookmark in *before* finishing the page and then get interrupted, you'll skip that last bit forever when you resume; that's exactly the auto-commit-too-early failure mode.

**Eager vs. cooperative rebalance** is the difference between stopping an entire assembly line to reassign *every* worker's station when one worker leaves, versus only reassigning the stations that actually belonged to the worker who left while everyone else keeps working.

## First-principles breakdown
Why does Kafka need a coordinator and a rebalance protocol at all, instead of just letting consumers "figure it out" among themselves? Because partition ownership must satisfy one hard invariant — exactly one consumer reads a given partition at a time within a group — and that invariant can only be enforced by *some* authority that sees the whole group's membership at once. A fully peer-to-peer scheme (consumers independently deciding who reads what) can't reliably detect a crashed peer or resolve a split-brain disagreement about membership; a broker-backed coordinator can, because the broker is already the thing all consumers must talk to anyway, and it can use timeouts (heartbeats) as its single source of truth about who's alive.

The ground truths this rests on: (1) partitions, not messages, are the unit of ownership — you cannot subdivide a single partition's consumption across two consumers in the same group without breaking per-partition ordering guarantees; (2) group membership is inherently dynamic (crashes, deploys, scaling) and must be observable through some mechanism that doesn't depend on the failed member's own cooperation — hence heartbeats and timeouts rather than graceful-exit-only; (3) offset commits are *at-least-once* bookkeeping by default, not transactional acknowledgment — a commit says "resume point," and whether "resume point" ever implies "guaranteed fully processed" is a decision the *consumer author* makes (manual commit after processing) rather than something Kafka enforces for you. Exactly-once semantics, where they exist, are built on top of this primitive (offset commits participating in a transaction, covered in chapter 6), not a property of offsets themselves.

Where this reasoning hits its boundary: the eager-rebalance "stop everyone" design is a *direct consequence* of needing a globally consistent view before any consumer can safely resume — you can't let a consumer keep processing a partition it might be about to lose without risking two consumers reading the same partition simultaneously (a correctness violation, not just an inefficiency). Cooperative/incremental rebalancing only works by narrowing the "unsafe window" to just the partitions actually changing hands, trading some implementation complexity for less downtime — but it cannot eliminate the pause for partitions that *are* moving, because the same ownership invariant still has to hold at every instant. The next-gen (KIP-848) protocol pushes further by centralizing assignment computation, but this doesn't remove the invariant either — it only moves *where* the computation happens (broker vs. client), aiming to fix inconsistent client-side metadata views and operational blind spots, not the underlying need for coordinated, exclusive partition ownership.

## Visual representation

![Consumer poll cycle](Images/Ch4-Figure-4.1-consumer-poll-cycle.png)
*Figure 4.1 (book's original). The consumer poll → deserialize → process → commit cycle.*

![Consumer groups per service](Images/Ch4-Figure-4.2-consumer-groups-per-service.png)
*Figure 4.2 (book's original). Independent consumer groups (different services) reading the same topic without interfering.*

![Partition assignment within a group](Images/Ch4-Figure-4.4-partition-assignment-within-group.png)
*Figure 4.4 (book's original). Four partitions split across two consumer instances within one consumer group.*

![Finding the group coordinator](Images/Ch4-Figure-4.7-find-group-coordinator.png)
*Figure 4.7 (book's original). Each consumer asks a broker which broker is its group's coordinator.*

![Joining the group](Images/Ch4-Figure-4.8-join-group-request.png)
*Figure 4.8 (book's original). JoinGroupRequest/Response; one consumer is elected group leader and receives the full member/subscription list.*

![Distributing assignments](Images/Ch4-Figure-4.9-sync-group-assignment.png)
*Figure 4.9 (book's original). SyncGroupRequest/Response: the leader's computed assignment is distributed back to all members via the coordinator.*

![Rebalance after a failure](Images/Ch4-Figure-4.10-4.11-rebalance-after-failure.png)
*Figures 4.10–4.11 (book's original). Normal partition assignment, then redistribution after one consumer instance fails.*

![RangeAssignor and RoundRobinAssignor](Images/Ch4-Figure-4.12-4.13-range-roundrobin-assignor.png)
*Figures 4.12–4.13 (book's original). RangeAssignor's co-partitioned ranges vs. RoundRobinAssignor's even spread across topics.*

![StickyAssignor vs RoundRobinAssignor on rebalance](Images/Ch4-Figure-4.14-sticky-vs-roundrobin-rebalance.png)
*Figure 4.14 (book's original). RoundRobinAssignor reshuffles everything on failure; StickyAssignor only reassigns the orphaned partition.*

![Next-gen rebalance protocol](Images/Ch4-Figure-4.15-next-gen-rebalance-protocol.png)
*Figure 4.15 (book's original). KIP-848 flow: a new consumer joins, the coordinator computes and incrementally hands out the new target assignment via ConsumerHeartBeat.*

![Consumer lag calculation](Images/Ch4-Figure-4.20-consumer-lag-calculation.png)
*Figure 4.20 (book's original). Lag per partition per consumer group, computed as latest produced offset minus latest committed offset.*

![Compression on the producer side](Images/Ch4-Figure-4.22-compression-producer-side.png)
*Figure 4.22 (book's original). Batch compression on the producer, compressed storage on the broker, transparent decompression on the consumer.*

![Confluent REST Proxy](Images/Ch4-Figure-4.23-confluent-rest-proxy.png)
*Figure 4.23 (book's original). REST clients talk HTTP(S) to the REST Proxy, which relays to Kafka over the native binary protocol.*

```mermaid
sequenceDiagram
    participant C1 as Consumer 1 (new)
    participant C2 as Consumer 2 (existing)
    participant Coord as Group Coordinator (a broker)
    C1->>Coord: FindCoordinator
    Coord-->>C1: coordinator identity
    C1->>Coord: JoinGroupRequest(subscription)
    C2->>Coord: JoinGroupRequest(subscription)
    Coord-->>C2: JoinGroupResponse(memberId, members, subscriptions) — C2 elected leader
    Coord-->>C1: JoinGroupResponse(memberId)
    Note over C2: Leader computes partition assignment using configured strategy
    C2->>Coord: SyncGroupRequest(assignments)
    C1->>Coord: SyncGroupRequest(memberId)
    Coord-->>C1: SyncGroupResponse(assignment)
    Coord-->>C2: SyncGroupResponse(assignment)
    Note over C1,C2: Rebalance complete — each partition owned by exactly one consumer
```

```mermaid
flowchart LR
    A[Poll broker] --> B{Messages ready?}
    B -- no --> A
    B -- yes --> C[Deserialize batch]
    C --> D[Process messages]
    D --> E{enable.auto.commit?}
    E -- true --> F[Offset committed on timer, independent of processing success]
    E -- false --> G[Application commits offset explicitly after processing confirmed done]
    F --> A
    G --> A
```

## Worked example — built directly in your vault
The chapter's consumer configuration is concrete and directly runnable as a properties file; reproduced in [[Ch4-consumer-config-example]] at `Claude Notes/Sources/Kafka for Architects/Examples/Ch4-consumer-config-example.md`. It mirrors the final Customer 360 ODS setup from section 4.2.13 (Figure 4.17): string deserializers, shared `group.id=cust360`, per-topic `client.id` prefixes, `enable.auto.commit=false`, `auto.offset.reset=earliest`, plus a minimal poll-loop pseudocode showing where a manual `commitSync()` belongs relative to processing.

## Real-world implementation guide
Checklist for standing up a real consumer group:
1. **Pick the partition count first, deliberately.** It is the hard ceiling on your consumer group's parallelism — you cannot add more active consumers than partitions later without a topic change.
2. **Choose the offset-commit strategy by asking "can I tolerate losing a message, or duplicating one?"** If losing data is worse, use manual commits (`enable.auto.commit=false`), commit only after processing is durably done, and make processing idempotent. If occasional minor loss on crash is acceptable, default auto-commit is simpler.
3. **Choose `auto.offset.reset` based on whether a brand-new consumer needs history.** `earliest` for anything rebuilding state or backfilling; `latest` (default) for pure "going forward" streams. Set `offset.retention.minutes` to cover your worst realistic downtime so you don't silently reset.
4. **Choose the assignment strategy based on your topic shape.** Need to correlate same-key data across co-partitioned topics → RangeAssignor (default) or the new protocol's Range assignor. Need even load across unrelated topics → RoundRobinAssignor. Need to minimize rebalance disruption → StickyAssignor or CooperativeStickyAssignor; consider the KIP-848 protocol if you're already on KRaft.
5. **Tune timeouts together, not independently.** Set `heartbeat.interval.ms` and `session.timeout.ms` (~1:3 ratio) for failure detection speed vs. false-positive rebalances; set `max.poll.interval.ms` generously enough for your actual processing time per batch (not the default blindly), especially if processing touches slow external systems.
6. **Use static group membership (`group.instance.id`) if restarts are routine** (rolling deploys, autoscaling blips) and you want to avoid rebalance churn on every pod restart.
7. **Guard against cross-system duplication/loss explicitly** when a consumer also writes to an external system (DB, etc.) — pick and document which ordering (commit-then-write or write-then-commit) you accept, and build idempotency or dedup to cover the resulting failure mode.
8. **Monitor consumer lag continuously**, not just at launch — it's the earliest signal that a consumer group can't keep up with partition throughput.

## What the source doesn't tell you — community perspective
A web search was run for current (2025–2026) community guidance on KIP-848 / the next-generation consumer rebalance protocol and on CooperativeStickyAssignor pitfalls.

- Confluent's own CooperativeStickyAssignor migration guidance (documented in Kafka's upgrade notes and widely referenced in community posts) flags a specific, non-obvious pitfall this chapter doesn't dwell on: you cannot switch a live consumer group directly from the eager `RangeAssignor`/`RoundRobinAssignor` to `CooperativeStickyAssignor` in one deploy — doing so can cause a `ClassCastException`/inconsistent assignment protocol error during the transition, because eager and cooperative consumers briefly disagree about the rebalance protocol version while instances roll. The standard safe path is a two-phase rollout: first deploy with *both* assignors listed (cooperative first) so the group negotiates to the eager protocol initially, then do a second deploy removing the eager assignor once all instances support cooperative.
- Community discussion around KIP-848 (now generally available as the modern consumer group protocol in recent Kafka releases, after being "preview" at the time this book was written) reports that production adopters value it most for eliminating a long-standing operational pain point this chapter also calls out — client-side rebalance logic drifting out of sync across different client library versions/languages in mixed fleets — since assignment now lives centrally on the broker. The main adoption gate in practice is the KRaft requirement (no ZooKeeper support), which matters for anyone still mid-migration off ZooKeeper.
- (Web search was available and used for the above; if you want the exact current source links added, say so and they can be fetched and cited directly.)

## Deeper commentary — how this applies to your setup specifically
Open question for you: what does your own consumer landscape actually look like — a handful of long-lived microservices each with one stable consumer group (where static membership and sticky assignors matter most), or a frequently-autoscaled fleet (where rebalance frequency and the eager-vs-cooperative choice matters a lot more)? And are you on KRaft already, or still on ZooKeeper-based clusters (which rules out KIP-848 for now)? Tell me and this section can be filled in with assignor and timeout recommendations specific to your actual deployment shape.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is stronger for retention than re-reading.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, the five-step consumer poll cycle and where offset commit sits in it.
- [ ] Be able to name all four built-in partition assignment strategies and pick the right one for a given topic shape (correlated multi-topic vs. unrelated vs. rebalance-sensitive).
- [ ] Know the difference between `session.timeout.ms` and `max.poll.interval.ms` and which one fires for a *stalled poll loop* vs. a *dead process*.
- [ ] Check whether your production consumer groups use manual or automatic offset commits, and whether that choice matches your actual tolerance for message loss vs. duplication.
- [ ] If migrating to CooperativeStickyAssignor, confirm you're doing the two-phase rollout, not a direct switch.

## Questions / things to decide for your own vault
- Do you want a dedicated comparison note mapping this chapter's four assignors (Range/RoundRobin/Sticky/CooperativeSticky) against the KIP-848 server-side assignors (Uniform/Range), once you know whether your clusters run KRaft?
- Should the worked consumer-config example in `Examples/` be extended into an actual runnable Java/Python snippet (with a real `KafkaConsumer` poll loop) rather than pseudocode, once your target language is known?

## Practice
- Exercises: [[Chapter 4 - Exercises]] · Answers: [[Chapter 4 - Exercises - Answers]]
- Quiz: [[Chapter 4 - Quiz]] · Answers: [[Chapter 4 - Quiz - Answers]]
- First-principles assignments: [[Chapter 4 - First-Principles Assignments]] · Answers: [[Chapter 4 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
No single video was verified as a direct, current match for this chapter's specific content (consumer groups, rebalance protocols, KIP-848) strongly enough to cite with confidence — omitted rather than guessed.

## Sources (external, beyond the original material)
- Confluent Kafka consumer configuration reference: https://docs.confluent.io/platform/current/installation/configuration/consumer-configs.html
- Partition assignment strategies and custom assignors (Medium/StreamThoughts): https://medium.com/streamthoughts/understanding-kafka-partition-assignment-strategies-and-how-to-write-your-own-custom-assignor-ebeda1fc06f3
- Confluent "Consumer Group Protocol" course: https://developer.confluent.io/courses/architecture/consumer-group-protocol/
- Confluent blog, Apache Kafka message compression: https://www.confluent.io/blog/apache-kafka-message-compression/
- Confluent REST Proxy documentation: https://docs.confluent.io/platform/current/kafka-rest/index.html
- Strimzi Kafka Bridge documentation: https://strimzi.io/docs/bridge/latest/
- Confluent blog, dynamic vs. static consumer rebalancing: https://www.confluent.io/blog/dynamic-vs-static-kafka-consumer-rebalancing/
- KIP-848: The Next Generation of the Consumer Rebalance Protocol: https://cwiki.apache.org/confluence/display/KAFKA/KIP-848%3A+The+Next+Generation+of+the+Consumer+Rebalance+Protocol

## Footnotes
No formal citations beyond the book's own named sources (KIP-848, Confluent/Strimzi documentation) were present in the extracted chapter text.

## Claude's pick — what I'd flag as most important
- The one invariant that explains almost everything else in the chapter: a partition is owned by exactly one consumer in a group at a time — every rebalance strategy, every timeout property, and the entire KIP-848 redesign exists only to enforce that invariant faster, more cheaply, or more consistently.
- Section 4.3.7's two-sided offset/external-system risk (lose data vs. duplicate it — there is no third option without a transactional bridge) is the single most operationally important idea in the chapter and is easy to under-appreciate until it causes a real incident.
- `max.poll.interval.ms` vs. `session.timeout.ms` is a frequent source of real-world confusion — one is about *process health* (heartbeats), the other is about *poll-loop health* (processing time); conflating them leads to mistuned timeouts in either direction.

## Related
- Previous: [[Chapter 3 - Kafka clients and message production]]
- Next: [[Chapter 5 - Kafka in real-world use cases]]
- MOC: [[Kafka for Architects - MOC]]
