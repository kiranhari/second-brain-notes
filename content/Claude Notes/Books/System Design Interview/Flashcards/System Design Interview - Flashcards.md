---
title: "System Design Interview — Flashcards"
tags: [book-notes, flashcards, system-design]
---

# System Design Interview — flashcards

One running spaced-repetition deck for the whole book, written in [Obsidian Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) syntax. Install the community plugin (Settings → Community plugins → browse → "Spaced Repetition") to get automated daily scheduling; these cards are plain Markdown and are readable without the plugin too.

Cards are tagged per chapter with `#flashcards/system-design-interview/chN`, so the plugin can schedule each chapter's cards as its own deck.

## Chapter 1

#flashcards/system-design-interview/ch1

What does a load balancer remove from the web tier?::A single point of failure, by distributing traffic across multiple servers and rerouting around a failed one.

What is the read-through caching pattern?::On a cache miss, query the database, store the result in the cache, then return it.

What is the difference between a stateful and a stateless web server?::A stateful server holds a specific client's session data in its own memory; a stateless server reads session state from a shared store, so any server can serve any request.

What does sticky sessions do, and what is its main cost?::It routes a given client's requests to the same server every time; the cost is added overhead, harder scaling, and lost sessions if that server fails.

What is the "celebrity problem" in sharding, also called?::The hotspot key problem — excessive load concentrated on one shard because of a small number of disproportionately popular rows.

What is the single most important decision when implementing sharding, per the book?::The choice of sharding key (partition key), since it determines how evenly data and load are distributed.

Name the three new problems sharding introduces, per the book.::Resharding data, the celebrity/hotspot problem, and losing the ability to do cross-shard SQL joins.

What technique does the book flag as the standard fix for the resharding problem?::Consistent hashing (covered in full in Chapter 5).

What does a CDN serve, and from where?::Static content (images, CSS, JS, video), served from the edge server geographically closest to the requesting user.

Name the four considerations for running a CDN in production, per the book.::Cost, expiry tuning, fallback behavior on CDN outage, and invalidation (vendor API or object versioning).

What are the three benefits of master/slave database replication, per the book?::Better performance (parallel reads), reliability (data survives a disaster at one location), and high availability (another node serves data if one goes offline).

What happens when a database master goes offline, per the book's design?::A slave is promoted to become the new master; a data-recovery script may need to backfill any lag between the old master and the promoted slave.

What two distinct technical problems must a true multi-data-center setup solve?::Traffic redirection (routing users to the nearest healthy data center, via geoDNS) and data synchronization (keeping data consistent across regions).

What is the core value of a message queue between a producer and a consumer?::It lets the producer and consumer scale independently, and neither needs to be online at the same time as the other.

What is the difference between storage-balance and load-balance in sharding?::Storage-balance means each shard holds a similar amount of data; load-balance means each shard receives a similar amount of read/write traffic — a scheme can have one without the other.
