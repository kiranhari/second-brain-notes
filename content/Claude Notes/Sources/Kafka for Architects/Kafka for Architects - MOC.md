---
title: "Kafka for Architects - MOC"
tags: [moc, book-notes, kafka]
---

# Kafka for Architects — Map of Content

*Kafka for Architects: Event-driven architecture, logs, microservices, real-time event processing* — Katya Gorshkova (Manning Publications). A technical reference for architects evaluating, designing, and operating Kafka-based systems, built around one running case study: Northwind Insurance's **Customer 360 operational data store (ODS)**, which recurs from Chapter 3 onward.

> [!note] Status
> Complete — all 12 chapters, each with original book figures, a runnable worked example, exercises, a tiered quiz, first-principles assignments, and flashcards. Cheat Sheet, Links note, this MOC, the Canvas board, and a 5-week [[Kafka for Architects - Study Plan|Study Plan]] are all built.

## Part 1 — Exploring Kafka building blocks

1. [[Chapter 1 - Getting to know Kafka as an architect]] — Kafka replaces synchronous service coupling with a durable, replayable event log; introduces brokers, controllers (KRaft), pub-sub, and the commit log.
2. [[Chapter 2 - Kafka cluster data architecture]] — Topics are partitioned, replicated commit logs; partition count and replication factor are the two hardest-to-change decisions you make early.
3. [[Chapter 3 - Kafka clients and message production]] — Producer behavior (durability, ordering, throughput) is entirely configuration-driven: `acks`, `partitioner.class`, `batch.size`, `linger.ms`.
4. [[Chapter 4 - Creating consumer applications]] — Consumer groups, the coordinator/leader split, rebalancing, and offset-commit strategy explain almost every real-world consumer bug.

## Part 2 — Solving problems with Kafka

5. [[Chapter 5 - Kafka in real-world use cases]] — Kafka's pull-based, partitioned, no-broker-logic profile fits event-driven microservices, data integration, log collection, and streaming — and explicitly not request-response or strict global ordering; contrasted with RabbitMQ, Pulsar, and cloud-native options.
6. [[Chapter 6 - Defining data contracts]] — The schema is the real contract (Kafka itself validates nothing); fact vs. delta events, compatibility modes, and Schema Registry govern how independently producers/consumers can evolve.
7. [[Chapter 7 - Kafka interaction patterns]] — Smart-endpoints/dumb-pipes, CQRS, event sourcing, data mesh, and Kafka Connect are Kafka's strengths; idempotence/transactions/the outbox pattern all exist to compensate for the lack of cross-system atomicity.
8. [[Chapter 8 - Designing streaming applications]] — Kafka Streams/ksqlDB/Flink turn "read-transform-write" into a managed graph of tasks, state stores, and changelogs; windowing and join semantics decide correctness.

## Part 3 — Delivering projects with Kafka

