---
title: "Chapter 9 — Quiz — Answers"
tags: [book-notes, kafka, quiz]
---

# Chapter 9 — Quiz — Answers

Source chapter: [[Chapter 9 - Managing Kafka within the enterprise]]
Quiz: [[Chapter 9 - Quiz]]

## Medium

**M1.** B) Broker and Controller — "The servers participating in the cluster assume one of two primary roles: Broker... Controller."

**M2.** B) In the Raft log managed exclusively by the controller quorum — "The authoritative source of truth for cluster-wide metadata resides exclusively within the Raft log managed by the controller quorum."

**M3.** C) 2N+1 — "the voting set is sized to 2N+1 nodes: even if N nodes fail, the remaining N + 1 nodes still form a majority."

**M4.** C) `process.roles` — "If this property is not set, the server is assumed to be running in ZooKeeper mode."

## Hard

**H1.** B) That it has all previously committed log entries, fetching any gaps from other controllers first — "First, it ensures that its local metadata state is consistent by verifying it has all previously committed log entries. If any entries are missing, the leader fetches them from other controllers."

**H2.** B) Each offers proprietary features/integrations (RBAC, tight IAM integration, multicloud replication) that complicate migrating away, compounded by egress fees at scale — matches the book's specific examples (Confluent Cloud's RBAC/schema constraints/mirroring, Amazon MSK's IAM/Kinesis/CloudWatch integration, Aiven's multicloud replication customizations) plus the egress-fee point.

**H3.** B) Each broker owns specific partitions, and adding a broker does not automatically rebalance data onto it — partition movement must happen explicitly — "Kafka does not automatically redistribute partitions when a new broker is added, which makes scaling more complex."

**H4.** B) Whether clients must present their own certificate (mutual TLS) — "A key property, ssl.client.auth, determines whether client authentication is required. If mutual TLS (mTLS) is enabled, clients must also generate their own keys."

## Very Hard

**V1.** B) Data at rest on the broker's disk, which is stored decrypted/plaintext — "Kafka's native encryption mechanisms only apply to data in motion... When a client sends encrypted data, the broker decrypts it and stores it in plaintext."

**V2.** B) It does not grant `IdempotentWrite` or transactional-ID permissions, which exactly-once semantics require — "the —producer flag does not grant idempotent write permissions (IdempotentWrite) or transactional ID permissions, which are required for exactly-once semantics."

**V3.** B) Client-to-broker traffic is the most exposed/cross-boundary, justifying strong authentication+encryption, while internal traffic is protected by network segmentation, avoiding unnecessary TLS overhead — "the team chose mTLS for client traffic—exposed and cross-boundary—and SASL over plaintext inside the private network to avoid TLS overhead, accepting the risk because the internal fabric is tightly segmented and monitored."
