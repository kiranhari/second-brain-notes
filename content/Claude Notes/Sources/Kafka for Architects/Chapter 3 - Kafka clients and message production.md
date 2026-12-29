---
title: "Chapter 3 — Kafka clients and message production"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 3
tags: [book-notes, kafka, producers]
status: done
---

# Chapter 3 — Kafka clients and message production

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 3: "Kafka clients and message production." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A Kafka producer's entire job — serialize, pick a partition, batch, send, wait for (or skip) an acknowledgment, retry — is handled by the client library, and nearly all of the behavior an architect cares about (durability, ordering, throughput, latency) is controlled purely through configuration parameters like `acks`, `partitioner.class`, `batch.size`, and `linger.ms`, not custom code.

## Why this matters
Chapter 2 established the broker-side mechanics — partitions, replication, offsets, log compaction. Chapter 3 moves to the client side: how producer applications actually get bytes into those partitions reliably. Every tradeoff introduced here (ordering vs. load balancing, latency vs. durability, throughput vs. memory) is a direct consequence of the partition/replication model from chapter 2, so this chapter is where those abstract broker concepts become concrete configuration decisions a developer makes.

## Direct quotes from the source
> [!quote] On why client configuration matters
> "Generally, extensive programming is not needed to modify the client. Instead, the client code should remain straightforward, with adjustments made through name-value parameters."

> [!quote] On the acks tradeoff
> "Essentially, you need to choose between latency (how quickly the acknowledgment is delivered) and durability (the confidence that you will not lose the data)."

> [!quote] On acks=all's real meaning
> "The parameter value is called all, and it can be a bit misleading because you might assume that replication to all followers is necessary for client acknowledgment. However, if some followers are lagging, the leader does not wait for them and sends the acknowledgment after the message is delivered to the in-sync followers."

> [!quote] On sticky partitioning with no key
> "If the key is absent (null), the default UniformStickyPartitioner partitioner uses sticky partitioning: it sends each batch of records to a single partition, then switches (rotates) to another partition for the next batch. This means that no per-key ordering or co-location is guaranteed."

> [!quote] On idempotence
> "By default, settings like enable.idempotence=true, acks=all, and an appropriate configuration of retries and max.inflight.requests.per.connection ensure that batches are delivered exactly once, in the order they were sent, and without duplicates."

## The chapter in full (so you never need to go back to the source)

### 3.1 Communicating with Kafka

**The big picture.** In the running Customer 360 ODS case study, a frontend-facing application receives and validates customer profile changes, stores them locally, and crafts/sends messages to Kafka — it's a *producer*. A separate application consolidates data from several topics (profile changes, billing, interactions) to build a unified customer view — it's a *consumer*. Both embed Kafka client logic directly into their code. Developers typically reach for higher-level frameworks (Spring-Kafka, Micronaut-Kafka) rather than the raw low-level client library, trading fine-grained control (custom message conversion, dead-letter routing, precise offset/concurrency handling) for developer convenience. Because client configuration drives so much of the system's actual behavior, understanding it fully is essential regardless of framework choice.

A "Field notes" dialogue (Max, Eva, Rob) frames the Customer 360 proof-of-concept: two producer microservices (one for profile/address updates, one for transactions) plus an aggregating consumer service for customer support, all talking to Kafka. The team agrees that frameworks reduce the Kafka expertise needed per developer, that Java and Python both have first-class client support, and that the hardest part isn't the library API but choosing the right configuration parameters and handling asynchronous-delivery guarantees correctly.

**3.1.1 How producers send messages to brokers.** The simplified producer routine (Figure 3.1) is:
1. Message is encoded into byte arrays (serialization).
2. A partitioning strategy picks a destination partition.
3. The message is added to a batch (batches are assembled per partition for efficiency).
4. When a batch is ready, it's sent to the broker leading that partition.
5. The producer optionally waits for a broker acknowledgment.
6. On error or lost acknowledgment, the batch is retransmitted.

Kafka uses its own binary protocol over TCP/IP; client libraries for many languages implement this protocol while sharing the same architectural principles and a consistent configuration-parameter set. Kafka guarantees **bidirectional version compatibility**: old clients work with new brokers and vice versa. Before talking, the broker advertises its supported API-version range; the client picks the highest mutually compatible version (Figure 3.2); if none exists, an exception is thrown. This is handled transparently by the client library and lets brokers and clients be upgraded independently.

**3.1.2 Configuring clients.** The `send` method looks simple from the application's point of view, but the library silently handles batching, partition-distribution strategy, and retries behind it. Kafka's design philosophy is: don't modify client *code* to change behavior — change *configuration* (name-value parameters) instead. A client microservice (Figure 3.3) is composed of: the application code, the Kafka client library (low-level broker communication), a serialization library (for Avro/JSON/etc.), other supporting libraries (network, compression, security — mostly pulled in as dependencies of the Kafka client lib), and externalized configuration files. Externalizing configuration from code, and keeping serialization as a separate library, are both called out explicitly as application-architecture best practices — they improve portability and predictability across environments and let you change parameters without redeploying. The same parameter set is supported (with minor variation) across frameworks. (Note: examples in the chapter use Java class names, but the concepts apply to every language's client.)

