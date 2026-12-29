---
title: "Chapter 10 — Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 10 — Quiz

Source chapter: [[Chapter 10 - Organizing a Kafka project]]
Answers: [[Chapter 10 - Quiz - Answers]]

## Medium

**M1.** According to the chapter, what should happen before a team starts designing events, schemas, or Kafka brokers for a new use case?
A) Choose the replication factor
B) Answer the strategic question of what business outcomes are being achieved, via business discovery
C) Select a message compression algorithm
D) Set up the Schema Registry

**M2.** What does Kafka guarantee about message ordering?
A) Global ordering across the entire topic
B) Ordering only within a single partition
C) Ordering only across consumer groups
D) No ordering guarantee under any circumstance

**M3.** What is the default value of `auto.create.topics.enable`, and what does the chapter recommend for shared production clusters?
A) Default `false`; recommend enabling it in production
B) Default `true`; recommend disabling it in production
C) Default `true`; recommend leaving it enabled everywhere
D) The property does not have a default value

**M4.** In the GitOps model described in the chapter, what is stored in Git — a script that creates the topic, or something else?
A) A script that creates the topic step by step
B) The declarative desired final state of the topic's configuration
C) A binary snapshot of the Kafka broker's disk
D) Nothing; Git only stores access credentials

## Hard

**H1.** Per section 10.2.2, who is responsible for maintaining a Kafka topic's schema and configuration artifacts, and why?
A) The consumer team, because they define what data they need
B) The producer team, because it determines the structure of the data being published
C) A central platform team, regardless of who produces or consumes
D) Whichever team created the Git repository first

**H2.** What is the key difference between EmbeddedKafkaBroker and Testcontainers for integration testing, per the chapter?
A) EmbeddedKafkaBroker requires Docker; Testcontainers does not
B) EmbeddedKafkaBroker is an in-memory broker limited to the Spring ecosystem; Testcontainers runs a real Dockerized broker across languages with higher fidelity but more overhead
C) They are functionally identical with no trade-offs
D) Testcontainers cannot test consumer behavior, only producer behavior

**H3.** Why does the chapter recommend against using a dedicated shared real Kafka cluster for routine integration testing?
A) Real clusters cannot run producer or consumer tests at all
B) It requires maintaining the full ecosystem (controllers, Schema Registry, Connect), creates coordination problems across teams, and needs a clean state per test run
C) Real clusters are always more expensive than any other option regardless of team size
D) Real clusters do not support ACLs

**H4.** What does the Kafka Streams `TopologyTestDriver` let you do?
A) Deploy a topology directly to production without code changes
B) Test an entire Kafka Streams topology without requiring a running Kafka cluster, using TestInputTopic/TestOutputTopic objects
C) Automatically generate a topology from a business requirement document
D) Replace the need for any unit testing of stream processing logic

## Very Hard

**V1.** A team sets up a shared Kafka cluster for Dev and UAT to save cost. Per section 10.2.4, which combination of safeguards does the chapter say is required to make this safe?
A) Nothing extra is needed beyond normal topic naming
B) Topic name prefixes per environment, separate Schema Registries per environment, strict per-environment credentials/ACLs, environment-based configuration, and quota enforcement
C) Only a firewall rule separating the two environments
D) A single shared Schema Registry is sufficient as long as ACLs exist

**V2.** The chapter states that GitOps "forces us to store the state of our target system" rather than scripts that create it. What specific capability does this unlock that scripting-based management does not provide as a natural consequence?
A) Faster broker startup times
B) A reconciliation loop that can calculate the diff between desired and actual state and apply only the necessary delta, making drift detectable
C) The ability to run Kafka without any replication
D) Automatic schema compatibility without a Schema Registry

**V3.** Why does the chapter emphasize using percentile-based latency metrics (P95/P99) over simple averages when defining latency requirements?
A) Percentiles are easier to calculate than averages
B) Averages can mask spikes and outliers, while percentiles better represent real-world performance including tail behavior
C) Kafka's monitoring tools only support percentile metrics
D) Averages are only valid for throughput, never for latency
