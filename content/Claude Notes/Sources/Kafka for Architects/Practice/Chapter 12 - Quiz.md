---
title: "Chapter 12 — Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 12 — Quiz

Source chapter: [[Chapter 12 - What's next for Kafka]]
Answers: [[Chapter 12 - Quiz - Answers]]

## Medium

**M1.** According to the chapter, what is the dominant characteristic of most current Kafka implementations from an application developer's perspective?
A) Fully automated with no manual configuration
B) Highly handcrafted, with repeated custom wiring for consumption, retries, and schema management
C) Entirely managed by low-code platforms already
D) Built exclusively on the Processor API

**M2.** What two named low-code platforms does the chapter cite as using Kafka directly as their integration backbone?
A) TensorFlow Serving and MLflow
B) Nussknacker and Quix
C) WarpStream and AutoMQ
D) MirrorMaker and Cluster Linking

**M3.** Why can't a browser-compiled WASM module connect to Kafka using a standard Kafka client library?
A) WASM modules cannot be larger than 1MB
B) Kafka requires Java, and WASM only supports C/C++/Rust
C) Kafka uses a binary protocol over raw TCP, which browsers cannot open directly
D) Browsers block all outbound network connections by default

**M4.** In the serverless event-processing pattern shown in figure 12.3, what triggers the Lambda function?
A) A scheduled cron job
B) An HTTP request arriving via AWS API Gateway
C) A Kafka consumer poll timeout
D) A direct TCP connection from the browser

## Hard

**H1.** What is the key difference between Kafka at the edge and a standard managed cloud Kafka deployment?
A) Edge Kafka uses a different wire protocol
B) Edge Kafka runs close to the event source under constrained resources and forwards data centrally when connectivity allows
C) Edge Kafka cannot be replicated to any central cluster
D) Edge Kafka does not support producers, only consumers

**H2.** In diskless Kafka (KIP-1150), what replaces the role that the local sequential log played in maintaining message ordering?
A) A vector clock embedded in each message
B) The batch coordinator, which tracks batch locations and assigns offsets
C) Ordering is no longer guaranteed at all
D) The producer's system clock timestamp

**H3.** Why does diskless Kafka eliminate the need for a dedicated partition leader?
A) Because diskless topics don't support partitions
B) Because storage is now shared and accessible, so any broker can serve read requests
C) Because the batch coordinator itself serves all reads directly
D) Because consumers connect directly to object storage, bypassing brokers entirely

**H4.** What distinguishes a stream-table join pattern (from chapter 8) that the book draws on when describing Kafka as a feature store?
A) Nothing — feature stores don't use compacted topics
B) Compacted topics retain only the latest value per key, giving low-latency access to current feature values by entity
C) Feature stores require transactional writes, which diskless topics disable
D) Feature values must be stored in a relational database, never a Kafka topic

## Very Hard

**V1.** The chapter names two explicit, initial limitations of diskless topics under KIP-1150 at time of writing. What are they?
A) No consumer groups and no partitions
B) No log compaction and no transactional writes
C) No producers and no schema validation
D) No replication and no object storage support

**V2.** Why does the book characterize serverless functions as poorly suited to "core Kafka consumption," even though they work well for simple event transformation?
A) Serverless functions cannot connect to any messaging system
B) Kafka's model depends on long-lived consumers with stable partition ownership, which conflicts with short-lived, stateless function instances
C) AWS Lambda cannot be triggered by API Gateway
D) Kafka topics cannot be read by functions written in non-JVM languages

**V3.** What is the central analogy the chapter draws to justify Kafka as a coordination layer for AI agents?
A) Agents are identical to Kafka Connect connectors
B) The agent's observe-decide-act loop maps onto the same consume-process-produce pattern underlying Kafka Streams applications
C) AI agents require a dedicated Kafka cluster separate from all other workloads
D) Agents replace the need for consumer groups entirely