**3.1.3 Connecting to Kafka.** There are two categories of data movement in a Kafka cluster (Figure 3.4): broker-to-broker *replication* (leader → follower partitions) and producer/consumer-to-broker *client traffic*. Both are served by the same Kafka process, exposed on different ports via named **listeners**, because different traffic classes need different security postures. The chapter's worked example defines three listeners:
- `INTERBROKER` — broker-to-broker replication, no auth/encryption (fully trusted network).
- `INTERNAL` — producers/consumers on the trusted internal network: authentication + authorization, no encryption.
- `EXTERNAL` — producers/consumers from outside: authentication + authorization + encryption (least-trusted clients).

Each listener is declared as `${LISTENER_NAME}://${SERVER}:${PORT}`:
```
listeners=EXTERNAL://broker1.example.com:9092,INTERNAL://broker1:9093,INTERBROKER://10.0.0.2:9094
```
`advertised.listeners` is the address set actually *handed back* to a connecting client — the broker picks which listener's addresses to advertise based on which port the client connected through (Figure 3.5: connect on 9092 → get `EXTERNAL` addresses; connect on 9093 → get `INTERNAL` addresses; replication flows over 9094/`INTERBROKER`):
```
advertised.listeners=EXTERNAL://broker1.example.com:9092,INTERNAL://broker1:9093
```
On the client side, `bootstrap.servers` lists one or more brokers to make the *first* contact with (a broker is chosen at random if multiple are listed); that bootstrap broker returns full cluster metadata scoped to whichever listener matches the port the client connected on. Returned addresses must be resolvable from the client's network.
```
bootstrap.servers=broker1.example.com:9092,broker2.example.com:9092,broker3.example.com:9092
```
Two more broker-side properties complete the picture: `listener.security.protocol.map` (maps each listener name to a security protocol, e.g. `SASL_SSL`, `SASL_PLAINTEXT`, `PLAINTEXT`) and `inter.broker.listener.name` (which listener brokers use to talk to each other — `INTERBROKER` in the example). Full worked config:
```
listeners=EXTERNAL://broker1.example.com:9092,INTERNAL://broker1:9093,INTERBROKER://10.0.0.2:9094
advertised.listeners=EXTERNAL://broker1.example.com:9092,INTERNAL://broker1:9093
listener.security.protocol.map=EXTERNAL:SASL_SSL,INTERNAL:SASL_PLAINTEXT,INTERBROKER:PLAINTEXT
inter.broker.listener.name=INTERBROKER
```
On the client side, the matching property is `security.protocol=SASL_SSL` alongside `bootstrap.servers`. (Keystore/truststore details for SASL_SSL are deferred to chapter 9.) This section covers client↔broker and broker↔broker *data-plane* communication only; chapter 9 covers additional internal cluster-coordination channels.

**3.1.4 Serializing and deserializing data.** Brokers are content-agnostic: they move raw bytes and know nothing about message structure. Producers convert business objects into byte arrays; consumers convert bytes back into objects. The two sides must *independently agree* on the serialization format — Kafka has no schema registry built in to enforce this (schema registries and data contracts are covered in chapter 6). Mismatched serializer/deserializer pairs throw a runtime error, not a compile-time one. This chapter uses only primitive serializers: `StringSerializer`, `IntegerSerializer`, `LongSerializer`, `ByteArraySerializer`, with matching deserializers. Producer-side config:
```
key.serializer=org.apache.kafka.common.serialization.IntegerSerializer
value.serializer=org.apache.kafka.common.serialization.StringSerializer
```
Consumer-side (must match):
```
key.deserializer=org.apache.kafka.common.serialization.IntegerDeserializer
value.deserializer=org.apache.kafka.common.serialization.StringDeserializer
```
Custom serializers/deserializers are supported by implementing the client library's interfaces (Java example given, but the concept is language-agnostic).

**3.1.5 Setting quotas.** Because a Kafka cluster is shared infrastructure, clients must be prevented from monopolizing broker resources. Quotas cap the data rate producers/consumers can push/pull and the percentage of broker request-handling threads a client may consume. When a client exceeds its quota, the broker *throttles* it by delaying its response rather than rejecting the request outright. Clients are identified for quota purposes in one of two ways:
- **User principal** — the authenticated identity established via Kafka's auth mechanisms; quotas can be assigned per authenticated user. This is the **recommended** approach.
- **client.id** — a free-form string set in client configuration. Usable for quotas, but *not recommended* as the sole identifying key, because it's arbitrary (can be auto-generated by a framework, or spoofed) rather than cryptographically tied to an identity.

Quotas are configured per broker and measured over small rolling time windows; they can be set as cluster-wide defaults or scoped to a specific `client.id` / user principal.

