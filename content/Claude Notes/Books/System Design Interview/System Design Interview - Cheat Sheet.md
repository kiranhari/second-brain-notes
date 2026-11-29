---
title: "System Design Interview — Cheat Sheet"
tags: [book-notes, cheat-sheet, system-design]
---

# System Design Interview — cheat sheet

One dense, low-prose reference page. Built incrementally as each chapter is finished. Every entry links back to the chapter where it is explained in full.

## Chapter 1: Scale From Zero to Millions of Users

| Term | One-line definition | See |
|---|---|---|
| Load balancer | Distributes traffic across web servers, removes the web tier's SPOF | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Master/slave replication | Master handles writes, slaves handle reads; a slave is promoted if the master dies | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Read-through cache | On a miss: query DB, store result in cache, return it | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| LRU / LFU / FIFO | Cache eviction policies: least-recently-used, least-frequently-used, first-in-first-out | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| CDN | Geographically distributed edge servers caching static content | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Sticky sessions | Pins a client's requests to one server; adds overhead, fragile on failure | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Stateless web tier | Session state lives in a shared store; any server answers any request | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| GeoDNS | Routes a user to the data center nearest their location | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Message queue | Decouples producer and consumer; neither needs to be online simultaneously | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Sharding | Splitting one database into independently managed pieces by a sharding key | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Sharding key / partition key | The column(s) that determine how rows distribute across shards | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Celebrity / hotspot problem | Excessive load on one shard from a small number of very popular rows | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Resharding | Redistributing data after adding/removing shards; plain modulo hashing reshuffles almost everything | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |

### If you're trying to do X, see technique Y

| If you need to... | Use | Chapter |
|---|---|---|
| Remove the web tier's single point of failure | Load balancer + 2+ web servers | 1 |
| Remove the database's single point of failure | Master/slave replication | 1 |
| Reduce repeated expensive reads | Read-through cache | 1 |
| Reduce static-asset latency globally | CDN | 1 |
| Scale the web tier horizontally without session bugs | Stateless web tier + shared session store | 1 |
| Serve international users with low latency and survive a regional outage | Multi-data-center + geoDNS | 1 |
| Decouple a slow background task from the request path | Message queue | 1 |
| Scale past a single database server's capacity | Sharding, with a carefully chosen sharding key | 1 |
| Minimize data movement when adding/removing shards | Consistent hashing (Chapter 5, flagged in Ch1) | 1, 5 |

## Related
- MOC: [[System Design Interview - MOC]]
- Flashcards: [[System Design Interview - Flashcards]]
- Links: [[System Design Interview - Links]]
