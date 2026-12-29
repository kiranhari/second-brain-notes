---
title: "Chapter 6 - Quiz - Answers"
chapter: 6
tags: [practice, quiz, answers, sources/system-design-interview-vol2, chapter/6]
---

Quiz: [[Chapter 6 - Quiz]].

## Medium
- **M1: B.** Real-Time Bidding, completing in roughly 100 ms.
- **M2: B.** Raw data preserves the ability to recompute history correctly if a bug is later found in the aggregation logic.
- **M3: B.** Aggregate nodes hold the in-memory running counters; Map nodes transform/key events, Reduce nodes merge partial results.
- **M4: B.** Tumbling windows are fixed-size and non-overlapping.

## Hard
- **H1: B.** It lets the input-offset commit and the output write both live inside Kafka's own transactional machinery, making the whole step atomic — something impossible if the aggregation service wrote straight to a different system like Cassandra.
- **H2: B.** Lambda forces the same business logic to be implemented and maintained twice, once per layer — the chapter's stated major drawback.
- **H3: C.** A late event past the watermark is dropped or routed to a separate late-data correction path, per the configured policy — it is a deliberate trade-off, not an automatic retry or counted-anyway outcome.

## Very Hard
- **VH1: B.** The write has already been applied once by the time the ack arrives; if the crash happens before the offset is persisted, the system has no record that this work was done, so restart reprocesses the same batch and writes it again — a duplicate, even though every individual step "succeeded."
- **VH2: B.** Each of read-offset, process, and write is a separate operation on a separate machine, so any one of them can fail while the others succeed; only treating the whole sequence as one atomic transaction eliminates the crash windows between them that would otherwise, individually, each be a source of either a gap or a duplicate.