**3.1.6 Field notes: Setting up the Customer 360 ODS.** This is the first concrete setup of the chapter's running case study — later chapters (4, 6, 7, 8, 9) build directly on these decisions:
- **Infrastructure**: on-premises cluster, 3 brokers. For the proof-of-concept phase, security is explicitly deferred — plaintext communication, no encryption/auth restrictions yet.
- **Connection**: `bootstrap.servers=kafka1.ex.com:9092,kafka2.ex.com:9092,kafka3.ex.com:9092` (note: source text has a typo, `boostrap.servers`, in this listing — the correct property name is `bootstrap.servers`, used correctly elsewhere in the chapter).
- **Serialization**: the team picks **JSON encoded as strings** for both key and value, for both services:
  ```
  key.serializer=org.apache.kafka.common.serialization.StringSerializer
  value.serializer=org.apache.kafka.common.serialization.StringSerializer
  ```
- **client.id convention**: each microservice gets a *logical-name prefix* — `profile.srv-` for ProfileService, `trans.srv-` for TransactionService. The team deliberately does **not** append an ephemeral instance/container ID to the client ID, reasoning that Kafka already logs the producing host/IP, so instance-level tracing doesn't need to live in `client.id`.
- **Documentation split**: implementation details stay internal to the client app; **serializers and client IDs get documented in AsyncAPI** with an accompanying diagram, because key/value types matter to the *consumer* team and client IDs matter to the *monitoring* team. AsyncAPI models producer/consumer behavior as `operations` (e.g., `action: send`) referencing a `channel`, with implementation specifics (like `clientId`) captured in a `bindings.kafka` block. Example (Listing 3.1):
  ```yaml
  operations:
    updateCustomerProfile:
      title: Customer profile data is updated.
      description: Notifies about updating the profile data.
      action: send
      channel:
        $ref: '#/channels/customerProfile'
      bindings:
        kafka:
          clientId:
            type: string
            enum: ['profile.srv']
    newTransaction:
      title: .
      description: Notifies about new transactions.
      action: send
      channel:
        $ref: '#/channels/transactions'
      bindings:
        kafka:
          clientId:
            type: string
            enum: ['trans.srv']
  ```
- **Architecture notes callout** summarizing this section: Kafka's version compatibility means client/broker versions need not match; clients need the right connection string + auth/security settings; key and value serialization choices must be shared with consumer teams so they can deserialize correctly.

### 3.2 Sending a message

Producers always talk to **partition leaders** directly (never followers). To know which broker leads which partition, the producer sends a metadata request to the cluster and caches the broker↔partition-leader mapping client-side. The cache's lifetime is governed by `metadata.max.age.ms` (**default 5 minutes** — Figure 3.6: the client loops "every 5 minutes," requests metadata, stores it). If a leadership change happens between refreshes and the client sends to a broker that's no longer the leader, the client library transparently catches the resulting temporary error, re-fetches metadata, and resends to the new leader — logged as an informational message, invisible to application code.

**Invoking send.** At minimum you specify: the target **topic** (required), a **key**, and a **value** — at least one of key/value must be present. Optional extras: headers, an explicit partition override, a timestamp, and a delivery callback; these are usually left to defaults.

**What happens after `send()` is called** (the full 9-step algorithm, Figure 3.7):
1. The message object is created from key, headers, value (all individually optional, but key or value required).
2. Key and value are serialized into bytes independently — potentially with different serializers.
3. A partition is selected.
4. The message is appended to an in-memory batch (batches are created per partition, held in producer memory).
5. When the batch hits its max size *or* its timeout expires, it's considered ready and sent to the partition's leader broker.
6. The leader writes the batch and replicates it to followers.
7. Once acknowledgment is received, the whole batch (not just one message) is considered delivered; offset/partition metadata becomes available to the app.
8. If a retriable exception occurs and the retry limit/timeout hasn't been exceeded, the batch is resent.
9. If the exception is non-retriable, it's thrown to the client application.

**3.2.1 Partitioning strategy.** Partitions are processed independently and possibly by different consumer instances on different machines — never assume cross-partition ordering; ordering is guaranteed **only within a single partition**. Strategies:
- **Default (key-based hashing)**: `hash(key) mod numPartitions`. Same key → same partition → preserved per-key ordering.
- **No key present (null)**: the default `UniformStickyPartitioner` uses **sticky partitioning** — it sends one whole batch to a single partition, then rotates to a different partition for the next batch. This gives good batching efficiency but provides **no per-key ordering or co-location guarantee**. If you need ordering, co-location, or compaction semantics, you must supply a stable key.
- **Round-robin** (override via `partitioner.class=org.apache.kafka.clients.producer.RoundRobinPartitioner`): ignores keys entirely, cycles through partitions message-by-message, giving very even load distribution but zero per-key ordering guarantee.
- **Rarely-used options**: explicitly specify the target partition index in `send()`, or implement a fully custom partitioner component — useful when your key distribution is highly skewed (a few keys dominate traffic) or when you want to load-balance based on live system-load signals rather than a hash. **Tradeoff**: any strategy that dynamically/manually assigns partitions sacrifices the ability to guarantee ordering for a given key unless all messages for that key are still routed to the same partition.

