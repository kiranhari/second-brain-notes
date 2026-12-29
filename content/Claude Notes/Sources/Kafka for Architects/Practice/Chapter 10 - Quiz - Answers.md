---
title: "Chapter 10 — Quiz — Answers"
tags: [book-notes, kafka, quiz]
---

# Chapter 10 — Quiz — Answers

Source chapter: [[Chapter 10 - Organizing a Kafka project]]
Quiz: [[Chapter 10 - Quiz]]

## Medium

**M1. B** — Answer the strategic question of what business outcomes are being achieved, via business discovery.
The chapter is explicit that skipping this and jumping straight to technical modeling risks an inaccurate model of a messy real-world process — missing edge cases, timing constraints, or approval steps.

**M2. B** — Ordering only within a single partition.
"Kafka does not support global ordering, only per-partition ordering." If ordering matters across the business process, the partitioning key must be chosen deliberately to route related events to the same partition.

**M3. B** — Default `true`; recommend disabling it in production.
`auto.create.topics.enable` defaults to `true`, which is fine for dev/playground environments but unsuitable for production clusters shared across teams — the chapter recommends setting it (and `auto.register.schemas`) to `false` there.

**M4. B** — The declarative desired final state of the topic's configuration.
"Instead of committing scripts that create Kafka topics, we store the desired final state—a declarative definition of the topic with its full configuration." This is called out as GitOps's single most important advantage.

## Hard

**H1. B** — The producer team, because it determines the structure of the data being published.
Data ownership naturally falls on whoever controls the data's structure. Consumer teams can request changes, but only via pull requests reviewed and merged by the producer team.

**H2. B** — EmbeddedKafkaBroker is an in-memory broker limited to the Spring ecosystem; Testcontainers runs a real Dockerized broker across languages with higher fidelity but more overhead.
The chapter states EmbeddedKafkaBroker "may not support every Kafka feature—especially edge cases—and it's not available outside the Spring ecosystem," while Testcontainers gives "higher confidence: tests exercise real network, protocol, and persistence paths" at the cost of needing Docker and more execution time.

**H3. B** — It requires maintaining the full ecosystem (controllers, Schema Registry, Connect), creates coordination problems across teams, and needs a clean state per test run.
The chapter also notes network latency/performance fluctuate based on cluster load, making results inconsistent — on top of the operational and coordination overhead.

**H4. B** — Test an entire Kafka Streams topology without requiring a running Kafka cluster, using TestInputTopic/TestOutputTopic objects.
`TopologyTestDriver` lets you pipe records into input topics and verify output from output topics, with no mock producers/consumers and no real cluster needed, including simulating time progression for stateful processing.

## Very Hard

**V1. B** — Topic name prefixes per environment, separate Schema Registries per environment, strict per-environment credentials/ACLs, environment-based configuration, and quota enforcement.
The chapter lists all five as required when sharing a single cluster across lower environments, specifically to prevent schema conflicts, cross-environment access, and resource overuse.

**V2. B** — A reconciliation loop that can calculate the diff between desired and actual state and apply only the necessary delta, making drift detectable.
Because Git stores the target state (not a sequence of imperative steps), the CI/CD pipeline — or a periodic validation pass — can always compare "what we want" to "what exists" and surface or correct any divergence, including manual out-of-band changes.

**V3. B** — Averages can mask spikes and outliers, while percentiles better represent real-world performance including tail behavior.
The chapter explicitly calls average latency "less common" and "less useful on its own, as it can mask spikes and outliers," preferring P95/P99 and maximum-latency metrics.
