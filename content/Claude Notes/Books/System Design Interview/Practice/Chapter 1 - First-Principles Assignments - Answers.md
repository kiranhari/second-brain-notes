---
title: "Chapter 1 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 1 first-principles assignments — answers

Assignments: [[Chapter 1 - First-Principles Assignments]].

## Assignment 1: redundancy

1. **Restated claim:** Having a backup copy of a component means the system keeps working if the original copy fails.
2. **Assumption:** The backup copy is not exposed to the same failure cause as the original (it is not, for example, plugged into the same power circuit, running in the same data center, or holding a bug that fails identically under the same input).
3. **Ground truths needed:** Hardware and networks fail independently of each other most of the time (not perfectly, but enough to matter); a failure detection and failover mechanism exists and works fast enough that the backup actually takes over before users notice; the backup is actually caught up enough with the original to serve correct data.
4. **Rebuilt argument:** If two things are unlikely to break at exactly the same time, and you can quickly switch to the one that still works, then having two of that thing beats having one, for the specific purpose of staying available. This has nothing to do with replication as a database-specific concept; it is the general principle behind having a spare tire, a second cell tower, or two people who both know how to do a job.
5. **Boundary:** If the two servers sit in the exact same rack, plugged into the same power strip, a power failure takes out both simultaneously; the redundancy bought nothing. This is exactly why the chapter's multi-data-center section insists on geographic separation, not merely a second machine.

## Assignment 2: caching

1. **Restated claim:** Storing a copy of frequently requested data somewhere faster to access than the original source speeds up the system overall.
2. **Assumption:** The same piece of data gets requested many times relative to how often it changes (a high read-to-write ratio for that specific piece of data).
3. **Ground truths needed:** Memory access is meaningfully faster than disk or database access for the same data; a meaningful fraction of requests ask for the same data repeatedly, rather than every request being for something unique; the cost of occasionally serving slightly stale data is acceptable for this use case.
4. **Rebuilt argument:** If fetching something is slow, and many requests ask for the exact same thing, keeping a fast copy of the most-asked-for things saves you from redoing the slow fetch every time. The saving only exists because of repetition; if nothing repeats, there is nothing to cache.
5. **Boundary:** A system where almost every request is for genuinely unique data (for example, a system generating one-time random reports where no two requests ever ask for the same report) gets no benefit from caching, and instead pays the cost of checking the cache (a wasted lookup) on every single request, making it strictly worse than no cache at all.

## Assignment 3: statelessness and autoscaling

1. **Restated claim:** If no server keeps private memory of who a user is, you can freely add or remove servers without breaking anyone's session.
2. **Assumption:** The shared store itself is reliable and fast enough that reading session data from it does not become its own new bottleneck or failure point.
3. **Ground truths needed:** A load balancer can route any request to any currently healthy server; every server, given a user's session ID, can retrieve the same session data from the shared store; adding or removing a server does not require migrating any in-memory data, because there is none to migrate.
4. **Rebuilt argument:** The only reason adding or removing a server is risky is if that server is holding onto information nobody else has a copy of. Remove that private information entirely, keep it in one shared place instead, and now every server is interchangeable, which is exactly what you need to freely add or remove them.
5. **Boundary:** This logic weakens for systems with very few distinct users and extremely strict latency requirements per user, for example a system with one dedicated connection per hardware device that must respond in microseconds; here, the overhead of a network round trip to a shared store might outweigh the flexibility statelessness buys, and a stateful design (accepted as a deliberate tradeoff, not an oversight) can be the right call.

## Assignment 4: sharding and the celebrity problem

1. **Restated claim:** If every shard holds roughly the same number of rows, the sharding scheme is working well.
2. **Hidden assumption:** Every row is accessed (read or written) roughly as often as every other row.
3. **Actual ground-truth property needed:** Access frequency, not just row count, needs to be distributed roughly evenly across shards, since a shard's real-world bottleneck is how much traffic it has to handle, not how many bytes it stores.
4. **Rebuilt argument:** Storage balance only measures how much data sits on each shard. Load balance measures how much work each shard actually has to do. These happen to coincide only if access patterns are roughly uniform across all rows, an assumption that fails badly the moment a small number of rows (like a celebrity's account) attract a hugely disproportionate share of all requests; the shard holding that row drowns in traffic while other shards, equally full of data, sit nearly idle.
5. **Boundary where storage balance and load balance coincide:** A system where data genuinely is accessed near-uniformly, for example an internal logging system where every log row is written once and almost never read again, or a dataset where no single entity is dramatically more popular than any other (no celebrities, no viral content, no hot accounts). In that specific case, the naive "balance the row count" approach would work fine in practice, because the hidden assumption from step 2 happens to actually hold.