**3.2.2 Field notes: Partitioning strategy for the Customer 360 ODS.** The team chooses **key-based partitioning for both topics**:
- `CUSTOMER_PROFILES` — keyed by **customer identifier**, because preserving update ordering per customer is critical.
- `TRANSACTIONS` — keyed by **transaction identifier**. Natural ordering here is actually governed by a business timestamp field on the transaction object, and there's some debate about whether a key is even necessary — but the team decides a key still improves data organization and processing, so they key by transaction ID anyway.

Documentation gap noted: AsyncAPI has no standard field for describing partitioning strategy — the team's workaround is a free-text `description` attribute plus a supplementary hand-drawn diagram (Figure 3.8) capturing topic name, key, key/value format, partitioning strategy, and `client.id` prefix for both `ProfileService` → `CUSTOMER_PROFILES` and `TransactionService` → `TRANSACTIONS`.

**3.2.3 Acknowledgment strategies.** The core tradeoff: **latency** (how fast you get confirmation) vs. **durability** (confidence data survives a failure). Set via the producer's `acks` property — different producers writing to the same topic may use different `acks` values.
- **`acks=0`** — fastest, least reliable. The producer doesn't wait for any broker response; it considers the message sent the instant bytes hit the network. The message offset is never known to the producer. If the write actually fails on the broker side, the producer has no way to know and will **not** retry.
- **`acks=1`** — the leader acknowledges once *it* has the message written, **before** replication to followers completes (replication happens in the background, unacknowledged). If the leader crashes before replicating, the message is physically lost even though the producer believes it was delivered. This was the **default before Kafka 3.0** — a middle-ground compromise between latency and durability.
- **`acks=all`** (equivalently `acks=-1`) — strongest durability guarantee: acknowledgment is sent only once the message is replicated to **all in-sync replicas (ISRs)**, not literally "all replicas" (the name is acknowledged in the text as "a bit misleading"). Lagging followers outside the ISR set are not waited for. The leader itself counts as an in-sync replica. This is where `min.insync.replicas` (introduced in chapter 2) becomes load-bearing: its **default is 1**, meaning with the default setting, `acks=all` can behave identically to `acks=1` in practice if only the leader is required to be "in sync." For genuinely critical data, `min.insync.replicas` must be raised — common practice is **replication.factor − 1**, balancing durability against availability (you can tolerate that many replica failures and still accept writes).

Replication factor and `acks` together are called out as the two settings with the single biggest performance/reliability impact on an application; chapter 11 covers the throughput/latency/integrity tradeoff space in depth.

**3.2.4 Field notes: Implementing an acknowledgment strategy.** Given the business-criticality of Customer 360 data and acceptable latency budget, the team picks **`acks=all`** for both services, for maximum durability. This gets added to the AsyncAPI documentation for `updateCustomerProfile`:
```yaml
operations:
  updateCustomerProfile:
    title: Customer profile data is updated.
    description: Notifies about updating the profile data.
    action: send
    channel:
      $ref: '#/channels/customerProfile'
bindings:
  kafka:
    clientId:
      type: string
      enum: ['profile.srv']
    acks: all
```

**3.2.5 Batches and timeouts.** Messages aren't sent the instant `send()` is called — they're accumulated into per-partition batches in producer memory and flushed by a background thread. An acknowledgment (or its absence) always applies to the **entire batch**, not an individual message — so a lost ack triggers a full-batch resend. Error handling is framework-dependent, but application code typically needs a callback to handle delivery exceptions.

