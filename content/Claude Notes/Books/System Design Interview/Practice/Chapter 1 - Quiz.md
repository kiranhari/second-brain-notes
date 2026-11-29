---
title: "Chapter 1 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 1 quiz

Multiple choice, no answers here — see [[Chapter 1 - Quiz - Answers]].

## Medium

1. What does a load balancer primarily remove from the web tier?
   - A. Database read latency
   - B. A single point of failure
   - C. The need for a cache
   - D. The need for DNS

2. In master/slave database replication, what does the master handle?
   - A. Only read operations
   - B. Only write operations
   - C. Both reads and writes equally
   - D. Nothing; it is a passive backup only

3. What is the read-through caching pattern?
   - A. The cache is updated on a fixed schedule regardless of requests
   - B. On a cache miss, the server queries the database, stores the result in cache, then returns it
   - C. All reads always go to the database, never the cache
   - D. The cache proactively pre-loads every possible query result

4. What is a CDN primarily used for?
   - A. Running backend business logic
   - B. Storing session state
   - C. Serving static content from a location near the user
   - D. Replacing the load balancer entirely

5. What does "stateless web tier" mean?
   - A. The server never responds to requests
   - B. Any server in the pool can handle any request, since session state lives in a shared store
   - C. The server stores all state in its own local memory
   - D. The database has no schema

## Hard

6. A system uses sticky sessions. A web server crashes. What is the most direct consequence, per this chapter?
   - A. The load balancer automatically migrates sessions to a new server with no data loss
   - B. Users whose sessions lived on that server lose their session data
   - C. The database becomes temporarily read-only
   - D. The CDN stops serving cached assets

7. Which of these is NOT one of the chapter's four stated reasons to consider NoSQL over a relational default?
   - A. Needing super-low latency
   - B. Having unstructured or non-relational data
   - C. Wanting built-in multi-table JOIN support
   - D. Needing to store a massive volume of data

8. A cache's expiration policy is set far too long. What is the most likely symptom, per the chapter?
   - A. The database gets hit on every single request
   - B. Served data can become stale
   - C. The cache runs out of memory immediately
   - D. Write throughput to the master database drops

9. In the chapter's multi-data-center design, what does geoDNS primarily do?
   - A. Encrypts traffic between data centers
   - B. Routes each user to the data center nearest their location
   - C. Replicates the database automatically
   - D. Replaces the need for a load balancer within each data center

10. What is the core value of introducing a message queue between a producer and a consumer?
    - A. It guarantees the consumer processes messages faster than the producer creates them
    - B. It lets the producer and consumer scale independently and not need to be online simultaneously
    - C. It removes the need for a database entirely
    - D. It is required for a system to support more than one data center

## Very Hard

11. A system shards its database by `user_id % N`. The team adds virtual capacity by increasing N from 4 to 5, using the same modulo scheme. What happens to existing key-to-shard mappings for the vast majority of rows?
    - A. They stay exactly the same, since only new rows are affected
    - B. Almost all of them change, since the divisor used in the modulo operation changed
    - C. Only rows whose `user_id` is a multiple of 5 move
    - D. Exactly 1/5 of rows move, proportional to the new shard added

12. A sharding scheme perfectly balances storage, each shard holds exactly the same number of rows. Which problem from this chapter can still occur despite this perfect storage balance?
    - A. The celebrity/hotspot problem, since storage balance does not guarantee load balance
    - B. Resharding, since storage is already balanced
    - C. Single point of failure in the web tier
    - D. Cache staleness

13. Why does the chapter recommend moving session state to a shared NoSQL store rather than simply replicating it across every web server's local memory?
    - A. NoSQL is always faster than any in-memory operation
    - B. Replicating session state everywhere would still require every server to be updated on every session change, while a stateless design requires no server-to-server session propagation at all
    - C. Relational databases cannot store session data
    - D. Web servers cannot read from NoSQL stores

14. Two data centers each have their own cache and database. A failover sends 100% of traffic to Data Center 1 after Data Center 2 goes offline. Under what specific condition, per the chapter's own reasoning, could users still experience incorrect or missing data immediately after this failover?
    - A. If Data Center 1's data was not kept synchronized with Data Center 2's before the outage
    - B. If the load balancer in Data Center 1 is misconfigured
    - C. If the CDN's TTL is set too short
    - D. This cannot happen once failover completes

15. A team wants to reduce CDN invalidation complexity for a frequently updated static asset. Per the chapter, which approach avoids relying on the CDN vendor's own invalidation API?
    - A. Lowering the TTL to zero
    - B. Object versioning, e.g. appending a version parameter like `?v=2` to the asset URL
    - C. Disabling the CDN for that asset type entirely
    - D. Moving the asset into the database
