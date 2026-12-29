---
title: "Chapter 4 — Quiz — Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 4 — Quiz — Answers

Back to quiz: [[Chapter 4 - Quiz]]

## Medium

**M1. B.** The offset marks a message's position within its partition; combined with topic and partition, it uniquely identifies a message. (A, C, D describe unrelated properties.)

**M2. B.** The workload's write-heavy/read-heavy, almost purely sequential, no-update/delete pattern is exactly what a WAL serves efficiently, while a general-purpose database's broader feature set adds overhead this workload doesn't need. (A, C, D are false claims not made by the chapter.)

**M3. B.** Restricting a partition to one consumer per group at a time is the specific constraint that preserves per-partition ordering while still allowing parallel consumption across different partitions. (A, C, D don't describe the actual mechanism.)

**M4. B.** Pull puts the consumer in control of its own rate, which naturally handles both real-time and batch consumers and avoids overwhelming a slow consumer, unlike push where the broker controls delivery rate. (A is false — push is a real, used model elsewhere; C and D are unsupported claims.)

## Hard

**H1. B.** ACK=1 acknowledges the producer once the leader alone has persisted the message; if the leader crashes before any follower replicates it, that message is lost even though it was "acknowledged." (A describes ACK=all; C describes ACK=0; D misattributes which party is doing the acknowledging.)

**H2. B.** A decommissioned partition must stay readable (though not writable) until the end of its retention period, since consumers might still need to read data that's within the promised retention window — only after retention expires can the storage actually be freed. (A, C, D misstate the chapter's reasoning.)

**H3. A.** Over-provisioning (keeping the old replica alive while the new one catches up, then removing the old one only after the new one is caught up) avoids ever having fewer durable copies than the configured minimum during the transition. (B, C, D are not claims the chapter makes — the over-provisioning is temporary, not permanent, and is a controller-driven choice, not an API requirement.)

## Very Hard

**V1. B.** At-least-once plus deduplication is a practical workaround that depends on the downstream system actually supporting idempotent writes or dedup logic — which isn't universally true or always easy to retrofit. True exactly-once delivery provides the guarantee as a native system property, without relying on every downstream consumer implementing its own correct deduplication, at a real cost in system complexity and performance — which is exactly why the chapter reserves it for cases (financial use cases) where that cost is worth paying rather than relying on consumer-side workarounds. (A, C, D are false or overstated.)

**V2. B.** The chapter's "not large... as long as a topic is not super hot" framing is specifically about *connection count / throughput* at the leader. Geographic distance introduces a different bottleneck entirely — per-request network latency — which stays a problem even for a topic with very few consumers and low overall throughput, which is exactly why the chapter names a dedicated feature (reading from the closest ISR, KIP-392) as the fix for this specific case rather than treating it as solved by the leader's connection capacity. (A, C, D are unrelated to the latency mechanism described.)

**V3. B.** Waiting for more replicas to acknowledge a write necessarily takes at least as long as the slowest of those replicas takes to respond — there's no way to get the safety benefit of more confirmations without paying for it in wait time, which is precisely the mechanical reason the chapter frames this as a tradeoff dial rather than a strictly-improving choice. (A contradicts the actual mechanism; C and D are false claims about what replicas are.)
