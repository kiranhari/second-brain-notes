---
title: "Chapter 12 — What's next for Kafka"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 12
tags: [book-notes, kafka, future-directions, ai-ml]
status: done
---

# Chapter 12 — What's next for Kafka

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 12: "What's next for Kafka." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Kafka is moving from "the messaging layer microservices talk through" to a general-purpose backbone — orchestrating declarative platforms, reaching into WASM/serverless/edge runtimes, splitting storage from brokers entirely (diskless Kafka), and becoming the shared, replayable memory that feeds incremental ML models, feature stores, and autonomous AI agents.

## Why this matters
This is the book's closing chapter, and it is deliberately speculative rather than prescriptive — a tour of directions the Kafka ecosystem is leaning toward, not a set of patterns you'd implement verbatim today. It matters because it reframes everything the first eleven chapters built (the log, the broker, the consumer group, Kafka Streams) as the *substrate* for four forward-looking bets: higher-level orchestration tooling, new execution environments, a fundamentally different storage architecture, and a central role in AI/ML systems.

## Direct quotes from the source
> [!quote] On why "handcrafted" Kafka integrations don't scale
> "Every new application feels like a bespoke project. Developers must reimplement message consumption, correlation, retries, error handling, and schema management—often from scratch. Building on Kafka becomes expensive, time-consuming, and operationally risky."

> [!quote] On what diskless Kafka actually changes
> "The proposal introduces the concept of diskless topics, where data is stored exclusively in remote object storage rather than on the broker's local disk. Crucially, the Kafka client API remains unchanged, so producers and consumers interact with diskless topics exactly as they would with traditional ones."

> [!quote] On the ordering problem once there's no local log
> "But if Kafka no longer maintains a local sequential log, how is message ordering preserved? In this model, ordering is maintained through metadata. A new component called the batch coordinator tracks where each batch is stored and assigns offsets."

> [!quote] On incremental learning's core mechanism
> "Incremental (or online) learning... allows a model to adapt continuously, updating its parameters as new data arrives, typically in small, manageable batches."

> [!quote] On Kafka's role for AI agents
> "Kafka thus becomes the shared memory and coordination layer for distributed agents, allowing them to operate independently, interact asynchronously, and scale without tight coupling or centralized orchestration."

