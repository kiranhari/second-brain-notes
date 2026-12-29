---
tags: [book-notes, kafka, quiz, answers]
---

# Chapter 3 — Quiz — Answers

Related note: [[Chapter 3 - Kafka clients and message production]] · Questions: [[Chapter 3 - Quiz]]

## Medium

**M1. A. 0 ms** — `linger.ms` defaults to 0, meaning the batch is sent as soon as the sender thread is available, with no deliberate accumulation wait. B/C are plausible-sounding nonzero values some teams tune to, but not the default. D confuses `linger.ms` with `batch.size`'s unit.

**M2. B. Name-value configuration parameters** — the chapter's explicit design philosophy: client behavior is customized through configuration, not code changes. A, C, and D describe real mechanisms elsewhere in software but are not how the Kafka client library itself exposes tuning.

**M3. B. One or more initial brokers the client connects to for cluster metadata** — the client connects to one of these (randomly, if several are given) and receives back the full broker/listener metadata appropriate to the port used. A overstates it (the client doesn't need every partition leader listed up front). C confuses it with `inter.broker.listener.name`. D describes consumer-group coordination, covered in chapter 4.

**M4. C. `StringSerializer`** — matches plain string values directly. A is for raw bytes, B and D are for integer/long primitives, not strings.

**M5. B. 16 KB** — explicitly stated as the default maximum batch size. A and C are plausible "tuned" values, not the default; D is too small and not mentioned in the text.

## Hard

**H1. B. The leader acknowledges the write, then crashes before replicating it to any follower** — this is exactly the `acks=1` failure mode described: the leader confirms receipt before replication completes in the background, so a leader crash before replication finishes physically loses the message despite a successful ack. A is a pre-send failure, unrelated to the acks setting. C is a consumer-side concern, not a producer durability issue. D isn't how `acks=1` risk is framed in the text (followers may exist but simply haven't replicated yet).

**H2. C. Sends each batch to one partition, then rotates to a different partition for the next batch** — this is the explicit sticky-partitioning behavior described for `UniformStickyPartitioner` when no key is present. A is wrong (it doesn't pin to only partition 0). B describes something Kafka doesn't do. D describes the *round-robin* partitioner, a different, explicitly-configured strategy.

**H3. B. `enable.idempotence=true` with `acks=all` and correctly configured retries/in-flight limits** — stated directly in 3.2.5 as the combination required for exactly-once, in-order, duplicate-free delivery. A is the opposite of durable/ordered. C and D address batching/traceability, not the delivery-guarantee mechanism.

**H4. C. Because the acknowledgment only waits for in-sync replicas, not literally all replicas, so lagging followers are not waited for** — the text explicitly calls the name "all" "a bit misleading" for this exact reason. A is false (acks=all and acks=-1 are the same value, not a deprecation relationship). B is the opposite of the actual behavior. D is false — replication still happens, just not waited on for lagging followers.

**H5. B. It specifies the addresses returned to a connecting client, which may differ from what the broker binds to internally, chosen based on the port the client connected through** — exactly how Figure 3.5 and the surrounding text describe it (connect on 9092 → EXTERNAL addresses; connect on 9093 → INTERNAL addresses). A confuses it with `inter.broker.listener.name`. C and D are unrelated properties.

## Very Hard

**VH1. B. When the in-sync replica set, at acknowledgment time, consists only of the leader itself** — with `min.insync.replicas=1`, the leader alone satisfies the ISR requirement, so `acks=all` can acknowledge after only the leader has the write — functionally identical risk profile to `acks=1` in that moment. A overstates the guarantee (the chapter explicitly says lagging followers outside the ISR aren't waited for, regardless of replication factor). C is a real best practice but not what creates this specific equivalence — idempotence affects duplicate/ordering guarantees, not this particular ISR-size issue. D is unrelated.

**VH2. B. The message is lost because it never left producer memory as a durable write; recovery is the client application's responsibility, not Kafka's** — directly stated in 3.2.5: unsent batches are lost on a client crash, and handling that situation is explicitly the client's responsibility. A, C, and D all invent recovery mechanisms the chapter does not describe; Kafka has no visibility into data that never reached a broker.

**VH3. A. Because per-partition ordering only applies to... messages arriving at the broker in whatever order they are received, not a guarantee of cross-producer chronological ordering** — the chapter states Kafka preserves the order messages are *appended* to a partition, but with multiple producers writing concurrently, network timing determines arrival order at the broker, which need not match the producers' individual send-time order. B, C, and D all misstate Kafka's actual partition-ordering mechanics.

**VH4. B. The client library catches the resulting temporary error, fetches fresh metadata immediately (ahead of the 5-minute cache window), and resends the batch to the newly elected leader** — explicitly described: the error is "swiftly addressed by the client library, which fetches the latest metadata from the broker and resends the batch to the newly selected leader," logged as informational, not an immediate failure. A contradicts the described automatic recovery. C ignores the described immediate (not scheduled) refresh-on-error behavior. D invents a ZooKeeper-to-producer notification path not described in the chapter.

**VH5. B. Because the overall retry lifecycle is actually bounded by timeout properties such as `delivery.timeout.ms`, which can cause the producer to give up well before the retry count is exhausted** — the chapter explicitly notes the huge default `retries` value "doesn't imply that the client will retry indefinitely; rather... timeout properties should be employed," with `delivery.timeout.ms` as the real outer bound on the whole send lifecycle. A, C, and D all misstate or invent constraints not described in the text.
