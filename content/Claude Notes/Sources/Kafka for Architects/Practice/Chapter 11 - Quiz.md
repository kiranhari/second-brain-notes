---
title: "Chapter 11 — Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 11 — Quiz

Source chapter: [[Chapter 11 - Operating Kafka]]
Answers: [[Chapter 11 - Quiz - Answers]]

## Medium

**M1.** What is the correct order for upgrading components in a Kafka cluster, per the chapter?
A) Brokers, then controllers, then supporting components
B) Controllers (or ZooKeeper), then brokers, then supporting components
C) Supporting components, then brokers, then controllers
D) All components simultaneously to minimize downtime

**M2.** After adding a new broker to a cluster, what happens to existing topics' partitions?
A) They are automatically redistributed to include the new broker
B) They are not automatically moved; manual redistribution via the reassignment tool is required
C) They are deleted and recreated on the new broker
D) The cluster refuses to accept the new broker until partitions are rebalanced

**M3.** Which host-level metric does the chapter call out as the most critical to monitor?
A) CPU utilization
B) Network traffic
C) Free disk space
D) Page cache hit ratio

**M4.** What translates Kafka's JMX metrics into a format Prometheus can scrape?
A) Grafana
B) Alertmanager
C) A JMX exporter
D) ZooKeeper

## Hard

**H1.** Why does the book say delaying client library upgrades is risky despite Kafka's strong bidirectional compatibility?
A) Old clients cannot actually connect to new brokers
B) It creates a false sense of safety, leaving applications missing new features, security patches, and performance improvements
C) Bidirectional compatibility was removed in version 4.0
D) New brokers reject connections from clients more than one version behind

**H2.** What must you do before shutting down a broker you intend to remove from the cluster?
A) Nothing — simply shutting it down is sufficient
B) Reassign partition leadership away from it using a manually crafted reassignment JSON
C) Increase its replication factor
D) Enable unclean leader election

**H3.** In the durability-vs-availability trade-off (Table 11.2), what does setting `acks=all` with a high `min.insync.replicas` optimize for, and at what cost?
A) Optimizes availability; costs some data durability
B) Optimizes durability; costs potential downtime if too few replicas are in sync
C) Optimizes throughput; costs latency only
D) Has no effect on either durability or availability

**H4.** Which Kafka-specific metrics does the chapter identify as the earliest signs of consumer or producer overload?
A) Free disk space and page cache hit ratio
B) Request latencies and consumer lag
C) Class loading/unloading statistics
D) Active controller count only

## Very Hard

**V1.** A stretched cluster across three data centers achieves RTO = 0 and RPO = 0. Why does the book say you need at least three data centers (not two) to achieve this with KRaft?
A) KRaft requires exactly three brokers total
B) The KRaft quorum requires a majority of controllers to be operational, which needs at least three independent locations
C) Kafka's replication factor is capped at three
D) Three data centers are required only for regulatory compliance, not technical reasons

**V2.** In an active-passive disaster recovery configuration, why is RPO typically greater than zero?
A) The passive cluster never receives any replicated data
B) Replication to the passive cluster is asynchronous, so some data may not have been replicated at the moment of failure
C) RPO is always zero in active-passive configurations
D) The active cluster stops accepting writes during replication

**V3.** What is the key distinguishing feature of an active-active disaster recovery configuration compared to active-passive, and what new risk does it introduce?
A) Active-active has no risk at all because both sites are identical
B) Both data centers are fully operational simultaneously, achieving RTO = 0, but asynchronous bidirectional replication introduces the possibility of data conflicts or loss (RPO > 0)
C) Active-active uses synchronous replication, guaranteeing RPO = 0
D) Active-active requires no cross-cluster replication at all
