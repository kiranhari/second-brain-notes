---
title: "Kafka for Architects - Links"
tags: [book-notes, kafka, links]
---

# Kafka for Architects — Links

Every external link actually used across all chapter notes (community research, sources, videos), collected by chapter.

## Chapter 1 — Getting to know Kafka as an architect

No external links were independently sourced for Chapter 1 — the web-search tool was unavailable this session, so the "What the source doesn't tell you" section was skipped rather than fabricated. The chapter note's "1.8 Online resources" list reproduces the book's own cited links verbatim (not independently verified); those are sourced from the book itself, not from external research, so they are intentionally left out of this fragment per the instruction to list only externally-used links.

## Chapter 2 — Kafka cluster data architecture

## Chapter 2 — Kafka cluster data architecture

- [Kafka Replication and Committed Messages](https://docs.confluent.io/kafka/design/replication.html) — Confluent design doc, cited by the book; depth on leader-follower sync and durability guarantees.
- [How to Choose the Number of Topics/Partitions in a Kafka Cluster?](https://www.confluent.io/blog/how-choose-number-topics-partitions-kafka-cluster/) — Confluent blog, cited by the book; used in the "community perspective" section for more concrete per-broker partition-count guidance than the chapter gives.
- [Kafka topic partitioning: Strategies and best practices](https://newrelic.com/blog/best-practices/effective-strategies-kafka-topic-partitioning) — New Relic, cited by the book; operations-angle reinforcement of the chapter's key-skew/hotspot example.
- [Understanding Kafka Compaction](https://www.naleid.com/2023/07/30/understanding-kafka-compaction.html) — naleid.com, cited by the book; alternate walkthrough of compaction timing mechanics.
- [Deep dive into Apache Kafka storage internals: segments, rolling and retention](https://strimzi.io/blog/2021/12/17/kafka-segment-retention/) — Strimzi, cited by the book; deeper technical follow-up on segment/retention internals.
- [Kafka Topic Configuration Reference for Confluent Platform](https://docs.confluent.io/platform/current/installation/configuration/topic-configs.html) — Confluent, cited by the book; official reference for every topic-level config property named in the chapter.

## Chapter 3 — Kafka clients and message production

## Chapter 3 — Kafka clients and message production
Source note: [[Chapter 3 - Kafka clients and message production]]

- [Kafka Protocol Guide](https://kafka.apache.org/protocol.html) — official wire-protocol/API-version reference, cited by the chapter for low-level client/broker communication.
- [Kafka Listeners — Explained](https://www.confluent.io/blog/kafka-listeners-explained/) — Confluent blog cited by the chapter on internal/external/inter-broker listener configuration.
- [Kafka Producer Configuration Reference for Confluent Platform](https://docs.confluent.io/platform/current/installation/configuration/producer-configs.html) — cited by the chapter as the full producer config parameter reference.
- [Kafka Acks Explained](https://betterprogramming.pub/kafka-acks-explained-c0515b3b707e) — cited by the chapter for acknowledgment-mode tradeoffs.
- [Understanding Kafka partition assignment strategies and how to write your own custom assignor](https://medium.com/streamthoughts/understanding-kafka-partition-assignment-strategies-and-how-to-write-your-own-custom-assignor-ebeda1fc06f3) — cited by the chapter, deep-dive on consumer-group partition assignment (foreshadows chapter 4).
- [Spring for Apache Kafka](https://spring.io/projects/spring-kafka) — cited by the chapter, high-level framework for Kafka integration in Spring apps.
- [Spring Cloud Stream](https://spring.io/projects/spring-cloud-stream) — cited by the chapter, messaging-middleware abstraction framework.

## Chapter 4 — Creating consumer applications

# Chapter 4 external links

- [Confluent Kafka consumer configuration reference](https://docs.confluent.io/platform/current/installation/configuration/consumer-configs.html) — book-cited; comprehensive property reference used to cross-check the batch/timeout property definitions in section 4.2.6–4.2.7.
- [Understanding Kafka partition assignment strategies (Medium/StreamThoughts)](https://medium.com/streamthoughts/understanding-kafka-partition-assignment-strategies-and-how-to-write-your-own-custom-assignor-ebeda1fc06f3) — book-cited; deep dive on the assignors covered in section 4.2.9, including how to write a custom one.
- [Confluent "Consumer Group Protocol" course](https://developer.confluent.io/courses/architecture/consumer-group-protocol/) — book-cited; explains the coordinator/leader protocol from section 4.2.3 in more depth.
- [Confluent blog: Apache Kafka message compression](https://www.confluent.io/blog/apache-kafka-message-compression/) — book-cited; supports the producer-vs-broker compression trade-offs in section 4.4.
- [Confluent REST Proxy documentation](https://docs.confluent.io/platform/current/kafka-rest/index.html) — book-cited; official docs for the REST Proxy covered in section 4.5.
- [Strimzi Kafka Bridge documentation](https://strimzi.io/docs/bridge/latest/) — book-cited; the Kubernetes-oriented alternative to Confluent REST Proxy mentioned in section 4.5.
- [Confluent blog: dynamic vs. static Kafka consumer rebalancing](https://www.confluent.io/blog/dynamic-vs-static-kafka-consumer-rebalancing/) — book-cited; expands on static group membership (section 4.2.8).
- [KIP-848: The Next Generation of the Consumer Rebalance Protocol](https://cwiki.apache.org/confluence/display/KAFKA/KIP-848%3A+The+Next+Generation+of+the+Consumer+Rebalance+Protocol) — book-cited; the official proposal behind section 4.2.10.

## Chapter 5 — Kafka in real-world use cases

## Chapter 5 — Kafka in real-world use cases

- [Top 5 Kafka use cases](https://blog.bytebytego.com/p/ep92-top-5-kafka-use-cases) — book's own listed reading, a short guide to the five most popular Kafka use cases.
- [Event Sourcing using Apache Kafka](https://www.confluent.io/blog/event-sourcing-using-apache-kafka/) — book's own listed reading, overview of event-sourced application design on Kafka.
- [When NOT to use Apache Kafka?](https://www.kai-waehner.de/blog/2022/01/04/when-not-to-use-apache-kafka/) — book's own listed reading, overview of poor-fit use cases for Kafka.
- [Beyond Limits: Produce large records without undermining Apache Kafka](https://conduktor.io/blog/beyond-limits-produce-large-records-without-undermining-apache-kafka) — book's own listed reading, large-record handling without hurting performance.
- [Does Apache Kafka really preserve message ordering?](https://aiven.io/blog/kafka-real-ordering) — book's own listed reading, what Kafka can/can't guarantee about ordering.
- [Ensuring Message Ordering in Kafka: Strategies and Configurations](https://www.baeldung.com/kafka-message-ordering) — book's own listed reading, how client settings affect ordering guarantees.
- [Kafka vs. Pulsar: Streaming data platforms compared](https://quix.io/blog/kafka-vs-pulsar-comparison) — book's own listed reading, comparison across architecture/performance/ecosystem.

Note: web search tooling was unavailable in this session, so no independent community-research links (beyond the book's own "Online resources" list) were added for this chapter.

## Chapter 6 — Defining data contracts

# Chapter 6 external links

- [Schema Registry Concepts for Confluent Platform](https://docs.confluent.io/platform/current/schema-registry/fundamentals/index.html) — book-cited; core concepts for how schemas are stored, versioned, and used (section 6.1).
- [Building an Event-Driven Data Mesh](https://learning.oreilly.com/library/view/building-an-event-driven/9781098127596/) — book-cited; patterns/best practices for event-driven architectures (6.6 online resources).
- [What do you mean by Event-Driven?](https://martinfowler.com/articles/201701-event-driven.html) — book-cited; Martin Fowler's overview of event-driven architecture styles (6.6).
- [Should You Put Several Event Types in the Same Kafka Topic?](https://www.confluent.io/blog/put-several-event-types-kafka-topic/) — book-cited; trade-offs of multiple event types per topic, directly relevant to section 6.4.3's subject strategies (6.6).
- [Schemas for Kafka topics: Multiple Schemas vs. Composite Schemas](https://medium.com/@bryan_56456/schemas-for-kafka-topics-multiple-schemas-vs-composite-schemas-comprehensive-comparison-b34880e81987) — book-cited; comparison of schema-structuring approaches (6.6).
- [Confluent: Schema Evolution and Compatibility](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html) — community research; current guidance on BACKWARD/FORWARD/FULL modes, the Kafka Streams BACKWARD-only constraint, Protobuf's FORWARD-compatibility trap for new message types, and numeric-type changes that pass compatibility checks but can corrupt data downstream.
- [Confluent: Why Avro for Kafka Data (Jay Kreps)](https://www.confluent.io/blog/avro-kafka-data/) — community research; the original rationale for choosing Avro over JSON/XML at Kafka's origin, plus concrete field-level best practices (use enums over magic strings, require `doc` fields) not spelled out in the book.

## Chapter 7 — Kafka interaction patterns

# Chapter 7 external links

- [Kong: "What is a Service Mesh?"](https://konghq.com/blog/learning-center/what-is-a-service-mesh) — book-cited; tutorial-style overview behind section 7.1.1's service mesh explanation.
- [Envoy: Kafka mesh filter documentation](https://www.envoyproxy.io/docs/envoy/latest/configuration/listeners/network_filters/kafka_mesh_filter) — book-cited; the experimental feature mentioned as bridging Kafka client libraries and service meshes.
- [DZone: "Synchronous Kafka: Using Spring Request-Reply"](https://dzone.com/articles/synchronous-kafka-using-spring-request-reply-1) — book-cited; step-by-step guide to the request-response pattern from section 7.1.2.
- [Confluent Hub connector marketplace](https://www.confluent.io/hub) — book-cited; where to find source/sink connector plugins discussed in section 7.3.
- [Confluent: Kafka Connect architecture documentation](https://docs.confluent.io/platform/current/connect/design.html) — book-cited; official design docs behind sections 7.3.1–7.3.2.
- [Confluent blog: "Kafka Connect Deep Dive — Converters and Serialization Explained"](https://www.confluent.io/blog/kafka-connect-deep-dive-converters-serialization-explained) — book-cited; expands on converters (section 7.3.3).
- [Confluent blog: "Transactions in Apache Kafka"](https://www.confluent.io/blog/transactions-apache-kafka) — book-cited; expands on exactly-once semantics (section 7.4.2).
- [KIP-939: Support Participation in 2PC](https://cwiki.apache.org/confluence/display/KAFKA/KIP-939%3A+Support+Participation+in+2PC) — book-cited; the proposal for distributed transaction support referenced in section 7.4.3.
- [Data Mesh Architecture reference site](https://www.datamesh-architecture.com) — book-cited; the data mesh paradigm reference behind section 7.2.

## Chapter 8 — Designing streaming applications

# Chapter 8 external links

- [Kafka Streams documentation](https://kafka.apache.org/documentation/streams/) — book-cited; official API and architecture docs for section 8.1–8.3.
- [Kafka Streams in Action, Second Edition — William P. Bejeck Jr. (Manning)](https://www.manning.com/books/kafka-streams-in-action-second-edition) — book-cited; hands-on companion for building/deploying Kafka Streams applications.
- [Confluent blog: Crossing the Streams — Joins in Apache Kafka](https://www.confluent.io/blog/crossing-streams-joins-apache-kafka/) — book-cited; deep dive on the join semantics (stream-stream, stream-table, table-table) covered in section 8.3.6.
- [ksqlDB product page (Confluent)](https://www.confluent.io/product/ksqldb/) — book-cited; referenced for section 8.4.1's ksqlDB overview.
- [Apache Flink](https://flink.apache.org) — book-cited; referenced for section 8.4.2's Flink overview.
- [Amazon Kinesis Data Analytics](https://aws.amazon.com/pm/kinesis) — book-cited; cloud-managed stream processing, section 8.4.3.
- [Azure Stream Analytics](https://azure.microsoft.com/en-us/products/stream-analytics) — book-cited; cloud-managed stream processing, section 8.4.3.
- [Google Cloud Dataflow](https://cloud.google.com/products/dataflow) — book-cited; cloud-managed stream processing, section 8.4.3.

## Chapter 9 — Managing Kafka within the enterprise

# Chapter 9 external links

- [How to (actually) Configure a Kafka Cluster in KRaft Mode for Testing & Development (Medium)](https://medium.com/@hjdjoo/how-to-actually-configure-a-kafka-cluster-in-kraft-mode-for-testing-development-8f90f09e36b1) — book-cited; practical step-by-step KRaft configuration guide for section 9.1.
- [The Apache Kafka Control Plane (Confluent Developer course)](https://developer.confluent.io/courses/architecture/control-plane/) — book-cited; explains control-plane/metadata architecture for section 9.1.
- [KRaft Configuration for Confluent Platform](https://docs.confluent.io/platform/current/kafka-metadata/config-kraft.html) — book-cited; official KRaft configuration and deployment reference for section 9.1.2.
- [Multi-Cloud Replication in Real-Time with Apache Kafka and Cluster Linking (Medium)](https://kai-waehner.medium.com/multi-cloud-replication-in-real-time-with-apache-kafka-and-cluster-linking-e02071186b36) — book-cited; multi-cloud replication architectures for section 9.2.
- [Use TLS Authentication in Confluent Platform](https://docs.confluent.io/platform/current/security/authentication/mutual-tls/overview.html) — book-cited; mTLS configuration overview for section 9.3.2/9.3.3.
- [Encryption at rest for Apache Kafka (Red Hat Developers)](https://developers.redhat.com/articles/2024/06/05/encryption-rest-apache-kafka#implementation_choices) — book-cited; at-rest encryption techniques and the Kroxylicious proxy for section 9.3.5.
- [KIP-317: Add end-to-end data encryption functionality to Apache Kafka](https://cwiki.apache.org/confluence/display/KAFKA/KIP-317%3A+Add+end-to-end+data+encryption+functionality+to+Apache+Kafka) — book-cited; the still-undecided proposal for native E2EE, section 9.3.5.
- [Migrate from ZooKeeper to KRaft on Confluent Platform](https://docs.confluent.io/platform/7.9/installation/migrate-zk-kraft.html) — added for community perspective; staged migration phases and known ACL/log-directory pitfalls not covered in the book.
- [Moving from ZooKeeper to KRaft: Operational Checklist (AutoMQ)](https://www.automq.com/blog/moving-zookeeper-to-kraft-operational-checklist) — added for community perspective; clarifies what KRaft migration does and does not automatically solve operationally.

## Chapter 10 — Organizing a Kafka project

# Chapter 10 external links

- [AsyncAPI Generator](https://github.com/asyncapi/generator) — book-cited; tooling for generating code/documentation from AsyncAPI definitions, referenced for section 10.1.3/10.2.5's AsyncAPI-to-Kafka pipeline.
- [Automate the deployment of Apache Kafka on any platform (Confluent)](https://www.confluent.io/product/confluent-platform/flexible-devops-automation/) — book-cited; tools/APIs for automating Confluent Platform deployment across environments, section 10.4.
- [Testing Kafka Streams (Apache Kafka docs)](https://kafka.apache.org/40/documentation/streams/developer-guide/testing.html) — book-cited; official documentation on unit, topology, and integration testing for Kafka Streams apps, sections 10.3.1 and 10.4.
- [Testing Kafka Applications: Testcontainers, Embedded Kafka, and Mocks (Conduktor)](https://www.conduktor.io/blog/testing-kafka-testcontainers-embedded-mocks) — community research; current guidance on the testing pyramid applied to Kafka, including a real-world warning against over-relying on Testcontainers for tests that mocks could cover.
- [Finalizing JUnit 5 test case with Kafka Streams and Spring Boot takes several minutes (testcontainers-java #8948)](https://github.com/testcontainers/testcontainers-java/discussions/8948) — community research; documents a real Testcontainers/Spring Boot shutdown-ordering gotcha not covered by the book.

## Chapter 11 — Operating Kafka

- "Monitoring Distributed Systems" (Google SRE book chapter): https://sre.google/sre-book/monitoring-distributed-systems/ — cited by the book (11.5) for distributed-systems monitoring best practices.
- Confluent, "JMX Monitoring Stacks" repository: https://github.com/confluentinc/jmx-monitoring-stacks — cited by the book (11.5); ready-to-run JMX monitoring stacks for Kafka.
- Apache Kafka official documentation, "Upgrading Kafka": https://kafka.apache.org/documentation/#upgrade — cited by the book (11.5) for upgrade guidance.
- Confluent, "Supported Versions and Interoperability for Confluent Platform": https://docs.confluent.io/platform/current/installation/versions-interoperability.html — cited by the book (11.5) for version compatibility across Confluent Platform components.
- Strimzi, GitHub issue #11019, "Explicitly add JmxReporter to metric.reporters when JMX Exporter is enabled": https://github.com/strimzi/strimzi-kafka-operator/issues/11019 — used in the chapter's community-perspective section to document a real Kafka 4.0 interaction between custom metric.reporters (e.g., Cruise Control) and JMX exporter metrics silently dropping.
- Strimzi Kubernetes monitoring guide: https://klogic.io/blog/strimzi-kafka-monitoring/ — used to note that default JMX exporter rules over-collect per-topic/per-partition series on larger clusters.
- OneUptime, "How to Monitor Kafka Metrics with Prometheus": https://oneuptime.com/blog/post/2026-01-26-kafka-prometheus-monitoring/view — used to confirm that consumer lag requires a dedicated exporter (Kafka Exporter / kafka-lag-exporter), since broker-side JMX alone does not expose it.

## Chapter 12 — What's next for Kafka

# Chapter 12 external links

- [Nussknacker](https://nussknacker.io) — book-cited; low-code streaming platform using Kafka as its backbone, section 12.1.
- [Quix](https://quix.io) — book-cited; low-code streaming platform using Kafka as its backbone, section 12.1.
- [Apache StreamPipes](https://streampipes.apache.org) — book-cited; plugin-based low-code platform supporting multiple messaging systems, section 12.1.
- [WebAssembly](https://webassembly.org) — book-cited; reference for WASM itself, section 12.2.1.
- [Redpanda Data Transforms](https://www.redpanda.com/blog/wasm-architecture) — book-cited; broker-side WASM transform example referenced as a template for future Kafka direction, section 12.2.1.
- [KIP-1150: Diskless Topics (Apache Kafka wiki)](https://cwiki.apache.org/confluence/display/KAFKA/KIP-1150%3A+Diskless+Topics) — book-cited; the core proposal discussed in section 12.3.
- [Aiven: KIP-1150 Accepted, and the Road Ahead](https://aiven.io/blog/kip-1150-accepted-and-the-road-ahead) — added via community research; confirms KIP-1150's March 2026 acceptance and project history.
- [softwaremill.com: Diskless Kafka, Object Storage, KIP-1150, and Kafka's Future](https://softwaremill.com/diskless-kafka-object-storage-kip-1150-and-kafkas-future/) — added via community research; distinguishes "accepted direction" from "shipped feature," notes sub-KIPs still under discussion.
- [Conduktor: Diskless Kafka glossary entry](https://www.conduktor.io/glossary/diskless-kafka) — added via community research; comparison table of tiered storage vs. diskless and vendor implementations (Aiven Inkless, WarpStream, AutoMQ).
- [AutoMQ: KIP-1150 Diskless Topics Explained](https://www.automq.com/blog/kip-1150-explained-diskless-topics-kafka-future) — added via community research; timeline projection and cost-savings analysis.
- [github.com/aiven/inkless](https://github.com/aiven/inkless) — added via community research; reference implementation of KIP-1150.
- [topicpartition.io: KIP-1150 in Apache Kafka is a big deal](https://topicpartition.io/blog/kip-1150-diskless-topics-in-apache-kafka) — added via community research; cost and latency comparison data for diskless vs. classic tiered Kafka.
- [TensorFlow Serving](https://www.tensorflow.org) — book-cited; ML framework with native Kafka integration, section 12.4.1.
- [MLflow](https://mlflow.org) — book-cited; ML framework with native Kafka integration, section 12.4.1.
- [Seldon](https://www.seldon.io) — book-cited; ML framework with native Kafka integration, section 12.4.1.