Note: the extracted PDF text for pages 369–383 contained only normal prose, figure captions, and the chapter summary — no embedded text resembling an instruction directed at an AI assistant was found. Page 383 (end of chapter, before the book's index) extracted as blank.

## The chapter in full (so you never need to go back to the source)

### Opening: the LinkedIn origin story, revisited
The chapter opens by retelling Kafka's founding motivation — LinkedIn in the late 2000s needed to move away from slow, point-to-point batch data integration toward a system that could handle massive event volumes with low latency and durable, replayable storage. Kafka's "smart endpoints and dumb pipes" philosophy (a central, durable, replayable log instead of brittle point-to-point pipelines) is positioned as the thread connecting everything the book has covered — and the launching point for asking where Kafka goes from here.

### 12.1 Kafka as an orchestration platform
The book's diagnosis of current Kafka usage: most implementations are "highly handcrafted." Application developers hand-wire message consumption, correlation, retries, error handling, and schema management for every new service — flexible, but slow, complex, and fragile. The proposed direction is *not* heavier visual tooling or complex modeling environments for their own sake, but raising the abstraction level so developers can apply established patterns and standardized, ready-to-use orchestration frameworks, keeping their effort on business logic rather than plumbing.

Concretely, this is already happening via **low-code streaming platforms**: tools with visual design surfaces (model a scenario graphically) plus declarative configuration (YAML), predefined constructs for common operations, and customization points for code when needed. Figure 12.1 shows the pattern: an **Actor** uses a **UI Designer** to create a scenario, deploys it, and a **Platform engine** automatically creates the downstream artifacts — Kafka topics, Schema Registry schemas, and (in this example) Apache Flink jobs. Named examples: **Nussknacker** (nussknacker.io) and **Quix** (quix.io) use Kafka directly as their integration backbone; **Apache StreamPipes** (streampipes.apache.org) instead supports multiple messaging systems via a plugin architecture. The typical workflow across these tools: (1) develop a microservice's logic visually or via config, using predefined constructs/libraries; (2) deploy via platform tooling, which packages the app, deploys it as a container, and provisions artifacts like Kafka topics automatically — no manual intervention.

The book frames this as a clear trend: Kafka is being repositioned from "low-level messaging system you integrate against" to "technical backbone underneath a declarative, developer-friendly platform" — the center of gravity moves from managing topics/messages to modeling business processes and automating deployment.

### 12.2 Integration with new runtimes
The section asks how Kafka fits as the computing landscape diversifies beyond "microservices talking to brokers."

**12.2.1 Kafka with WebAssembly.** WASM (webassembly.org) lets code written in C/C++/Rust compile to a compact binary format that runs in the browser at near-native speed, alongside JavaScript (figure 12.2: source compiles to WASM bytecode, loaded by a runtime that interacts with HTML indirectly through JS glue code calling DOM/browser APIs). The book contrasts this with the earlier, failed attempt at the same goal — Java applets — which suffered from security problems, a required client-side Java Runtime Environment, and fragile browser-plugin dependence; WASM avoids all three.

The natural question — "can WASM code talk to Kafka directly?" — runs into a hard constraint: Kafka's protocol is binary-over-TCP, and browsers cannot open raw TCP sockets; they're limited to HTTP and WebSocket. Compiling an existing Kafka client to WASM doesn't change this. The **REST Proxy** (HTTP-based) is one existing workaround, with its own trade-offs. Beyond that, WASM-Kafka integration is explicitly described as early-stage and experimental, with two live threads of exploration: (1) **broker-side processing** — Redpanda's Data Transforms (uploaded WASM modules doing filtering/enrichment/routing inside the broker) as a template for what could eventually apply to Kafka itself; (2) **browser-side applications** — experiments using WebSocket-based Kafka proxies letting WASM-compiled frontends send/receive Kafka events directly, bypassing intermediate stores like a database or Elasticsearch. More broadly, WASM's sandboxed, cross-language execution model is gaining traction as a way to embed custom logic into data pipelines generally.

**12.2.2 Serverless Kafka.** The book disambiguates two different things people mean by "serverless Kafka": (a) Kafka *itself* running in a serverless operational model, vs. (b) serverless *applications* that consume/process Kafka data. For (a): a normal managed Kafka cloud service still requires you to provision brokers, create topics, and configure partitions — you pay for a cluster whether or not it's fully used. **Serverless Kafka** goes one step further: you still define topics (name + a few settings), but brokers, partitions, and capacity planning disappear from your concern — the platform auto-scales, handles failover and throughput, and bills by actual usage (data volume processed) rather than pre-provisioned infrastructure. The book is explicit that this is still *real* Kafka underneath — same protocol, same topics, same semantics, not a Kafka-compatible substitute. Cost trade-off: provisioned clusters are usually cheaper for steady, high-throughput workloads; serverless tends to win for bursty or many-small workloads.

For (b), serverless *event processing* means running the processing logic itself as FaaS (function-as-a-service, e.g., AWS Lambda): a function triggers on an event, processes it, optionally emits a result downstream, then shuts down — no infrastructure to provision or maintain. Figure 12.3 shows a concrete pattern: browser → HTTP request → AWS API Gateway → triggers a Lambda function → the function converts the data and publishes it to Kafka. This fits stateless, independent-event processing well.

The book is equally direct about the limits: **cold start latency** (idle functions take time to initialize), and more fundamentally, a structural mismatch — Kafka's consumption model depends on long-lived consumers holding stable partition ownership and managing offsets, while serverless functions are short-lived and stateless; frequent instantiation/rebalancing degrades performance and adds coordination overhead. Stateful processing on serverless requires bolting on an external state store (Redis, DynamoDB), adding latency and consistency complexity. Verdict: serverless is "generally unsuitable for core Kafka consumption" wherever you need steady partition ownership, low latency, stateful joins/aggregates, or exactly-once semantics — those stay with long-running services or dedicated frameworks (Kafka Streams, Flink).

**12.2.3 Kafka at the edge.** Both deployment models covered earlier in the book — on-premises and managed cloud — assume centralized infrastructure. Some use cases need Kafka deployed physically close to the event source: tight latency requirements, local compliance/security constraints, or unreliable/intermittent connectivity to a central data center. **Kafka at the edge** means running a small Kafka cluster directly on-site (a factory floor, a vehicle, a retail location, an industrial gateway). Defining characteristics: deployed outside centralized infra near sensors/devices; runs under constrained CPU/memory/storage; designed for resilience under unreliable/disconnected networks; supports local real-time filtering/enrichment/alerting; forwards data to a central cluster once connectivity is available. Figure 12.4 shows this architecture: IoT sensors feed a small edge Kafka cluster, which replicates to the full cluster in the data center. Two named integration mechanisms: **MirrorMaker** (open-source Kafka tool, consumes from one cluster and produces to another — basic cross-cluster replication) and **Cluster Linking** (Confluent Platform feature, links clusters directly at the broker level, more integrated/real-time, no consumer/producer round-trip needed).

### 12.3 Diskless Kafka: decoupling storage from brokers
The book's framing of the problem: in Kafka's traditional architecture the broker is *stateful* — it's both the server process and the local disk storage. In cloud environments this has two costs: disks are expensive for high-throughput storage, and **cross-zone replication incurs real ingress/egress cost** as brokers replicate data to each other across availability zones. The book explicitly calls back to chapter 5's coverage of **Apache Pulsar**, which already separates message serving from long-term storage — the same separation is now being explored for Kafka, motivated by object storage (S3, GCS) being dramatically cheaper than attached disk in cloud-native environments.

This direction is formalized in **KIP-1150** ("Diskless Topics," cwiki.apache.org — cited by the book as "still under discussion" at time of writing). The proposal: **diskless topics** store data exclusively in remote object storage, never on broker local disk — while the **client API stays unchanged**, so producers/consumers interact with diskless topics exactly like traditional ones. The book flags initial limitations the KIP carried at the time: no log compaction support, and transactional writes disabled — both expected to be temporary as the design matures.

Mechanically: when a broker receives a batch from a producer, it writes it to remote object storage rather than local disk. Since storage is now shared, *any* broker can serve reads — there's no more need for a dedicated partition leader, and Kafka's traditional replication layer becomes unnecessary because durability/availability now live in the object store itself. This raises an obvious question the book poses directly: without a local sequential log, how is ordering preserved? Answer: via a new **batch coordinator** component. Brokers report batch metadata (where each batch landed, in what order) to the batch coordinator, which builds a consistent offset stream; a consumer resolves the correct batch locations by contacting the batch coordinator before fetching. Figure 12.5 traces the producer path end to end: Producer → Broker (produce request) → Broker uploads the file to Remote storage → storage confirms the upload is finished → Broker submits metadata to the Batch coordinator → coordinator returns coordinates → Broker sends the produce response back to the Producer.

Freed from maintaining persistent local state, brokers can be spun up/down dynamically for **stateless scaling** based on load — the architecture shifts Kafka's broker role closer to "cache and coordinator" than "full stateful server." The explicit trade-off the book names: reduced storage cost and better elasticity, at the cost of **increased read latency**, since data must be fetched remotely rather than from local disk — a trade the book judges acceptable for many cloud-native workloads prioritizing throughput, scale-out, and cost over the lowest possible latency.

### 12.4 Kafka in AI/ML world
The section opens by contrasting two eras of ML system design: the traditional batch era (train on historical data, update periodically, deploy static feature sets — fine when decisions could tolerate being hours/days stale) versus today's demand for real-time insight and continuous adaptation (fraud detection, personalization, anomaly monitoring). Kafka's fit: it captures and distributes event streams in real time, forming the backbone for live inference, incremental learning, and feedback-driven optimization.

**12.4.1 Incremental learning.** The book first walks the conventional ML training pipeline for context: (1) clean/normalize historical data; (2) define input features and the target variable; (3) split into training/test subsets; (4) build a model (choose + configure an algorithm); (5) train and evaluate. Once trained, the model is deployed separately from training — typically to a **model server** that hosts it and handles prediction requests. When wired to streaming data: a new event arrives from Kafka → the application extracts relevant fields → sends them to the model server → receives a prediction back. Named frameworks with native Kafka integration: **TensorFlow Serving**, **MLflow**, **Seldon** — they can consume events from Kafka topics directly, process them, and publish predictions to another topic (figure 12.6: a model is trained/evaluated/deployed offline, then a Kafka Streams app consumes input events, calls `predict()` against the model, and produces predictions to an output topic). Kafka can also feed a separate pipeline that builds training datasets from topic data — still fundamentally batch training under the hood, just batch-fed from a streaming source.

**Incremental (online) learning** is presented as the real shift: instead of static datasets and periodic retraining, the model updates its own parameters continuously as small batches of new data arrive (figure 12.7: the model sits directly on a Kafka topic via a consumer reading small batches, "accumulate → update" against the model, same predict-and-produce shape as figure 12.6, but now the model itself is being retrained incrementally, not just invoked). This fits applications where conditions shift quickly — fraud detection, real-time personalization, operational monitoring — because the model never waits for a scheduled retrain. Named benefits: no need to retain vast historical datasets (lower infrastructure cost, simpler data-retention compliance — consumed data can be discarded once used). Named trade-offs/risks, stated plainly by the book: must guard against **concept drift** and accumulation of bias/noise; auditing or reproducing specific past model decisions becomes harder when the underlying streaming data isn't archived.

**12.4.2 Feature engineering in motion.** Traditional ML features are static dataset columns (e.g., "number of logins," "average session duration" for churn prediction). In event-driven systems, raw data is a stream of discrete events, and turning it into meaningful features (e.g., "clicks per session," "average order value over the last 10 minutes") requires the time-windowed/session-based streaming computation techniques covered in chapter 8. The book highlights Kafka's second ML role here: acting as a **feature store**. Computed feature values get published to a Kafka topic; **compacted topics** in particular serve as an up-to-date, keyed-by-entity (e.g., user ID) repository of the latest feature values, giving downstream systems low-latency access for real-time inference.

**12.4.3 Kafka and AI agents.** The chapter's final conceptual move: from systems that make isolated predictions to **AI agents** that act autonomously on a user's behalf, needing to observe events, hold contextual state, coordinate actions, and learn from feedback. The book maps the agent loop directly onto the chapter 8 consume-process-produce pattern: (1) the agent subscribes to Kafka topics to receive observations/signals; (2) it maintains internal state by continuously processing those event streams; (3) it emits new events representing decisions/actions, potentially triggering downstream responses. The book calls out maintaining context as "especially critical" — an agent's decisions depend not just on the current event but on a continuously evolving world model, and Kafka's subscription model keeps that state current with minimal latency. The closing claim: Kafka becomes "the shared memory and coordination layer for distributed agents," letting them act independently, interact asynchronously, and scale without tight coupling or centralized orchestration.

### Chapter summary (as given in the book)
- Kafka's role has expanded from messaging infrastructure to a central platform for event-driven architecture and modern system design.
- Kafka can serve as an orchestration foundation, letting developers model workflows faster and at a higher level of abstraction, often via low-code/declarative tooling.
- Kafka is adapting to emerging runtimes (WebAssembly, serverless, edge) showing flexibility for next-generation deployment models.
- Diskless Kafka is a significant architectural shift — decoupling compute from storage to reduce cloud costs and scale more efficiently.
- Kafka is positioned to be the backbone for real-time inference, incremental learning, and continuous feature delivery in ML systems.
- Kafka enables distributed AI agents by acting as a coordination layer for observation, decision, and autonomous action.
- The book's closing image: Kafka as "the nervous system of intelligent, reactive systems" that adapt, respond, and evolve in real time.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where |
|---|---|---|
| Orchestration platform | Low-code/declarative layer (visual + YAML) that auto-provisions Kafka topics, schemas, and processing jobs | 12.1 |
| WASM + Kafka | Browsers can't open raw TCP, so WASM-Kafka integration goes through REST Proxy or WebSocket proxies; broker-side WASM transforms (Redpanda) hint at future direction | 12.2.1 |
| Serverless Kafka (platform) | Same Kafka protocol/semantics, but brokers/partitions/scaling abstracted away; usage-based billing | 12.2.2 |
| Serverless event processing | FaaS (e.g., Lambda) triggered per event; mismatched with Kafka's long-lived-consumer model for stateful/low-latency work | 12.2.2 |
| Kafka at the edge | Small, resource-constrained local cluster near the data source, replicating to a central cluster when connected | 12.2.3 |
| Diskless Kafka / KIP-1150 | Topic data lives only in object storage, not broker disk; client API unchanged; removes partition leaders and inter-broker replication | 12.3 |
| Batch coordinator | New component that tracks batch locations/offsets in diskless Kafka, replacing the local sequential log for ordering | 12.3 |
| Incremental (online) learning | Model updates its parameters continuously from small streaming batches instead of periodic batch retraining | 12.4.1 |
| Kafka as feature store | Compacted topics hold the latest feature value per entity key for low-latency inference lookups | 12.4.2 |
| Kafka and AI agents | Agents subscribe (observe), maintain state (context), and publish (act) — Kafka as shared memory/coordination layer | 12.4.3 |

## Explain it simply (the Feynman test)
**Diskless Kafka, for a 10-year-old:** imagine a library where, instead of every librarian keeping their own copy of every book on their own desk (and constantly photocopying to keep each other's copies in sync), there's one big warehouse (object storage) where all the books actually live. Librarians (brokers) don't store books anymore — they just help you find the right box in the warehouse and tell you where to look. It's cheaper (no need for every librarian's desk to be a mini-library) and it's easier to add more librarians when it's busy, but checking a book out takes a little longer because someone has to walk to the warehouse instead of reaching into a desk drawer.

**Kafka as a feature store, for a 10-year-old:** imagine a scoreboard that always shows each player's *current* stats — not their stats from this morning, but updated the instant something happens. Instead of a coach writing down a player's stats on a fresh piece of paper every game (static features), the scoreboard is wired directly to the game feed and updates itself continuously. Anyone who needs "this player's current stats, right now" just looks at the scoreboard instead of asking the coach to go recalculate.

## First-principles breakdown
Separate what *necessarily* follows from Kafka's existing architecture from what is comparatively speculative.

**Grounded extrapolations (natural consequences of Kafka's existing design):**
- **Diskless Kafka** is the least speculative item in the chapter. Chapter 7 already covered **tiered storage** (moving cold segments to object storage while keeping hot data on broker disk) and chapter 5 already covered Pulsar's storage/serving separation as an existing, working design. Diskless Kafka is tiered storage pushed to its logical extreme — "all" data in object storage instead of "cold" data — plus a coordination layer (batch coordinator) replacing the ordering role the local log used to play. This is why it has a concrete KIP and (per the community-research section below) working forks already in production; it's an engineering extension, not a conceptual leap.
- **Kafka at the edge** also follows directly: it's just "run a smaller cluster, plus existing replication tools (MirrorMaker/Cluster Linking) you already have." Nothing about the core protocol changes.
- **Kafka as a feature store** is a straightforward reuse of a mechanism the book already established in chapter 2/8: compacted topics as "latest value per key." Calling that a "feature store" is a labeling/positioning choice on top of existing, well-understood Kafka behavior.

**More speculative / positioning-driven claims:**
- **Kafka with WebAssembly** is explicitly flagged by the book itself as "early stage," "experimental," with "no mainstream Kafka features built on WASM today." The browser-TCP mismatch is a real, hard constraint, not a solved problem — this section describes possibility, not direction.
- **Serverless Kafka** (the platform side) is a real, shipping product category — but the book is careful to list structural limitations (cold starts, stateless-vs-long-lived-consumer mismatch) that mean it is not a universal replacement for provisioned clusters; the "when is it actually better" calculus is workload-dependent, closer to a cost-optimization option than an architectural inevitability.
- **Kafka and AI agents** is the most marketing-adjacent section. The argument — "an agent's consume→process→produce loop looks like a Kafka Streams topology, therefore Kafka is agents' natural coordination layer" — is a reasonable analogy, but it elides the actual hard problems of agent coordination (conflicting concurrent actions, long-running multi-step plans, tool-call failure semantics) that Kafka's pub/sub model doesn't inherently solve. Treat this subsection as "Kafka is a plausible plumbing layer for agent event flow," not "Kafka solves agentic coordination."

## Visual representation

![Figure 12.1 — Orchestration platform workflow](../Kafka%20for%20Architects/Images/Ch12-Figure-12.1-orchestration-platform-workflow.png)
*A user creates a scenario via a UI Designer, which is deployed through a Platform engine that automatically provisions Kafka topics, Schema Registry schemas, and Apache Flink jobs.*

![Figure 12.2 — WASM running alongside JavaScript in the browser](../Kafka%20for%20Architects/Images/Ch12-Figure-12.2-wasm-browser-runtime.png)
*C/C++/Rust compiles to WASM bytecode, loaded by a runtime that interacts with HTML indirectly via JavaScript glue code.*

![Figure 12.3 — Lambda publishing events to Kafka](../Kafka%20for%20Architects/Images/Ch12-Figure-12.3-lambda-publish-to-kafka.png)
*An HTTP request through AWS API Gateway triggers a Lambda function, which converts the data and publishes it to Kafka.*

![Figure 12.4 — Kafka at the edge](../Kafka%20for%20Architects/Images/Ch12-Figure-12.4-kafka-at-the-edge.png)
*IoT sensors feed a small Kafka cluster at the edge, which replicates to the full cluster in the data center.*

![Figure 12.5 — Diskless Kafka producer path](../Kafka%20for%20Architects/Images/Ch12-Figure-12.5-diskless-kafka-producer-path.png)
*Producer → Broker → Remote storage (upload) → Batch coordinator (metadata/coordinates) → Broker → Producer response.*

![Figure 12.6 — ML model deployment and real-time predictions](../Kafka%20for%20Architects/Images/Ch12-Figure-12.6-ml-model-deployment-predictions.png)
*A model trained offline is invoked by a Kafka Streams app's `predict()` call against incoming events, producing predictions downstream.*

![Figure 12.7 — Incremental learning retraining loop](../Kafka%20for%20Architects/Images/Ch12-Figure-12.7-incremental-learning-retraining.png)
*Small batches accumulate and update the model directly, so it retrains continuously instead of waiting for a scheduled cycle.*

```mermaid
flowchart LR
    subgraph Classic["Classic Kafka"]
        P1[Producer] --> B1[Broker\n+ local disk]
        B1 -- replicates --> B2[Broker\n+ local disk]
        B1 -- replicates --> B3[Broker\n+ local disk]
        C1[Consumer] --> B1
    end

    subgraph Diskless["Diskless Kafka (KIP-1150)"]
        P2[Producer] --> B4[Broker\n(stateless)]
        B4 -- upload batch --> OS[(Object storage\nS3 / GCS)]
        B4 -- submit metadata --> BC[Batch coordinator]
        BC -- coordinates --> B4
        C2[Consumer] --> B5[Broker\n(stateless)]
        B5 -- resolve batch location --> BC
        B5 -- fetch batch --> OS
    end
```

## Worked example — built directly in your vault
None. This chapter is explicitly forward-looking and exploratory — the book gives architecture diagrams and narrative description for diskless Kafka, WASM, serverless, and AI-agent integration, but no runnable code listing (no Java/Kafka Streams snippet, no WASM module, no Lambda handler) that would justify a vault example file. Skipped per instructions.

## Real-world implementation guide
**If you're evaluating diskless Kafka today:**
- [ ] Confirm whether you need this at all — diskless Kafka's benefits (lower disk cost, no cross-zone replication cost, stateless broker scaling) matter most for cloud-native, cost-sensitive, high-throughput workloads; if you're on-prem or latency-critical, the trade-off (higher read latency) may not be worth it.
- [ ] Check the current status of KIP-1150 and its implementation sub-KIPs (1163, 1164, 1165) before planning around it — as of this note it is **accepted as direction** but not yet in mainline, GA Apache Kafka (see community perspective below).
- [ ] If you need this now, evaluate existing production implementations (Aiven Inkless, WarpStream, AutoMQ) rather than waiting for upstream — they differ in coordinator design, storage backend, and latency profile.
- [ ] Plan around the stated limitations: no log compaction, no transactional writes initially; confirm these match (or don't block) your actual workload.
- [ ] Budget for meaningfully higher read latency (hundreds of milliseconds to low seconds, depending on implementation) versus classic Kafka's sub-100ms — this is not a drop-in replacement for latency-sensitive consumers.

**If you're evaluating Kafka as a feature store / ML backbone:**
- [ ] Confirm your inference path actually needs sub-second-fresh features — if periodic batch refresh is good enough, you don't need streaming feature engineering at all.
- [ ] Decide early whether you need a dedicated feature store product (Feast, Tecton) versus a compacted Kafka topic — the latter is simpler but gives you none of a feature store's point-in-time correctness tooling or feature versioning.
- [ ] For incremental learning, explicitly design for concept drift detection and model rollback — the book flags this as a real risk, not a footnote.
- [ ] If auditability/reproducibility of predictions matters (regulated domains), archive the consumed stream data separately — don't rely on "the model learned from it" as your audit trail.

**If you're evaluating Kafka for AI agent coordination:**
- [ ] Treat this as "Kafka is a reasonable event bus for agent I/O," not as a solved multi-agent coordination framework — you still need to design conflict resolution, idempotency, and failure handling for agent actions yourself.
- [ ] Start with the same consumer-group/partition-ownership model already covered in chapters 2–4; nothing about "AI agent" changes Kafka's underlying guarantees.

## What the source doesn't tell you — community perspective
Web search performed (query: "KIP-1150 diskless Kafka 2026 status"). Since the book's publication, KIP-1150 ("Diskless Topics") has moved forward and firmed up considerably:
- **KIP-1150 was formally accepted by the Apache Kafka community on March 2, 2026** (9 binding, 5 non-binding votes) — a *directional* acceptance, not a shipped feature. ([Aiven blog](https://aiven.io/blog/kip-1150-accepted-and-the-road-ahead))
- As of the most recent coverage, the **implementation KIPs — KIP-1163 (Diskless Core) and KIP-1164 (Diskless Coordinator) — are still "Under Discussion,"** meaning diskless topics are **not yet a generally available upstream Apache Kafka feature**, even though the direction is locked in. ([softwaremill.com analysis](https://softwaremill.com/diskless-kafka-object-storage-kip-1150-and-kafkas-future/), [Conduktor glossary](https://www.conduktor.io/glossary/diskless-kafka))
- The only currently running reference implementation is **Aiven's Inkless** fork (AGPLv3, runs on Kafka 4.x, PostgreSQL as coordinator, S3/GCS/Azure Blob support) — explicitly *not* meant as a long-term fork, intended to be upstreamed. ([github.com/aiven/inkless](https://github.com/aiven/inkless))
- Independent vendor implementations already exist and predate the upstream KIP: **WarpStream** (stateless agents, direct-to-S3, now part of Confluent) and **AutoMQ** (Kafka fork with pluggable WAL, in production since 2024). Cost-savings estimates in community writeups cluster around **70–97% lower storage/replication cost** versus classic tiered Kafka, traded against **p99 latency moving from under 100ms to roughly 150ms–2s** depending on implementation. ([AutoMQ blog](https://www.automq.com/blog/kip-1150-explained-diskless-topics-kafka-future), [topicpartition.io](https://topicpartition.io/blog/kip-1150-vs-freight))
- One analyst projection (based on the KRaft and Tiered Storage KIP precedents) estimates implementation KIPs accepted by late 2027 and production-grade GA no earlier than **2029–2031** for the upstream feature — i.e., production adoption today means picking a vendor fork, not waiting for mainline Kafka. ([AutoMQ blog](https://www.automq.com/blog/kip-1150-explained-diskless-topics-kafka-future))

This matters directly for the implementation checklist above: "diskless Kafka" is real and being used in production in 2026, but almost entirely through third-party forks/products, not stock Apache Kafka.

## Deeper commentary — how this applies to your setup specifically
Open question for you: do any of your current or planned Kafka workloads actually have the cost profile diskless Kafka targets — high-throughput, cloud-native, cross-zone replication cost pain — or are you running small-to-medium clusters where the added read latency wouldn't be worth it? Separately, if you're exploring Kafka for ML, is your team closer to "needs a feature store" or "needs incremental/online learning" — those are different investments (a compacted topic is enough for the former; the latter requires model infrastructure the book only sketches).

## In your own words (fill this in yourself)


## Practical / actionable takeaways
- [ ] If evaluating Kafka orchestration tooling, decide whether you want a Kafka-native low-code layer (Nussknacker, Quix) or a plugin-based multi-broker layer (Apache StreamPipes) before committing — they solve the same problem differently.
- [ ] Don't plan a WASM-to-Kafka browser integration as a near-term production path — the book and the ecosystem both treat this as experimental; use the REST Proxy if you need browser-to-Kafka today.
- [ ] Reserve serverless event processing (FaaS) for genuinely stateless, bursty Kafka consumption — never for anything needing steady partition ownership, exactly-once semantics, or stateful joins.
- [ ] If running Kafka at the edge, decide MirrorMaker vs. Cluster Linking based on whether you need broker-level direct linking (Cluster Linking, Confluent-only) or a vendor-neutral consumer/producer bridge (MirrorMaker).
- [ ] Track KIP-1150/1163/1164 status directly (cwiki.apache.org) before committing architecture decisions to "upstream diskless Kafka" — as of now, production diskless Kafka means a vendor fork.
- [ ] If building ML on Kafka, start with the feature-store pattern (compacted topics) before reaching for full incremental/online learning — it's the lower-risk, more immediately useful of the two.

## Questions / things to decide for your own vault
- Is any current project a realistic candidate for diskless Kafka once it reaches GA, or is this purely future-watching for your setup?
- Does your organization have (or need) a dedicated feature store, or would a compacted Kafka topic genuinely suffice for your ML teams' needs?
- If you build anything resembling an "AI agent on Kafka," what will your conflict-resolution and idempotency strategy be — since the book doesn't actually specify one?

## Practice
- Exercises: [[Chapter 12 - Exercises]] · Answers: [[Chapter 12 - Exercises - Answers]]
- Quiz: [[Chapter 12 - Quiz]] · Answers: [[Chapter 12 - Quiz - Answers]]
- First-principles assignments: [[Chapter 12 - First-Principles Assignments]] · Answers: [[Chapter 12 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
(Omitted — no specific video verified for this chapter's content.)

## Sources (external, beyond the original material)
- [KIP-1150: Diskless Topics (Apache Kafka wiki)](https://cwiki.apache.org/confluence/spaces/KAFKA/pages/345377898/KIP-1150+Diskless+Topics) — official proposal, status, and sub-KIP links.
- [Aiven: KIP-1150 Accepted, and the Road Ahead](https://aiven.io/blog/kip-1150-accepted-and-the-road-ahead) — acceptance vote details and project history.
- [softwaremill.com: Diskless Kafka, Object Storage, KIP-1150, and Kafka's Future](https://softwaremill.com/diskless-kafka-object-storage-kip-1150-and-kafkas-future/) — independent status analysis distinguishing "accepted direction" from "shipped feature."
- [Conduktor: Diskless Kafka glossary entry](https://www.conduktor.io/glossary/diskless-kafka) — comparison table of tiered storage vs. diskless, and vendor implementations.
- [AutoMQ: KIP-1150 Diskless Topics Explained](https://www.automq.com/blog/kip-1150-explained-diskless-topics-kafka-future) — timeline projection and cost-savings analysis.
- [github.com/aiven/inkless](https://github.com/aiven/inkless) — reference implementation of KIP-1150.
- [topicpartition.io: KIP-1150 in Apache Kafka is a big deal](https://topicpartition.io/blog/kip-1150-diskless-topics-in-apache-kafka) — cost and latency comparison data.

## Footnotes
(None — all citations above are inline links to the sources used.)

## Claude's pick — what I'd flag as most important
- **Diskless Kafka is the one direction in this chapter with real teeth today** — it has an accepted KIP, multiple production vendor implementations, and quantified cost savings (70–97% in community benchmarks), even though upstream Apache Kafka support is still years away. Everything else in the chapter (WASM, serverless, AI agents) is comparatively exploratory.
- **The batch coordinator is the conceptual crux of diskless Kafka** — understanding that ordering moves from "the log's physical sequence" to "a metadata service's assigned offsets" is the single idea that explains why diskless Kafka can drop partition leaders and inter-broker replication entirely.
- **Treat the AI-agent section as an analogy, not an architecture** — "agents look like a consume-process-produce loop" is true and useful framing, but doesn't supply the coordination guarantees (conflict resolution, idempotent multi-step actions) that real multi-agent systems actually need.

## Related
- Previous: [[Chapter 11 - Operating Kafka]]
- MOC: [[Kafka for Architects - MOC]]
