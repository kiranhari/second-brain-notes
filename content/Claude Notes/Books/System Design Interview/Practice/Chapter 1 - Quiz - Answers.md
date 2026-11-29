---
title: "Chapter 1 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 1 quiz — answers

Quiz: [[Chapter 1 - Quiz]].

## Medium

1. **B — A single point of failure.** The load balancer's main job is removing the web tier's SPOF by distributing traffic across multiple servers; if one fails, traffic reroutes. (A) is the cache/replication's job, (C) is unrelated, (D) a load balancer still relies on DNS to be reached in the first place.

2. **B — Only write operations.** The master handles inserts, updates, and deletes; slaves handle reads only. (A) reverses the roles. (C) is wrong because the whole point of the split is dividing reads and writes. (D) is wrong, the master is active and handles all writes.

3. **B.** This is the chapter's exact definition of read-through: check cache, on miss query the database, store the result, then return it. (A) describes a scheduled refresh strategy, not read-through. (C) ignores the cache entirely. (D) describes a different, proactive strategy the chapter does not describe this way.

4. **C.** A CDN's purpose is serving static content (images, CSS, JS, video) from a server geographically close to the user. (A) and (B) are not CDN responsibilities in this chapter's design. (D) is wrong, a CDN and load balancer solve different problems and both remain present.

5. **B.** Statelessness means session state lives in a shared store so any server can answer any request. (A) is nonsensical. (C) describes the stateful architecture the chapter contrasts statelessness against. (D) is unrelated.

## Hard

6. **B.** Sticky sessions pin a user's requests to one specific server; if that server crashes, the session data held only in that server's memory is lost. (A) is false, this is exactly the failure mode sticky sessions do not handle gracefully. (C) and (D) are unrelated consequences.

7. **C.** The chapter's four reasons are super-low latency, unstructured/non-relational data, simple serialize/deserialize needs, and massive data volume — built-in multi-table JOIN support is a reason to prefer relational databases, not NoSQL, since NoSQL generally does not support JOINs well.

8. **B.** An expiration policy set too long means served data can go stale, since the cache will not refresh from the database until the long expiration passes. (A) describes the opposite problem (expiration too short). (C) and (D) are not direct consequences of a long TTL.

9. **B.** GeoDNS routes users to their nearest data center based on location. (A), (C), and (D) describe responsibilities of other components (security, replication, and the load balancer within each data center respectively), not geoDNS.

10. **B.** The chapter's stated core value of a message queue is letting producer and consumer scale independently and not need to be online simultaneously. (A) overstates a guarantee the queue does not provide on its own (workers must still be sized correctly). (C) and (D) are false; databases and multi-data-center support are unrelated to this specific mechanism.

## Very Hard

11. **B.** Changing the divisor in a modulo-based scheme changes the result of `user_id % N` for the overwhelming majority of existing IDs, not just the newly added capacity's share — this is exactly the rehashing problem the chapter names as sharding's first major issue, and is the same underlying mechanism, applied to sharding instead of a server pool.

12. **A.** Storage-balance and load-balance are explicitly called out in this chapter's first-principles breakdown as different properties. A storage-perfect sharding scheme can still concentrate disproportionate read/write traffic onto one shard if a small number of rows (e.g. celebrity accounts) draw most of the actual access.

13. **B.** Replicating session data to every server's local memory would still require propagating every session change to every server, recreating a coordination problem; a shared store instead lets every server simply read from one place, with zero server-to-server session propagation needed. (A) is an overgeneralization the chapter does not make. (C) and (D) are factually false.

14. **A.** The chapter's own reasoning is explicit: if data was not synchronized across data centers before the outage, a failover can route users to a data center that is missing their data or holds a stale copy of it — this is named as the harder of the two multi-data-center challenges, specifically because routing alone (geoDNS) does not guarantee data availability.

15. **B.** The chapter names object versioning (for example `?v=2`) as the alternative to calling the CDN vendor's own invalidation API, forcing clients onto a new cached version without needing to invalidate the old one directly. (A) does not avoid invalidation, it avoids caching altogether, with a real performance cost. (C) and (D) are not solutions the chapter proposes.
