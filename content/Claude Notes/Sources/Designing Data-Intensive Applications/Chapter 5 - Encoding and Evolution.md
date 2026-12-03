---
title: "Chapter 5: Encoding and Evolution"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 5
tags: [book-notes, encoding, serialization, schema-evolution, protobuf, avro, rpc, beginner-friendly]
status: done
---

# Chapter 5: Encoding and Evolution

> [!cite] Source reference
> *Designing Data-Intensive Applications*, 2nd Edition, Martin Kleppmann & Chris Riccomini. O'Reilly Media. Chapter 5: "Encoding and Evolution." Source: the user's uploaded PDF.

> [!summary] One-line takeaway
> Because old and new versions of your code and data inevitably coexist during real deployments, every data format you choose must support backward compatibility (new code reads old data) and forward compatibility (old code reads new data), and that single property matters more than raw encoding efficiency.

## Prerequisite concepts (read this first if you are new to this topic)

- **Rolling upgrade.** Deploying a new software version gradually, a few machines at a time, instead of replacing every machine at once, so the service never goes fully down during a deploy.
- **Schema.** The agreed-upon structure (field names, types) that data is expected to follow. Already introduced in Chapter 3; this chapter is specifically about what happens when that structure changes.
- **RPC (remote procedure call).** A programming pattern that tries to make calling a function on a remote machine look like calling an ordinary local function.
- **Message broker / message queue.** A middleman service that temporarily holds messages between a sender and one or more receivers, so they don't have to communicate directly or be online at the same moment.

## Why this chapter matters

Chapter 2 introduced evolvability as a goal; this chapter is the concrete mechanics of achieving it for data specifically. Every format and dataflow pattern here (JSON, Protobuf, Avro; databases, REST/RPC, workflows, message brokers) answers the same underlying question: when my code changes, how do I keep old and new versions of my data and code working together without anyone's data getting silently corrupted or lost. This directly sets up Chapters 6-7 (replication/sharding, where nodes running different code versions constantly coexist) and Chapter 12 (stream processing, built on these same message formats).

## Direct quotes from the source

> [!quote] On why compatibility is unavoidable
> "With server-side applications you may want to perform a rolling upgrade... This means that old and new versions of the code, and old and new data formats, may potentially coexist in the system at the same time."

> [!quote] On the two compatibility directions
> "Backward compatibility: Ensures that newer code can read data written by older code. Forward compatibility: Ensures that older code can read data written by newer code."

> [!quote] On why forward compatibility is the harder of the two
> "Backward compatibility is normally not hard to achieve... Forward compatibility can be trickier, because it requires older code to ignore additions made by a newer version of the code."

> [!quote] On field tags in Protocol Buffers
> "You can change the name of a field in the schema, since the encoded data never refers to field names, but you cannot change a field's tag, since that would make all existing encoded data invalid."

> [!quote] On the "data outlives code" principle
> "A database generally allows any value to be updated at any time. Within a single database, you may have some values that were written five milliseconds ago and others that were written five years ago... This observation is sometimes summed up as data outlives code."

> [!quote] On why RPC is not just a local function call
> "All of these factors mean that there's no point trying to make a remote service look too much like a local object in your programming language, because it's a fundamentally different thing."

## The chapter in full (so you never need to go back to the source)

### Why encoding and compatibility matter

