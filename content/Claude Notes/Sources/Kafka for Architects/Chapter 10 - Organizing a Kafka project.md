---
title: "Chapter 10 — Organizing a Kafka project"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 10
tags: [book-notes, kafka, project-management, testing, gitops]
status: done
---

# Chapter 10 — Organizing a Kafka project

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 10: "Organizing a Kafka project." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A Kafka project succeeds or fails on process, not code: capture business-first event requirements before touching topics, manage cluster state declaratively through Git (GitOps) instead of ad hoc CLI/UI changes, and test Kafka-facing code in three escalating layers — mocked unit tests, embedded/Testcontainers integration tests, and real-cluster performance benchmarks.

## Why this matters
Chapters 1–9 built the technical foundations of Kafka — internals, clients, data contracts, patterns, stream processing, and enterprise governance — around the Customer 360 ODS case study. Chapter 10 steps back to the organizational layer: how do you stop a successful Kafka pilot from turning into an unmanageable, undocumented "spaghetti server" the moment more teams want in? The chapter answers this with three disciplines — requirements gathering, declarative cluster management (GitOps), and a layered testing strategy — that convert a working prototype into an operable, auditable, and testable system.

## Direct quotes from the source
> [!quote] On why teams skip the hardest part
> "Unfortunately, many teams skip this crucial phase. Instead, they jump straight into technical modeling, often driven more by system internals than by real business needs."

> [!quote] On Kafka's ordering limits shaping requirements
> "Kafka does not support global ordering, only per-partition ordering. If ordering is required, we must consider how to partition the data to preserve it."

> [!quote] On why manual topic management doesn't scale
> "Configuration is not formally registered anywhere. The only way to determine what exists in the cluster is by manually inspecting it using tools... Actions are not audited. No built-in tracking exists of who created artifacts, when they were created, or why they were modified."

> [!quote] On the single most important benefit of GitOps
> "The most important advantage of GitOps is that it forces us to store the state of our target system. Instead of committing scripts that create Kafka topics, we store the desired final state—a declarative definition of the topic with its full configuration."

> [!quote] On the trade-off behind Testcontainers
> "Testcontainers are a powerful and flexible solution for integration testing... However, the trade-off is higher confidence: tests exercise real network, protocol, and persistence paths... avoiding false positives from misconfigured mocks."

Note: the extracted PDF text for this chapter contained only normal prose, the "Field notes" dialogue, figure captions, and reversed/rotated text labels from vector diagrams (e.g., "recudorP"/"edoc" for sideways "Producer"/"code" labels) — these render correctly in the extracted figure images. No embedded text resembling an instruction directed at an AI assistant was found.

## The chapter in full (so you never need to go back to the source)

### 10.1 Defining Kafka project requirements
The chapter opens with a "Field notes" dialogue: as more teams want to adopt Kafka, the account manager, architect, and engineer realize that ad hoc scripts for topics/partitions/schemas/ACLs will turn into a "spaghetti server" unless requirements are gathered and enforced systematically — covering both functional requirements (what the topic needs to do) and nonfunctional requirements (cost, latency, throughput).

**10.1.1 Identifying event-driven workflows.** Before any technical modeling, teams must answer a strategic question: *what business outcomes are we trying to achieve?* Skipping this and jumping straight to technical modeling risks an inaccurate model of a messy real-world process — missing edge cases (what if the process is cancelled halfway through?), timing constraints (immediate vs. delayed), or approval steps (automatic vs. human review). Business-discovery techniques include stakeholder workshops/whiteboard sessions (event storming), one-on-one interviews with business experts, user stories written from the customer's perspective, and BPMN or simple flow diagrams. Framing requirements as "When X happens, Y should occur" (e.g., "When a client pays the debt, the case is closed") keeps the conversation in business language, grounding later event design in real expectations.

