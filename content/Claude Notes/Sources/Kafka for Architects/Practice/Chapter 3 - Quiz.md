---
tags: [book-notes, kafka, quiz]
---

# Chapter 3 — Quiz

Related note: [[Chapter 3 - Kafka clients and message production]] · Answers: [[Chapter 3 - Quiz - Answers]]

## Medium

**M1.** What is the default value of `linger.ms`?
A. 0 ms
B. 5 ms
C. 100 ms
D. 16 KB

**M2.** Which property lets a producer customize behavior (e.g., batching, partitioning, retries) without changing application code?
A. Environment variables only
B. Name-value configuration parameters
C. A recompiled client library per environment
D. JVM command-line flags exclusively

**M3.** What does the `bootstrap.servers` property specify?
A. The final list of every partition leader in the cluster
B. One or more initial brokers the client connects to for cluster metadata
C. The brokers used only for replication
D. The consumer group coordinator's address

**M4.** Which serializer would you use to send a message value that is a plain string?
A. `ByteArraySerializer`
B. `IntegerSerializer`
C. `StringSerializer`
D. `LongSerializer`

**M5.** What is the default batch size (`batch.size`)?
A. 1 MB
B. 16 KB
C. 64 KB
D. 4 KB

## Hard

**H1.** A producer sets `acks=1`. Which failure scenario can still result in message loss even though the producer believes the message was delivered?
A. The producer's network connection drops before sending
B. The leader acknowledges the write, then crashes before replicating it to any follower
C. The consumer fails to commit its offset
D. The topic has no followers configured at all

**H2.** With no message key provided, what does the default `UniformStickyPartitioner` do?
A. Always sends every message to partition 0
B. Hashes a randomly generated key for every message
C. Sends each batch to one partition, then rotates to a different partition for the next batch
D. Distributes every individual message round-robin across all partitions

**H3.** Which combination of settings is required for Kafka's idempotent-producer guarantee (exactly-once, in-order, no duplicates) to hold, per the chapter?
A. `acks=0` and unlimited retries
B. `enable.idempotence=true` with `acks=all` and correctly configured retries/in-flight limits
C. `linger.ms=0` and `batch.size=16384`
D. A custom partitioner and `client.id` set to a UUID

**H4.** Why does the book describe `acks=all` as potentially misleading?
A. Because `acks=all` is deprecated in favor of `acks=-1`
B. Because the broker actually waits for every replica, in-sync or not, before acknowledging
C. Because the acknowledgment only waits for in-sync replicas, not literally all replicas, so lagging followers are not waited for
D. Because `acks=all` disables replication entirely

**H5.** What is the purpose of `advertised.listeners` as distinct from `listeners`?
A. It lists only the brokers used for inter-broker replication
B. It specifies the addresses returned to a connecting client, which may differ from what the broker binds to internally, chosen based on the port the client connected through
C. It is a deprecated alias for `bootstrap.servers`
D. It configures which serializer a client must use

## Very Hard

**VH1.** A topic has `replication.factor=3` and `min.insync.replicas=1`. A producer uses `acks=all`. Under what condition does this configuration provide essentially the same durability guarantee as `acks=1`?
A. Never — `acks=all` always waits for all three replicas regardless of `min.insync.replicas`
B. When the in-sync replica set, at acknowledgment time, consists only of the leader itself
C. Only if `enable.idempotence` is also set to false
D. Only during a planned broker restart

**VH2.** A producer application crashes after `send()` was called but before the batch containing that message was acknowledged. Which statement correctly describes the fate of that message and whose responsibility it is?
A. Kafka automatically recovers the message from the broker's write-ahead log on the next producer restart
B. The message is lost because it never left producer memory as a durable write; recovery is the client application's responsibility, not Kafka's
C. The consumer will detect the gap via offset tracking and request a resend from the producer
D. The message is retried automatically by ZooKeeper on the producer's behalf

**VH3.** Why does the chapter explain that multiple producers writing concurrently to the same partition can still produce an overall message order that doesn't match any single producer's send order, even though Kafka guarantees per-partition append ordering?
A. Because per-partition ordering only applies to a single producer's own messages as they interleave with writes from other producers arriving at the broker in whatever order they are received, not a guarantee of cross-producer chronological ordering
B. Because Kafka partitions are processed out of order internally
C. Because round-robin partitioning is always used when there are multiple producers
D. Because acks=0 is required whenever more than one producer writes to a topic

**VH4.** Combining `metadata.max.age.ms` (default 5 minutes) with a sudden partition-leadership change, what is the actual mechanism by which a producer recovers from sending to a broker that has lost leadership, rather than failing outright?
A. The producer discards the batch and logs a fatal error requiring manual restart
B. The client library catches the resulting temporary error, fetches fresh metadata immediately (ahead of the 5-minute cache window), and resends the batch to the newly elected leader
C. The producer waits exactly 5 minutes for the next scheduled metadata refresh before resending
D. ZooKeeper notifies the producer directly of the new leader's address

**VH5.** Why is raising `retries` to a very large value, by itself, insufficient to guarantee a producer will "never give up" on delivering a message?
A. Because `retries` is ignored unless `acks=0` is set
B. Because the overall retry lifecycle is actually bounded by timeout properties such as `delivery.timeout.ms`, which can cause the producer to give up well before the retry count is exhausted
C. Because Kafka brokers reject any retry count above 3
D. Because `retries` only applies to consumer applications, not producers
