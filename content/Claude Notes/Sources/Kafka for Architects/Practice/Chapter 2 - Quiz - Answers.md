---
title: "Chapter 2 - Quiz - Answers"
tags: [book-notes, kafka, practice, quiz, answers]
---

# Chapter 2 — Quiz: Answers

Answer key and explanations for [[Chapter 2 - Quiz]]. Back to chapter: [[Chapter 2 - Kafka cluster data architecture]].

## Medium

**M1. B** — The `⟨topic, partition, offset⟩` tuple (section 2.4.3) is the only identifier; Kafka doesn't generate a separate message UUID (A is wrong), the key alone isn't unique (C — multiple messages can share a key), and there's no "broker ID + sequence number" identifier scheme (D).

**M2. C** — Both default to 1 (section 2.3: "in the open source Apache Kafka, the default number of partitions is 1, and the default replication factor is also 1"). A/B/D invert or mix up the real defaults.

**M3. B** — Producers always talk to the partition's current leader (section 2.3.1); replication to followers happens asynchronously afterward. A, C, and D all describe mechanisms the book explicitly rules out.

**M4. B** — `min.insync.replicas` is the minimum ISR count (leader included) required for a write to succeed (section 2.3.1/2.3.2). A confuses it with a replica-count cap, C confuses it with a partition-count setting, and D describes something closer to ISR *membership* timing, not this setting itself.

**M5. C** — 7 days is the stated default (section 2.4.5). A and B are plausible-sounding but wrong numbers; D ignores that Kafka retention is time/size-bounded by default, not indefinite.

**M6. C** — A null value is explicitly defined as a tombstone marking the key for deletion (section 2.5.1). A is wrong — Kafka accepts null values in compacted topics by design. B and D describe behaviors never mentioned in the chapter.

## Hard

**H1. B** — This is exactly the scenario described in section 2.4.6: new messages may hash differently under the new partition count, while old messages stay put, risking split history for a key. A overstates Kafka's behavior (no automatic redistribution happens), C is false (Kafka does allow increasing partition count on a non-empty topic, just not decreasing it), and D incorrectly claims permanent key-to-partition stability which the chapter explicitly contradicts.

**H2. B** — Matches section 2.4.5 precisely: `CreateTime` = producer-set, `LogAppendTime` = broker-set on receipt, and the book recommends `LogAppendTime` for more predictable deletion timing. A reverses the definitions; C and D are not supported anywhere in the text.

**H3. B** — Each replica must live on a distinct broker (section 2.3: "Each copy is stored on a different server in the cluster, so the replication factor can't exceed the number of brokers"). A invents a fixed cap of 3 (the book uses 3 only as a *recommendation*, not a hard limit), C misattributes the constraint to partition count, and D describes a nonexistent "multi-replica-per-broker mode."

**H4. B** — Directly from section 2.4.5's marketing-campaign example: an unexpected volume spike can prematurely evict still-needed data under size-based retention. A is an overgeneralization the book never makes, C is false (the chapter explicitly says time- and size-based retention can be combined), and D incorrectly ties size-based retention to compaction, which is an unrelated, independently configured feature.

**H5. B** — Section 2.4.6: prime partition counts "can lead to an uneven distribution of data and load among brokers when the number of partitions does not align well with the number of brokers." A, C, and D all describe mechanisms never claimed in the text (Kafka doesn't reject primes outright, offset math is unaffected, and compaction is unrelated to partition count parity).

## Very Hard

**V1. B** — This is the key-skew explanation from section 2.4.1 (East/Central/West hotspot example) applied to a consumer-group context: partition *count* per instance being equal doesn't guarantee equal *traffic* per instance if the key distribution itself is skewed. A, C, and D all invent mechanisms (automatic lag correction, mandatory uniform config) that the chapter never describes — Kafka does not auto-balance traffic skew, only partition *assignment*.

**V2. B** — Section 2.5.1 is explicit: "A compacted topic in Kafka cannot have a partitioning strategy other than 'by key.'" A timestamp-hash partitioning strategy would scatter a given key's updates across multiple partitions, breaking compaction's core guarantee that the latest-value-per-key logic operates correctly within a single partition's log. A and C are directly contradicted by the text, and D understates it as a documentation-only issue when it's a real runtime correctness problem.

**V3. B** — This mirrors Exercise 2's scenario: RF=3, min ISR=2, and losing 2 of 3 replicas drops the live ISR count to 1, below the configured minimum — so the producer gets an exception on write (section 2.3.2), even though the single surviving replica retains everything previously acknowledged (no data loss, but the partition is unavailable for new writes). A ignores the min-ISR check entirely, C invents a "silent queueing" behavior not described in the book, and D invents an auto-downgrade mechanism that doesn't exist.

**V4. B** — Section 2.5.1 states explicitly that "Kafka does not offer quick access to messages by a specific key... Kafka maintains a commit log with sequential access" even for compacted topics — there is no key→offset index, so getting the latest state means reading until you've encountered the newest entry for every key of interest. A invents a B-tree index that doesn't exist in the chapter's description, and C/D invent motives/mechanisms never stated.

**V5. B** — This combines sections 2.3.1 and 2.3.2: ISR membership is dynamic (a replica falls out of ISR once it's sufficiently behind, per the lag-tracking mechanism implied by "an in-sync replica... has successfully caught up with the leader"), and writes continue as long as the *remaining* in-sync count still satisfies `min.insync.replicas` — but durability is now resting on fewer replicas than the configured RF suggests, which is exactly the gap the chapter uses to motivate choosing `min.insync.replicas` deliberately rather than leaving it at the broker default. A, C, and D all invent behaviors (permanent removal + new replica creation, write-pausing, static ISR) not described anywhere in the chapter.
