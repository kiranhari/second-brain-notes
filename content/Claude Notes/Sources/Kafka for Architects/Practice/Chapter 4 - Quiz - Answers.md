---
title: "Chapter 4 — Quiz — Answers"
tags: [book-notes, kafka, quiz]
---

# Chapter 4 — Quiz — Answers

Source chapter: [[Chapter 4 - Creating consumer applications]]

## Medium

**M1.** **C) RangeAssignor.** Stated explicitly in section 4.2.9: "The default rebalance strategy, RangeAssignor, is an eager strategy." It's also the default `partition.assignment.strategy`.

**M2.** **B) `enable.auto.commit`.** Section 4.2.4: "This behavior is controlled by the enable.auto.commit configuration property." `auto.offset.reset` instead governs behavior when no committed offset exists.

**M3.** **C) It records the consumer's resume position — nothing about processing success.** Direct quote, section 4.2: "A commit just records your place in the stream (where to start next time); it does not acknowledge each message individually."

**M4.** **B) 7 days.** Section 4.3.5: `offset.retention.minutes` "defaults to a 7-day timeframe."

## Hard

**H1.** **C) The group leader, which is one of the consumers.** Section 4.2.3: the group leader (a consumer, not a broker) "calculates the assignment of partitions to consumers using a configured strategy, returning the assignment to the coordinator." The coordinator (a broker) only orchestrates and distributes; it doesn't compute the assignment itself in the classic protocol.

**H2.** **B) No rebalance occurs, since 20s < 30s session timeout.** Section 4.2.7: `session.timeout.ms` is the max time without a heartbeat before the coordinator considers the consumer dead. 20 seconds of silence is under the 30-second threshold, so the consumer is never marked unhealthy, and heartbeats resuming at 20s keep it in good standing. (Note this is a different mechanism from `max.poll.interval.ms`, which governs time between *polls*, not heartbeats — a hung heartbeat thread specifically is what `session.timeout.ms` covers.)

**H3.** **C) You may receive more than one message per key if compaction hasn't fully run yet.** Section 4.2.12, verbatim: "clients need to be mindful that compacted topics only guarantee that at least the most recent message for each key will be retained. You may also receive older messages for the same key if the log cleaner hasn't fully compacted the log yet." The client-side API is identical to a regular topic (ruling out A), and compacted topics are read normally by consumer groups (ruling out D).

**H4.** **B) RangeAssignor revokes and reassigns all partitions at once (eager); CooperativeStickyAssignor only revokes/reassigns the partitions that actually need a new owner.** Section 4.2.7 and 4.2.9: eager strategies are "stop-the-world" — full revoke-and-reassign; cooperative strategies adjust ownership only for the subset of partitions that need new owners, letting everything else keep running uninterrupted.

## Very Hard

**V1.** **B) The concept of a group leader.** Section 4.2.10, explicit: "there is no concept of a group leader in the new protocol." The coordinator still exists (now doing more work — computing assignments itself via server-side assignors), and heartbeats and assignment strategies both still exist, just restructured into the combined `ConsumerHeartBeat` API.

**V2.** **B) Message duplication, because the message will be reprocessed and the DB write repeated, since Kafka has no built-in distributed transaction spanning Kafka and an external system.** Section 4.3.7 states this exact ordering risk directly: "updating the database first but failing to commit the offsets afterward could result in message duplication." Kafka cannot prevent this on its own because "Kafka does not support distributed transactions" across itself and an external system — the fix requires idempotent writes or an external coordination mechanism, not a Kafka setting.

**V3.** **B) To tolerate occasional missed/delayed heartbeats (e.g., due to transient network or GC pauses) without falsely declaring a healthy consumer dead.** Section 4.2.7: `session.timeout.ms` "must be set higher than heartbeat.interval.ms, typically three times higher, ensuring the broker receives at least one heartbeat out of three attempts." The 3x margin exists specifically so a single missed heartbeat (transient blip) doesn't itself trigger an unnecessary rebalance.
