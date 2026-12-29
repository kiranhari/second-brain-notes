---
title: "Chapter 5 — Exercises — Answers"
tags: [book-notes, kafka, exercises, answers]
---

# Chapter 5 — Exercises — Answers

Linked from: [[Chapter 5 - Kafka in real-world use cases]] · Questions: [[Chapter 5 - Exercises]]

### 1. Design the trade-off
Switching to a compacted `PROFILES` topic (Figure 5.2) means Kafka itself becomes the durable source of truth: only the latest value per customer key is retained, older versions are garbage-collected by the log cleaner. Customer360Service can then run with an in-memory database, rebuilding its state by replaying the compacted topic from the beginning on startup (or after a crash) instead of relying on its own durable disk-backed store.

**What changes operationally:** you no longer run/back up a separate durable database for this service, but you now depend entirely on the compacted topic's correctness and on compaction actually keeping up (log compaction runs asynchronously — a burst of writes can leave stale+latest versions co-existing briefly). Startup time also changes shape: instead of being near-instant (read from local disk), it now requires a full replay of the compacted topic, which scales with the number of distinct keys, not message volume — usually fine, but worth load-testing before switching.

**New risk introduced:** you lose the full change history (compaction keeps only the latest value per key) — if you ever need "what did this customer's profile look like on March 3rd," compaction has already discarded that. The chapter's "forever retention without compaction" pattern is the one to reach for instead if historical audit matters.

**Recommendation:** switch only if (a) there's no audit/history requirement on profile changes, and (b) you're comfortable with Kafka itself being the durable system of record — otherwise keep the durable database, or use "forever retention" plus tiered storage instead of compaction.

### 2. Pick the tool
Use **Kafka Connect** with a **JDBC Source Connector** pointed at the PostgreSQL `country_codes` table, requiring no custom code. Since `country_codes` is static/rarely-changing reference data updated directly at the source (not via application logic), the chapter explicitly recommends **snapshot-based replication** (reading the current state) rather than CDC — CDC (via a tool like Debezium) is the right choice specifically for high-churn operational data where you need every insert/update/delete captured as it happens; a rarely-changing lookup table doesn't need that granularity, and periodic snapshot polling is simpler to operate.

### 3. Trace a failure
Kafka sits as a durable intermediary buffer between the log producers and Elasticsearch. During the two-hour Elasticsearch outage: applications keep logging through Fluentd into Kafka exactly as before — producers are completely unaffected because they only ever talk to Kafka, never to Elasticsearch directly. The Kafka Connect sink connector's consumption of log topics stalls or fails (since its downstream, Elasticsearch, is unreachable), so messages simply accumulate in the Kafka topic up to the topic's retention limit. No log data is lost as long as the topic's retention window is longer than the outage. Once Elasticsearch comes back, the sink connector resumes consuming from where its committed offset left off and backfills the two hours of buffered logs into Elasticsearch — this is exactly the "reliability and durability" advantage the chapter names: downstream downtime doesn't propagate back to producers, and data is replayed once the system is restored.

### 4. Spot the mismatch
This is section 5.2.1's point-to-point gap: Kafka is built around publish-subscribe, where every consumer subscribed to a topic (or, more precisely, every active consumer group) can see every message — there's no built-in "exactly one worker in an undifferentiated pool gets this message, then it's gone" semantics the way a traditional queue provides. Within one consumer group Kafka does guarantee a given partition is owned by exactly one consumer instance at a time, so in practice you can simulate point-to-point delivery by putting all ten workers in one consumer group and relying on partition assignment — but that requires enough partitions to spread load across workers, and it's explicitly called "challenging" in the text, since you're repurposing partition ownership rather than using true per-message queue semantics.

Workarounds: (a) **Kafka-native** — put all ten workers in a single consumer group, size the topic's partition count to the worker pool, and rely on consumer-group partition assignment as a substitute for queue semantics (acceptable if task volume per partition is roughly even). (b) **Platform switch** — use RabbitMQ (or any queue-pattern broker), where a queue naturally gives exactly-once-per-message delivery to one of several competing consumers, with removal on acknowledgment, which is the native fit the chapter names for "push notifications and task assignments to specific workers."

### 5. Explain the surprising order
Per Figure 5.11: Producer A sends at 10:00:00 with 5s latency, arriving at the broker at 10:00:05. Producer B sends at 10:00:01 with 1s latency, arriving at 10:00:02. So **Producer B's message is stored first** (arrives at 10:00:02), and **Producer A's message is stored second** (arrives at 10:00:05) — even though A sent its message *before* B did.

Why this doesn't violate Kafka's ordering guarantee: Kafka only promises order as messages are *written to the partition log*, i.e., broker-arrival order — it makes no promise about preserving the relative *send* order of messages coming from two independent producers, because the broker has no way to know (or control) when each producer originally dispatched its message, only when it physically received it. "Ordering" in Kafka is a property of the log's append sequence, not a property of wall-clock send time across different clients.

### 6. Large payloads
Two patterns are named: (a) **split-and-reassemble** — break the 15 MB PDF into smaller message parts, attach sequence numbers, and route all parts to the *same partition* so one consumer gets all pieces in order; the consumer must also tolerate a failure mid-reassembly without losing already-received parts. (b) **referenced messages (preferred)** — store the PDF in an external object store (e.g., S3-style blob storage) and send only a small reference/pointer message through Kafka (Figure 5.9); the consumer reads the reference and fetches the actual file from the external system.

The book calls (b) preferred because it avoids inflating Kafka's producer/consumer/replication memory and network costs with a genuinely large payload — Kafka handles what it's good at (ordered, lightweight event delivery) and the blob store handles what it's good at (large binary storage). The one real risk: if the Kafka reference message expires (per the topic's retention policy) before a consumer ever reads it, the external store can end up holding an **orphaned file with no valid pointer left in Kafka**, which then needs separate cleanup logic — the reference's lifecycle in Kafka and the file's lifecycle in the external store are not automatically kept in sync.