9. [[Chapter 9 - Managing Kafka within the enterprise]] — Three decisions in disguise: KRaft metadata quorum, on-prem/cloud/hybrid deployment, and TLS/authn/authz — all governed by majority-quorum agreement.
10. [[Chapter 10 - Organizing a Kafka project]] — Requirements-first, GitOps-managed cluster config, and a three-layer test strategy (unit/integration/performance) are what makes a Kafka project succeed.
11. [[Chapter 11 - Operating Kafka]] — Day-2 operations: upgrades, broker scaling, layered monitoring, throughput-vs-latency and durability-vs-availability trade-offs, and RTO/RPO-driven disaster recovery.
12. [[Chapter 12 - What's next for Kafka]] — Kafka as a general-purpose backbone: orchestration, WASM/serverless/edge runtimes, diskless Kafka (storage/broker decoupling), and the AI/ML feature-store/agent-memory use case.

## How the chapters build on each other

```mermaid
flowchart TD
    subgraph Part1["Part 1 — Building blocks"]
        C1[Ch1: Ecosystem & architecture] --> C2[Ch2: Cluster, topics, partitions]
        C2 --> C3[Ch3: Producers]
        C3 --> C4[Ch4: Consumers]
    end
    subgraph Part2["Part 2 — Solving problems"]
        C5[Ch5: Use cases & alternatives]
        C6[Ch6: Data contracts / Schema Registry]
        C7[Ch7: Interaction patterns, Connect, transactions]
        C8[Ch8: Streaming — Kafka Streams/ksqlDB/Flink]
        C5 --> C6 --> C7 --> C8
    end
    subgraph Part3["Part 3 — Delivering projects"]
        C9[Ch9: Enterprise mgmt — KRaft, deployment, security]
        C10[Ch10: Project org, GitOps, testing]
        C11[Ch11: Operating — upgrades, monitoring, DR]
        C12[Ch12: What's next — WASM, diskless, AI/ML]
        C9 --> C10 --> C11 --> C12
    end
    C4 --> C5
    C8 --> C9
    ODS[("Customer 360 ODS\n(running case study)")]
    C3 -.feeds.-> ODS
    C4 -.feeds.-> ODS
    C6 -.feeds.-> ODS
    C7 -.feeds.-> ODS
    C8 -.feeds.-> ODS
    C9 -.feeds.-> ODS
    C10 -.feeds.-> ODS
```

## Vault structure built

```
Claude Notes/Sources/Kafka for Architects/
  Chapter 1-12 - <Title>.md          12 chapter "bible" notes
  Kafka for Architects - MOC.md       this file
  Kafka for Architects - Canvas.canvas  visual skim board (chapter gists)
  Kafka for Architects - Cheat Sheet.md  every term/config, one line each
  Kafka for Architects - Links.md       every external link used, by chapter
  Examples/                           12 runnable worked examples (configs, schemas, SQL, pseudocode)
  Images/                             114 extracted/rendered figures from the book
  Flashcards/
    Kafka for Architects - Flashcards.md  ~210 cards, Obsidian Spaced Repetition syntax
  Practice/                           72 files: Exercises, Quiz, First-Principles Assignments (+ Answers) × 12 chapters
```

## Study coverage overview

| Chapter | Exercises | Quiz tiers | First-principles assignments | Flashcards |
|---|---|---|---|---|
| 1 | 6 | Medium/Hard/Very Hard | 4-5 | 15 |
| 2 | 6 | Medium/Hard/Very Hard | 5 | 15 |
| 3 | 6 | 5/5/5 | 5 | 15 |
| 4 | 6 | 4/4/3 | 5 | 15 |
| 5 | 6 | 6/5/5 | 4 | 30 |
| 6 | 6 | 6/6/5 | 5 | 15 |
| 7 | 6 | 6/5/4 | 5 | 22 |
| 8 | 6 | Medium/Hard/Very Hard (11 total) | 5 | 15 |
| 9 | ~6 | Medium/Hard/Very Hard | 4-5 | 21 |
| 10 | ~6 | Medium/Hard/Very Hard | 4-5 | 16 |
| 11 | ~6 | Medium/Hard/Very Hard | 4-5 | 17 |
| 12 | ~5 | 4/4/4 | 3-4 | 15 |

## Open decisions flagged across all chapters

- Partition count and replication factor for your own topics (Ch2) — hard to change later, worth deciding deliberately up front.
- Which data format and compatibility mode fits your organization's deploy cadence (Ch6).
- Request-response vs. CQRS vs. event sourcing for your own service boundaries (Ch7).
- Kafka Streams vs. ksqlDB vs. Flink for your stream-processing needs (Ch8).
- On-prem vs. cloud vs. hybrid deployment, and your actual RTO/RPO targets (Ch9, Ch11).
- How much of KIP-1150 "diskless Kafka" to track now vs. wait for GA (Ch12).

## Recurring theme

Nearly every chapter reduces to the same tension: Kafka's architecture (append-only log, no broker-side logic, pull-based consumption) buys you massive decoupling and scale, but it also means the *architect* — not the platform — has to actively design for ordering, consistency, schema evolution, and delivery guarantees that a traditional broker might have handled for you. The book's recurring answer is "make it a configuration/design decision up front," not "let Kafka figure it out."

## Links & resources
- Cheat Sheet: [[Kafka for Architects - Cheat Sheet]]
- Flashcard deck: [[Kafka for Architects - Flashcards]]
- Links note: [[Kafka for Architects - Links]]
- Canvas board: [[Kafka for Architects - Canvas]]
- Study Plan: [[Kafka for Architects - Study Plan]]