Key configuration knobs:
- **`buffer.memory`** — total memory available for unsent batches. If the client crashes, unsent (unacknowledged) batches are lost — the client, not Kafka, is responsible for handling that failure mode. A message should only be considered "delivered" by the application once its acknowledgment is actually received.
- **`batch.size`** — max size of a single batch, **default 16 KB**. A batch ships as soon as it's full.
- **`linger.ms`** — extra milliseconds to wait for more messages to accumulate before sending an under-full batch. **Default 0** — meaning the batch is sent immediately whenever the sender thread is free, with essentially no deliberate wait.
- **`retries`** — number of resend attempts after a failed acknowledgment. Default (recent Kafka versions) is **2,147,483,647** (Java's `Integer.MAX_VALUE`) — this is *not* "retry forever," it's a signal that the actual bound on retry behavior is enforced through timeout properties, not a retry counter:
  - **`delivery.timeout.ms`** — the hard upper bound for reporting overall success/failure, covering the *entire* send lifecycle including all retries and ack-waiting.
  - **`request.timeout.ms`** — how long the producer waits for a response to one single request (covers sends, ack waits, and metadata lookups individually, not the whole multi-retry process).
  - **`max.block.ms`** — upper bound on how long `send()` can block when there isn't enough buffer memory available; exceeding it throws an exception.

**Asynchronous edge cases flagged (and deferred to chapter 7 on delivery guarantees)**: What if a batch is written successfully but the acknowledgment is lost — could the producer retry and create a duplicate? What if a batch succeeds only after several retries — could that cause reordering within a partition? Kafka's answer, for now: with `enable.idempotence=true` (plus `acks=all` and correctly configured `retries` / `max.inflight.requests.per.connection`), Kafka guarantees **exactly-once, in-order, duplicate-free batch delivery** — as long as these settings stay correctly configured together.

**Architecture notes: Configuring producers for the Customer 360 ODS** (summary callout):
- Serializers: `key.serializer` / `value.serializer` both set to String serialization (aligned with the JSON format decision).
- Partitioning: keyed by entity identifier for both topics.
- Client IDs: unique prefix per service, for monitoring; must be unique per producer instance.
- Acknowledgment strategy: `acks=all`, chosen for data-loss protection.

**3.2.6 Common producer challenges** — five recurring pitfalls:
1. **Wrong partitioning strategy** — choosing poorly between key-based (ordering, but risk of hot partitions if keys are skewed) and round-robin (even load, no ordering). The right choice depends on whether your application needs message sequencing, balanced load, or processing parallelism most.
2. **Not enough memory** — batches live in producer memory until acknowledged; `send()` blocks waiting for old batches to be freed by acknowledgment before new memory can be reused. `buffer.memory` and `batch.size` must be sized to actual throughput needs, and the app must never exceed the configured max batch size. Monitoring both client and broker sides is called out as essential (expanded in chapter 11).
3. **Incorrect timestamps** — an unsynchronized/inaccurate producer clock assigns wrong timestamps, which directly corrupts retention-policy decisions (premature deletion, over-retention, compliance exposure) and log-compaction behavior under time-based cleanup. A subtlety: when `message.timestamp.type=LogAppendTime` (from chapter 2), **an entire batch gets one single timestamp**, which can mask or misrepresent individual message times within that batch. All system components must agree on whether the authoritative timestamp source is the producer or the broker — mismatches break expected sequencing.
4. **Several producers writing concurrently** — Kafka guarantees per-partition append ordering, but when multiple independent producers write to the same partition, their messages can interleave in an order that doesn't match any single producer's send order — achieving true *global* ordering across producers is hard. Kafka also has **no built-in way to tag which producer originated a message** — there's no automatic provenance metadata. Best practice: embed a producing-application identifier in message **headers** yourself, implemented in the producer's own code, to make tracing/accountability possible.
5. **Transactions with other systems** — e.g., updating a database row and emitting a Kafka event for that same change need to be atomic, but Kafka has no native distributed-transaction support spanning an external database. Send-then-update risks an erroneous event if the DB write fails; update-then-send risks consumers never learning about a change if the Kafka send fails. This dilemma is explicitly deferred to chapter 7.

**Architecture notes: Advanced producer configuration** (closing summary callout):
- Use keys for ordering; skip keys if ordering doesn't matter.
- Default acks/retries settings are generally well-chosen — change them only with strong justification.
- Default `batch.size` / `linger.ms` are usually fine, but benchmark before deviating.
- Always set a meaningful `client.id` per producer for traceability.
- By default, message timestamps are set **on the producer side**.

### 3.3 Online resources
The chapter closes with six curated external links: the official Kafka Protocol Guide, a Confluent blog post on listener configuration, Confluent's full producer-configuration reference, an article on acks modes, a deep-dive on partition-assignment strategies (consumer-group-focused, foreshadowing chapter 4), and the Spring for Apache Kafka / Spring Cloud Stream project pages.

## Core concepts (quick-scan version)

| Concept | What it means | Key default(s) |
|---|---|---|
| Bidirectional version compatibility | Client and broker negotiate the highest mutually-supported API version at connect time | — |
| `listeners` | Named host:port endpoints the broker exposes, one per trust/security tier | `EXTERNAL`, `INTERNAL`, `INTERBROKER` in the example |
| `advertised.listeners` | Addresses returned to a client, selected by which port it connected on | — |
| `bootstrap.servers` | Initial broker(s) a client connects to for cluster metadata | — |
| `listener.security.protocol.map` | Maps listener name → security protocol (`PLAINTEXT`, `SASL_PLAINTEXT`, `SASL_SSL`) | — |
| `inter.broker.listener.name` | Which listener brokers use to talk to each other | — |
| `key.serializer` / `value.serializer` | Converts key/value objects to bytes on the producer side | no default — must match deserializer |
| Quotas | Throttle a client's data rate / broker-thread usage | identified by user principal (preferred) or `client.id` |
| `metadata.max.age.ms` | How long producer caches broker↔partition-leader metadata | 5 minutes |
| Default partitioner | Hash of key mod partition count; `UniformStickyPartitioner` (sticky batching) if key is null | — |
| `partitioner.class` | Override, e.g. `RoundRobinPartitioner` | key-hash based |
| `acks` | Durability/latency tradeoff: `0` (fire-and-forget), `1` (leader only), `all`/`-1` (all ISRs) | pre-3.0 default was `1` |
| `min.insync.replicas` | Minimum ISR count required before `acks=all` acknowledges | 1 |
| `buffer.memory` | Memory available for unsent batches | — |
| `batch.size` | Max bytes per batch | 16 KB |
| `linger.ms` | Extra wait time to accumulate a batch before sending | 0 ms |
| `retries` | Resend attempts after failed ack | 2,147,483,647 |
| `delivery.timeout.ms` | Upper bound on entire send-including-retries lifecycle | — |
| `request.timeout.ms` | Upper bound on one single request/response | — |
| `max.block.ms` | Upper bound on `send()` blocking when buffer memory is full | — |
| `enable.idempotence` | Combined with `acks=all` + correct retries/in-flight config → exactly-once, in-order, no duplicates | — |
| `max.inflight.requests.per.connection` | Part of the idempotence guarantee combination | — |

## Explain it simply (the Feynman test)
**Serialization**: imagine mailing a letter — you can't put your thoughts directly in the mailbox, you have to write them down on paper first. Serialization is "writing your data down" into bytes so it can go through the wire; deserialization is the receiver "reading the letter" back into something meaningful. Both sides have to agree on the language the letter is written in, or the reader gets gibberish.

**Partitioning strategies**: think of a post office with several delivery trucks (partitions). If you want all mail for one person to arrive in the order it was sent, you always put it on the *same truck* (key-based hashing) — that's the only way to guarantee order. If you don't care about order and just want every truck equally loaded, you deal mail out round-robin, one truck at a time.

**Acknowledgment strategies**: it's the difference between (a) dropping a letter in a mailbox and walking away without checking anything (`acks=0`), (b) handing it to one postal worker and getting a "got it" receipt, even though it hasn't reached the sorting warehouse yet (`acks=1`), and (c) waiting until the letter is confirmed to be inside the warehouse *and* copied to backup shelves before you walk away (`acks=all`). Each step back buys more certainty the letter won't vanish, at the cost of standing around longer.

**Batching + linger.ms**: it's like waiting at a bus stop. `batch.size` is "the bus leaves once it's full"; `linger.ms` is "the bus also leaves after N minutes even if it's not full, so passengers don't wait forever." With `linger.ms=0`, the bus leaves the instant the driver is free — even with just one passenger aboard.

## First-principles breakdown
**Claim**: `acks=all` is Kafka's strongest durability guarantee.

**Decompose.** What does "durable" actually require at the hardware/network level? A message is durable once it's written to storage media that will survive the failure of any single machine. `acks=all` achieves this *only if* the in-sync-replica set actually spans multiple physically independent brokers (ideally different racks/availability zones) — if `min.insync.replicas=1` (the default), "all in-sync replicas" can mean just the leader itself, and the guarantee silently degrades to the same durability profile as `acks=1`. So the real guarantee isn't a property of `acks=all` alone — it's a property of the *combination* `acks=all` + `min.insync.replicas ≥ 2` + a replication factor that actually places those replicas on independently-failing hardware.

**Ground truths this depends on**: (1) a write acknowledged by a broker before an `fsync` to durable storage can still be lost if that broker crashes immediately after acking but before the OS page cache is flushed to disk — Kafka's durability here relies on replication substituting for per-write fsync, not on fsync itself (Kafka historically relies on OS-level flushing and replication rather than forcing an fsync on every write, which is the deliberate throughput/durability tradeoff baked into the design); (2) "in-sync" is a liveness/lag threshold (controlled by `replica.lag.time.max.ms` from chapter 2), not a guarantee of byte-for-byte catch-up at the instant of acknowledgment — a replica can be "in sync" by Kafka's bookkeeping while still a few messages behind in extreme cases around leader election; (3) network partitions can let a producer believe a write succeeded (ack received) while a subsequent, rare combination of leader failure and incomplete ISR convergence still loses data — this is why `acks=all` is a *strong* guarantee, not an absolute one.

**Rebuild in plain language**: durability in Kafka isn't a single on/off switch — it's a chain of configuration decisions (replication factor, `min.insync.replicas`, `acks`) that all have to be set consistently, or the weakest link decides the actual guarantee you get, regardless of what the strongest-sounding individual setting implies.

**Boundary condition the source doesn't dwell on**: the chapter correctly flags that `min.insync.replicas=1` can make `acks=all` behave like `acks=1`, but doesn't explicitly state the inverse risk: even with `min.insync.replicas` properly raised, `acks=all` still doesn't protect against *correlated* failures (e.g., a whole-rack power outage taking out the leader and every in-sync follower simultaneously) unless replicas are physically/topologically diversified — a fact that becomes architecturally relevant once you design for cross-AZ or cross-datacenter durability (a topic for later chapters).

## Visual representation

![Figure 3.1 — Producer send workflow](../Kafka%20for%20Architects/Images/Ch3-Figure-3.1-producer-send-workflow.png)
*Figure 3.1 (source). Simplified workflow of message transmission by a producer: serialize → select partition → batch → send → ack/retry.*

![Figure 3.2 — Protocol version selection](../Kafka%20for%20Architects/Images/Ch3-Figure-3.2-protocol-version-selection.png)
*Figure 3.2 (source). Client and broker negotiate the highest mutually compatible API version before communicating.*

![Figure 3.3 — Client application structure](../Kafka%20for%20Architects/Images/Ch3-Figure-3.3-client-application-structure.png)
*Figure 3.3 (source). A typical client microservice: externalized config, Kafka client lib, serialization lib, other libs, application code.*

![Figure 3.4 — Client requests and data replication](../Kafka%20for%20Architects/Images/Ch3-Figure-3.4-client-requests-replication.png)
*Figure 3.4 (source). The same broker process serves producer/consumer requests and inter-broker replication traffic.*

![Figure 3.5 — Listener ports](../Kafka%20for%20Architects/Images/Ch3-Figure-3.5-listener-ports.png)
*Figure 3.5 (source). Internal, external, and inter-broker clients each connect through a different port/listener.*

![Figure 3.6 — Metadata caching](../Kafka%20for%20Architects/Images/Ch3-Figure-3.6-metadata-caching.png)
*Figure 3.6 (source). The producer refreshes its broker↔partition-leader metadata cache every `metadata.max.age.ms` (default 5 minutes).*

![Figure 3.7 — Producer message-sending workflow](../Kafka%20for%20Architects/Images/Ch3-Figure-3.7-producer-send-workflow-full.png)
*Figure 3.7 (source). The full 9-step send algorithm, including the retry/ack decision branches.*

![Figure 3.8 — Draft diagram for producer services](../Kafka%20for%20Architects/Images/Ch3-Figure-3.8-draft-diagram-producer-services.png)
*Figure 3.8 (source). The Customer 360 ODS team's hand-drawn documentation of topic, key, format, partitioning, and client.id for each producer service.*

```mermaid
flowchart LR
    A[Application code] --> B[Serializer\nkey + value → bytes]
    B --> C{Partitioner\nkey hash / sticky / round-robin}
    C --> D[Per-partition batch\nin producer memory]
    D -->|batch.size full OR linger.ms elapsed| E[Send to partition leader]
    E --> F{Broker response}
    F -->|acks=0: none awaited| G[Considered sent]
    F -->|acks=1: leader write only| G
    F -->|acks=all: ISR replication done| G
    F -->|error, retriable| H[Retry batch\nuntil retries/timeout exhausted]
    H --> E
    F -->|error, non-retriable| I[Exception thrown to app]
```

## Worked example — built directly in your vault
The chapter's own configuration listings are directly runnable as a Java producer `.properties` file. Reproduced (with the team's full Customer 360 decisions from 3.1.6, 3.2.2, and 3.2.4 combined into one coherent config, plus the batching/timeout defaults from 3.2.5) at:
`Claude Notes/Sources/Kafka for Architects/Examples/Ch3-producer-config-example.properties`

