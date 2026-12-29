---
title: "Chapter 6 — Quiz"
tags: [book-notes, kafka, practice, quiz]
---

# Chapter 6 — Quiz

Related note: [[Chapter 6 - Defining data contracts]] · Answers: [[Chapter 6 - Quiz - Answers]]

## Medium

**M1.** What does Kafka's Schema Registry primarily provide to producers and consumers?
A. Automatic correction of malformed messages before they reach the broker
B. A versioned, centrally accessible way to look up and validate schema structure
C. Guaranteed message ordering across multiple topics
D. Encryption of message payloads in transit

**M2.** According to the chapter, where does schema validation actually happen in a Kafka system using Schema Registry?
A. Entirely on the Kafka broker, before the message is appended to the log
B. Split evenly between the broker and the client
C. Entirely on the client side (producer and consumer)
D. Inside the `_schemas` topic itself via a compaction hook

**M3.** A fact event (Event-Carried State Transfer) is best described as:
A. An event containing only the fields that changed
B. An event containing the entity's complete current state, regardless of what changed
C. An event that is never persisted, only streamed
D. An event that combines several smaller events into one

**M4.** Under the default Schema Registry compatibility mode (BACKWARD), which side of an integration is upgraded first?
A. The producer
B. Neither — both must upgrade simultaneously
C. The consumer
D. Whichever side registers the new schema first

**M5.** What is a Kafka "subject," as the term is used by Schema Registry?
A. The Kafka topic's partition count
B. The domain/type of an event that is versioned and whose compatibility rules are managed
C. The consumer group ID associated with a topic
D. The business analyst responsible for the event's definition

**M6.** Which of these is explicitly listed as a drawback of delta events in the chapter?
A. They cannot be serialized in Avro
B. Consumers must apply events in sequence to reconstruct current state, since no single event carries full state
C. They always require a schema per combination of changed attributes
D. They cannot be used with compacted topics

## Hard

**H1.** A producer sends an `Order` message using `TopicNameStrategy` to a topic called `ORDERS`. A separate team registers the exact same `com.example.Order` schema against a different topic, `ARCHIVE`. What happens to the two subjects created in Schema Registry?
A. They are merged into a single subject because the schema is identical
B. Two fully independent subjects (`ORDERS-value` and `ARCHIVE-value`) are created and evolve separately
C. Registration against `ARCHIVE` is rejected because the schema is already registered elsewhere
D. The second registration silently aliases to the first subject's version history

**H2.** A team needs three different event types (`OrderCreated`, `OrderShipped`, `OrderCancelled`) to land in the same Kafka topic so a downstream consumer can process them in guaranteed order per order ID. Which subject-naming strategy combination is required, and what must also be true of the message key?
A. TopicNameStrategy; the key can be anything, since topic order is already guaranteed
B. RecordNameStrategy or TopicRecordNameStrategy; the key must be the order ID for all three event types
C. TopicNameStrategy; the key must be a randomly generated UUID per message
D. RecordNameStrategy; no key is needed since RecordNameStrategy guarantees global ordering automatically

**H3.** Under FORWARD compatibility, a new schema version removes an optional field `discountCode` (which had a default) and adds a new mandatory field `taxRegion`. Is this schema version change forward compatible, and why?
A. Yes — removing an optional field and adding any field are both explicitly allowed under FORWARD compatibility
B. No — adding a mandatory field with no default breaks forward compatibility, since old consumers can process unknown new fields but the field itself still must be addable under the mode's defined rules, and removing an optional field is fine, but the combination still needs validation per field, not per version
C. No — FORWARD compatibility never allows removing any field, optional or not
D. Yes — FORWARD compatibility ignores mandatory fields entirely since old consumers can't see them anyway

**H4.** Why does the chapter recommend turning off automatic schema registration (`auto.register.schemas=false`) in a production system?
A. Automatic registration is slower and adds network latency to every produce call
B. Automatic registration lets an unreviewed, potentially wrong schema become the source of truth the moment the first producer sends a message, bypassing controlled release review
C. Automatic registration is incompatible with the Avro format
D. Automatic registration disables the `_schemas` topic's compaction

