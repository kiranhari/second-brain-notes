---
title: "Chapter 11 — Quiz — Answers"
tags: [book-notes, kafka, quiz]
---

# Chapter 11 — Quiz — Answers

Source chapter: [[Chapter 11 - Operating Kafka]]
Quiz: [[Chapter 11 - Quiz]]

## Medium

**M1. B) Controllers (or ZooKeeper), then brokers, then supporting components**
The chapter's upgrade sequence (11.1) is explicit: (1) KRaft controllers/ZooKeeper, (2) Kafka brokers, (3) supporting components (Connect, Schema Registry, REST Proxy) — each validated before proceeding.

**M2. B) They are not automatically moved; manual redistribution via the reassignment tool is required**
11.1.1 is explicit: a new broker only gets partitions for newly created topics automatically. Existing partitions require the partition reassignment tool to redistribute.

**M3. C) Free disk space**
11.2.2 calls free disk space "arguably the most critical" host-level metric, since Kafka stores all messages as immutable log files and running out of disk causes complete broker failure.

**M4. C) A JMX exporter**
11.2.4: Prometheus doesn't natively understand the JMX format, so a JMX exporter (a lightweight Java agent) translates JMX metrics into the Prometheus exposition format.

## Hard

**H1. B) It creates a false sense of safety, leaving applications missing new features, security patches, and performance improvements**
11.1.3: bidirectional compatibility genuinely works, but it leads teams to postpone client upgrades indefinitely, missing out on improvements and patches.

**H2. B) Reassign partition leadership away from it using a manually crafted reassignment JSON**
11.1.2: the first of three required steps before shutdown is reassigning leadership away from the broker being removed, and the reassignment tool does not auto-generate this plan — it must be crafted manually.

**H3. B) Optimizes durability; costs potential downtime if too few replicas are in sync**
Table 11.2 and the surrounding text in 11.3.2: `acks=all` and high `min.insync.replicas` ensure data safety, but if too few replicas stay in sync, the partition goes offline rather than risk data loss — downtime is the accepted cost.

**H4. B) Request latencies and consumer lag**
11.2.2: "For producers and consumers, request latencies and consumer lag offer early signs of system overload or application inefficiency."

## Very Hard

**V1. B) The KRaft quorum requires a majority of controllers to be operational, which needs at least three independent locations**
11.4.1: "Since the KRaft quorum requires a majority of controllers to be operational, you need at least three data centers to achieve true high availability." With only two, losing one location can mean losing quorum entirely.

**V2. B) Replication to the passive cluster is asynchronous, so some data may not have been replicated at the moment of failure**
11.4.1, on active-passive: "Because replication is asynchronous, there can be some data loss (RPO > 0)."

**V3. B) Both data centers are fully operational simultaneously, achieving RTO = 0, but asynchronous bidirectional replication introduces the possibility of data conflicts or loss (RPO > 0)**
11.4.1: active-active eliminates failover entirely (clients redirect automatically between live sites, giving RTO = 0), but because both sites accept writes under asynchronous replication, data conflicts or loss remain possible (RPO > 0) on an unplanned outage.
