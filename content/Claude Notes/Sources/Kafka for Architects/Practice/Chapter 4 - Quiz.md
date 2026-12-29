---
title: "Chapter 4 — Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 4 — Quiz

Source chapter: [[Chapter 4 - Creating consumer applications]]
Answers: [[Chapter 4 - Quiz - Answers]]

## Medium

**M1.** What is the default partition assignment strategy in Kafka?
A) RoundRobinAssignor
B) StickyAssignor
C) RangeAssignor
D) CooperativeStickyAssignor

**M2.** Which property controls whether a consumer commits offsets automatically on a timer?
A) `auto.offset.reset`
B) `enable.auto.commit`
C) `offset.retention.minutes`
D) `fetch.min.bytes`

**M3.** What does committing an offset actually guarantee, per the chapter?
A) The message was successfully fully processed
B) The message will never be redelivered under any circumstance
C) It records the consumer's resume position — nothing about processing success
D) The message has been deleted from the partition

**M4.** By default, how long does the broker retain committed offsets for an inactive consumer group?
A) 24 hours
B) 7 days
C) 30 days
D) Indefinitely

## Hard

**H1.** In the standard (pre-KIP-848) rebalance protocol, which entity actually computes the partition assignment?
A) The group coordinator broker
B) ZooKeeper
C) The group leader, which is one of the consumers
D) Each consumer computes its own assignment independently

**H2.** A consumer group's `session.timeout.ms` is 30 seconds and `heartbeat.interval.ms` is 3 seconds. A consumer process hangs (no crash, no heartbeats) for 20 seconds, then resumes. What happens?
A) A rebalance is triggered because heartbeats stopped
B) No rebalance occurs, since 20s < 30s session timeout
C) The consumer is immediately removed from the group
D) `max.poll.interval.ms` forces an immediate rebalance

**H3.** Which statement about reading from a compacted topic is correct?
A) The consumer API must be different from reading a regular topic
B) You are guaranteed to receive exactly one message per key
C) You may receive more than one message per key if compaction hasn't fully run yet
D) Compacted topics cannot be read by consumer groups, only by explicit assignment

**H4.** Why does CooperativeStickyAssignor allow unaffected consumers to keep processing during a rebalance, while the default RangeAssignor does not?
A) CooperativeStickyAssignor doesn't use a group coordinator
B) RangeAssignor revokes and reassigns all partitions at once (eager); CooperativeStickyAssignor only revokes/reassigns the partitions that actually need a new owner
C) CooperativeStickyAssignor skips heartbeats entirely
D) There is no real difference; both behave identically

## Very Hard

**V1.** In the next-generation (KIP-848) consumer rebalance protocol, which of these is explicitly eliminated compared to the classic protocol?
A) The group coordinator
B) The concept of a group leader
C) Heartbeats
D) Partition assignment strategies entirely

**V2.** A consumer writes to an external database and then commits the Kafka offset. The process crashes after the DB write succeeds but before the commit completes. What is the correct characterization of the resulting failure mode, and why can't Kafka alone prevent it?
A) Data loss, because Kafka has no way to retry an uncommitted offset
B) Message duplication, because the message will be reprocessed and the DB write repeated, since Kafka has no built-in distributed transaction spanning Kafka and an external system
C) No failure occurs, because Kafka guarantees exactly-once delivery by default
D) The consumer group is permanently stuck and requires manual offset reset

**V3.** Why must `session.timeout.ms` typically be set to roughly 3x `heartbeat.interval.ms` rather than just slightly more than one heartbeat interval?
A) It's an arbitrary Kafka convention with no functional reason
B) To tolerate occasional missed/delayed heartbeats (e.g., due to transient network or GC pauses) without falsely declaring a healthy consumer dead
C) Because the group leader needs 3 heartbeats to compute an assignment
D) Because brokers only check heartbeats every third interval
