---
title: "Chapter 6 — Defining data contracts"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 6
tags: [book-notes, kafka, schema-registry, event-design]
status: done
---

# Chapter 6 — Defining data contracts

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 6: "Defining data contracts." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> An event's schema is the real contract in a Kafka system — Kafka brokers never validate anything — so every design choice (fact vs. delta, which compatibility mode, which format, who owns the schema) is really a choice about how independently producers and consumers are allowed to evolve without breaking each other.

## Why this matters
Chapters 1-4 built the Customer 360 ODS's cluster, topics, producers, and consumers; Chapter 5 (in parallel) surveys real-world use cases. This chapter answers the question those chapters left open: once bytes are flowing through a topic, what do they actually *mean*, who decides that meaning, and how does that meaning survive a schema change six months from now without silently breaking a downstream team's consumer. This is the architect's core deliverable for an event-driven system — the data contract.

## Direct quotes from the source
> [!quote] On what an event actually is
> "An event is a single, immutable fact that something happened, accompanied by a timestamp."

> [!quote] On the limits of the Schema Registry
> "A consumer must still be written with prior knowledge of the message structure—it cannot 'discover' business semantics from the registry. The registry simply provides the means to look up the schema safely and consistently."

> [!quote] On where validation actually happens
> "It's important to note that all validation happens on the client side. Kafka brokers do not inspect the contents of messages; they treat them as raw byte arrays."

> [!quote] On the real cost of delta events
> "Because delta events do not include the full state, consumers cannot rely on reading just the latest event to obtain the current state. Instead, they must apply each delta event in sequence to accurately reconstruct and maintain the state."

> [!quote] On why compatibility rules exist at all
> "Ensuring schema compatibility guarantees that no exceptions occur due to incorrect schema versions... Schema repositories must validate that schemas adhere to the selected compatibility strategy to prevent such issues."

Note: the extracted PDF text for this chapter contained only normal prose, a "Field notes" team dialogue, code/schema listings, tables, and figure captions. No embedded text resembling an instruction directed at an AI assistant was found anywhere in pages 165-203.

## The chapter in full (so you never need to go back to the source)

### 6.1 How Kafka handles event structure
Kafka brokers never interpret the bytes they store — so producers and consumers must independently agree on structure. The ecosystem's standard answer is the **Schema Registry**: a separate clustered server (not part of the broker) that stores schemas, versions them on every change, and exposes a REST API. Figure 6.1 traces the full loop: a schema creator registers `Order-v1`/`Order-v2` via the API (arrows A/B); the registry persists them in an internal compacted topic, `_schemas` (arrows E/F) — it has no database of its own; a producer (`OrderService`) retrieves the schema to serialize (arrow C) and sends a message containing a **schema ID + raw data** (arrow D); a consumer (`ShippingService`) receives the message (arrow H), extracts the schema ID, and fetches the matching schema from the registry (arrow G) to deserialize. The registry runs as a primary/secondary cluster for failover — one primary handles writes, others serve reads, and a new primary is elected automatically if the primary dies. It supports three formats: Avro, Protobuf, and JSON Schema. Crucially, the registry does not remove the consumer's need for prior domain knowledge — it only guarantees safe, consistent schema lookup, not semantic understanding. Using it is optional (clients could manage their own compatibility) but is the ecosystem's best practice.

### 6.2 Designing events