## Real-world implementation guide
1. **Decide your durability requirement first, independent of Kafka.** Can you tolerate losing the last few seconds of unacknowledged writes if a broker dies? If no (financial, compliance, or "source of truth" data — like Customer 360 profile updates), start from `acks=all` and raise `min.insync.replicas` to at least 2. If yes (metrics, logs, best-effort telemetry), `acks=1` or even `acks=0` may be fine and buys you latency.
2. **Pick your partitioning strategy from your ordering requirement, not from load-balancing instinct.** If any consumer logic depends on "updates for entity X arrive in the order they were sent," you must key by that entity's ID. If there's no such dependency, round-robin (or the no-key sticky default) gives better load distribution.
3. **Size `buffer.memory` and `batch.size` to your actual throughput**, not the defaults blindly — the 16 KB default batch size is conservative for high-throughput producers; benchmark before changing.
4. **Set a meaningful, prefixed `client.id` per service** before anything goes near production — retrofitting this after an incident, when you need to trace "who sent this bad message," is much harder.
5. **Turn on `enable.idempotence=true`** unless you have a specific reason not to — it closes the duplicate/reordering gap described in 3.2.5 essentially for free in modern Kafka versions.
6. **Document serializer choice and partitioning strategy somewhere consumer teams can see it** (AsyncAPI, a wiki page, whatever your org uses) — Kafka itself enforces nothing here, so a silent mismatch is a silent outage waiting to happen.

