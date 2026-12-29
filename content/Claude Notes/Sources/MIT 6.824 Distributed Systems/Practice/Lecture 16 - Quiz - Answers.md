---
title: "Lecture 16 - Quiz - Answers"
tags: [book-notes, practice, mit-6824, lecture16]
---

# Lecture 16 — Quiz — Answers

Quiz: [[Lecture 16 - Quiz]]. Unit note: [[Lecture 16 - Cache Consistency Memcached]].

## Medium

**M1. Correct answer: C.**
A delete can only ever move the cache toward "absent," which is never itself wrong — at worst it costs an extra miss. A `set`, if issued by a slow writer after a newer write has already landed, can install a stale value with no mechanism left to correct it. (A) is false — the choice isn't about RPC latency. (B) is false — memcached's API supports `set` from any client. (D) is false — delete replication across regions is handled by the database's own replication/McSqueal mechanism, not an inherent property of "delete" as an operation.

**M2. Correct answer: B.**
The lecture states memcached runs "at least 10× faster" than MySQL for reads on equivalent hardware — the economic case for caching is getting more reads/sec per dollar of hardware, not new functionality. (A) reverses the roles — MySQL, not memcached, provides transactions. (C) is not the stated bottleneck — read throughput, not storage capacity, is what triggers each architecture transition in section 2. (D) is backwards — memcached provides *weaker* consistency than a transactional database, which is the whole problem this lecture addresses.

**M3. Correct answer: B.**
In the lookaside pattern, the front end — not memcached — is responsible for going to the database on a miss, then separately issuing a `set` RPC to install the result. (A) describes a look-through cache, which Facebook explicitly does not use. (C) and (D) are not part of the normal miss-handling path (gutter servers only come into play on a server *failure*, not an ordinary cache miss).

**M4. Correct answer: B.**
The lecture names exactly two cases: never serving data that is stale for a long time, and read-your-own-writes. (A), (C), and (D) are not the two cases given in the lecture.

**M5. Correct answer: B.**
The regional pool exists specifically for keys not popular enough to be worth replicating per-cluster — it holds a single copy, shared across all clusters in the region, trading parallel hot-key serving for memory efficiency. (A), (C), and (D) describe other parts of the architecture (region-to-region replication, the write path to MySQL, and monitoring, respectively), none of which is the regional pool's purpose.

**M6. Correct answer: C.**
Gutter servers are a small, normally-idle pool that temporarily absorbs traffic that would otherwise overload the database while a failed memcached server is being replaced. (A) is wrong — gutter servers are explicitly temporary, not a permanent replacement. (B) and (D) describe roles gutter servers don't play.

## Hard

**H1. Correct answer: B.**
Once a lease is outstanding for a key, memcached tells subsequent missers on that same key to simply wait rather than issuing their own database queries — this collapses what would be several simultaneous database queries into exactly one. (A) describes the thundering-herd problem the lease mechanism exists to prevent, not what actually happens. (C) and (D) aren't part of the lease protocol as described.

**H2. Correct answer: B.**
Memcached replication is targeted specifically at letting hot keys be served in parallel by multiple independent clusters, without needing to replicate the (much larger, more expensive) backing MySQL dataset at the same granularity — MySQL stays sharded (not replicated) within a region because the point of in-region replication is cache-level parallelism for popular reads, not database-level fault tolerance (that's handled by cross-*region* MySQL replication instead). (A) is not stated or implied. (C) is false — MySQL replication within a data center is common and not disk-constrained in the way described. (D) mischaracterizes it as accidental; the lecture presents it as a deliberate choice tied to the partition-vs-replication tradeoff.

**H3. Correct answer: B.**
The lecture explicitly walks through this ordering: if the delete arrives after the stale set, the stale value is briefly cached (since the lease was still valid when the set landed), but the delete still fires and evicts it — extending the staleness window slightly but never making it permanent. (A) is exactly the bug leases are designed to avoid, and the lecture shows it does *not* happen in this ordering. (C) and (D) are not described anywhere in the mechanism.

**H4. Correct answer: B.**
Cold-start mode's whole point is to check a warm cluster's memcached before ever falling back to MySQL, preventing the enormous load spike a brand-new, fully empty cluster would otherwise impose on the database. (A) misstates cold-start mode as a write-only mechanism; it's specifically about reads/misses. (C) and (D) don't match the described mechanism (there's no passive-wait step, and the regional pool is checked implicitly as part of the normal routing, not as the sole fallback).

**H5. Correct answer: B.**
The deep reason is that memcached frequently holds partially-processed results — pre-rendered fragments, joined/aggregated query results — rather than raw database rows, and only the front-end PHP code contains the logic to reconstruct those from the database; memcached itself has no way to know how. (A) is an overgeneralization not supported by the lecture. (C) is factually about memcached's actual capabilities (it is shardable) and unrelated to the look-through/lookaside distinction. (D) is not the stated reason — MySQL does expose a normal query interface a look-through cache could, in principle, call.

## Very Hard

**VH1. Correct answer: B.**
A regional-pool key has only one (or very few) cached copies region-wide; if it suddenly becomes very popular, that single copy (and the one server holding it) becomes a serialization bottleneck for all the new read traffic, and nothing in the described architecture dynamically promotes a key from the regional pool into per-cluster replication in response to a popularity spike — the classification is effectively static, decided by the front-end software's notion of "is this key popular," not adjusted automatically in real time. (A) contradicts the mechanism's actual design (it has no special-case handling for spikes). (C) and (D) are not described anywhere in the paper or lecture.

**VH2. Correct answer: B.**
If client 1's first `get` happens *after* the delete, there was never a stale lease for a late `set` to exploit — client 1 simply experiences an ordinary miss, is granted a brand-new lease, and fetches the already-current value from the database. The permanent-staleness race specifically requires a lease to be outstanding *before* the write/delete happens, so that the later, now-invalidated lease is what a stale `set` mistakenly tries to use; reordering client 1's read to be entirely after the delete removes that precondition. (A), (C), and (D) all describe behaviors not supported by the lease protocol as described in the lecture.

**VH3. Correct answer: B.**
The lease-invalidation-on-delete mechanism (section 9) depends on the delete reaching the *same server* that is holding the outstanding lease for that key. Gutter servers, by design (section 8), are deliberately excluded from receiving ordinary deletes, to avoid doubling delete traffic. So for a key currently being served by a gutter server during a primary-server outage, a concurrent write's delete never reaches the gutter server, meaning the lease-based protection against permanent staleness does not apply there — staleness for that key, during that window, is bounded only by the gutter server's short TTL, a weaker and less precise guarantee than the lease mechanism provides elsewhere. (A) ignores this explicit architectural gap. (C) and (D) are not supported by anything in the lecture or paper.
