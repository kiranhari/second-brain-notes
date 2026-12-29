---
title: "Chapter 6 - First-Principles Assignments"
chapter: 6
tags: [practice, first-principles, sources/system-design-interview-vol2, chapter/6]
---

See [[Chapter 6 - Aggregate Ad Click Events]]. Answers: [[Chapter 6 - First-Principles Assignments - Answers]].

1. **Derive the watermark trade-off from scratch.** Without naming "watermark," explain from first principles why any system that buckets events by event-time must choose some finite wait time before closing a bucket, and show mathematically/logically why no finite wait time can guarantee zero late-dropped events while also guaranteeing bounded latency.
2. **Challenge the assumption that exactly-once requires a distributed transaction.** Could idempotent writes alone (where re-applying the same write twice has no additional effect) achieve the same billing-correctness goal without a transaction? Work out under what conditions idempotency alone suffices, and where it breaks down for this specific use case (hint: think about what "increment a counter" vs. "set a counter to an absolute value" means for idempotency).
3. **Re-derive Kappa from Lambda's drawback.** Starting only from the problem "we don't want to implement business logic twice," derive the shape of a solution yourself before reading further — what would you need to be true about your streaming system (retention, replay capability) for "just replay the stream" to be a viable substitute for a separate batch layer?
4. **Question the star schema.** The chapter uses a star schema to support filtering by ip/user_id/country. From first principles, under what data-volume and query-pattern assumptions does this join-based approach stay cheap, and at what point (cardinality, query frequency) would you expect it to stop being the right choice?
5. **Derive the hotspot problem from the partitioning choice.** Starting from "we partition Kafka by `ad_id` for ordering correctness," derive why this choice necessarily creates a hotspot risk, and show that this isn't a bug in the implementation but a direct, unavoidable consequence of the partitioning key choice itself — then derive, from first principles, why "add more partitions" alone cannot fully fix a true single-key hotspot.
