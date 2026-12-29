---
title: "Chapter 7 — Exercises — Answers"
tags: [book-notes, kafka, exercises, answers]
---

# Chapter 7 — Exercises — Answers

Source chapter: [[Chapter 7 - Kafka interaction patterns]]
Questions: [[Chapter 7 - Exercises]]

## 1. Request-response over Kafka
Implementation: the requesting service adds a `CORRELATION_ID` header to the outgoing message, plus (for the manual-assignment strategy) the response topic and partition it expects the reply on. The responding service reads the request, processes it, and publishes a reply carrying the same correlation ID to the designated response topic/partition. The requester's own consumer reads replies and matches them back to pending requests by correlation ID.

The moment the responder crashes mid-request: nothing in Kafka detects or recovers this for you. If the *requester* instance crashes (not the responder), whichever instance inherits its partitions on rebalance has no memory of the correlation ID it was waiting on — the reply, when it eventually arrives, is effectively orphaned unless request context was persisted externally. If the *responder* crashes before replying at all, the requester simply never gets a response — Kafka provides zero guarantee the responder will ever reply, so the requester must implement its own timeout and either resend (requiring idempotent processing on the responder) or give up and alert.

Is this the right call? Generally no — the chapter calls this an antipattern precisely because of the correlation/context-management burden and the complete absence of a "my request was definitely answered" guarantee. Unless this interaction already lives entirely inside the Kafka ecosystem and genuinely benefits from Kafka's durability/replay properties, plain HTTP or gRPC is simpler and was built for exactly this synchronous use case.

## 2. Introducing CQRS for ProfileService
This is a textbook CQRS candidate: reads vastly outnumber writes (50x) and the query model (a three-table join) is meaningfully more complex than the simple write model (update one row). Introduce CQRS by: (a) keeping `ProfileService`'s write path essentially as-is — it remains the command model, validating and persisting updates, now also emitting a `ProfileUpdated` event to Kafka on every change; (b) standing up one or more separate query services, each consuming that event stream and maintaining its own denormalized, pre-joined read view optimized for the actual query pattern (e.g., an Elasticsearch index, or an in-memory/Redis cache) — this directly replaces the expensive three-table join at read time; (c) retiring the old REST read endpoint on `ProfileService` in favor of a read endpoint on the new query service.

New operational risk introduced: eventual consistency — a client that writes a profile update and immediately reads it back through the new query service may briefly see stale data, which didn't exist when reads and writes shared one transactional database. You've also taken on data duplication (the read view is a second copy of the same data) and a new synchronization burden (every future schema change to profile data must be propagated to both the write model and every read model independently).

## 3. Snapshotting design
Store: a periodic snapshot of the service's full in-memory customer state, written to external storage (e.g., MongoDB, matching the book's example), tagged with the exact `<topic, partition, offset>` the snapshot was taken at for every partition the service consumes.

Trigger: pick one of the three patterns the chapter names — time-based (e.g., nightly), count-based (every N events), or business-event-based (e.g., end-of-day). For a 40-minute replay problem, a daily or count-based trigger is a reasonable starting point; tune based on how much "events since last snapshot" shrinks replay time.

Restart behavior: on startup, the service loads the latest snapshot from MongoDB into memory, reads the stored offsets from that snapshot, and then replays *only* the events on the topic after those offsets — not from offset 0. This should shrink startup time roughly in proportion to how recent the snapshot is relative to the full event history. Trade-offs to plan for: snapshot-write overhead during normal operation, and the harder problem of snapshot consistency if updates can occur concurrently with the snapshot process itself.

## 4. Kafka Connect pipeline for `orders`
Source connector tracking mode: `timestamp` mode on `updated_at`, since the table has updates (not just inserts) and no hard deletes to worry about — `incrementing` alone would miss updates to existing rows, and `bulk` is unworkable at 500M+ rows.

Sink connector write mode: `upsert` — since the source will deliver both new orders and updates to existing ones (via the timestamp tracking), the sink needs to insert-or-update by primary key rather than blind `INSERT`, which would fail or duplicate on any row that's seen a second update.

Likely production problem from 7.3.10: *imbalance in task distribution* is plausible if this grows into a multi-table pipeline, but for a single 500M-row table the more immediate risk is *parallelizing loading of data* — a single large table assigned to one task caps throughput, and timestamp-mode polling against a 500M-row table without a well-maintained index on `updated_at` will also be a real performance bottleneck (not explicitly named as a category, but a direct consequence of "defining offsets in the source system" at this scale).

## 5. Redesigning PaymentService with the transactional outbox
Components: a `payment_events` (or similarly named) outbox table, written in the *same* database transaction as the payment record itself; a message relay process (standalone, or a Kafka Connect source connector watching the outbox table) that polls for unpublished rows and publishes them to Kafka, then marks them published (or deletes them).

Failure mode now prevented: the exact incident described — DB write succeeds, Kafka publish never happens because the process crashed in between — can no longer occur, because the event row is written atomically with the payment row inside one database transaction. If the service crashes right after that transaction commits, the event row is already durably on disk in the outbox table; the relay will find and publish it whenever it next runs, with no dependence on the original request's process surviving.

New failure mode introduced: the relay's own publish-then-mark-published step is *not* itself atomic. If the relay crashes after successfully publishing to Kafka but before marking the row published, the row will be picked up and republished on the next poll — a duplicate `PaymentCompleted` event. This is addressed not by making that step atomic (you can't, across two systems, without 2PC) but by requiring every downstream consumer of `PaymentCompleted` to be idempotent.

## 6. Idempotence vs. transactions (four-writes model)
`enable.idempotence=true` guarantees correctness *within a single producer writing to a single partition*: no duplicate writes, no out-of-order writes, for that one producer-partition relationship. It has no mechanism for coordinating visibility *across* multiple, independent writes to different topics/partitions — it simply doesn't track that concept.

In the `OrderService` example, the pipeline needs four writes to become visible together or not at all: the offset commit to `__consumer_offsets` (marking the input Order as processed) and the three output writes to `SHIPMENTS`, `BILLING`, and `INVENTORY`. With only idempotence and no transaction, each of those four writes succeeds or fails *independently*. Concretely: `OrderService` could crash after successfully writing `Shipment` and `Billing` but before writing `Inventory` and before committing the offset. On restart, having no committed offset for that Order event, it would reprocess the same order — producing a *second* `Shipment` and a *second* `Billing` event (each individually non-duplicated thanks to idempotence, since they're new sends, but duplicated at the business level because the whole order got reprocessed), while the original partial `Inventory` write is simply missing one occurrence. Idempotence alone cannot prevent this, because "did this one send land exactly once" and "did this *set* of four related writes all become visible together" are different guarantees — only the transaction coordinator, tracking all partitions touched under one transactional ID, can make the whole group atomic.