**H5.** Which statement correctly distinguishes atomic events from composite events, per the chapter's discussion of the `UserProfile`/`SocialAccount` example?
A. Atomic events are always smaller in byte size than composite events, with no other meaningful difference
B. Composite events bundle multiple related entity changes into one event to avoid consumer-side ordering/correlation problems; atomic events are fine-grained and risk arriving out of order relative to events they logically depend on
C. Atomic events guarantee delivery order across channels, while composite events do not
D. Composite events can only be used with Protobuf; atomic events require Avro

**H6.** A consumer receives a message that fails to deserialize against the schema fetched from the registry (a "poison pill"), and the exception is left uncaught. What does the chapter say happens next, assuming the consumer restarts automatically?
A. Kafka automatically skips the bad message and advances the offset
B. The consumer's offset was never committed, so on restart it re-reads and re-fails on the same message, repeating indefinitely
C. The Schema Registry quarantines the message and prevents it from being re-delivered
D. The broker deletes the malformed message from the topic to allow progress

## Very Hard

**VH1.** A subject has gone through schema versions V1 through V6 under default (non-transitive) BACKWARD compatibility. Each individual version change (V1→V2, V2→V3, …, V5→V6) was independently verified compatible with its immediate predecessor. Which statement is necessarily true?
A. V6 is guaranteed to be compatible with V1, since compatibility is transitive by construction
B. V6 is only guaranteed to be compatible with V5; compatibility with V1-V4 was never checked unless BACKWARD_TRANSITIVE was used
C. V6 is guaranteed incompatible with V1, since six versions is beyond the default compatibility window
D. The Schema Registry automatically upgrades non-transitive checks to transitive after five versions

**VH2.** The chapter's first-principles material (and this note's own breakdown) argues that compatibility-mode checks are "syntactic, not semantic." Which scenario below best illustrates a change that would pass every standard compatibility mode's checks while still silently breaking the business meaning of the data?
A. Renaming a field from `zip` to `postalCode` — rejected outright by every mode, so this is a syntactic failure, not a semantic one
B. Adding a required field with no default — rejected outright by every mode for a structural reason
C. Keeping a field's name and type identical (e.g. `score: int`) across versions, while silently redefining what the number represents (e.g. "credit score" becomes "engagement score")
D. Deleting a required field with no default — rejected for a structural reason, unrelated to semantics

**VH3.** A compacted topic (`CUSTOMER_PROFILES`) needs to migrate to an incompatible schema version, using the MigrationService pattern from Figure 6.17. Which single implementation mistake would most likely cause silent, hard-to-detect data corruption rather than an obvious failure?
A. The MigrationService crashing partway through and needing a restart
B. The MigrationService failing to preserve the original message keys during the transform, breaking log compaction's ability to correctly collapse records for the same entity
C. The MigrationService logging verbosely during migration
D. The MigrationService using a different consumer group ID than the original consumers

**VH4.** Kafka Streams applications, per current Confluent guidance (not stated in the book itself), are restricted to which compatibility mode, and why?
A. FORWARD only, because Streams apps always upgrade producers before consumers
B. BACKWARD only, because a Streams app must be able to read both new input records and its own existing changelog/state-store data written under the old schema, forcing the consuming side to always upgrade first
C. NONE only, because Streams applications manage their own internal schema versioning outside Schema Registry
D. FULL only, because Streams apps are both producer and consumer simultaneously

**VH5.** Combining this chapter's event-granularity material (6.2.2/6.2.3) with Chapter 4's consumer-group partition assignment: a team wants strict per-order event ordering across `OrderCreated`, `OrderShipped`, and `OrderCancelled` (three atomic event types in one polyglot topic, keyed by order ID) consumed by a group with 3 consumer instances and 6 partitions. What must additionally be true for ordering to actually be preserved end-to-end?
A. Nothing further — keying by order ID alone is sufficient regardless of partition assignment
B. All three event types for a given order ID must hash to the same partition (guaranteed by using the same key), and that partition must be processed by a single consumer instance at a time — true under normal (non-rebalancing) operation, but a rebalance mid-processing could briefly risk reordering if offsets aren't committed carefully
C. The topic must have exactly 3 partitions to match the 3 consumer instances, or ordering is impossible
D. Ordering across event types is never possible in Kafka regardless of keying, since Kafka only guarantees intra-partition ordering for a single producer's sends, not across types