Checklist for this week:
- [ ] Confirm current `acks` and `min.insync.replicas` values for every production topic that matters.
- [ ] Confirm every producer has a real, prefixed `client.id`.
- [ ] Confirm `enable.idempotence` is on where it should be.
- [ ] Confirm partitioning keys match actual ordering requirements, not just "whatever field was convenient."

## What the source doesn't tell you — community perspective (2024-2025)
1. **`enable.idempotence=true` became the real Kafka default long before this book's edition implies**, and modern client versions (since Kafka 3.0) set `acks=all` and `retries=MAX_INT` automatically *once idempotence is enabled* — many teams in community discussions report being surprised that "explicitly setting acks=1 for speed" silently gets overridden or conflicts with idempotence requirements (idempotent producers require `acks=all`). Always check your actual effective config, not just what you think you set.
2. **`linger.ms=0` is frequently called out as a default worth changing** in high-throughput pipelines — multiple Confluent/community blog posts and conference talks on producer tuning recommend `linger.ms` in the 5-100ms range plus a larger `batch.size` (often 32KB-64KB or higher) for substantial throughput gains with minimal added latency, especially when compression is enabled (compression works much better on larger batches).
3. **Sticky partitioning (the `UniformStickyPartitioner` default since Kafka 2.4+/3.x) is a relatively recent change** that surprised teams used to the older round-robin-without-key default — community threads note it can cause momentary load imbalance under low-traffic conditions because a producer "sticks" to one partition until a batch fills, which takes longer when traffic is light.
4. **A commonly reported production pitfall**: setting `max.in.flight.requests.per.connection > 5` with idempotence enabled is explicitly disallowed/limited by newer client versions, since ordering-with-retries guarantees only hold up to that cap — teams who bump this value for "more parallelism" without checking idempotence compatibility have hit silent ordering bugs.
5. **On the ones-origin-tracking pitfall (3.2.6)**: community guidance converges on using Kafka message **headers** for producer-identity/tracing (as the book recommends) combined with distributed tracing standards (e.g., W3C Trace Context propagated via headers) rather than inventing a bespoke header scheme — this keeps the pattern interoperable with broader observability tooling.

