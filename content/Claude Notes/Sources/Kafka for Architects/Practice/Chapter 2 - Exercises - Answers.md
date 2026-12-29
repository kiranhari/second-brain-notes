---
title: "Chapter 2 - Exercises - Answers"
tags: [book-notes, kafka, practice, answers]
---

# Chapter 2 — Exercises: Answers

Worked answers for [[Chapter 2 - Exercises]]. Back to chapter: [[Chapter 2 - Kafka cluster data architecture]].

### 1. OrderEvents partitioning key
Partition by **order ID**. Kafka only guarantees ordering *within* a single partition (section 2.2.3), so the only way to guarantee all lifecycle events for one order are processed in the order they occurred is to force them into the same partition — which means they must share a key, and order ID is the natural choice (analogous to the book's customer-ID-for-balance-updates example, figure 2.7/2.8).

If you instead partitioned by `region`, every order from the same region would land in the same partition regardless of which specific order it belongs to. This breaks the *intra-order* ordering guarantee in two ways: (a) events for *different* orders in the same region would interleave within the partition, which is harmless for ordering but creates a hot/uneven partition if order volume isn't evenly spread across regions (the chapter's East/Central/West skew example); (b) more subtly, regional partitioning doesn't actually threaten per-order ordering by itself (since all of one order's events would still land in one partition, namely its region's), but it does *co-locate unrelated orders*, so a single hot region creates a parallelism bottleneck — you lose the scalability benefit of partitioning without gaining anything, since order-level ordering was never actually at risk from the order ID itself.

### 2. RF=3, min ISR=2, sequential broker failures
- **Normal state**: all 3 replicas (1 leader + 2 followers) are in sync; producer writes are acknowledged once all in-sync replicas (3, matching RF here) confirm receipt, per the "acknowledge only after ISR replication" principle (section 2.3.1).
- **First broker fails**: if it held a follower, the ISR set drops to 2 (leader + 1 remaining follower). Since `min.insync.replicas` = 2, writes can still succeed — the live ISR count (2) still meets the minimum. If the failed broker held the *leader*, Kafka triggers leader election among the remaining in-sync followers (section 2.3.1); a new leader is elected and producers refresh their metadata after getting a stale-leader error, then continue writing.
- **Second broker (holding another replica of the same partition) also fails** while the first is still down: now only 1 replica remains alive for that partition. The live ISR count (1) is below `min.insync.replicas` (2), so the producer receives an **exception** when attempting to write (section 2.3.2) — no data is lost (the surviving replica still holds everything that was previously acknowledged), but the partition becomes **unavailable for new writes** until enough replicas recover to restore ISR ≥ 2.

### 3. Migrating 4 → 12 partitions safely
Naively changing the partition count while using key-based routing breaks ordering because the producer's partition-selection hashing (keyed by customer ID) depends on the *current* partition count — once the count changes, the same customer ID can hash to a *different* partition than before, while that customer's older messages remain sitting in the old partition. A consumer reading "customer X's history" would now find it split across two partitions with no way to reconstruct global order between them (section 2.4.6: "changing the number of partitions after creating the topic is highly undesirable... can disrupt the order of messages").

Safe process (per the book's own description in 2.4.6):
1. Stop the producer application(s) writing to the topic.
2. Wait until all consumers have fully drained/consumed the existing data (no in-flight messages left unprocessed).
3. Increase the partition count from 4 to 12 (a non-prime number, consistent with the book's "avoid primes" advice).
4. Restart the producer application(s). New messages will now be distributed (by the same key-hashing logic) across all 12 partitions, while previously written messages remain in their original locations in the original 4 partitions — the history isn't reshuffled, only new writes use the new, wider partition space.
5. Document the partition-count change (e.g., update the AsyncAPI spec) and note the migration date, since any downstream tooling assuming the old partition count needs updating too.

### 4. CurrentInventoryLevels: streaming or compacted?
**Compacted topic**, keyed by **SKU**. Reasoning: the use case is explicitly "only the latest value per key matters" (section 2.5.1's defining criterion), matches the book's `AccountService`/`DashboardService` balance example almost exactly (swap "account balance" for "SKU stock count"), and the requirement that data "survive consumer restarts without replay from an external database" is precisely what compaction is for — a restarting consumer can read the compacted topic from the beginning and reconstruct current state for every SKU without needing the full, uncompacted history (section 2.5.1: "the DashboardService can read the topic from the beginning to get the latest balance values"). A plain streaming topic with time-based retention would risk losing a SKU's last-known count entirely once its retention window passes, if that SKU hasn't been updated recently — exactly the failure mode compaction avoids.

### 5. Diagnosing consumer imbalance
Two plausible root causes, both grounded in the chapter's content:
1. **Key skew** (section 2.4.1's East/Central/West example): if the partitioning key isn't evenly distributed in the real traffic (e.g., most customers/orders map to a small subset of keys, or a hash collision concentrates several "hot" keys into the same partition), some partitions receive disproportionately more messages — and since each consumer instance is assigned whole partitions (not a share of message volume), the instance holding the hot partition(s) does more work even with an even partition-to-instance ratio.
2. **Uneven partition-to-consumer assignment itself**: if partition count isn't evenly divisible by consumer-instance count (e.g., 10 partitions over 3 consumers), some instances inevitably get one more partition than others — this is a pure assignment-arithmetic imbalance, independent of key skew, and is part of why the chapter advises against prime partition counts (section 2.4.6) relative to the number of consumers/brokers.

### 6. Why compaction is harder with Kafka's partition design
A system that supports in-place updates by key could implement "keep only the latest value per key" trivially — just overwrite the existing record when a new value arrives; there's only ever one physical record per key. Kafka's partitions are explicitly immutable and append-only (section 2.2.1: "a sequence of immutable records"), and messages can't be deleted at arbitrary offsets (section 2.5.2) — every update for a key is a brand-new append, never an overwrite, so *multiple* physical records for the same key coexist in the log indefinitely unless something actively removes the old ones. This is why Kafka needs a dedicated asynchronous **background cleaner process** (section 2.5.2) that periodically rewrites whole segments to drop superseded records — an entire extra subsystem (with its own tunable timing knobs: dirty ratio, min/max compaction lag) that a native key-value store simply wouldn't need, precisely because Kafka's core design trades "cheap, fast sequential writes" for "no free in-place update."
