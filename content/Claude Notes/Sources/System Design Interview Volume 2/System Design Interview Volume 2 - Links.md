---
title: "System Design Interview, Volume 2 — Links"
tags: [book-notes, links]
---

# System Design Interview, Volume 2 — Links

Every external link used across this source's notes, one running reference, updated as each chapter is finished.

## Chapter 1 — Proximity Service
- [Uber Engineering: H3 — A Hexagonal Hierarchical Geospatial Indexing System](https://www.uber.com/blog/h3/) — alternative hexagonal-grid geospatial index not covered by the book, worth knowing as a fourth option.
- [Redis GEOHASH command documentation](https://redis.io/commands/geohash/) — real-world geohash implementation referenced by the chapter.
- [PostGIS official site](https://postgis.net/) — production-grade geospatial database extension referenced by the chapter and widely used in practice today.

## Chapter 2 — Nearby Friends
- [Redis Streams documentation](https://redis.io/docs/latest/develop/data-types/streams/) — the delivery-guaranteed alternative to plain Redis pub/sub, relevant when "occasional loss is acceptable" doesn't hold.
- [Elixir / Phoenix Framework](https://www.phoenixframework.org/) — modern on-ramp to BEAM-VM concurrency, relevant to the chapter's Erlang-hiring discussion.

## Chapter 3 — Google Maps
- [Valhalla open-source routing engine](https://valhalla.github.io/valhalla/) — real-world implementation of hierarchical routing tiles similar to this chapter's design.
- [Google Maps Platform — Vector Maps overview](https://developers.google.com/maps/vector-maps) — the production evolution toward vector tiles referenced in this chapter's community notes.
- [Uber H3 geospatial indexing](https://www.uber.com/blog/h3/) — alternative hexagonal tiling scheme, cross-referenced from Chapter 1.

## Chapter 4 — Distributed Message Queue
- [KIP-500: Replace ZooKeeper with a Self-Managed Metadata Quorum (KRaft)](https://cwiki.apache.org/confluence/display/KAFKA/KIP-500%3A+Replace+ZooKeeper+with+a+Self-Managed+Metadata+Quorum) — the real-world removal of Kafka's ZooKeeper dependency.
- [Apache Kafka 4.0 release notes](https://kafka.apache.org/blog) — confirms full ZooKeeper removal.
- [Kafka Transactions / Exactly-Once Semantics documentation](https://kafka.apache.org/documentation/#semantics) — matured exactly-once support beyond what the chapter describes.

## Chapter 5 — Metrics Monitoring and Alerting System
- [OpenTelemetry](https://opentelemetry.io/) — modern vendor-neutral standard for metrics/traces/logs collection, the contemporary evolution of this chapter's custom collector design.
- [Prometheus: "Pull doesn't scale – or does it?"](https://prometheus.io/blog/2016/07/23/pull-does-not-scale-or-does-it/) — primary source the book itself cites for the pull-scalability rebuttal.
- [Honeycomb — observability for high-cardinality data](https://www.honeycomb.io/) — a system explicitly built around the high-cardinality case this chapter's model avoids.

## Chapter 6 — Aggregate Ad Click Events
- [Apache Flink — Event Time and Watermarks](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/) — the production reference implementation of this chapter's watermark concept.
- [KIP-98: Exactly Once Delivery and Transactional Messaging](https://cwiki.apache.org/confluence/display/KAFKA/KIP-98+-+Exactly+Once+Delivery+and+Transactional+Messaging) — the concrete Kafka mechanism underlying the chapter's "full distributed transaction" fix.
- [Jay Kreps — Questioning the Lambda Architecture](https://www.oreilly.com/radar/questioning-the-lambda-architecture/) — the original argument for Kappa architecture over Lambda.
- [ClickHouse](https://clickhouse.com/) and [Apache Druid](https://druid.apache.org/) — the real-time OLAP engines named as this chapter's alternative to a hand-built aggregation pipeline.

## Chapter 7 — Hotel Reservation System
- [Chris Richardson — Pattern: Saga](https://microservices.io/patterns/data/saga.html) — the Saga pattern's canonical reference, expanding on orchestration vs. choreography beyond the chapter's summary.
- [Debezium](https://debezium.io/) — the concrete Change Data Capture tool named for propagating database changes to the Redis cache.
- [MySQL — `SELECT ... FOR UPDATE` locking reads](https://dev.mysql.com/doc/refman/8.0/en/innodb-locking-reads.html) — detail on pessimistic locking's actual row/gap-lock behavior, more subtle than the chapter's simplified model.

## Chapter 8 — Distributed Email Service
- [Apache James](https://james.apache.org/) — real open-source mail server implementing JMAP over WebSocket, cited as the real-time server example.
- [JMAP (JSON Meta Application Protocol)](https://jmap.io/) — modern REST-ish proposed replacement for IMAP, directly relevant to the chapter's "legacy protocols are too limited" problem.
- [RocksDB](https://rocksdb.org/) — LSM-tree-based embedded key-value store, a concrete real-world example of the data structure used for the chapter's custom search engine option.
- [Amazon SES — Dedicated IP warm-up guide](https://docs.aws.amazon.com/ses/latest/dg/dedicated-ip-warming.html) — the source of the chapter's 2-6 week IP warm-up guidance.

## Chapter 9 — S3-like Object Storage
- [Backblaze — Cloud Storage Durability](https://www.backblaze.com/blog/cloud-storage-durability/) — the source of the chapter's erasure-coding durability calculations (11 nines).
- [Ceph RADOS Gateway](https://docs.ceph.com/en/pacific/radosgw/index.html) — real-world object storage system cited as not having a standalone metadata store.
- [Ambry: LinkedIn's Scalable Geo-Distributed Object Store](https://assured-cloud-computing.illinois.edu/files/2014/03/Ambry-LinkedIns-Scalable-GeoDistributed-Object-Store.pdf) — source of the chapter's "95% of requests are reads" statistic.
- [Facebook Haystack / f4 photo storage papers](https://www.usenix.org/conference/osdi10/finding-needle-haystack-facebooks-photo-storage) — real-world systems matching this chapter's small-object-packing and erasure-coding design almost exactly.

## Chapter 10 — Real-time Gaming Leaderboard
- [Redis sorted set source code](https://github.com/redis/redis/blob/unstable/src/t_zset.c) — the actual skip-list + hash-table implementation underlying ZSET.
- [Redis documentation — Leaderboards use case](https://redislabs.com/solutions/use-cases/leaderboards/) — official reference for the pattern this chapter builds from scratch.
- [Why does Redis Cluster only have 16384 slots?](https://stackoverflow.com/questions/36203532/why-redis-cluster-only-have-16384-slots) — explains the hash-slot design choice behind Redis Cluster sharding.
- [AWS — Building a real-time gaming leaderboard with Amazon ElastiCache for Redis](https://aws.amazon.com/blogs/database/building-a-real-time-gaming-leaderboard-with-amazon-elasticache-for-redis) — real-world AWS reference architecture matching this chapter's serverless option.

## Chapter 11 — Payment System
- [Stripe — Idempotent Requests](https://stripe.com/docs/api/idempotent_requests) — production reference for idempotency key behavior, expiry, and conflict handling.
- [Square — Books, an immutable double-entry accounting database service](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/) — real production implementation of the double-entry ledger principle.
- [Uber — Reliable Processing in a Streaming Payment System](https://www.youtube.com/watch?v=5TD8m7w1xE0) — production-scale validation of this chapter's retry/dead-letter-queue pattern using Kafka.
- [Confluent — Chain Services with Exactly-Once Guarantees](https://www.confluent.io/blog/chain-services-exactly-guarantees/) — deeper treatment of the exactly-once decomposition this chapter states explicitly.

## Chapter 12 — Digital Wallet
- [Martin Fowler — Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) — the canonical explanation of the Command/Event/State pattern this chapter builds its design around.
- [Martin Fowler — CQRS](https://martinfowler.com/bliki/CQRS.html) — the original source for separating the write-side and read-side State Machines.
- [Diego Ongaro & John Ousterhout — In Search of an Understandable Consensus Algorithm (Raft paper)](https://raft.github.io/raft.pdf) — the primary source for the Leader/Candidate/Follower roles and quorum-based fault tolerance used for the Event list.
- [EventStoreDB](https://www.eventstore.com/) — a production database purpose-built for Event Sourcing, a real-world counterpart to this chapter's custom Event-list storage.
- [TiKV](https://tikv.org/) and [etcd](https://etcd.io/) — real-world distributed stores combining Raft replication with RocksDB local storage, matching this chapter's reliability architecture almost exactly.

## Chapter 13 — Stock Exchange
- [LMAX Exchange](https://www.lmax.com/exchange) — famous for its open-source Disruptor library, the best-known real-world implementation of this chapter's lock-free ring-buffer and single-threaded application-loop ideas.
- [IEX ("Flash Boys Exchange")](https://en.wikipedia.org/wiki/IEX) — attracts investors by deliberately adding latency (a "speed bump") to counter exactly the market-data unfairness this chapter describes, a philosophy opposite to "minimize latency everywhere."
- [Aeron](https://github.com/real-logic/aeron/wiki/Design-Overview) — the reliable UDP-based messaging library the chapter cites directly for event replication across machines.
- [Latency Numbers Every Programmer Should Know](https://gist.github.com/jboner/2841832) — the reference the chapter cites for network and disk access latency figures underlying its performance analysis.
- [CME Supported Matching Algorithms](https://www.cmegroup.com/) — real exchange documentation of matching algorithm variants (FIFO, pro-rata, FIFO with LMM) beyond what the chapter covers in depth.
