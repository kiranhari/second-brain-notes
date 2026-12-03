---
title: "Chapter 12 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 12
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 12 - Quiz

Multiple choice. No answers here, check [[Chapter 12 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 12 - Stream Processing]].

## Medium

**M1.** Per the chapter, what is an event in stream processing?
A. A database transaction that spans multiple tables
B. A small, immutable, timestamped record of something that happened
C. A scheduled batch job's output file
D. A network packet captured for debugging

**M2.** What is the main difference between load balancing and fan-out when multiple consumers read a topic?
A. Load balancing delivers each message to one consumer; fan-out delivers each message to every consumer
B. Fan-out is only used with a single consumer
C. Load balancing requires a log-based broker; fan-out does not
D. There is no real difference, only naming

**M3.** Per the chapter, why can't a traditional AMQP/JMS-style broker support replaying old messages?
A. Because messages are deleted once acknowledged, leaving nothing to replay
B. Because such brokers don't support acknowledgments at all
C. Because replay requires a distributed transaction
D. Because AMQP does not support multiple consumers

**M4.** What does an offset represent in a log-based message broker like Kafka?
A. The total number of topics in the cluster
B. A monotonically increasing per-partition sequence number tracked per consumer
C. The physical disk location of the broker's configuration file
D. A measure of clock skew between producer and consumer

**M5.** Per the chapter, what problem does change data capture (CDC) solve that dual writes cannot?
A. It eliminates the need for a database entirely
B. It gives the database a single, authoritative write order that every downstream consumer applies identically, avoiding the race condition dual writes create
C. It makes every write synchronous across all systems
D. It removes the need for message brokers

**M6.** What is log compaction, per the chapter?
A. Compressing every message with gzip before storage
B. Keeping only the most recent event per key and discarding older ones for that key
C. Merging two separate topics into one
D. Deleting an entire topic after a fixed retention period

## Hard

**H1.** Per the chapter, why does combining load balancing with message redelivery risk reordering messages?
A. Because load balancing and redelivery are incompatible and cannot be used together
B. Because a redelivered message, originally meant for a crashed consumer, may be redelivered to a different consumer that has already processed later messages
C. Because redelivery always happens before any message is processed
D. Because Kafka forbids redelivery by design

**H2.** Per the chapter, why does the outbox pattern avoid the dual-write problems while still technically performing two writes?
A. Because both writes land in the same database, inside a single atomic transaction, rather than in two independently-ordered systems
B. Because the outbox table is never actually written to
C. Because outbox writes are asynchronous and therefore risk-free
D. Because the outbox pattern eliminates the second write entirely

**H3.** Per the chapter, why is a stream-table join's "window" conceptually different from a stream-stream join's window?
A. A stream-table join has no window of any kind
B. The table side of a stream-table join conceptually reaches back to the beginning of time, since any historical update is still relevant, unlike a stream-stream join's bounded time window
C. A stream-table join only works within a single one-second window
D. Stream-table joins never use windows, only stream-stream joins do

**H4.** Per the chapter, why does measuring request rate by processing time (rather than event time) make a stream processor's restart look like a traffic spike?
A. Because restarts always double the real traffic
B. Because the backlog accumulated during the outage gets rapidly processed in a short burst of real time, which processing-time measurement mistakes for a genuine increase in event arrival rate
C. Because event time and processing time are always identical in practice
D. Because restarts reset all timestamps to zero

**H5.** Per the chapter, why is "effectively-once" a more accurate term than "exactly-once" for stream processing fault tolerance?
A. Because messages are literally guaranteed to be processed exactly one time, with no exceptions
B. Because a message may actually be processed more than once (e.g., after a retry), but the externally visible effect is made indistinguishable from single processing
C. Because exactly-once semantics are mathematically impossible under all circumstances
D. Because "effectively-once" refers to a different, unrelated guarantee about network delivery

## Very Hard

**V1.** Per the chapter's table–table join example (posts joined with follows to build a home timeline), what does the product-rule analogy (u·v)′ = u′v + uv′ actually describe?
A. That the stream of changes to a materialized join is produced by joining each side's changes against the other side's current state
B. That stream joins require calculus to implement in practice
C. That table-table joins cannot be maintained incrementally
D. That u and v must be numerically differentiable functions

**V2.** A team relies on idempotent writes (using a persisted message offset) to achieve fault tolerance in their stream processor. Per the chapter, what hidden assumption would break this guarantee if violated?
A. That the processor never needs to restart
B. That a retried task replays the exact same messages in the exact same order, that processing is deterministic, and that no other node concurrently mutates the same state
C. That the broker is AMQP-based rather than log-based
D. That all consumers belong to the same consumer group

**V3.** Per the chapter, why does CDC typically allow log compaction to discard old versions of a record, while event sourcing typically does not?
A. Because event sourcing does not use logs at all
B. Because a CDC event usually carries a full replacement value per key, making the latest event sufficient, while an event-sourced event usually expresses intent, requiring the full history to reconstruct current state
C. Because CDC events are always smaller in size than event-sourced events
D. Because log compaction is only supported by AMQP brokers, not log-based ones
