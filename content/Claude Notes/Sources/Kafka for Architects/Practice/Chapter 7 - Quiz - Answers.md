---
title: "Chapter 7 — Quiz — Answers"
tags: [book-notes, kafka, quiz, answers]
---

# Chapter 7 — Quiz — Answers

Source chapter: [[Chapter 7 - Kafka interaction patterns]]
Questions: [[Chapter 7 - Quiz]]

## Medium

**M1. C — At the producer/consumer endpoints.**
Kafka brokers only transport bytes and never interpret message content, so all processing logic is forced to the endpoints. (A) is wrong because brokers are deliberately "dumb." (B) describes a service mesh's cross-cutting concerns, not business logic. (D) configures sidecars, it doesn't host logic itself.

**M2. B — Command Query Responsibility Segregation.**
This is the chapter's explicit definition. The other options are plausible-sounding but fabricated expansions of the acronym.

**M3. B — On the local disks of the Kafka broker.**
Hot data stays local for low-latency access; cold data is offloaded to cheaper cloud storage (S3/Azure/GCS). (A) describes the cold tier. (C) and (D) are unrelated internal topics/components.

**M4. C — `connect-configs`.**
The chapter names this as the default topic storing connector configuration. `connect-statuses` (A) stores running-connector status; `connect-offsets` (B) tracks source connector offsets; `__consumer_offsets` (D) is the general Kafka consumer-offset topic, unrelated to Connect configuration.

**M5. B — true.**
Since Kafka 0.11.0, idempotence defaults to enabled, which is why the chapter frames it as largely automatic rather than something architects must remember to turn on. (C) and (D) misstate its scope — it's a standard producer setting independent of whether transactions are also used.

**M6. C — Delete the database record matching the message's key.**
The chapter states this explicitly for the JDBC sink connector. (A), (B), and (D) all contradict the stated tombstone-handling behavior.

## Hard

**H1. B — It centralizes logic into a development bottleneck and is a logical single point of failure even when clustered.**
These are the chapter's two explicitly named reasons. (A) is false — ESBs are known precisely for doing transformation/routing/auditing. (C) and (D) are unrelated fabrications.

**H2. C — No automatic recovery happens — custom logic must handle it, since manual assignment has no failover.**
The chapter states this directly as the trade-off of manual partition assignment: the assignment is fixed by hand, so Kafka's normal consumer-group failover doesn't apply, and custom recovery logic is required. (A) and (B) describe behavior manual assignment explicitly lacks; (D) conflates this with sink-connector DLT handling, a different mechanism.

**H3. B — Incrementing mode only tracks new rows via an ever-increasing key/sequence column, which doesn't change when an existing row is modified.**
The chapter states incrementing mode "only detects inserts, making it ideal for immutable data but unable to track updates" — an updated row's incrementing key value is unchanged, so the connector has no signal that anything changed. (A), (C), and (D) misstate the actual mechanism and limitation.

**H4. A — Broadcasting uses one shared response topic filtered per-instance via separate consumer groups; dedicated topics give each instance its own isolated topic.**
This is the structural distinction the chapter draws between the two strategies (Figures 7.8 and 7.9): broadcasting relies on *every* instance seeing *every* response and filtering by correlation ID, while dedicated topics physically isolate each instance's replies. (B) is false — they have real trade-offs (filtering overhead vs. topic-count growth). (C) and (D) are fabricated distinctions.

**H5. B — The business-table write and the outbox-table insert, because they share one database transaction.**
This is exactly what the pattern guarantees — both rows commit or roll back together, inside the database's own native ACID transaction. (A) and (C) describe the relay-to-Kafka hop, which the chapter explicitly says is *not* guaranteed atomic — that's the whole reason duplicates/orphaned rows remain possible. (D) overstates the limitation; the local DB-transaction atomicity genuinely is guaranteed.

## Very Hard

**V1. B — It coordinates Connect *worker* membership and task redistribution across the cluster, which is a separate concern from any embedded consumer group a connector might also use internally.**
The chapter explicitly distinguishes the worker-level `group.id` (cluster membership/heartbeating/task redistribution on worker failure) from a source connector's own internal consumer `group.id`, if it happens to embed a consumer for its own purposes — two unrelated coordination layers that happen to share terminology. (A) and (C) are false; (D) is an unrelated fabrication.

**V2. B — The consumer may see output records from a transaction that later gets aborted, defeating the exactly-once guarantee from that consumer's point of view.**
`read_uncommitted` returns both committed and aborted transactional messages; only `read_committed` filters aborted ones out. Enabling transactions on the producer side guarantees nothing about what an individual consumer chooses to see — that's a separate, consumer-side setting (`isolation.level`). (A) is false precisely because isolation level governs consumer-side visibility of transactional writes; (C) and (D) don't follow from a consumer-side misconfiguration.

**V3. A — Idempotence only guarantees correctness within one producer-partition relationship; it has no mechanism for coordinating atomic visibility across multiple independent writes to different topics.**
Idempotence prevents duplicate/out-of-order writes for a single producer writing to a single partition — it has no concept of "these four writes, across different topics and the `__consumer_offsets` topic, must all become visible together." That cross-partition atomicity is specifically what Kafka's transaction mechanism adds on top of idempotence, not a replacement for it. (B), (C), and (D) are fabricated or false claims about idempotence's scope.

**V4. B — Because the relay's publish-to-Kafka step and its own cleanup (delete/mark-published) step are two separate operations with no inherent atomicity between them, even though the original business-write + outbox-insert pair is atomic.**
The chapter states this explicitly: the pattern "shifts the dual-write problem to the outbox cleanup process," which still lacks atomicity between publishing and deleting/marking-published — so duplicate messages or orphaned outbox rows remain possible if that step fails partway. (A) is false — Kafka's lack of 2PC is the *reason* the pattern exists, not a claim about the pattern's internal mechanics. (C) is false; outbox writes are explicitly written inside a DB transaction. (D) is false; KIP-939 is a proposal, not yet shipped, and doesn't retroactively obsolete the pattern.