**10.1.2 Turning business workflows into events.** Once business workflows are understood, the task shifts to identifying key events and which systems produce/consume them — aligned with domain-driven design (DDD), where events express aggregate state changes in the ubiquitous language. For each event, you must define the producer and the consumer(s). Understanding how a proposed event-driven workflow fits the current process landscape requires an **event catalogue** — a structured view mapping business processes to event-driven artifacts. The chapter works a loan-processing example end to end: `LoanApplicationSubmitted` → `RiskAssessmentCompleted` → `ComplianceCheckCompleted` → `LoanApproved`/`LoanRejected`, each catalogued with: event name (past tense), producer, consumer(s), business meaning, trigger condition, expected reaction, business owner, and event data requirements. These early catalogues are typically owned by business analysts or solution architects and serve as the bridge between business understanding and technical implementation — general-purpose metadata/catalogue tools (Apache Atlas, DataHub, Amundsen) fit this stage better than developer-oriented tools like AsyncAPI, which suit the later implementation phase.

**10.1.3 Gathering functional requirements for Kafka topics.** Once a use case is confirmed Kafka-suitable, a set of key questions shapes topic/consumer configuration: Should events be processed in order? (Kafka only guarantees per-partition ordering — if order matters, choose a partitioning key like `customerId`/`caseId` carefully, otherwise prefer round-robin for throughput.) Can we partition without breaking business logic? Do we need permanent retention (log compaction) vs. delete retention? Is this critical business data (affects replication factor, acks, offset-commit strategy)? Does the event carry sensitive/regulated data (encryption, field-level masking, access controls)? Are consumers idempotent (Kafka doesn't guarantee exactly-once by default — retries/duplicates can occur)? Real-time or batch processing? Do events need correlation across workflows (shared identifier like `applicationId`)? Is the schema fixed or dynamic, and which fields are optional? Once Kafka is chosen, functional requirements are formalized (in AsyncAPI or a company-wide system): references to the originating business events, producer/consumer service identifiers and consumer groups, consumer assignment strategy (server-side assignment since Kafka 3.0) and consumption model (exclusive vs. shared consumer groups since Kafka 4.0), topic naming conventions, replication factor, partition count, retention/compaction policy, message format (Avro/JSON/Protobuf), key field and key serializer, message headers (correlation ID, versioning), whether null keys are allowed, value serializer, producer acks mode, consumer offset-commit strategy, and schema evolution compatibility (backward/forward/full). Reusable **event types** bundle predefined characteristics so new events don't need every property defined from scratch. Not every topic maps to a business event — intermediate/repartitioning topics created by Kafka Streams or Flink are technical, but must still be catalogued for governance, compliance, and monitoring.

**10.1.4 Identifying nonfunctional requirements.** Message size requirements: average size (guides batching/linger/compression decisions) and peak size (sets `max.message.bytes` on the broker and `fetch.message.max.bytes` on the consumer) plus a compression strategy (snappy, lz4, zstd — trading CPU for bandwidth/storage); these parameters directly drive cloud cost, since providers bill by throughput, partition count, and retained storage. Latency requirements: the chapter's Table 10.1 distinguishes producer latency (send → ack), broker delivery latency (time in Kafka before fetch), consumer latency (available → fetched), processing latency (deserialize/validate/enrich/write), and end-to-end latency (production → final business effect) — percentile metrics (P95/P99, max latency) are preferred over averages, which mask spikes. Throughput requirements: Table 10.2 models expected volume, peak rate, pattern, and burst-handling behavior, informed by questions about event frequency, peak/off-peak periods, burstiness, and growth trajectory (will volume double next year? new channels? new regulations?). Other nonfunctional concerns: encryption (in transit/at rest, field-level masking, infrastructure vs. application-level), data-loss tolerance classified as Critical (no loss acceptable), Important (occasional loss tolerable with fallbacks), or Non-critical (best-effort), and dead-letter handling (DLT configuration, alerting, retries, escalation).

### 10.2 Maintaining cluster structure
**10.2.1 Using CLI and UI tools.** `auto.create.topics.enable` (default `true`) auto-creates topics with default broker-level config on first producer send; `auto.register.schemas` (default `true`) similarly auto-registers unseen schemas. Fine for dev/playground, unsuitable for shared production clusters — both should be set to `false` there. CLI tools ship with Kafka for topic/config/ACL management; UI tools offer visual management but neither scales as a long-term solution: configuration isn't formally registered anywhere, cluster structure can't be reliably replicated across environments, and actions aren't audited. This pushes the industry toward a **declarative** approach: version-controlled, automated configuration.

**10.2.2 Using GitOps for Kafka configurations.** Using Git as the single source of truth gives version control/history, full change tracking, and safe rollbacks. The core idea: store the *desired final state* of a topic (not a script that creates it) — illustrated in Figure 10.1 (a user pushes a topic config to Git; the CI/CD server retrieves the latest Git state and the current cluster state, calculates the diff, and applies only the necessary modifications). Configs are text (YAML/JSON); a Git push triggers a webhook-driven CI/CD pipeline that compares Git-declared state against cluster state and applies only the delta. Manual direct changes can't be technically prevented, but a periodic validation/drift-detection pipeline can flag and reconcile discrepancies. For team collaboration (Figure 10.2), the producer team owns topic/schema artifacts (since it owns the data structure); consumer teams request changes via pull requests, which the producer team reviews, approves/merges, or rejects with feedback — giving transparency and a structured approval workflow. Open-source GitOps tools — Kafka-GitOps and Jikkou — use custom YAML formats and typically implement a three-step pipeline: validation (policy rules like minimum partitions, naming conventions, retention), change planning (preview before applying, since cluster changes can be destructive), and applying changes. On Kubernetes, GitOps tools like Argo CD and Flux work with Kubernetes operators (Strimzi, Confluent for Kubernetes/CFK) via custom resource definitions (CRDs): Kafka resources are YAML in Git; the GitOps tool pull-syncs changes into CRs; the operator translates CRs into a running Kafka cluster (Figure 10.3). Off-Kubernetes, infrastructure-as-code tools (Ansible, Puppet, Terraform) follow the same GitOps workflow pattern.

**10.2.3 Using the Kafka Admin API.** The Admin Client API supports topic management (create/modify/delete, partitions, replication, retention), broker configuration updates, ACL management, and consumer-group offset management. The Schema Registry API (HTTP-based, accessible via SDKs or direct cURL/scripts) administers schemas. Kafka Connect's REST API supports connector CRUD, lifecycle management (pause/resume/restart), and monitoring. Together these APIs power DevOps/GitOps automation.

**10.2.4 Setting up environments.** At minimum: Dev (synthetic data, frequent resets), UAT (production-like, used by QA, synthetic or anonymized data), and Prod (real data, SLA-bound, highest stability/security requirements). Additional environments: Preproduction/staging, dedicated performance-testing environments, and production-data-testing environments for incident reproduction. Best practice is separate Kafka clusters per environment (with their own brokers, controllers, Schema Registries, Connect) since replication factor and sizing legitimately differ by environment. Sharing one cluster across lower environments cuts cost but demands topic-name prefixes (e.g., `DEV.transactions`, `UAT.transactions`), separate Schema Registries per environment, strict per-environment credentials and ACLs, environment-based configuration variables, and quota enforcement. Copying production data into UAT in real time is discouraged (schema-version mismatches, PII exposure); instead use a controlled migration pipeline: mask/anonymize sensitive fields, transform to the UAT schema version, and schedule periodic (not real-time) updates.

**10.2.5 Choosing a solution for the Customer 360 ODS.** The ODS team adopts GitOps using their existing AsyncAPI specs as the single source of truth, but since they use neither a proprietary GitOps tool's format nor Kubernetes, they build a custom CI/CD pipeline: convert AsyncAPI definitions into Kafka-compatible configs via AsyncAPI generators, generate GitOps-tool-consumable resource formats, commit the generated resources back to Git for version control/traceability, and sync the cluster to the latest Git state — keeping architecture definition (AsyncAPI) cleanly separated from operational implementation.

### 10.3 Testing Kafka applications
**10.3.1 Unit testing.** Verifies a single component in isolation, asserting public/observable behavior (mocking dependencies rather than testing private methods). The line between unit and integration testing blurs for Kafka code: the chapter defines unit testing here as verifying a component's response to input (e.g., does it call the producer with the right data, or handle an incoming message correctly) without involving real Kafka infrastructure. For `ProfileService` (a producer), a unit test invokes the service directly and checks the return value or that the producer was called correctly (Figure 10.4). For `Customer360Service` (a consumer), the test calls the consumer's handler method directly with a deserialized message, simulating delivery, and inspects side effects (Figure 10.5). Rather than real Kafka client objects, tests substitute **mocks** (Mockito in Java) for the producer/consumer so no real cluster or network call is involved (Figure 10.6). For Kafka Streams topologies, the dedicated `TopologyTestDriver` lets you test an entire topology without a running cluster or manual mocks — using `TestInputTopic`/`TestOutputTopic` objects with real serializers/deserializers, plus support for simulating time progression and inspecting intermediate state.

**10.3.2 Integration testing.** Validates the communication layer itself: does the producer send correctly, are messages persisted, can the consumer connect/retrieve/process them. A producer integration test invokes the real service, which produces to a real-ish Kafka, and a test consumer subscribes and verifies message content/metadata (Figure 10.7). A consumer integration test sends via a test producer and uses Mockito's `ArgumentCaptor` to capture what was passed into the consumer's handling logic (Figure 10.8). Running these against a **dedicated real cluster** is possible but costly: it requires the full ecosystem (controllers, Schema Registry, Connect), creates coordination problems in shared clusters (topic-name collisions, offset management, test interference), and demands a clean state per test run (creating/deleting topics, resetting groups) — plus inconsistent results from fluctuating network/load conditions. The lighter alternative for Spring apps is **EmbeddedKafkaBroker** (spring-kafka): an in-memory broker started/stopped with the test, giving a clean state with zero extra infrastructure and no code changes (Figures 10.9–10.10). Its limits: it may not support every Kafka feature/edge case and only exists in the Spring ecosystem. **Testcontainers** runs a real Dockerized Kafka broker per test lifecycle (Figures 10.11–10.12) — supported across languages, closer to production behavior (real TLS/SASL, ACLs, Schema Registry compatibility, offsets/rebalances, transactions), at the cost of Docker overhead and slower execution. The chapter's guidance: use Testcontainers for critical integration paths, keep unit tests for fast isolated logic.

**10.3.3 Performance tests.** Run after integration tests pass, to confirm nonfunctional requirements (10.1.4) are actually met under load. Kafka ships CLI tools: `kafka-producer-perf-test.sh` (producer performance under given batch/linger/compression settings), `kafka-consumer-perf-test.sh` (consumer throughput), and `kafka.tools.EndToEndLatency` (via `kafka-run-class.sh`, measuring production-to-consumption latency). Running meaningful tests requires creating test topics with the target configuration, defining the load (message size, rate, total count, optional throttling), and configuring realistic producer/consumer client settings — output includes throughput, latency, and percentile metrics (P50/P95/P99). Beyond built-in tools, JMeter, Gatling, and K6 offer Kafka plugins for realistic, parameterized, CI-integrable load scenarios. Kafka's **Trogdor** framework goes further, supporting fault injection (simulated broker failures, network partitions) to test resilience and recovery, not just throughput. Defined nonfunctional requirements become the input for deriving Kafka configuration and performance tuning, which chapter 11 covers in depth.

### 10.4 Online resources
The chapter lists: the "AsyncAPI Generator" GitHub repo/docs (generating code/docs from AsyncAPI definitions); Confluent's "Automate the deployment of Apache Kafka on any platform" page (tools/APIs for automating Confluent Platform deployment/configuration across environments); and the official "Testing Kafka Streams" documentation (unit, topology, and integration testing approaches for Streams apps).

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Event catalogue | Structured mapping of business processes to events (name, producer, consumer(s), meaning, trigger, reaction, owner, data) |
| Functional requirement (topic) | Ordering, partitioning key, retention/compaction, schema/serializers, acks, offset-commit strategy, naming |
| Nonfunctional requirement | Message size, latency (producer/broker/consumer/processing/end-to-end), throughput, encryption, data-loss tolerance, DLT handling |
| `auto.create.topics.enable` | Default `true`; auto-creates topics on first produce — disable in shared production clusters |
| `auto.register.schemas` | Default `true`; auto-registers unseen schemas on produce — disable in shared production clusters |
| GitOps | Declaring Kafka state (topics, schemas, ACLs) in Git as the single source of truth; CI/CD reconciles cluster to match |
| Kafka-GitOps / Jikkou | Open-source GitOps tools using custom YAML formats for Kafka resources |
| Argo CD / Flux | Kubernetes GitOps tools that pull-sync Git state into CRs for a Kafka operator |
| Kubernetes operator (Strimzi / CFK) | Translates Kafka CRDs into a running Kafka cluster |
| Admin Client API | Programmatic topic/broker/ACL/consumer-group management |
| Dev / UAT / Prod | Minimum three environments; separate clusters preferred, shared cluster needs prefixes + strict ACLs |
| Unit testing (Kafka) | Verify component logic via mocked producer/consumer, no real cluster (Mockito) |
| `TopologyTestDriver` | Tests a full Kafka Streams topology without a running cluster |
| EmbeddedKafkaBroker | In-memory Kafka broker for Spring integration tests; lightweight, Spring-only |
| Testcontainers | Real Dockerized Kafka broker for integration tests; cross-language, higher fidelity, slower |
| `ArgumentCaptor` | Mockito utility to capture arguments passed to a consumer's handler for verification |
| Performance testing tools | `kafka-producer/consumer-perf-test.sh`, `EndToEndLatency`, JMeter, Gatling, K6, Trogdor (fault injection) |
| Testing pyramid (applied to Kafka) | Many fast mocked unit tests → fewer embedded/Testcontainers integration tests → few performance/load tests |

## Explain it simply (the Feynman test)
**GitOps-managed topics**: imagine a shared household chore chart pinned on the fridge (Git) instead of everyone just doing chores from memory and occasionally forgetting who did what. Whoever wants a chore changed has to edit the chart (commit a change), and a roommate who's responsible for checking the chart (the CI/CD pipeline) compares the chart to what's actually been done around the house (the cluster's real state) and only fixes the specific things that don't match yet. If someone quietly does an extra chore off the chart (a manual change), it still gets noticed next time someone checks the chart against the house (drift detection) — the chart stays the one place everyone trusts.

**The testing pyramid for Kafka**: think of it like learning to drive. First you practice steering, braking, and signaling alone in a parking lot with no other cars (unit tests with mocks — fast, cheap, isolated). Then you drive on a quiet practice course with a few real cars around (integration tests with EmbeddedKafka or Testcontainers — closer to reality, slower, more setup). Finally, you take one supervised trip on an actual highway during rush hour to see how you handle real traffic and real speed (performance tests against a real cluster under real load) — you don't want to learn to drive for the first time in rush-hour traffic, and you don't want to ship software that's only ever been "driven" in a parking lot.

## First-principles breakdown
Why does GitOps — declarative, version-controlled Kafka configuration — matter specifically for Kafka topic management, rather than being a generic DevOps nicety applied here out of habit?

The ground truth being protected is **configuration drift and the loss of auditability** in a system where many teams can independently create artifacts with real operational and cost consequences. A Kafka topic's configuration (partitions, replication factor, retention, compaction) is not a cosmetic setting — it determines durability guarantees, storage cost, and whether downstream consumers can even read the data correctly (e.g., compaction silently changes what "the data" means over time). When topics are created imperatively — by a script someone ran once, or by `auto.create.topics.enable` firing on the first stray message — the *cluster itself* becomes the only record of what configuration exists, and that record has no history, no attribution, and no mechanism to detect when it has quietly diverged from what anyone intended. The chapter is explicit that this isn't a hypothetical risk: "configuration is not formally registered anywhere" and "actions are not audited" are listed as the two concrete failure modes that make ad hoc management untenable at scale.

GitOps resolves this by relocating the source of truth from the live, mutable cluster to an append-only, reviewable log (Git) that already has mature tooling for exactly the properties Kafka management needs: diffs (what changed), blame/history (who changed it and when), and branches/pull requests (a review gate before anything takes effect). Crucially, the *desired final state* is stored, not the imperative steps to reach it — this means a reconciliation loop (the CI/CD pipeline or GitOps operator) can always compute "what's the difference between what we want and what exists" and apply only that delta, rather than needing to understand or re-run a sequence of historical scripts correctly. This is what makes drift *detectable*: a periodic validation pass comparing Git state to cluster state surfaces any out-of-band change, even one made directly by an authorized administrator bypassing the pipeline.

The boundary of this reasoning is important: GitOps makes drift *visible and reconcilable*, but it does not make direct cluster access *impossible* — the chapter says so plainly ("you cannot technically prevent authorized users from making direct modifications"). It is a detection-and-correction mechanism, not an access-control mechanism; ACLs and credential management remain the actual enforcement layer. GitOps also assumes the Git-stored definitions are themselves correct and reviewed — it protects you from *uncoordinated* drift between Git and the cluster, but a bad configuration that's properly committed, reviewed, and merged will be applied just as faithfully as a good one. In other words, GitOps raises the *process quality floor* (every change is visible, attributable, and reversible) without raising the *decision quality ceiling* (whether the change was a good idea in the first place) — that still depends on the requirements work in 10.1 and the review discipline of the people approving pull requests.

## Visual representation

![Applying Kafka cluster modifications via GitOps](Images/Ch10-Figure-10.1-GitOps-pipeline.png)
*Figure 10.1 (book's original). A user pushes topic config to Git; the CI/CD server retrieves the latest Git state and the current cluster state, calculates the necessary modifications, and applies them.*

![Collaborating on changes via pull requests](Images/Ch10-Figure-10.2-PR-collaboration.png)
*Figure 10.2 (book's original). A consumer-team developer creates a pull request; a producer-team developer reviews and merges it; the merge triggers the CI/CD pipeline.*

![Applying changes with a Kubernetes operator](Images/Ch10-Figure-10.3-K8s-operator-GitOps.png)
*Figure 10.3 (book's original). Argo CD monitors Git-stored Kubernetes YAML manifests, syncs changes into CRs, and the Kafka operator (e.g., Strimzi) detects and applies those CRs to the running Kafka cluster.*

![Unit testing Kafka components using mock implementations](Images/Ch10-Figure-10.6-mock-unit-testing.png)
*Figure 10.6 (book's original). ProfileService (producer) and Customer360Service (consumer) tested in isolation by replacing the real Kafka producer/consumer with mocks — no Kafka cluster involved.*

```mermaid
flowchart LR
    U[Developer] -->|1. commit & push topic config| G[(Git repo)]
    G -->|2. webhook triggers| CI[CI/CD pipeline]
    CI -->|3. validates policy rules| V{Validation}
    V -->|4. retrieves cluster state| K[(Kafka cluster)]
    CI -->|5. calculates diff| D[Change plan / preview]
    D -->|6. applies approved delta| K
    K -.->|periodic drift check| CI
```

```mermaid
flowchart TB
    subgraph Pyramid["Testing pyramid applied to Kafka"]
        direction TB
        P[Performance tests\nreal cluster + load tools\nJMeter / Gatling / K6 / Trogdor] 
        I[Integration tests\nEmbeddedKafkaBroker or Testcontainers\nreal broker, real serialization]
        UT[Unit tests\nmocked producer/consumer\nMockito, TopologyTestDriver]
    end
    UT --> I --> P
```

## Worked example — built directly in your vault
The chapter describes a GitOps-managed topic declaratively (Figure 10.1: `Topic: name: profiles, partitions: 8`) and Mockito/ArgumentCaptor-based test patterns, but gives no single complete runnable file for either. Two representative artifacts are built from the chapter's own described shapes:

- `Claude Notes/Sources/Kafka for Architects/Examples/Ch10-gitops-topic-config.yaml` — a declarative GitOps-style topic definition (extending the book's `profiles` topic example with the full set of functional requirements from 10.1.3: partitions, replication factor, retention, compaction, and consumer-group metadata).
- `Claude Notes/Sources/Kafka for Architects/Examples/Ch10-test-example.md` — a worked, runnable-shape Java/JUnit/Mockito test for `ProfileService` (unit test with a mocked producer) alongside its Testcontainers-based integration-test counterpart, following the structure of Figures 10.6 and 10.11.

## Real-world implementation guide
**Gathering Kafka project requirements:**
- [ ] Run business discovery first (workshops, interviews, user stories, BPMN) before any topic/schema design — resist jumping to technical modeling.
- [ ] Build an event catalogue for every candidate event: name (past tense), producer, consumer(s), business meaning, trigger condition, expected reaction, business owner, data requirements.
- [ ] Walk every candidate topic through the 10.1.3 question list (ordering, partitioning key, retention policy, criticality, sensitivity, idempotency, real-time vs. batch, correlation, schema stability) before finalizing its configuration.
- [ ] Formalize functional requirements in AsyncAPI or an equivalent system of record — don't let them live only in someone's head or a Slack thread.
- [ ] Collect nonfunctional data explicitly: average/peak message size, compression strategy, percentile latency targets (P95/P99), throughput (expected volume, peak rate, pattern, burst handling, growth trajectory), encryption needs, data-loss tolerance tier, and dead-letter-handling policy.

**Setting up a testing strategy:**
- [ ] Default to mocked unit tests (Mockito, or `TopologyTestDriver` for Streams topologies) for business logic — fast, no infrastructure, isolates the code under test.
- [ ] Use EmbeddedKafkaBroker for Spring-based integration tests needing a lightweight, clean-state broker with no Docker dependency.
- [ ] Use Testcontainers when you need cross-language support, closer-to-production fidelity (real TLS/SASL, ACLs, Schema Registry, rebalances, transactions), or features EmbeddedKafkaBroker doesn't cover.
- [ ] Avoid a dedicated shared real-cluster environment for routine integration testing — the coordination and clean-state overhead outweighs the benefit versus EmbeddedKafka/Testcontainers.
- [ ] Only after integration tests pass, run performance tests (`kafka-producer/consumer-perf-test.sh`, `EndToEndLatency`, or JMeter/Gatling/K6) against real infrastructure, explicitly validating the nonfunctional requirements gathered in 10.1.4 — and consider Trogdor for fault-injection resilience testing.

## What the source doesn't tell you — community perspective
A 2025–2026 Conduktor engineering post on testing Kafka applications makes a sharper claim than the book does about where most teams get the mock/integration balance wrong: it reports cutting CI time from 18 minutes to 3 by replacing Testcontainers-based tests with `MockProducer` for pure business-logic tests, reserving Testcontainers only for wiring/end-to-end checks (Schema Registry, multi-broker scenarios) — essentially the same pyramid the book describes, but with a concrete warning that over-relying on integration tests (not under-relying) is the common mistake teams actually make. Separately, a 2024 GitHub discussion on `testcontainers/testcontainers-java` (#8948) documents a real-world gotcha the book doesn't mention: a Spring Boot + Kafka Streams integration test can hang for several minutes at JVM shutdown if the Testcontainers Kafka container is torn down before the Spring context finishes closing, producing repeated "Node disconnected" errors — a maintainer confirmed it's expected Testcontainers teardown-ordering behavior, not a bug, and the practical fix is managing container/context shutdown ordering explicitly rather than assuming it's automatic.

Links: [Testing Kafka Applications: Testcontainers, Embedded Kafka, and Mocks (Conduktor)](https://www.conduktor.io/blog/testing-kafka-testcontainers-embedded-mocks); [Finalizing JUnit 5 test case with Kafka Streams and Spring Boot takes several minutes (testcontainers-java #8948)](https://github.com/testcontainers/testcontainers-java/discussions/8948).

## Deeper commentary — how this applies to your setup specifically
Open question for you: are you currently managing any Kafka (or Kafka-adjacent) configuration imperatively — scripts, manual CLI/UI changes, or `auto.create.topics.enable` left on — and if so, which of the chapter's three GitOps benefits (version history, change tracking, or safe rollback) would matter most if you adopted a declarative pipeline tomorrow? And separately: for your own services that talk to Kafka, do your current tests sit mostly at the "mocked unit test" layer, the "real cluster" layer, or somewhere in between — and does the Conduktor community note above (over-relying on integration tests is the common failure, not under-relying) match or contradict your own experience?

## In your own words (fill this in yourself)


## Practical / actionable takeaways
- [ ] Treat requirements gathering (business discovery → event catalogue → functional requirements → nonfunctional requirements) as a mandatory gate before any topic gets created in a shared environment.
- [ ] Disable `auto.create.topics.enable` and `auto.register.schemas` in any cluster shared across teams or used for production.
- [ ] Move Kafka configuration management to a GitOps pipeline (even a custom one, as the ODS team builds in 10.2.5) — store desired state, not imperative scripts.
- [ ] Give producer teams ownership of topic/schema artifacts and route consumer-requested changes through pull requests.
- [ ] Build your test suite in explicit layers: mocked unit tests first, EmbeddedKafka/Testcontainers integration tests second, real-cluster performance tests last — and only run performance tests against the nonfunctional requirements you actually collected.
- [ ] Document a data-loss tolerance tier (Critical/Important/Non-critical) and dead-letter-handling policy per topic, not as an afterthought during an incident.

## Questions / things to decide for your own vault
- Which GitOps tool (or custom pipeline, like the ODS's AsyncAPI-generator approach) fits your organization's existing source-of-truth (AsyncAPI, proprietary catalog, or none yet)?
- Do you currently have separate Kafka clusters per environment, or a shared lower-environment cluster — and if shared, do you have the topic-prefix/ACL/quota discipline the chapter says is required to make that safe?
- At what point in your testing pyramid would you escalate from EmbeddedKafkaBroker to Testcontainers — is it Schema Registry compatibility, multi-broker behavior, or something else specific to your stack?

## Practice
- Exercises: [[Chapter 10 - Exercises]] · Answers: [[Chapter 10 - Exercises - Answers]]
- Quiz: [[Chapter 10 - Quiz]] · Answers: [[Chapter 10 - Quiz - Answers]]
- First-principles assignments: [[Chapter 10 - First-Principles Assignments]] · Answers: [[Chapter 10 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
(Omitted — no specific video verified for this chapter's content.)

## Sources (external, beyond the original material)
- [Testing Kafka Applications: Testcontainers, Embedded Kafka, and Mocks (Conduktor)](https://www.conduktor.io/blog/testing-kafka-testcontainers-embedded-mocks) — community guidance on when to use mocks vs. EmbeddedKafka vs. Testcontainers.
- [Finalizing JUnit 5 test case with Kafka Streams and Spring Boot takes several minutes (testcontainers-java #8948)](https://github.com/testcontainers/testcontainers-java/discussions/8948) — real-world Testcontainers teardown-ordering gotcha not covered by the book.

## Footnotes
(None — no additional external citations beyond the two community links above and the book itself.)

## Claude's pick — what I'd flag as most important
- The **GitOps principle of storing desired state, not imperative scripts** (10.2.2) is the single idea with the highest leverage in this chapter — it's what makes drift detectable and rollbacks safe, and it generalizes far beyond Kafka.
- The **three-layer testing strategy** (mocked unit → EmbeddedKafka/Testcontainers integration → real-cluster performance) gives a clear, defensible default for "how much Kafka infrastructure does this test actually need" — and the community research above suggests the real-world failure mode is reaching for Testcontainers too often, not too rarely.
- The **event catalogue as a business-to-technical bridge** (10.1.2) is easy to skip under delivery pressure, but the loan-processing worked example shows it's cheap to build and prevents exactly the kind of "we jumped straight to topic design" mistake the chapter opens with.

## Related
- Previous: [[Chapter 9 - Managing Kafka within the enterprise]]
- Next: [[Chapter 11 - Operating Kafka]]
- MOC: [[Kafka for Architects - MOC]]
