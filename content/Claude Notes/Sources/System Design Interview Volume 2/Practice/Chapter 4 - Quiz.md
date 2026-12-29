---
title: "Chapter 4 — Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 4 — Quiz

Multiple choice, 4 options each. No answers in this file. Answers: [[Chapter 4 - Quiz - Answers]]

## Medium

**M1.** What is a partition's "offset"?
A. The number of replicas for that partition
B. A message's position within its partition
C. The broker ID hosting the partition's leader
D. The size in bytes of the partition's active segment

**M2.** Why does the chapter recommend a write-ahead log (WAL) over a database for message storage?
A. Databases cannot store text data
B. The workload is predominantly sequential read/write with no update/delete, which a WAL serves more efficiently than a general-purpose database
C. WALs are required by law for financial data
D. Databases cannot be replicated

**M3.** Within a single consumer group, what constraint ensures per-partition message ordering is preserved even with multiple consumers reading in parallel?
A. Each consumer must read every partition
B. A single partition can only be consumed by one consumer within that group at a time
C. All consumers in a group must use the same offset
D. Partitions are reassigned every second

**M4.** Why does the chapter favor the pull model over the push model for consumers?
A. Push is technically impossible to implement
B. Pull lets consumers control their own consumption rate, avoiding overwhelming slower consumers and supporting both real-time and batch consumption styles
C. Pull guarantees exactly-once delivery automatically
D. Push requires more network bandwidth in all cases

## Hard

**H1.** What does ACK=1 mean, and what is its specific failure mode?
A. The producer waits for all ISR members; no failure mode exists
B. The producer is acknowledged once the leader persists the message; if the leader fails before any follower replicates it, the message is lost
C. The producer never waits for any acknowledgment and never retries
D. The consumer acknowledges receipt, not the producer

**H2.** Why is "reducing the number of partitions is not a shortcut to reclaiming storage space" true, according to the chapter?
A. Partitions cannot be removed under any circumstances
B. A decommissioned partition must remain readable until its retention period expires, since consumers may still need to read data from it
C. Reducing partitions always increases the total data stored
D. Partition count has no relationship to storage at all

**H3.** Why does the chapter recommend temporarily over-provisioning replicas when adding a new broker, rather than immediately redistributing them?
A. To avoid a window where a partition has fewer durable copies than its configured minimum during the transition
B. Over-provisioning is required by the coordination service's API
C. It permanently increases the replica count for all partitions
D. It eliminates the need for a controller to manage the process

## Very Hard

**V1.** Why does the chapter explicitly distinguish at-least-once delivery (duplicates possible, no loss) from exactly-once (neither duplicates nor loss), given that at-least-once plus consumer-side deduplication might seem to achieve the same practical outcome?
A. They are identical in every respect; the distinction is purely terminological
B. At-least-once plus dedup depends on the downstream system supporting idempotent/dedup logic, which not all systems do; true exactly-once provides the guarantee natively, at significantly higher system cost and complexity
C. Exactly-once is only a marketing term with no technical meaning
D. At-least-once cannot be combined with deduplication under any circumstances

**V2.** The chapter notes that reading from the leader replica (rather than from ISRs generally) is usually fine because "the number of connections to the leader replicas is usually not large as long as a topic is not super hot." Under what condition would this reasoning specifically break down, independent of total system throughput?
A. When the topic has more partitions than consumers
B. When consumers are geographically distant from the leader's broker, making per-read latency the bottleneck rather than connection count or throughput
C. When ACK=0 is used
D. When the message key is absent

**V3.** Why does the chapter frame ISR-based acknowledgment levels (ACK=all/1/0) as a durability-vs-latency tradeoff rather than a simple "more replicas is always better" rule?
A. Because more replicas always strictly improves both durability and latency simultaneously
B. Because waiting for more replicas to confirm necessarily takes at least as long as the slowest required replica responds, so stronger durability guarantees are mechanically paid for with higher acknowledgment latency
C. Because replicas are not actually copies of the same data
D. Because only the leader replica is ever durable