## Deeper commentary — how this applies to your setup specifically
Open question for you: which of your own producer applications (if any) currently run with default `acks`/`linger.ms`/`batch.size` settings without anyone having deliberately chosen them? This chapter's core lesson is that these are architecture decisions, not implementation details — worth auditing your real producers against the checklist above.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Audit production topics for `acks` + `min.insync.replicas` alignment with actual durability needs.
- [ ] Verify every producer sets a real `client.id` with a stable logical-name prefix.
- [ ] Confirm `enable.idempotence=true` is active where exactly-once/ordered delivery matters.
- [ ] Review partitioning keys against actual ordering requirements.
- [ ] Document serializer/deserializer and partitioning decisions somewhere the consumer team can see them.

## Questions / things to decide for your own vault
- Do you want a standing "producer config review" checklist template built from the Real-world implementation guide above, reusable across projects?
- Should the Customer 360 ODS case study get its own standalone tracking note across chapters 3/4/6/7/8/9, given how much it recurs?

## Practice
- Exercises: [[Chapter 3 - Exercises]] · Answers: [[Chapter 3 - Exercises - Answers]]
- Quiz: [[Chapter 3 - Quiz]] · Answers: [[Chapter 3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3 - First-Principles Assignments]] · Answers: [[Chapter 3 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
(No verifiable, directly relevant video found in this pass — omitted rather than fabricated. The author's own talks could be searched for separately if desired.)

## Sources (external, beyond the original material)
- [Kafka Protocol Guide](https://kafka.apache.org/protocol.html) — official wire-protocol reference, cited by the chapter.
- [Kafka Listeners — Explained](https://www.confluent.io/blog/kafka-listeners-explained/) — Confluent blog, cited by the chapter, on internal/external/inter-broker listener setup.
- [Kafka Producer Configuration Reference for Confluent Platform](https://docs.confluent.io/platform/current/installation/configuration/producer-configs.html) — cited by the chapter, full producer config parameter reference.
- [Kafka Acks Explained](https://betterprogramming.pub/kafka-acks-explained-c0515b3b707e) — cited by the chapter, on acknowledgment-mode tradeoffs.
- [Understanding Kafka partition assignment strategies and how to write your own custom assignor](https://medium.com/streamthoughts/understanding-kafka-partition-assignment-strategies-and-how-to-write-your-own-custom-assignor-ebeda1fc06f3) — cited by the chapter.
- [Spring for Apache Kafka](https://spring.io/projects/spring-kafka) — cited by the chapter.
- [Spring Cloud Stream](https://spring.io/projects/spring-cloud-stream) — cited by the chapter.

## Footnotes
(No separate numbered endnotes were found for this chapter in the source's end-of-book notes section — the chapter's own "Online resources" list above functions as its citation list and is reproduced in full.)

## Claude's pick — what I'd flag as most important
- The `acks=all` + `min.insync.replicas=1` interaction is the single most consequential — and most easily misunderstood — detail in the chapter: the name "all" overstates the guarantee unless you also raise `min.insync.replicas`.
- `enable.idempotence=true` plus `acks=all` plus correct in-flight-request limits is effectively "the right default" for most serious production producers, and should be treated as the starting point, not an advanced option.
- Sticky partitioning (no key → single-partition-per-batch, rotating) is a behavior change from older Kafka versions that's easy to miss if you learned Kafka from older material — worth double-checking against whatever Kafka version you actually run.

## Related
- Previous: [[Chapter 2 - Kafka cluster data architecture]]
- Next: [[Chapter 4 - Creating consumer applications]]
- MOC: [[Kafka for Architects - MOC]]
