---
title: "Lecture 16 - Quiz"
tags: [book-notes, practice, mit-6824, lecture16]
---

# Lecture 16 — Quiz

No answers here — see [[Lecture 16 - Quiz - Answers]]. Unit note: [[Lecture 16 - Cache Consistency Memcached]].

## Medium

**M1.** Why does a write in Facebook's system send a *delete* to memcached rather than directly pushing the new value in with a `set`?
A. A `set` RPC is slower than a `delete` RPC over the network
B. Memcached's API does not support `set` from a front end, only from the database
C. A delete can never install stale data, while a concurrent slow writer's `set` can leave a wrong value cached indefinitely
D. Deletes are replicated across regions automatically, while sets are not

**M2.** What is the primary performance reason Facebook introduces a caching layer (memcached) in front of MySQL at all, according to the lecture?
A. Memcached supports SQL transactions that MySQL cannot handle at scale
B. Memcached serves reads substantially faster than MySQL for the same hardware, saving money as load grows
C. MySQL cannot store more than a few gigabytes of data per server
D. Memcached provides stronger consistency guarantees than MySQL

**M3.** In the lookaside-cache read path, what does a front end do immediately after a cache miss?
A. It waits for the cache to forward the request to the database on its behalf
B. It queries the database directly, then separately installs the result into the cache
C. It retries the same cache server until the data appears
D. It falls back directly to a gutter server without contacting the database

**M4.** What are the two situations in which Facebook explicitly says it does care about consistency (as opposed to just not worrying about second-by-second freshness)?
A. Financial transactions and account logins
B. Never serving indefinitely stale data, and letting a user see their own just-made changes
C. Photo uploads and video uploads
D. Writes from the primary region and writes from the secondary region

**M5.** What is a "regional pool" of memcached servers for?
A. A backup copy of every cluster's data, used only during disaster recovery
B. A single shared pool holding one copy per key for data not popular enough to justify per-cluster replication
C. The pool of servers that handles all writes before they reach MySQL
D. A pool reserved exclusively for monitoring and metrics data

**M6.** What is a "gutter server"?
A. A permanent replacement for any memcached server that becomes overloaded
B. A server that only serves write traffic, never reads
C. A small, normally-idle server that temporarily absorbs traffic for a failed memcached server until it is replaced
D. A server dedicated to replicating data between the primary and secondary region

## Hard

**H1.** A front end misses on a popular key and is granted a lease. Before it finishes querying the database, three other front ends also miss on the same key. What does memcached tell those three front ends?
A. Each of them is also granted its own lease, so all four can query the database in parallel
B. They are told to wait, since a lease is already outstanding for that key
C. They are redirected to a gutter server automatically
D. Their requests are silently dropped until the first front end's lease expires

**H2.** Why does Facebook replicate memcached data across multiple clusters within a single region, given that MySQL itself is only sharded (not replicated) within that same region?
A. Memcached replication is required for correctness, while MySQL replication is optional
B. Clusters need independent failure domains, and replicating only at the memcached level lets popular keys be served in parallel across clusters without replicating the much larger backing dataset in MySQL
C. MySQL cannot be replicated within a single data center due to disk constraints
D. Memcached replication is a side effect of how TCP connections are load-balanced and was not a deliberate design choice

**H3.** Suppose a delete for key K arrives at memcached *after* a slow front end's stale `set(K, old_value, lease)` has already been accepted (because the lease was still valid when the set arrived). What is the resulting state of the cache, and how does the system eventually recover?
A. K is now permanently stuck with the stale value, since the delete arrived too late to help
B. K briefly holds the stale value, but the delete still arrives and evicts it, so staleness is bounded, not permanent
C. The delete is rejected because a set already happened on that key
D. The cache enters an error state and must be manually flushed

**H4.** A brand-new cluster is brought up with cold-start mode enabled. On a local cache miss, what does the front end do *before* it ever queries MySQL?
A. It immediately queries MySQL, since cold-start mode only applies to writes
B. It checks a warm cluster's memcached pool first, and only falls back to MySQL if that also misses
C. It waits a fixed delay to let its own memcached pool warm up passively
D. It queries the regional pool only, skipping both its own cluster and MySQL entirely

**H5.** Why is a look-through cache (one that forwards misses to the database itself) harder to implement cleanly for Facebook's workload than a lookaside cache, even though it would simplify consistency reasoning?
A. Look-through caches are always slower than lookaside caches regardless of workload
B. Memcached often caches partially-processed results (not 1:1 database records), and only the front-end code knows how to reconstruct those from the database
C. Look-through caches cannot be sharded across multiple servers
D. MySQL does not expose an API that a look-through cache could call

## Very Hard

**VH1.** Consider a key that is cached via the regional pool (single shared copy, not per-cluster) rather than via per-cluster replication. If this key suddenly becomes extremely popular (a flash hot-key event), what specific problem does the regional-pool placement create that per-cluster replication would have avoided, and why doesn't Facebook's architecture automatically fix this?
A. No problem — the regional pool is designed to handle arbitrary popularity spikes without modification
B. The single regional-pool copy becomes a serialization bottleneck under the new load, since there is only one server (or one replica per cluster at most) to absorb the now-heavy traffic, and the system has no described mechanism for dynamically promoting a cold key into the replicated tier
C. The key would automatically be deleted from the regional pool once it becomes popular
D. MySQL would immediately become the bottleneck instead, making the regional pool's placement irrelevant

**VH2.** Two clients race on the same key exactly as in the lecture's stale-set example, but this time the delete from client 2 arrives at memcached a moment *before* client 1 was ever granted a lease (i.e., client 1's very first `get` happens after the delete). What is the resulting lease/cache state, and why does this ordering never reproduce the permanent-staleness bug?
A. Client 1 is denied a lease entirely, and must retry indefinitely
B. Client 1's `get` is simply a normal miss after the delete; it is granted a fresh lease, queries the (already-updated) database, and installs the correct current value — the race never existed in this ordering because there was no lease outstanding for the stale read to exploit
C. The cache enters a deadlock, since two leases cannot coexist
D. This ordering is impossible under Facebook's protocol and is explicitly disallowed by the lease server

**VH3.** The lecture argues that gutter servers deliberately do *not* receive explicit deletes, relying instead on short TTLs. Combine this with the lease-invalidation mechanism from section 9: if a client reads a key from a gutter server (because the primary memcached server for that key is down), and a concurrent writer updates that same key and sends a delete — which, per section 8, does *not* reach the gutter server — what guarantee from section 9 is now weakened, and why?
A. No guarantee is weakened; gutter servers are fully covered by the lease mechanism just like ordinary memcached servers
B. The "no indefinitely stale data" guarantee is weakened for keys served via a gutter server during a primary-server outage, since the lease-invalidation-on-delete mechanism depends on the delete reaching the same server that holds the lease — and gutter servers, by design, never receive that delete, so staleness there is bounded only by the gutter server's short TTL, not by the lease mechanism
C. The read-your-own-writes guarantee is strengthened, since gutter servers always serve the freshest data
D. The guarantee is weakened only for writes originating in the secondary region, never for the primary region
