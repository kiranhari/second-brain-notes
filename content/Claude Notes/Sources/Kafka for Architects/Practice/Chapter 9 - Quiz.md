---
title: "Chapter 9 — Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 9 — Quiz

Source chapter: [[Chapter 9 - Managing Kafka within the enterprise]]
Answers: [[Chapter 9 - Quiz - Answers]]

## Medium

**M1.** What are the two primary server roles in a Kafka cluster?
A) Primary and Replica
B) Broker and Controller
C) Leader and Follower only
D) Producer and Consumer

**M2.** Where does the authoritative, committed cluster metadata live in KRaft mode?
A) In a regular replicated Kafka topic read by all brokers
B) In the Raft log managed exclusively by the controller quorum
C) In each broker's local configuration file
D) In the `__consumer_offsets` topic

**M3.** What is the formula for the number of controllers needed to tolerate N simultaneous failures?
A) N+1
B) 2N
C) 2N+1
D) N^2

**M4.** Which Kafka Streams/KRaft-adjacent property, if left unset on a server, causes it to default to legacy ZooKeeper mode?
A) `node.id`
B) `controller.quorum.voters`
C) `process.roles`
D) `listeners`

## Hard

**H1.** In the leader-controller failover process, what must a newly-elected leader verify before it starts serving requests?
A) Nothing — it serves requests immediately upon winning the election
B) That it has all previously committed log entries, fetching any gaps from other controllers first
C) That all brokers have reconnected to it
D) That ZooKeeper has approved the election

**H2.** Why does the book say Confluent Cloud, Amazon MSK, and Aiven each introduce a vendor lock-in risk?
A) They all use a completely different wire protocol than open-source Kafka
B) Each offers proprietary features/integrations (RBAC, tight IAM integration, multicloud replication) that complicate migrating away, compounded by egress fees at scale
C) They do not support the Kafka protocol at all
D) They require proprietary client libraries incompatible with the Kafka API

**H3.** Why is Kafka's autoscaling fundamentally different from scaling a stateless microservice?
A) Kafka has no concept of a broker
B) Each broker owns specific partitions, and adding a broker does not automatically rebalance data onto it — partition movement must happen explicitly
C) Kafka brokers cannot run more than one partition each
D) Kafka automatically rebalances partitions within milliseconds of adding a broker

**H4.** What does `ssl.client.auth=required` control on a Kafka broker?
A) Whether TLS is used at all
B) Whether clients must present their own certificate (mutual TLS)
C) Whether SASL is required in addition to TLS
D) The maximum TLS protocol version allowed

## Very Hard

**V1.** According to the chapter, what specifically does TLS/SSL in Kafka fail to protect, even when fully enabled for all client-broker traffic?
A) Data in transit between producer and broker
B) Data at rest on the broker's disk, which is stored decrypted/plaintext
C) The broker's own listener configuration
D) Nothing — TLS protects everything end-to-end automatically

**V2.** Why does the book say the `kafka-acls --producer` convenience flag is insufficient for a producer that needs exactly-once semantics?
A) It grants no permissions at all
B) It does not grant `IdempotentWrite` or transactional-ID permissions, which exactly-once semantics require
C) It only works for consumers, not producers
D) It requires a separate ZooKeeper connection

**V3.** For the Customer 360 ODS, why did the team choose mTLS specifically for client-to-broker traffic while using SASL_PLAINTEXT for broker-to-controller and inter-broker traffic?
A) mTLS is required by Kafka for all traffic by default
B) Client-to-broker traffic is the most exposed/cross-boundary, justifying strong authentication+encryption, while internal traffic is protected by network segmentation, avoiding unnecessary TLS overhead
C) SASL_PLAINTEXT is actually more secure than mTLS
D) The team had no certificates available for internal traffic
