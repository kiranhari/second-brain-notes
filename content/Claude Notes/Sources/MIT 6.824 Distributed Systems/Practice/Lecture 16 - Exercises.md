---
title: "Lecture 16 - Exercises"
tags: [book-notes, practice, mit-6824, lecture16]
---

# Lecture 16 — Exercises

No answers here — see [[Lecture 16 - Exercises - Answers]]. Back to the unit note: [[Lecture 16 - Cache Consistency Memcached]].

1. **Trace the race.** Client A misses on key `user:42:name`, gets lease L1. Before A reads the database, client B writes a new value for `user:42:name` and sends a delete. Then A's slow database read finally returns (the *old* value), and A tries to `set` it into memcached using L1. Walk through, step by step, what memcached does with A's `set`, and what the *next* client to read `user:42:name` will see.

2. **Design under constraints.** Suppose Facebook decided to make memcached "smart" — i.e., have memcached itself forward a miss to MySQL, fetch the data, and cache it, rather than the front end doing this (a look-through cache). Explain concretely why this is much harder to do than it sounds, given what you know about what's actually stored in memcached versus what's stored in MySQL.

3. **Cold-start arithmetic.** A cluster's database currently sees 2% of all reads (memcached absorbs the other 98%). The company adds a brand-new cluster with empty memcached and immediately routes 30% of total traffic to it, with no cold-start protection. Roughly estimate the new percentage of total reads that will hit the database, and explain why cold-start mode specifically targets this number.

4. **Gutter server tradeoffs.** Explain why gutter servers are deliberately *not* sent explicit delete messages, and what alternative mechanism keeps their data from staying wrong indefinitely. Then explain what would have to change about gutter servers for it to become *safe* to send them deletes directly.

5. **Thundering herd vs. permanent staleness.** These are presented in the lecture as two different problems, both fixed with leases. Explain, in your own words, what would go wrong if memcached only used leases for thundering-herd protection (section 7) but did **not** also invalidate leases on delete (section 9). Would thundering herds still be fixed? Would the staleness race still be fixed?

6. **Partition vs. replication, applied.** You have 6 memcached servers, each with 2GB of RAM, to cache a dataset where 95% of reads hit just 50 "hot" keys and the remaining 5% of reads are spread across 2 million "cold" keys. Propose a concrete split of those 6 servers between a replicated pool (for hot keys) and a partitioned pool (for cold keys), and justify your choice using the capacity-vs-parallelism tradeoff from section 5 of the note.