**6.2.1 Challenges in event design.** An event is "a single, immutable fact that something happened," with a timestamp. Designing its interface means choosing attribute names, types, metadata (version, tracking IDs), and the channels it flows through. The hardest design question is **granularity**: for a composite domain entity (Figure 6.2's `UserProfile`, which aggregates `Address` and `SocialAccount` collections), should an address change produce one event with the whole profile, one event per changed entity (Figure 6.3), or one event per changed *attribute* (Figure 6.4, e.g. `UserPhoneNumberUpdated`)? Analysis-phase event models (AsyncAPI YAML, DrawIO, Enterprise Architect, even Excel) are abstract and not directly mapped to a serialization format — teams must manually bridge analysis to implementation (JSON/Avro/etc.), since no tool does this mapping automatically. The other open question threading through the whole chapter: how do you change an event's structure later without breaking consumers?

**6.2.2 Fact and delta events.** Two patterns for notifying "something changed":
- **Fact events** (state events / Event-Carried State Transfer, ECST) always carry *every* attribute of the entity, regardless of what changed (Listing 6.1: a full `UserProfileUpdated` event even for a phone-number-only change). Designed by the producer team using their domain knowledge, since the producer can't anticipate every future consumer. *Advantages*: easy to design/maintain, resilient (a consumer can get current state just by reading the latest event, even after missing earlier ones), fully decouples producer from consumer-specific logic. *Drawbacks*: exposes all attributes to all consumers (access-control risk), redundant data, higher network/disk cost.
- **Delta events** carry only the entity ID and the changed attributes (Listing 6.2: just `userId` + `newPhoneNumber`). One schema with all fields optional avoids needing a schema per attribute combination. *Advantages*: smaller messages, selective exposure. *Drawbacks*: less reusable (tailored to one consumer's needs), and — the important one — consumers can't just read the latest event for current state; they must replay every delta in order, which is the event-sourcing pattern and is normally bounded with periodic snapshots ("snapshot + tail" recovery). Multi-field atomic updates (e.g., street+city+zip together) should *not* be split into separate delta events, since out-of-order or delayed delivery can produce invalid intermediate states — group them, or use a fact event instead.
- Rule of thumb from the book: public/off-the-shelf products lean fact events (broad audience); tightly-integrated in-house microservices lean delta (tailored). The Customer 360 ODS chooses **fact events**, because transactions and profile updates have broad applicability across many future consumers.

**6.2.3 Composite, atomic, and aggregate events.** Three ways to slice a domain model into events:
- **Composite events** combine multiple related changes (e.g., a whole profile) into one event — preferred when several entities change together within one use case, avoiding ordering problems.
- **Atomic events** are small, single-interaction events (e.g., separate `UserProfileCreated` and `SocialAccountCreated`). Risk: if sent on different channels, a consumer might see `SocialAccountCreated` before the `UserProfileCreated` it references — atomic events complicate consumer-side correlation/ordering logic.
- **Aggregate events** are synthesized from multiple smaller events into one higher-level outcome signal (Figure 6.5: `OrderCreated` + `InventoryChecked` + `ShipmentScheduled` → one `OrderCompleted` emitted by an intermediate `AggregateService`). Better built as a dedicated stream-processing service (covered later, chapter 8) than reimplemented per-consumer.

**6.2.4 Pulling state on notification.** A lighter pattern: the producer sends a tiny notification with no payload data (just "something changed" — Figure 6.6's `UserProfileChanged`), and the consumer reacts by synchronously calling back to fetch current state. Useful when the event itself can stay small and the producer doesn't need to know what each consumer actually needs — but it mixes async events with sync calls, creating real fragility: Figure 6.7 shows a consumer receiving the change notification but finding the profile already *deleted* by the time it calls back, causing an exception. This reflects the general hazard of eventually-consistent systems, not something specific to this pattern; fixing it needs versioning, coordination, or fallback handling — all added operational complexity.

**6.2.5 Evolution of types.** Modern systems must evolve without downtime — unlike the old "shut down, redeploy, migrate, restart" model. The guiding principle borrowed from software engineering is the **strangler fig pattern**: introduce new versions gradually; producers and consumers of different event versions coexist and run simultaneously. Four concrete strategies, in order of how the book presents them:
1. **Backward/forward compatibility** (figures 6.8–6.9) — covered in depth in 6.4.4; the dominant, Kafka-ecosystem-native approach, enforced via rules rather than custom code, at the cost of restricting which structural changes are legal (no renames, no type changes).
2. **A transformation component between systems** (Figure 6.10) — a dedicated intermediary converts new-format events to old format (or vice versa) so clients stay version-agnostic. Works well as a *temporary* bridge during migration, but breaks down if the new schema has dropped fields the old format needs — the transformer then must supply defaults, error out, or accept partial fidelity.
3. **Parallel pipelines** (Figure 6.11) — deploy a whole second producer+topic+consumer stack for the new version, optionally with a router splitting traffic (e.g. 80/20) between old and new pipelines, gradually shifting all traffic before decommissioning the old one.
4. (Implicit baseline) staying on one schema forever is not viable once requirements change — hence needing one of the above.

**6.2.6 Mapping events to Kafka messages.** A data contract has three parts: (1) the event's **structure** → a schema format in Kafka; (2) the **channel** → a Kafka topic; (3) the **triggering logic** (why/when it fires) → unfortunately not representable as a Kafka concept at all, and typically only documented in prose. A schema is the best-practice way to pin down part (1): a formal, language-independent description of fields/types/constraints, usually Avro/JSON Schema/Protobuf, from which code generators can produce language bindings (e.g. Java classes). When business analysts define events only in Wiki pages/specs disconnected from code, three real problems appear: no event catalog (consumers can't discover what's available), a gap between analysis docs and implementation that silently drifts, and inconsistent data types/structures between the business and technical representations. The fix is a formal (today still largely manual) schema-evolution process with compatibility checks, cross-team communication, and documentation.

**6.2.7 Data strategies for the Customer 360 ODS.** The team initially leaned toward plain JSON for its ubiquity, but the lead architect (database background, wants precision) pushed for formal contracts. Both `ProfileService` and `TransactionService` land on **fact events** — profile updates are infrequent, and transactions are immutable, so both fit the "send the whole current state" model well. On governance, the architect and data engineer agree strong rules are needed early to avoid disorganization as the system grows — but the team also deliberately allows temporary flexibility (loosely defined schemas, optional fields) during early, fast-changing development, with the explicit understanding that stronger validation and version control must follow once more teams start depending on these events.

### 6.3 Event governance

**6.3.1 Data formats.** Three serialization-format options, each independent of any programming language, each with its own REST-accessible schema:
- **Avro** (Apache Hadoop project) — compact binary; relies on the schema (not inline field names) to interpret bytes, so data is smaller. Listing 6.3 shows a `Client` schema: `type: record` defines a composite type, `namespace` groups types (maps to a Java package), `fields` carry name+type, unions like `["null","string"]` with a `default` express optionality. Two usage styles: generate language-specific classes, or manipulate records as dynamic name-value maps.
- **Protobuf** (Google) — Listing 6.4: `syntax = "proto3"`, a `package`, a `message` (Protobuf's record), fields each with a name, type, and a permanent numeric **tag** (never reuse/change a tag — it's baked into the binary wire format). In proto3, all fields are optional by design (the old "required" concept was dropped specifically to improve backward compatibility, so old clients can ignore new fields safely). Unlike Avro, Protobuf's schema is *not* shipped with the data — it (or generated code) must independently exist on both ends.
- **JSON Schema** — Listing 6.5: adds real structure/validation (types, `required`, ranges, `format: email`) on top of plain JSON. `additionalProperties: false` closes the schema to extra fields; leaving it open allows them. JSON data itself stays human-readable text, which is slower and larger than binary Avro/Protobuf but easier to debug.
- **Table 6.1 (comparison)**:

| Feature | Avro | JSON Schema | Protobuf |
|---|---|---|---|
| Serialization format | Binary | Text (JSON) | Binary |
| Schema definition language | JSON or Avro IDL | JSON-based | Protobuf-specific syntax |
| Compatibility rules | Strong | Less robust (open content model) | Strong |
| Data size | Compact | Larger | Compact |
| Human readability | Schema readable, data not | Both readable | Schema readable, data not |
| Performance | High | Lower | High |
| Complex type support | Supported | Limited | Supported |
| Language support | Broad | Broad (any JSON language) | Broad |

**6.3.2 Selecting a data format for the Customer 360 ODS.** JSON felt more familiar, but the team picks **Avro** — mature ecosystem, strong community/tooling across languages, good for rapid prototyping, balances performance with schema flexibility, minimal setup cost for a project this size.

**6.3.3 Data ownership.** Off-the-shelf products (e.g. a CRM) act as their own data owner with built-in CRUD + event interfaces. For in-house development, **the event producer owns the data contract** — they hold the domain knowledge — but reusability across the org should still be a design goal, not an afterthought. For the ODS proof-of-concept, the integration team must actively collaborate with the domain teams who actually understand the data, rather than defining contracts in isolation.

**6.3.4 Organizing data and communicating changes.** Producers must keep schemas in an accessible, central repository that other teams can review. Consumers need to (a) access schemas to generate their integration code, (b) be *notified* of new versions so they can migrate or lean on backward compatibility, and (c) have a real mechanism — pull requests or similar — to propose changes back to the contract, not just passively receive them.

**6.3.5 Designing events for the Customer 360 ODS.** Final decisions: fact events (works well with a compacted topic for profile state; natural fit for immutable transaction events too), Avro as the format. The harder question is *where the structure is defined as source of truth*. Option A: define it directly, abstractly, in AsyncAPI (Listing 6.6) — lets business analysts own it as a readable "source of truth," but AsyncAPI is less dev-friendly and can't express precise constraints even for optional fields; gaps remain when generating concrete Avro from it. Option B (the one the team picks): define the schema directly in Avro, store it in Git, and have AsyncAPI *reference* it externally via `$ref` (Listing 6.7) — reduces translation gaps and developer friction, at the cost of the abstract model and the concrete schema now being two files that must stay in sync.

### 6.4 Schema Registry

**6.4.1 Schema Registry in the Kafka ecosystem.** Confluent's Schema Registry — free on-prem, also offered managed in the cloud — is today's primary mechanism for enforcing Kafka data contracts. Figure 6.12 walks the full interaction: (1) publish schema, (2) serialize message, (3) produce, (4) consume, (5) get schema (only needed if not already cached — like step 1, this is an optional round-trip once caching kicks in), (6) deserialize. Schemas are immutable once versioned, which is what makes client-side caching safe. REST endpoints exist for registering, retrieving, and checking compatibility — any HTTP client (e.g. `curl http://schema-registry:8081/schemas/ids/1`) can call them. Client-side config just needs the serializer/deserializer class (`KafkaAvroSerializer`/`KafkaAvroDeserializer`) plus `schema.registry.url` (Listings 6.8–6.9, producer and consumer sides must match). Figure 6.13 shows the wire format Kafka actually sends: a 1-byte magic byte (0 = schema-associated message), a 4-byte schema ID, then n bytes of serialized data — the schema itself is never sent inline, only its ID. A message failing schema validation at the consumer is a **"poison pill"** — it throws on deserialization. Critically: **all this validation is entirely client-side.** Kafka brokers store raw byte arrays and never look inside them, so a misconfigured producer can push invalid data straight into a topic, and the first anyone finds out is when a consumer chokes on it. This single fact is why the book calls out "absence of server-side validation" as a top real-world concern (expanded in 6.5.1).

**6.4.2 Registering schemas.** Two registration paths: **automatic** (the producer client library checks compatibility and self-registers on first use — convenient but means an unreviewed schema can slip into production) and **manual** (registered explicitly via REST, ahead of time) — manual is the generally preferred, controlled-release approach. To force manual-only registration: `auto.register.schemas=false` plus `use.latest.version=true` (the latter can also be set consumer-side to always deserialize against the newest version). Both properties are Confluent Platform-specific, not part of vanilla Apache Kafka.

**6.4.3 The concept of a subject.** A **subject** is the Schema Registry's name for "the domain type being versioned" — decoupled from the question of exactly how events map onto Kafka topics, because that mapping varies by strategy. Compatibility rules are configured per subject. Three subject-naming strategies:
- **TopicNameStrategy** (default) — one subject per topic, named `<topic>-value` (or `-key`): e.g. registering `com.example.Client` on the `CLIENTS` topic creates subject `CLIENTS-value`; registering the *same* schema on a `PERSONS` topic creates an entirely independent `PERSONS-value` subject that evolves on its own — like two same-shaped-but-separately-named database tables. A topic under this strategy can only ever hold messages that are compatible versions of that one subject's schema.
- **RecordNameStrategy** — the subject is the schema's fully-qualified name (e.g. `com.example.ClientEvent`), entirely decoupled from any topic. Enables **polyglot topics** holding multiple distinct event types — valuable when strict ordering across event types matters (e.g. `ClientCreated`/`ClientUpdated`/`ClientDeleted` all keyed by client ID so partitioning preserves order), which `TopicNameStrategy` cannot do since each type would need its own topic/schema pairing.
- **TopicRecordNameStrategy** — hybrid: subject name is `<topic>-<fully.qualified.Name>`, so a topic can be polyglot *and* each event type inside it still evolves its own schema version history independently.

**6.4.4 Compatibility rules.** Compatibility mode is set per subject; an incompatible new version is flat-out rejected at registration time.
- **BACKWARD** (the default) — new consumers must be able to read old messages; consumers are upgraded first. Figure 6.14: V2 deletes `age` and adds optional `score` (default 10) — the upgraded consumer simply ignores the now-gone `age` field and fills `score` from its default. Allowed: deleting fields, adding *optional* fields (must carry a default). Downside called out explicitly: hard in practice when many independent consumers (possibly outside your org) all need upgrading before the producer can move.
- **FORWARD** — old consumers must read new messages; producers upgrade first. Figure 6.15: V2 removes `score`, adds mandatory `address` — the old (unupgraded) consumer ignores `address` and defaults `score`. Allowed: adding fields (old consumers ignore the unknown ones), deleting *optional* fields.
- **FULL** — both BACKWARD and FORWARD simultaneously; only optional-field add/delete is allowed, but producers and consumers can now upgrade in *any* order.
- **Transitive variants** (`BACKWARD_TRANSITIVE`, `FORWARD_TRANSITIVE`, `FULL_TRANSITIVE`) — default compatibility checks only compare a new version against the *immediately preceding* one; transitive modes check against *every* prior version (V10 must still satisfy V1-V9), which matters most for data lakes/analytics platforms and large orgs where some consumers lag far behind the latest schema.
- **NONE** — no checks at all; rarely used day-to-day, but useful as a deliberate, temporary escape hatch for an unavoidable breaking change (flip to NONE, make the change, flip back to BACKWARD/etc.).

**6.4.5 Alternatives to Schema Registry.** Several products are API-compatible drop-in replacements: **Karapace** (Aiven, open source, Apache-licensed, combines registry + REST proxy, good for lightweight deployments), **Apicurio** (Red Hat, free/open source, supports JSON Schema/Avro/Protobuf/OpenAPI/GraphQL, multiple storage backends, UI tooling), **AWS Glue Schema Registry** (tight AWS integration, versioning + compatibility built in, natural fit inside the AWS ecosystem).

**6.4.6 Handling data contracts without a centralized server.** Confluent's Schema Registry has three real limitations: (1) **no server-side validation** regardless — this is inherent to Kafka, not fixable by choosing a different registry; (2) **overly restrictive compatibility modes** — real-world needs like renaming a field, changing a type (string→enum), or restructuring entities simply don't fit backward/forward rules, forcing a planned migration instead; (3) **environment-specific schema IDs** — the same logical schema gets *different* numeric IDs in dev vs. prod, which breaks naively copying messages between clusters/environments and typically needs a migration component that rewrites the schema-ID bytes in-flight. Given these gaps, an alternative is pushing schema management entirely onto smart clients: Figure 6.16 shows schemas, serializers/deserializers, and migration/validation rules all bundled and shipped as versioned application libraries (Schemas V1 bundle vs. Schemas V2 bundle, each producer/consumer pulling in the version it needs). Drawbacks: loses compatibility with standard Kafka message-browsing UI tools (which expect centralized schema lookup), and carries high development overhead to build and maintain the custom serialization/migration machinery yourself.

**6.4.7 Commercial extensions for data contracts.** Confluent Platform's enterprise tier adds: **integrity constraints** (fine-grained validation rules written in Google's Common Expression Language, CEL, applied directly to schema elements); **enhanced metadata** (lineage, ownership, processing-history annotations on the contract itself); **rules and policies** (field-level encryption, configurable handling for invalid messages — mask or reject); **migration rules** (transform messages across schema versions in place, including supported rollback, without needing a separate topic per version).

### 6.5 Common problems in handling data contracts

**6.5.1 Absence of server-side validation.** Because brokers never validate, a misconfigured producer can write garbage into a topic. The failure loop this causes if unhandled: (1) consumer throws on deserialization, (2) if uncaught, the consumer dies without committing its offset, (3) on restart it re-reads the *same* poison message and dies again — forever. Kafka cannot delete a single message from a topic, so the practical fix is manually resetting the consumer's offset past the bad message with `kafka-consumer-groups.sh` once its offset is identified (via logs or a browsing tool). "Wrong format" isn't only garbage bytes — it can be as mundane as a missing required field. The standard mitigation is a **dead-letter topic**: redirect unprocessable messages there instead of crash-looping, and actively monitor that topic so bad data doesn't silently pile up unexamined.

**6.5.2 Handling incompatible changes for non-compacted topics.** When a change genuinely can't satisfy any compatibility mode, two manual migration patterns:
- *In place*: stop old producers → drain the topic → temporarily set compatibility to `NONE` → register the new schema → restore `BACKWARD`/`FORWARD` → upgrade producers and consumers → resume.
- *Side-by-side topics*: create `CLIENTS.V2` alongside `CLIENTS.V1` → stop producing to V1 → drain V1 → upgrade clients → redirect everyone to V2.
Both approaches risk downtime or demand careful orchestration; maintaining availability through the cutover often means running dual-write or dual-read temporarily (producers writing to both topics, or consumers reading both, until migration completes).

**6.5.3 Migrating state.** The two approaches above assume messages eventually expire (retention). **Compacted** topics storing long-lived state have no such luxury — every existing message must actually be migrated to the new schema. Figure 6.17 shows the standard shape: Phase 0, everyone on V1; Phase 1, a dedicated `MigrationService` consumes `Orders V1` and produces the transformed equivalent into a new `Orders V2` topic (preserving keys and timestamps is essential for consistency); Phase 2, once migration is complete, producers and consumers both cut over to V2 and the old topic/version is retired.

**6.5.4 Automatic registration of schemas.** Auto-registration (6.4.2) is convenient but risky: if the very first schema registered turns out to be wrong, fixing it means re-registering a new version and potentially cleaning up already-written data — both operationally painful, and a bad first schema can also quietly violate the intended evolution strategy before anyone reviews it. The fix is the same "register in advance, in a controlled, validated way" discipline recommended throughout the chapter. Two operational hardening steps are also called out: restrict write access to the internal `_schemas` topic (prevent unauthorized schema changes), and back it up (a corrupted `_schemas` topic can take down the entire registry's usefulness, cluster-wide).

### 6.6 Online resources (as listed by the book)
- "Schema Registry Concepts for Confluent Platform" — Confluent docs on how schemas are stored/versioned/used for compatibility.
- "Building an Event-Driven Data Mesh" — O'Reilly, event-driven architecture patterns and best practices.
- "What do you mean by Event-Driven?" — Martin Fowler, overview of event-driven architecture styles and tradeoffs.
- "Should You Put Several Event Types in the Same Kafka Topic?" — Confluent blog, trade-offs of multiple event types per topic.
- "Schemas for Kafka topics: Multiple Schemas vs. Composite Schemas" — Medium, comparison of schema-structuring approaches.

## Core concepts (quick-scan version)

| Concept | What it means |
|---|---|
| Event | Immutable, timestamped record that something happened |
| Fact event (ECST) | Carries the entity's *entire* current state on every change |
| Delta event | Carries only the entity ID + changed fields |
| Composite event | One event covering several related entity changes together |
| Atomic event | One event per single fine-grained change; ordering across atomic events is not guaranteed |
| Aggregate event | A higher-level event synthesized from several smaller ones (usually via a stream processor) |
| Subject | The Schema Registry's unit of versioning/compatibility — not necessarily 1:1 with a topic |
| TopicNameStrategy | Default subject strategy: one subject per topic (`<topic>-value`) |
| RecordNameStrategy | Subject = fully-qualified schema name, independent of topic — enables polyglot topics |
| TopicRecordNameStrategy | Hybrid: polyglot topic, but each record type still versions independently |
| Poison pill | A message that fails client-side schema validation/deserialization |
| Dead-letter topic | Destination for unprocessable messages instead of crash-looping the consumer |

**Compatibility modes at a glance:**

| Mode | Upgrade order | Allowed changes | Guarantees |
|---|---|---|---|
| BACKWARD (default) | Consumers first | Delete fields; add optional fields (with default) | New consumer can read old data |
| FORWARD | Producers first | Add fields; delete optional fields | Old consumer can read new data |
| FULL | Either order | Add/delete optional fields only | Both directions at once |
| BACKWARD/FORWARD/FULL_TRANSITIVE | Same as base mode | Same as base mode | Checked against *every* prior version, not just the last one |
| NONE | N/A | Anything | No safety net — deliberate escape hatch only |

## Explain it simply (the Feynman test)
Think of a **schema** like a recipe card pinned to a shared kitchen wall. Nobody checks that what you actually cooked matches the card — the kitchen (Kafka broker) just stores whatever dish shows up. If you quietly change the recipe (rename "sugar" to "sweetener") without updating the card, anyone who learned to cook from the old card burns the dish. That's why Schema Registry compatibility rules exist: they're rules about what kinds of recipe edits are "safe" to make without retraining every cook (consumer) first — you can add a new optional ingredient, you can drop one nobody needed, but you can't rename "flour" to "powder" and expect old cooks to understand.

**Fact vs. delta events** are like two ways of texting your roommate about the fridge. A fact event is "here's a full photo of the fridge's contents right now" — always complete, so your roommate never has to remember what happened before. A delta event is "I just took out the milk" — tiny, but your roommate has to have been tracking every previous text to know what's actually in the fridge now; miss one text and their mental picture is wrong.

## First-principles breakdown
**Claim:** Schema compatibility rules (BACKWARD/FORWARD/FULL) let producers and consumers be upgraded independently, in either order, without coordinated downtime.

**Decomposition — what has to be true for this to hold:**
1. **Deployments are genuinely decoupled in time.** Producer and consumer teams deploy on their own schedules; there is no single moment both can be "frozen" together. If that weren't true (a monolith deploy), compatibility rules would be solving a non-problem — you'd just change both sides atomically.
2. **"Unknown fields can be safely ignored" is actually a structural property of the serialization format,** not a hope. Avro/Protobuf encode this at the binary level (a reader without a field definition just skips those bytes); this is why the rules can be mechanically checked rather than argued about case by case.
3. **The only thing that varies between schema versions is *structure*, not *meaning*.** The whole model assumes a field's semantics stay stable once named — "adding an optional field" is safe only because nothing about existing fields' meaning changed.

**What's solid vs. assumed:** (1) and (2) are genuinely empirically grounded in how Kafka's client libraries and Avro/Protobuf encoding work — this isn't folklore. (3) is the fragile one, and the chapter's own material hints at it without naming it directly: 6.4.6 explicitly admits that renaming a field or changing its type is disallowed specifically *because* the registry cannot tell whether the rename preserves meaning — it can only check shape. A compatibility check is a **syntactic** guarantee, not a **semantic** one.

**Where the model breaks down — semantic drift that still passes:** Reusing a field name for a different meaning without changing its type sails straight through every compatibility check (same shape, same type) while silently corrupting every downstream consumer that assumed the old meaning. Example: adding an optional `score: int` field that means "credit score" in V2, then quietly repurposing it in V3 to mean "engagement score" while keeping the exact same name/type/default — BACKWARD and FORWARD both pass this with zero complaint, because nothing about the *shape* changed. The web research below (Confluent's own schema-evolution docs) independently surfaces the same boundary from the other direction: certain "safe-looking" type changes (narrowing int64→int32, widening int→float) pass Schema Registry's checks yet can silently corrupt values once interpreted by downstream systems like Flink/Iceberg — the registry is checking "can this be deserialized," not "does this preserve the number." Compatibility rules protect the *wire format*; they say nothing about whether the business fact encoded in that wire format still means what it used to.

## Visual representation

**Figure 6.1 — Schema Registry's role in producer/consumer flow (book's own diagram):**

![Figure 6.1 — Managing schemas in Kafka](Images/Ch6-Figure-6.1-schema-registry-flow.png)

```mermaid
flowchart LR
    SC[Schema creator] -->|register v1/v2| SR[(Schema Registry<br/>cluster)]
    SR -->|persists in| ST[("_schemas topic")]
    P[OrderService producer] -->|C: fetch schema| SR
    P -->|D: schemaID + data| T[("Orders topic")]
    T -->|H: schemaID + data| C2[ShippingService consumer]
    C2 -->|G: fetch schema by ID| SR
```

**Figure 6.2 — Composite entity being sliced into events (book's own diagram):**

![Figure 6.2 — UserProfile composite entity](Images/Ch6-Figure-6.2-composite-entity.png)

**Fact vs. delta event flow:**
```mermaid
flowchart TD
    A[Attribute changes] --> B{Fact or delta?}
    B -->|Fact ECST| C[Emit FULL entity state<br/>every time, any field changes]
    B -->|Delta| D[Emit only changed fields<br/>+ entity ID]
    C --> E[Consumer: read latest event<br/>= current state. Done.]
    D --> F[Consumer: must replay every<br/>prior delta in order to<br/>reconstruct state]
    F --> G[Mitigate with periodic<br/>snapshots + tail replay]
```

**Figure 6.13 — wire format of a Schema-Registry-aware message (book's own diagram):**

![Figure 6.13 — Message serialization format](Images/Ch6-Figure-6.13-message-schema-id-format.png)

**Schema evolution / compatibility decision flow:**
```mermaid
flowchart TD
    A[Need to change a schema] --> B{Which side<br/>upgrades first?}
    B -->|Consumers first| C[Use BACKWARD]
    B -->|Producers first| D[Use FORWARD]
    B -->|Either, any order| E[Use FULL]
    C --> F{Change type?}
    D --> F
    E --> F
    F -->|Add/remove optional field| G[Allowed — register new version]
    F -->|Rename field / change type /<br/>restructure| H[Not allowed by any mode]
    H --> I{Compacted topic<br/>holding state?}
    I -->|No, expires via retention| J["Drain + NONE + re-register<br/>OR side-by-side topic (6.5.2)"]
    I -->|Yes, must preserve all data| K[Build a MigrationService<br/>to rewrite every message (6.5.3,<br/>Figure 6.17)]
```

**Figures 6.14 / 6.15 — backward and forward compatibility worked examples (book's own diagrams):**

![Figure 6.14 — Backward compatibility example](Images/Ch6-Figure-6.14-backward-compatibility-example.png)
![Figure 6.15 — Forward compatibility example](Images/Ch6-Figure-6.15-forward-compatibility-example.png)

**Figure 6.8 — upgrade-order flow for backward compatibility (book's own diagram):**

![Figure 6.8 — Backward compatibility upgrade flow](Images/Ch6-Figure-6.8-backward-compatibility-flow.png)

**Figure 6.16 — client-side-only schema management alternative (book's own diagram):**

![Figure 6.16 — Distributing schemas as client libraries](Images/Ch6-Figure-6.16-client-side-schema-distribution.png)

**Figure 6.17 — migrating a compacted topic's state to a new schema (book's own diagram):**

![Figure 6.17 — Migrating messages with a transformation service](Images/Ch6-Figure-6.17-migration-service.png)

## Worked example — built directly in your vault
The chapter's Listings 6.1 and 6.3 together describe exactly the schema the Customer 360 ODS settled on in 6.2.7/6.3.5: a fact event carrying the full `UserProfile` (with nested `Address`/`SocialAccount` collections from Figure 6.2), serialized in Avro (the format chosen in 6.3.2). I combined those two listings into one runnable Avro schema at:

`Claude Notes/Sources/Kafka for Architects/Examples/Ch6-schema-example.avsc`

It defines `UserProfileUpdated` as a record wrapping `eventId`, `eventType`, `timestamp` (logical type `timestamp-millis`, matching the book's own `createdAt` pattern from Listing 6.3), and a nested `userProfile` record whose `addresses`/`socialAccounts` fields are Avro arrays of nested records — directly modeling Figure 6.2's one-to-many `UserProfile → Address`/`SocialAccount` relationships, something the book's own Listing 6.1 (plain JSON) shows as data but Listing 6.3 doesn't fully schema-ify. The file was validated by round-tripping it through Python's `json.loads` (it's valid JSON, as all Avro schemas must be) and confirming all four top-level fields parse. To evolve it under BACKWARD compatibility per 6.4.4, you could legally add a new optional field with a default, or delete `phoneNumber` — but you could not rename `userId` to `customerId` without breaking every existing consumer's expectations.

## Real-world implementation guide
1. **Decide fact vs. delta per event type, not globally.** Ask: "will most consumers want the whole entity, or just this one field?" High-fan-out, broadly-consumed entities (customer profile, order) usually want fact events; tightly-scoped internal signals between two services you control can be delta.
2. **Pick one serialization format for the whole system up front** (Avro is the default-safe choice per the book's own comparison table and the Customer 360 ODS's choice) — mixing formats per topic multiplies the operational surface area with no corresponding benefit.
3. **Set the compatibility mode per subject deliberately, not by accepting the registry's default blindly.** Ask which side of each integration you control and can upgrade first — that answer *is* the mode choice (you control the consumer → BACKWARD; you control the producer → FORWARD; you don't fully control either → FULL, accepting its narrower set of legal changes).
4. **Turn off auto-registration in anything beyond a prototype** (`auto.register.schemas=false`, `use.latest.version=true`) — require schemas to be reviewed and registered through CI/CD, not discovered by whatever the first producer happens to send.
5. **Stand up a dead-letter topic and monitoring before you need one** — the "poison pill crash loop" (6.5.1) is not a hypothetical; it's what happens by default the first time a producer ships a bad message.
6. **Decide your subject-naming strategy before you have more than one event type per topic** — retrofitting `RecordNameStrategy`/`TopicRecordNameStrategy` onto an existing `TopicNameStrategy` topic means a real migration, not a config flag flip.

Checklist for this week:
- [ ] For each existing/planned event type, write down fact vs. delta and why
- [ ] Confirm which compatibility mode is actually configured per subject (don't assume the default is what you want)
- [ ] Confirm `auto.register.schemas` is `false` outside of local dev
- [ ] Confirm a dead-letter topic exists and has an owner who gets alerted on new messages

## What the source doesn't tell you — community perspective (Confluent docs, 2025)
Two targeted lookups against Confluent's own current documentation (confirmed live, not secondhand) sharpen and extend what the chapter says:
- **Kafka Streams specifically only supports BACKWARD, never FORWARD** — because a Streams app must be able to read both new input records *and* its own old changelog/state-store data, which forces the consuming (Streams) side to always upgrade first. The book's general "pick based on who upgrades first" framing holds, but this is a case where the architecture removes the choice entirely. ([Confluent: Schema Evolution and Compatibility](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html))
- **Protobuf has a FORWARD-compatibility trap the chapter doesn't mention**: adding a brand-new message type is *not* forward compatible, so Confluent's own best-practice recommendation for Protobuf schemas is specifically `BACKWARD_TRANSITIVE`, not FULL or plain BACKWARD. If you're using Protobuf (not Avro, as the ODS chose), this chapter's generic compatibility-mode guidance needs that one asterisk.
- **"Safe" numeric changes can still corrupt data downstream even when Schema Registry approves them** — narrowing `int64`→`int32`, widening `int`/`long`→`float`/`double`, or changing decimal scale all pass normal compatibility checks but can silently corrupt values once consumed by a schema-aware analytics layer like Flink or Iceberg. This is a concrete, current-day instance of exactly the "syntactic vs. semantic" gap identified in the First-principles breakdown above.
- **Jay Kreps's original Confluent rationale for choosing Avro** (still cited as the field's reference argument) adds two concrete field-level practices the chapter doesn't spell out: use Avro `enum` types instead of magic strings to keep typos out of production data, and require a `doc` field on every schema field — cheap practices with real payoff once a schema has more than one consuming team. ([Confluent: Why Avro for Kafka Data](https://www.confluent.io/blog/avro-kafka-data/))

## Deeper commentary — how this applies to your setup specifically
Open question for you: which of this chapter's three subject-naming strategies (6.4.3) matches how you'd actually want to organize topics in your own vault/projects — one schema per topic (simplest, default), or do you have (or anticipate) a case where strict cross-type ordering matters enough to justify a polyglot topic under `RecordNameStrategy`/`TopicRecordNameStrategy`? Also worth deciding deliberately rather than by default: for anything you build that uses Kafka, will you actually run a Schema Registry, or is the scale small enough that the "no centralized server" client-side alternative (6.4.6, Figure 6.16) is genuinely less overhead for you?

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Classify every event type you own as fact or delta, with a stated reason
- [ ] Pick and document one serialization format (Avro/Protobuf/JSON Schema) per system, not per topic
- [ ] Set compatibility mode per subject explicitly based on who upgrades first in each integration
- [ ] Disable auto-registration outside local dev; require reviewed, CI-gated schema registration
- [ ] Stand up and actively monitor a dead-letter topic
- [ ] Decide your subject-naming strategy (TopicName / RecordName / TopicRecordName) before you need a polyglot topic

## Questions / things to decide for your own vault
- Do any of your own projects have an entity complex enough (like Figure 6.2's `UserProfile`) that the fact-vs-delta, composite-vs-atomic decisions in 6.2.2/6.2.3 actually apply right now?
- If you've never run a Schema Registry, is that because the client-side alternative (6.4.6) is genuinely the right call for your scale, or just because nobody's hit a poison-pill incident yet?

## Practice
- Exercises: [[Chapter 6 - Exercises]] · Answers: [[Chapter 6 - Exercises - Answers]]
- Quiz: [[Chapter 6 - Quiz]] · Answers: [[Chapter 6 - Quiz - Answers]]
- First-principles assignments: [[Chapter 6 - First-Principles Assignments]] · Answers: [[Chapter 6 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Sources (external, beyond the original material)
- [Confluent: Schema Evolution and Compatibility](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html) — current compatibility-mode guidance, Kafka Streams BACKWARD-only constraint, Protobuf FORWARD pitfall, numeric-type corruption risk
- [Confluent: Why Avro for Kafka Data (Jay Kreps)](https://www.confluent.io/blog/avro-kafka-data/) — original rationale for choosing Avro, field-level best practices (enums, doc fields)

## Footnotes
No numbered endnotes were found in the extracted chapter text (this book cites sources as inline parenthetical URLs rather than numbered footnotes); all citations above are drawn from the chapter's own inline "Online resources" list (6.6) or the community-research links.

## Claude's pick — what I'd flag as most important
- The single most consequential sentence in the chapter is the one about client-side-only validation ("Kafka brokers do not inspect the contents of messages") — nearly every "common problem" in 6.5 is a direct downstream consequence of that one architectural fact, not an unrelated set of gotchas.
- Compatibility modes are a **syntactic** safety net, not a semantic one — treat a green compatibility check as "this won't crash," never as "this still means the same thing."
- The fact-vs-delta choice in 6.2.2 is the one decision in this chapter most likely to be made implicitly, by accident, rather than deliberately — and it's the one with the biggest long-term blast radius on consumer complexity.

## Related
- Previous: [[Chapter 5 - Kafka in real-world use cases]]
- Next: [[Chapter 7 - Kafka interaction patterns]]
- MOC: [[Kafka for Architects - MOC]]
