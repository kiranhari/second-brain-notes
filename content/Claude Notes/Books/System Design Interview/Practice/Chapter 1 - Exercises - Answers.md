---
title: "Chapter 1 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 1 exercises — answers

Questions: [[Chapter 1 - Exercises]].

## 1. Viral traffic spike, in order

First: add a load balancer plus a second web server. This is the cheapest, fastest fix for the most urgent problem, a single overwhelmed server producing failed connections right now. Second: add a cache in front of the database, since a traffic spike multiplies read load most immediately, and caching is faster to add than replication or sharding. Third: add database replication (master/slave), since the database is now the next bottleneck once reads are cached, and replication both spreads read load further and removes the data tier's own single point of failure. Sharding, multi-data-center, and message queues would come later, only once this three-step response proves insufficient; the chapter treats them as solutions to problems at a larger scale than a single viral spike typically creates overnight.

## 2. Stale data after a cache is added

This matches the chapter's third cache consideration directly: the write to the database and the write (or invalidation) of the cache are not one atomic transaction. The most likely bug is that the profile update writes to the database but does not also invalidate or update the corresponding cache entry, so the cache keeps serving the old value until its TTL expires naturally. The fix is ensuring every write path that touches cached data also invalidates (or updates) the relevant cache key as part of the same operation, not as an afterthought.

## 3. Multi-data-center, two problems

The chapter names traffic redirection (getting users routed to the correct, nearest, healthy data center via geoDNS) and data synchronization (keeping data consistent across regions so a failover does not land a user on stale or missing data). If you only solve traffic redirection, you get users routed quickly to a data center that might not actually have their data yet, especially right after a failover; if you only solve data synchronization, routing can still misdirect users to a distant or unhealthy data center even though their data is technically available everywhere.

## 4. Resharding with the modulo approach

Going from `% 8` to `% 10` changes the divisor, and because the modulo operation's result depends on the divisor, almost every user's assigned shard number changes, even though their `user_id` itself never changed. This is the exact same underlying problem the chapter demonstrates with a load balancer's server pool (Chapter 1) and the one it names explicitly in the sharding section: a change in the number of buckets reshuffles nearly everything under plain modulo hashing. The chapter's own pointer to the fix is a single sentence: consistent hashing, covered in full in Chapter 5, is the standard technique for minimizing exactly this kind of mass reshuffling.

## 5. Sticky sessions versus statelessness, a decision rule

Stick with sticky sessions only if all three hold: the system is small enough that adding or removing servers happens rarely; a shared session store's added latency (even a few milliseconds) is genuinely unacceptable for the use case; and the team cannot yet justify the operational cost of standing up and maintaining a shared, replicated session store. Move to a stateless web tier as soon as any one of these flips: you expect to autoscale (add or remove servers based on load) regularly; a server failure must not cost users their session; or you are already running, or about to run, more than a small, fixed number of web servers. The chapter's own reasoning is that sticky sessions trade simplicity today for real scaling and failure-handling pain later, so the rule is really about how soon "later" actually arrives for your system.

## 6. Tracing a profile-picture request through the final architecture, CDN cache miss

1. The user's client requests the image from the CDN-provided domain.
2. The CDN does not have it cached (a miss), so it requests the file from the origin.
3. The origin, in this architecture, is reached via the load balancer, which routes to an available, stateless web server.
4. The web server checks its cache for the image data; assume this is also a miss, since it is a brand-new profile picture.
5. The web server queries the database. Because the system is sharded, it first determines the correct shard (via the sharding key, likely `user_id`), then reads from that shard's slave database (a read operation).
6. The result is written into the cache (read-through pattern) and returned to the web server, then to the CDN.
7. The CDN caches the file (attaching whatever TTL the origin specified) and serves it to the user.
8. Any subsequent request for the same image, from any user, is served directly from the CDN until the TTL expires, touching none of the components above.