Any time code changes, a corresponding change to the data it stores or sends usually follows (a new field, a changed record type). But code changes aren't instantaneous across a whole system: server-side rolling upgrades deploy gradually node by node (enabling zero-downtime deploys and safer rollback, directly supporting evolvability), and client-side apps are at the mercy of users who may delay updating for a long time. The result: old and new code, and old and new data formats, coexist simultaneously, in practice, not just as an edge case. This requires **backward compatibility** (newer code can read data written by older code, usually the easier direction, since the newer code's author already knows the old format and can explicitly handle it) and **forward compatibility** (older code can read data written by newer code, harder, since it requires old code to gracefully ignore fields it's never seen).

**The concrete risk (Figure 5-1):** newer code adds a `photoURL` field and writes a record containing it. An older version of the code later reads that same record, decodes it into a model object that doesn't know about `photoURL` (so the field is silently dropped during decoding), updates some other field, and writes the record back, now permanently missing `photoURL`, even though the old code never intended to delete it. The desirable behavior is for unrecognized fields to be preserved intact through a read-modify-write cycle; whether that happens depends entirely on how the encoding format and decoding code handle unknown fields.

For API calls specifically: an older client calling a newer service needs backward compatibility on the request and forward compatibility on the response; a newer client calling an older service needs the reverse (forward compatibility on the request, backward compatibility on the response).

### Formats for encoding data

**The core problem.** In-memory data (objects, structs, pointers) and on-the-wire/on-disk data (self-contained byte sequences) are different representations, since a pointer means nothing to another process. **Encoding** (serialization/marshaling) converts in-memory to bytes; **decoding** (parsing/deserialization/unmarshaling) is the reverse. (The book flags a genuine terminology clash: "serialization" also means something entirely different in the context of database transactions, Chapter 8, so this book consistently says "encoding" instead.) Some systems sidestep this entirely, operating directly on compressed on-disk data (Chapter 4's query vectorization) or using zero-copy formats designed to be used identically in memory, on disk, and on the network (Cap'n Proto, FlatBuffers).

**Language-specific formats** (Java's `Serializable`, Python's `pickle`, Ruby's `Marshal`, Kryo) are convenient (minimal extra code) but seriously flawed: tied to one language (locking you in, and blocking integration with other languages/organizations); a genuine **security risk**, since decoding such formats generally means instantiating arbitrary classes, letting an attacker who controls the byte sequence potentially achieve remote code execution; forward/backward compatibility is typically an afterthought; and efficiency (CPU time, encoded size) is often poor (Java's built-in serialization specifically called out as notoriously bloated and slow). General advice: avoid these for anything beyond very transient, same-process use.

**JSON, XML, CSV** are the standard language-independent, human-readable textual alternatives, but each has real problems: XML is criticized as verbose/overly complex; number encoding is genuinely ambiguous (XML/CSV can't distinguish a numeric string from an actual number without an external schema; JSON distinguishes strings from numbers but not integers from floats, and specifies no precision, so integers beyond 2^53 lose precision when parsed by languages using IEEE 754 doubles, e.g. JavaScript, X's API famously works around this by sending large post IDs twice, once as a JSON number, once as a string); binary data has no native representation in JSON/XML (worked around via Base64 text-encoding, at roughly a 33% size penalty); and CSV has no schema at all (meaning is left entirely to the application, and its escaping rules, though formally specified, aren't always correctly implemented by parsers). Despite all this, these formats remain genuinely good enough for most purposes, especially cross-organization data interchange, where the difficulty of getting different organizations to agree on *any* common format outweighs concerns about efficiency or elegance.

**JSON Schema** has become widely adopted (OpenAPI web services, Confluent/Apicurio schema registries, Postgres's `pg_jsonschema`, MongoDB's `$jsonSchema`). It supports standard primitive types plus a separate validation layer (e.g., a port number constrained to 1-65,535). A genuinely important nuance: JSON Schema content models can be **open** (any undefined field is still permitted, the default) or **closed** (only explicitly defined fields allowed), so most real JSON Schemas define what *isn't* allowed on known fields, rather than exhaustively defining everything that *is* allowed. This flexibility comes at real complexity cost: conditional if/else logic, named types, remote schema references, and the genuine difficulty of reasoning about forward/backward compatibility across schema changes (a concern XML Schema shares too).

**Binary variants of JSON/XML** (MessagePack, CBOR, BSON, and others for JSON; WBXML, Fast Infoset for XML) are more compact and often faster to parse, but none have achieved anywhere near the adoption of their textual counterparts. Crucially, since they don't prescribe a schema, they still must include every field name inside the encoded data itself (demonstrated concretely: Example 5-2's record, encoded with MessagePack, Figure 5-2, comes to 66 bytes, barely smaller than 81 bytes of whitespace-stripped plain JSON, since the field names `userName`, `favoriteNumber`, `interests` still have to be spelled out in full).

**Protocol Buffers (protobuf)**, developed at Google (closely comparable to Facebook's Thrift), *requires* a schema (its own interface definition language, IDL), with code generation producing per-language classes for encoding/decoding. Encoding the same example record (Figure 5-3) takes only 33 bytes, half of MessagePack's, because the schema lets the encoding omit field *names* entirely, replacing them with compact numeric **field tags** (1, 2, 3, matching the schema definition), with type and tag packed into a single byte, and integers encoded as **variable-length integers** (small numbers use fewer bytes; e.g., -64 to 63 fit in one byte). Protobuf has no explicit array type; a `repeated` field is instead represented as the same field tag simply appearing multiple times in a row.

**Protobuf's schema evolution rules, precisely:** field *names* can change freely (never encoded), but a field's *tag number* can never change or be reused (doing so invalidates all previously-encoded data). New fields need new, previously-unused tag numbers; old code reading data with an unrecognized tag simply skips it using its type annotation to know how many bytes to skip, preserving unknown fields correctly (directly solving Figure 5-1's data-loss problem) and maintaining **forward compatibility**. **Backward compatibility** holds as long as every field keeps a unique tag: new code reading old data that's missing a newer field just fills in that field's default value. Removing a field mirrors adding one with the compatibility directions reversed, and its old tag number must never be reused (reserving removed tag numbers in the schema definition is good practice). Changing a field's datatype is possible for some type pairs but risks silent truncation (e.g., widening 32-bit to 64-bit integers: new code reading old data is fine, filling missing high bits with zero, but old code reading new data may have a 64-bit value that doesn't fit its 32-bit variable).

**Apache Avro**, a second major binary schema format (started 2009 at Hadoop, specifically because Protocol Buffers didn't fit Hadoop's needs well), takes a genuinely different design: its schema (available in a human-editable **Avro IDL** or a machine-readable JSON form) has **no field tags at all**. Avro's encoding is just concatenated field *values*, nothing in the byte stream itself identifies a field's name or even its datatype, a string value looks indistinguishable from any other length-prefixed byte sequence without the schema. This makes Avro's example encoding the most compact of the three shown (32 bytes), but it also means **correct decoding absolutely requires knowing the exact schema used to write the data**, you can't parse Avro bytes meaningfully with the "wrong" schema, since there are no markers to self-describe the data at all.

**The writer's schema and the reader's schema (Figures 5-5, 5-6).** Avro's resolution mechanism is its key evolution feature: encoding always uses the **writer's schema** (whatever the encoding application currently has compiled in); decoding uses *two* schemas, the writer's schema (which must be identical to the one actually used at encode time) and a possibly-different **reader's schema** (the shape the reading application currently expects). Avro resolves any difference between them by matching fields **by name** (field order doesn't matter), filling in declared defaults for fields the reader expects but the writer's data doesn't contain, and silently ignoring fields the writer included that the reader's schema doesn't define. This is a genuinely different compatibility model than protobuf's single-schema-with-tags approach (Figure 5-5 contrasts the two directly): in protobuf, encoding and decoding each independently use whatever schema version they have; in Avro, decoding is fundamentally a two-schema reconciliation process.

**Avro's precise compatibility rules:** forward compatibility means the writer may use a *newer* schema than the reader; backward compatibility means the writer may use an *older* schema than the reader. You may only add or remove a field that has a declared **default value** (adding a defaulted field: old data missing it gets the default filled in when read with the new schema; removing a defaulted field: new data missing it similarly gets defaulted when read with the old schema). Adding a field with *no* default breaks backward compatibility outright (new readers then can't fill in a sensible value for old data lacking it); removing a field with no default breaks forward compatibility (old readers expecting it can't cope with new data that lacks it). Avro requires an explicit **union type** (e.g., `union { null, long }`) to permit a null value, rather than treating every field as nullable-by-default, deliberately more verbose but more explicit about what can and can't be null. Field *renames* are handled via declared aliases in the reader's schema (matching old writer field names), making renaming backward but *not* forward compatible; adding a new branch to a union type has the same asymmetric compatibility property.

**But how does the reader actually know which writer's schema was used?** Including the full schema with every record would typically dwarf the actual encoded data, defeating the point of a compact binary format. The real answer depends on context: a large file of millions of uniformly-schema'd records can simply embed the schema once at the start (Avro's "object container file" format); a database with individually-written records needs a schema *version number* per record, with a lookup table from version to full schema (exactly how Confluent's Schema Registry for Kafka and LinkedIn's Espresso work); and a live, bidirectional network connection can simply negotiate the schema version once at connection setup (Avro RPC's approach).

**A genuinely distinctive Avro advantage: dynamically generated schemas.** Because Avro's schema has no tag numbers to hand-assign, you can mechanically regenerate an Avro schema straight from, say, a changing relational database schema (one record type per table, one field per column) every time you export data, with zero manual bookkeeping, since fields are matched by name, not by a number someone has to remember never to reuse. Protobuf, by contrast, generally needs a human (or very careful automation) to assign and never collide tag numbers by hand, a task dynamically generated schemas were never a Protobuf design goal to support.

**The merits of schemas, generally** (comparing protobuf/Avro's simpler schema languages against XML/JSON Schema's much more expressive, validation-rule-heavy ones, and noting the historical precedent of ASN.1, a 1984-era schema language still used to encode SSL certificates via DER, but complex and poorly documented enough that the book advises against it for new work): schema-based binary encodings are more compact than schemaless binary JSON variants (field names can be omitted entirely); the schema itself is reliable, up-to-date documentation (since decoding actually requires it, unlike separately-maintained docs that can silently drift from reality); a stored schema registry lets you check compatibility of a proposed change *before* deploying it; and statically-typed languages get compile-time type checking from schema-generated code. The overall conclusion: schema evolution gives you much of the same flexibility schema-on-read/"schemaless" JSON databases offer, while still providing stronger guarantees and better tooling, though it's still wise to keep the number of concurrent schema formats in active use to a minimum, for operational simplicity.

### Modes of dataflow

Compatibility is fundamentally a relationship between *an encoding process* and *a decoding process*; the rest of the chapter surveys the concrete real-world shapes that relationship takes.

**Through databases.** The writer encodes, the reader decodes, sometimes that's literally the same process at two different points in time (a single process reading its own earlier database write is, conceptually, "sending a message to your future self," so backward compatibility is clearly required, or future-you can't read past-you's data). More realistically, many processes (often different versions, due to rolling upgrades) access a shared database concurrently, so forward compatibility is often required too, newer-written data may later be read by an older, not-yet-upgraded process instance. A key, easy-to-forget fact: **"data outlives code."** A database may simultaneously hold values written five milliseconds ago and five years ago, in whatever encoding was current at each respective time, unlike application code, which can usually be fully replaced within minutes of a deploy. Rewriting/migrating every old record into a new schema is possible but expensive at scale, so most databases defer it: LSM-tree engines naturally rewrite data into the current format as part of ordinary compaction (Chapter 4); relational databases commonly support "free" simple schema changes (e.g., adding a nullable column) without touching existing rows at all, filling defaults for old rows on read. This lets the whole database *appear* uniformly encoded with one current schema, even though the actual on-disk bytes span many historical schema versions. Genuinely complex migrations (e.g., splitting one column into many, moving data to a different table) still require real, often application-level, data rewriting, and maintaining full forward/backward compatibility across such deep migrations remains, per the book, an open research problem. For **archival storage** (periodic snapshots for backup or warehouse loading), the dump is typically re-encoded consistently in the *latest* schema regardless of the source's mixed historical encodings (since you're copying anyway), and since the result is written once and is thereafter immutable, Avro's object container format (or an analytics-friendly columnar format like Parquet) suits it particularly well.

**Through services: REST and RPC.** Services resemble databases in letting clients submit/query data, but expose a fixed, **application-specific API** rather than arbitrary query-language access, a deliberate encapsulation boundary. A core microservices design goal is independent deployability per team/service, which directly implies old and new API versions routinely coexist, making API-level compatibility just as essential as the data-encoding compatibility discussed above.

- **Web services** (HTTP-based) appear in three real contexts: a user-device client calling a service over the public internet; one internal service calling another within the same organization's private network; and cross-organization service calls (credit card processors, OAuth). **REST**, built on HTTP's own principles (URLs identifying resources, HTTP verbs/caching/content-negotiation), is the dominant design philosophy; **OpenAPI/Swagger** (for JSON-based web services) and **Protocol Buffers** (for gRPC) are the two most popular service-definition IDLs, letting client code generation, documentation, and compatibility checking all be derived from one authoritative definition. Frameworks (Spring Boot, FastAPI, gRPC) handle the cross-cutting routing/metrics/auth concerns so developers can focus on per-endpoint business logic; some frameworks (FastAPI) generate the IDL from code, others (gRPC) generate server scaffolding from an IDL written first.
- **The problems with RPC as a concept**, a recurring historical pattern (EJB/RMI limited to Java, DCOM limited to Microsoft, CORBA excessively complex with poor compatibility, SOAP/WS-* plagued by complexity): RPC's core idea, making a network call *look* like an ordinary local function call (**location transparency**), is fundamentally flawed, because a network call differs from a local call in ways that can't be papered over: it can fail unpredictably for reasons outside your control (unlike a local call, whose success depends only on parameters you control); it can return *no result at all* via a timeout, an outcome a local call simply doesn't have (you genuinely don't know whether the remote side ever received/processed the request); naive retries risk double-executing an action unless the protocol builds in explicit deduplication/idempotence; network latency is both much higher and far more variable than a local call's near-constant execution time; passing data means encoding it (pointers to local memory are meaningless across a network, and this gets genuinely awkward for large or mutable data); and cross-language RPC requires translating datatypes between languages that may not share the same number semantics (the JavaScript-large-integer problem resurfaces here too). The chapter's conclusion: don't try to disguise a remote call as a local one, REST's framing of network communication as a distinct kind of operation (not a disguised function call) is part of its genuine appeal.
- **Service discovery and load balancing**: a client needs to find a service's actual address, addressed by hardware load balancers (specialized datacenter appliances), software load balancers (NGINX, HAProxy, installable on ordinary machines), DNS (multiple IPs per domain name, but slow-to-propagate and cacheable, risking stale addresses in fast-changing environments), dedicated **service discovery systems** (etcd, ZooKeeper, where instances self-register with host/port/metadata and heartbeat their liveness, suiting highly dynamic environments far better than DNS), and **service meshes** (combining software load balancing with service discovery, deployed as an in-process library or "sidecar" alongside both client and server, enabling centralized, transparent TLS encryption and rich cross-service observability; Istio and Linkerd are named, common in Kubernetes-orchestrated environments). The right choice genuinely depends on how dynamic the deployment environment is.
- **Data encoding/evolution for RPC specifically**: unlike databases, RPC lets you reasonably assume servers get upgraded *before* clients, simplifying the requirement to backward compatibility on requests and forward compatibility on responses only. gRPC (Protobuf) and Avro RPC inherit their respective encoding's own compatibility rules directly; RESTful JSON APIs generally treat adding optional request parameters and adding new response fields as compatible changes. Compatibility is especially hard to ever fully retire for RPC used across organizational boundaries, since the service owner typically can't force external clients to upgrade, sometimes requiring indefinitely-maintained parallel API versions (with no industry consensus on *how* to signal version, URL path versioning and `Accept` header versioning both being common REST conventions).

**Durable execution and workflows (new, deeper material in this edition).** A multi-service business process (the book's example: a payment that must check fraud, then debit a card, then deposit funds, Figure 5-7, expressed in BPMN graphical notation) is a **workflow**, each individual step a **task** (also called an "activity" in Temporal, or a "durable function" elsewhere, same underlying concept under different names). A **workflow engine** decides when/where each task runs, what happens on failure, and how much runs in parallel, typically split into an **orchestrator** (schedules tasks) and an **executor** (actually runs them); triggers can be a time-based schedule, an external service call, or even a human action. Engines range from ETL-oriented (Airflow, Dagster, Prefect) to non-engineer-friendly graphical-notation tools (Camunda, Orkes) to **durable execution** frameworks (Temporal, Restate) specifically built for exactly-once, transaction-like guarantees across multiple independent services, precisely the payment example's core requirement (a failure partway through must never result in a charged card with no matching deposit), a guarantee that can't be achieved with an ordinary database transaction once third-party services outside your control are involved. The mechanism: durable execution frameworks log every RPC call and state change to durable storage (functioning like a write-ahead log), so if a task fails partway, re-executing the workflow **replays** already-successful steps from the log instead of actually re-calling them, pretending to make the call but returning the previously-logged result instead.

This mechanism has sharp, genuinely important edge cases the chapter is careful to flag: external third-party APIs (like a real payment gateway) still need to be **idempotent** themselves, and developers must remember to use unique request IDs to prevent true duplicate execution at that boundary. Because the framework expects to replay logged RPCs *in the same order* on re-execution, simply reordering function calls in your workflow code can introduce undefined behavior, the safer pattern is deploying a new code version as a genuinely separate version, so in-flight (already-started) workflow executions keep using the old code while only new invocations pick up the new version. Workflow code must also be **deterministic** (same inputs always produce the same outputs, since replay assumes this), so calling a raw random number generator or system clock directly is a real bug risk; frameworks typically provide their own deterministic equivalents (and some, like Temporal's Workflow Check, offer static analysis specifically to catch nondeterministic code). The book explicitly flags that durable, robust determinism is "tricky to do robustly" and returns to the topic in Chapter 9.

**Event-driven architectures.** Here a request is called an **event** or **message**; unlike RPC, the sender doesn't wait for the recipient to process it, and messages typically pass through an intermediary **message broker** (message queue, event broker), not a direct connection. Using a broker buys several real advantages over direct RPC: it buffers against an unavailable/overloaded recipient, automatically redelivers to a crashed consumer (preventing message loss), removes the need for direct service discovery, allows fanning the same message out to multiple recipients, and logically decouples sender from receiver entirely (the sender just publishes, indifferent to who, if anyone, consumes). Communication is inherently asynchronous (fire-and-forget), though a synchronous RPC-like request/response can still be layered on top via a separate reply channel if genuinely needed. **Message brokers** (historically commercial: TIBCO, IBM WebSphere; then open source: RabbitMQ, ActiveMQ, NATS, Redpanda, Kafka; now cloud-native: Kinesis, Azure Service Bus, Google Pub/Sub, compared further in Chapter 12) typically support two core distribution patterns: **queues** (one message delivered to exactly one of possibly-many consumers) and **topics** (one message delivered to *every* subscriber of that topic). Brokers impose no particular data model (a message is just bytes plus metadata), commonly carrying Protobuf/Avro/JSON payloads, often alongside a schema registry (or, for messaging specifically, **AsyncAPI**, the messaging-world counterpart to OpenAPI) to track and check compatibility of valid schema versions. Durability differs meaningfully by broker: many persist messages to disk (surviving a broker crash/restart) and auto-delete them once consumed, unlike a database, though some brokers can be configured to retain messages indefinitely, exactly what's needed to support event sourcing (Chapter 3). A consumer that republishes a message onward to another topic must take the same care preserving unknown fields that Figure 5-1 illustrated for databases, otherwise forward compatibility silently breaks at that republish step.

**Distributed actor frameworks.** The actor model is fundamentally a single-process concurrency pattern (each **actor** holds private, unshared local state, communicates only via asynchronous messages, and processes one message at a time, sidestepping threads/locks/race-conditions entirely by construction, with no delivery guarantee, messages can simply be lost in some error scenarios). **Distributed** actor frameworks (Akka, Orleans, Erlang/OTP) extend this exact same message-passing model across machines, transparently encoding/decoding messages into bytes whenever sender and recipient happen to live on different nodes. Location transparency actually works *better* here than in classic RPC, precisely because the actor model already assumes messages can be lost even within a single process, so the local/remote boundary isn't pretending away a difference that doesn't otherwise exist in the model, unlike RPC's local-call illusion. In effect, a distributed actor framework bundles a message broker and the actor programming model into one integrated system, but rolling upgrades still require the same forward/backward-compatible encodings discussed throughout this chapter, since old-version and new-version nodes will, as always, coexist and exchange messages during a deploy.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Encoding / decoding | Converting in-memory data to bytes (encoding) and back (decoding); aka serialization/deserialization |
| Backward compatibility | Newer code can read data written by older code |
| Forward compatibility | Older code can read data written by newer code |
| Rolling upgrade | Deploying a new version gradually, node by node, with no full downtime |
| JSON Schema | A schema/validation language for JSON; open or closed content models |
| Protocol Buffers (protobuf) | Google's schema-required binary format, using numeric field tags |
| Field tag | A compact numeric alias for a field, used instead of its name in protobuf |
| Avro | A schema-required binary format with no field tags; needs writer+reader schema to decode |
| Writer's schema / reader's schema | The schema used to encode data / the schema the decoding code currently expects |
| Schema registry | A service tracking valid schema versions and checking compatibility |
| Data outlives code | A database may hold values written under many different, older code/schema versions simultaneously |
| REST | A web-service design philosophy built on HTTP's own resource/verb/cache principles |
| RPC (remote procedure call) | Making a network call resemble an ordinary local function call |
| Location transparency | RPC's goal of hiding whether a call is local or remote (flawed in practice, per the chapter) |
| Idempotence | A request can be safely retried without causing duplicate effects |
| Service discovery | How a client finds the current network address of a service instance |
| Service mesh | Combined load balancing + service discovery, deployed alongside client and server |
| Workflow / task | A multi-step business process / one step within it |
| Durable execution | A workflow engine guarantee of exactly-once effects via logging and replaying RPCs/state changes |
| Determinism (in workflows) | Same inputs always produce the same outputs, required for safe replay |
| Message broker | An intermediary that holds and forwards messages between senders and receivers |
| Queue vs. topic | One consumer receives a message / every subscriber receives a copy |
| Actor model | A concurrency model of isolated actors with private state, communicating via async messages |

## Explain it simply (the Feynman test)

Imagine you and a friend are passing notes back and forth, but you keep changing your own handwriting style and adding new abbreviations over the years. **Backward compatibility** is: can your friend, using today's handwriting guide, still read a note you wrote last year in your old style? Usually yes, since you (today) already know what your past self's handwriting looked like. **Forward compatibility** is the harder direction: can your friend, using *last year's* handwriting guide, still make sense of a note you write *today*, even though it includes brand-new abbreviations they've never seen? That only works if you've agreed in advance that unfamiliar abbreviations should just be skipped over, not treated as gibberish that breaks the whole note.

**Protocol Buffers vs. Avro**, simply: imagine shipping furniture. Protobuf labels every single part with a little numbered sticker (leg #1, leg #2, screw #3) so the person assembling it later can identify any part even if they only have some of the manual's pages. Avro, instead, ships the parts in one exact, pre-agreed order with no stickers at all, and assembly only works if you have the *exact* instruction booklet that matches this specific box, because nothing on the parts themselves tells you what they are.

**Durable execution**, simply: imagine a recipe with steps that cost real money if repeated (don't want to charge a credit card twice). A durable execution framework is like a cook who keeps a detailed, append-only journal of every step actually completed. If the kitchen loses power halfway through and the cook has to start over, they first re-read the journal, silently skip every step already marked done (without actually redoing them), and only pick up cooking again from the first step the journal shows wasn't finished yet.

## First-principles breakdown

**Claim: "Forward compatibility is harder to achieve than backward compatibility."** Decompose to fundamentals: backward compatibility requires the newer code to correctly interpret a *known, finite* set of older formats, since the newer code's author, by definition, has already seen every older format version that came before them, this is a closed, enumerable problem. Forward compatibility requires older code to correctly handle data from a *version that doesn't exist yet* at the time the old code was written, the old code's author cannot have seen the future format, so the only viable strategy is a general, defensive rule applied in advance ("ignore anything you don't recognize, and never discard unrecognized data on write-back"), rather than handling every specific future case explicitly, since those future cases are fundamentally unknowable at authoring time. This is why schema-based formats like Protobuf and Avro build "skip/default unrecognized or missing fields" directly into their core decoding behavior, that single generic rule is the only thing that can possibly cover infinitely many not-yet-invented future schema versions in advance.

**Claim: "RPC's attempt to make network calls look like local calls is fundamentally flawed."** The underlying mechanism: a local function call's cost model has essentially three parameters, succeed, throw, or (rarely) hang forever, with near-uniform latency and perfectly reliable delivery of the call itself (memory either works or the whole process is already dead). A network call's cost model has a genuinely different, larger state space: succeed, fail with a clear error, fail silently via timeout (with the caller never learning whether the remote side actually acted on the request), and widely variable latency, several of which have no local-call equivalent at all. Papering over this with syntax that makes a remote call *look* like a local one doesn't change the underlying cost model, it just hides from the programmer exactly the information (did this actually happen or not? how long might this realistically take?) they need to write correct code at the call site. The hidden assumption worth flagging: this doesn't mean RPC frameworks are useless, gRPC is explicitly still endorsed by the book elsewhere, it means the abstraction should expose, not hide, the network's distinct failure modes (explicit timeouts, retries, idempotence keys), rather than pretending they don't exist.

## Visual representation

![Figure 5-1 from the book: Data loss when an older code version updates a record written by newer code](Images/Ch5-Figure-5-1-data-loss-on-schema-mismatch.png)
*Figure 5-1 (the book's own diagram): the `photoURL` field, unknown to the old code's model object, is silently dropped on read-modify-write.*

```mermaid
flowchart LR
    New[New code writes a record\nincl. photoURL field] --> DB[(Database)]
    DB --> Old[Old code reads record\ninto a model object\nthat doesn't know photoURL]
    Old -->|"re-encode + write back"| DBLoss[(Database:\nphotoURL now lost)]
```

![Figure 5-3 from the book: Our record encoded using Protocol Buffers](Images/Ch5-Figure-5-3-protobuf-encoding.png)
*Figure 5-3 (the book's own diagram): the same record from Example 5-2, encoded in 33 bytes using numeric field tags instead of field names.*

```mermaid
flowchart TD
    Start([Choosing an encoding format]) --> Q1{Need cross-org\ninterchange, human-readable?}
    Q1 -->|Yes| JSON[JSON / XML / CSV]
    Q1 -->|No| Q2{Need maximum compactness\n+ explicit schema evolution rules?}
    Q2 -->|Yes, tag-based| Proto[Protocol Buffers]
    Q2 -->|Yes, no tags,\ndynamically generated schemas| Avro[Avro]
    Q2 -->|No, just transient,\nsame-language, same-process| Lang[Language-specific\ne.g. pickle - use sparingly]
```

![Figure 5-7 from the book: A workflow expressed in BPMN notation](Images/Ch5-Figure-5-7-bpmn-workflow.png)
*Figure 5-7 (the book's own diagram): the payment-processing workflow, fraud check, then conditional credit card debit, then bank deposit.*

```mermaid
flowchart LR
    A[Client] -->|request: needs\nbackward compat| B[Service]
    B -->|response: needs\nforward compat| A
    C[Writer process] -->|encodes| D[(Database)]
    D -->|decodes| E[Reader process,\npossibly older or newer]
```

## Worked example - built directly in your vault

See [[Examples/Chapter 5 - Protobuf-Style Varint Encoding|Chapter 5 - Protobuf-Style Varint Encoding]] for a small, verified Python snippet implementing the variable-length integer encoding Protocol Buffers uses (the mechanism behind Figure 5-3's compact encoding of 1337).

## Real-world implementation guide

Next time you're designing a data format or API that needs to survive changes over time:

1. **Decide which compatibility direction you actually need**, per the chapter's own rule: for a database, assume you need both; for RPC, you can usually assume servers upgrade before clients, so prioritize backward-compatible requests and forward-compatible responses.
2. **If using a schema-based binary format, pick deliberately.** Need dynamically-generated schemas (e.g. auto-exporting a changing database schema)? Lean Avro. Need explicit, hand-controlled versioning via tags, and wide gRPC-ecosystem support? Lean Protobuf.
3. **Never let decoding code silently drop unknown fields.** Whatever format you use, verify explicitly that a read-modify-write round trip preserves fields your current code doesn't recognize, this is the single concrete bug Figure 5-1 illustrates, and it's easy to introduce by accident with a naive model-object mapping.
4. **If you're building a multi-step process across services that must not partially fail** (anything resembling "charge then fulfill"), recognize this as the durable-execution use case, not something to hand-roll with ad hoc retries and hope.

This week's checklist:
- [ ] Name, for your current project's main data format, which compatibility direction(s) you actually need, and verify your decoding code handles unknown/missing fields the way you intend.
- [ ] If you have an API with external consumers, write down your actual versioning strategy (URL path, header, or otherwise), even if it's informal today.
- [ ] If you have any multi-service process where a partial failure would be bad (double-charging, lost funds), name it explicitly as a durable-execution candidate, even if you don't adopt a framework for it yet.

## What the book doesn't tell you - community perspective (2024-2025)

- Independent chapter guides (e.g. ExplainThis's DDIA Ch. 5 series) emphasize a point the chapter itself makes but is easy to under-weight in practice: the specific encoding format you pick (JSON vs. Avro vs. Protobuf) usually matters less for long-term pain than whether your team actually *follows* the schema evolution rules consistently, teams that pick Protobuf but then casually reuse an old tag number, or pick JSON but skip schema validation entirely, get bitten regardless of which format they chose.
- Temporal's own public materials (directly relevant given the chapter's own worked example uses Temporal) stress a nuance the chapter only briefly touches: "deterministic replay" isn't just a code-style guideline, it's commonly enforced today via static-analysis tooling (Temporal's Workflow Check) precisely because manually auditing every workflow for hidden nondeterminism (stray `random()` calls, unguarded system clock reads, even certain map/dict iteration orders in some languages) does not scale reliably by code review alone.
- Community discussion around gRPC/Protobuf versioning in practice (echoing the chapter's own "no agreement on API versioning" point) continues to be unsettled as of 2024-2025, teams commonly mix URL-path versioning, header-based versioning, and field-deprecation-only strategies within the same organization, reinforcing the chapter's own advice to pick one deliberate strategy and document it, rather than improvising per-service.

## Deeper commentary - how this applies to your setup specifically

For a personal project with a single deployed version and no external API consumers, most of this chapter's compatibility machinery is genuinely not urgent yet, plain JSON with no schema is entirely reasonable. The moment this chapter's advice becomes concretely actionable for you is the first time you have two things running different code at once, even briefly, during your own deploy process, or the first time you expose any API another person's code (not just your own frontend) will call, that is exactly the moment "what happens when old code reads new data" stops being theoretical.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique across every source on learning from technical books, stronger than re-reading or highlighting.

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] For your main data format, write down explicitly: does old code reading new data preserve unknown fields, or silently drop them? Test it, don't assume.
- [ ] If you use Protobuf anywhere, check that no tag number has ever been reused after a field was removed.
- [ ] If you use Avro anywhere, check that every field you'd want to add or remove later already has a sensible default value declared now.
- [ ] Name one multi-step process in your own project where a partial failure would leave things in a bad state, and note whether it needs durable-execution-style handling.

## Questions / things to decide for your own vault

- Once Chapter 11-12 (batch and stream processing) are done, should this chapter's Avro/schema-registry discussion get a forward cross-link, since Kafka-based pipelines are exactly where this chapter's "database with individually written records" schema-version scenario shows up concretely?
- Should a small "Where Does This Go" quick-reference note now be built covering encoding-format choice (JSON vs. Protobuf vs. Avro vs. language-specific), given this chapter's own decision tree is genuinely reusable across future projects?

## Glossary (chapter-specific, beginner-oriented)

- **Marshaling / unmarshaling** - alternate terms for encoding/decoding, common in some programming-language communities.
- **IDL (interface definition language)** - a language for formally describing a schema or API shape, used to generate code, documentation, or both.
- **Varint (variable-length integer)** - an integer encoding where small values use fewer bytes than large ones, used by Protocol Buffers.
- **BPMN (Business Process Model and Notation)** - a standardized graphical notation for describing workflows.
- **Sidecar** - a helper process or container deployed alongside a main application process (common in service mesh architectures).
- **Crypto-shredding** - (cross-reference to Chapter 3) deleting data by destroying its decryption key, relevant to event/message retention too.

## Practice

- Exercises: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - Exercises]] - Answers: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - Exercises - Answers]]
- Quiz: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - Quiz]] - Answers: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - First-Principles Assignments]] - Answers: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/ddia/ch5`, see [[Designing Data-Intensive Applications - Flashcards]]

## Video

"Getting to know Temporal", a video with Temporal's co-founder/CEO and head of product covering durable execution directly, the exact concept this chapter's workflow section is built around. [Watch on YouTube](https://www.youtube.com/watch?v=wIpz4ioK0gI)

## Sources (external, beyond the book)

- [DDIA Chapter 5 Guide - Encoding and Evolution, Part 2 - ExplainThis](https://www.explainthis.io/en/swe/ddia-ch5-encoding-evolution-part-2)
- ["Getting to know Temporal" (YouTube)](https://www.youtube.com/watch?v=wIpz4ioK0gI)

## Footnotes

[^1]: "CWE-502: Deserialization of Untrusted Data." Common Weakness Enumeration, cwe.mitre.org, July 2006. Archived at perma.cc/26EU-UK9Y
[^15]: Martin Kleppmann. "Schema Evolution in Avro, Protocol Buffers and Thrift." martin.kleppmann.com, December 2012. Archived at perma.cc/E4R2-9RJT
[^19]: Tony Hoare. "Null References: The Billion Dollar Mistake." At QCon London, March 2009.
[^30]: Pat Helland. "Data on the Outside Versus Data on the Inside." At 2nd Biennial Conference on Innovative Data Systems Research (CIDR), January 2005. Archived at perma.cc/GH56-WYZS
[^41]: Brandur Leach. "Designing Robust and Predictable APIs with Idempotency." stripe.com, February 2017. Archived at perma.cc/JD22-XZQT
[^46]: "Temporal. Temporal Service." docs.temporal.io, 2024. Archived at perma.cc/32P3-CJ9V
[^49]: "Temporal. Temporal Workflow." docs.temporal.io, 2024. Archived at perma.cc/B5C5-Y396

*(The book's Chapter 5 contains 52 numbered references in full; the ones above are the most load-bearing for quotes and claims used in this note. The complete reference list is preserved in the chapter's raw extracted text for this vault's own archival purposes.)*

## Claude's pick - what I'd flag as most important

- The protobuf-vs-Avro distinction (tags vs. no tags) is the single most concrete, reusable technical fact in this chapter, understanding exactly why Avro needs both a writer's and reader's schema to decode anything, while protobuf doesn't, explains almost every practical difference between how the two get used in real systems.
- "Data outlives code" deserves to be remembered as its own standalone principle, it quietly explains why database schema migrations are hard in a way application code deploys simply aren't, and it is the throughline connecting this chapter back to Chapter 4's storage internals.
- The durable execution section is the newest, most forward-looking material in this chapter (reflecting how much the industry has shifted toward frameworks like Temporal since the 1st edition), and is worth treating as a genuinely new tool in your vocabulary, not just a footnote on top of ordinary RPC.

## Related

- Previous: [[Chapter 4 - Storage and Retrieval]]
- Next: [[Chapter 6 - Replication]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Cheat Sheet: [[Designing Data-Intensive Applications - Cheat Sheet]]
