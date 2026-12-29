---
title: "Chapter 9 — Managing Kafka within the enterprise"
book: "[[Kafka for Architects - MOC|Kafka for Architects]]"
chapter: 9
tags: [book-notes, kafka, kraft, deployment, security]
status: done
---

# Chapter 9 — Managing Kafka within the enterprise

> [!cite] Source reference
> *Kafka for Architects* — Katya Gorshkova. Manning Publications. Chapter 9: "Managing Kafka within the enterprise." Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A production Kafka cluster is really three decisions in disguise — how metadata quorum (KRaft, replacing ZooKeeper) keeps the control plane fault-tolerant, where the cluster physically lives (on-prem/cloud/hybrid), and how authentication, authorization, and encryption are layered on by configuration alone — and all three decisions are driven by the same underlying rule: a majority of nodes must agree before anything is considered true.

## Why this matters
This chapter opens Part 3, "Delivering projects with Kafka." Chapters 1–8 built the mechanics of Kafka itself — brokers, producers, consumers, data contracts, interaction patterns, and stream processing — all assuming a cluster that already exists and is already reachable. Chapter 9 steps back to the question every team eventually hits once a prototype needs to become real: who manages the cluster's own bookkeeping (metadata), where does the cluster physically run, and how is it locked down well enough for a security team to sign off. Skipping these decisions doesn't make them go away — it just means they get made badly, under pressure, during an incident or an audit.

## Direct quotes from the source
> [!quote] On the two roles in a Kafka cluster
> "The servers participating in the cluster assume one of two primary roles: Broker—Responsible for processing and storing messages, as well as serving producer and consumer requests. Controller—Responsible for managing metadata updates, communicating changes to brokers, and detecting server failures through heartbeats."

> [!quote] On why Raft replication differs from broker replication
> "In Raft replication, the leader controller does not commit an update until a majority of follower controllers acknowledge it, ensuring strong consistency. This differs from broker replication, where consistency is configurable and does not rely on quorum acknowledgment."

> [!quote] On the 2N+1 rule
> "The requirement for a majority of voters to be operational has significant implications for the architecture. In this context, N represents the number of node failures the cluster should be able to tolerate... the voting set is sized to 2N+1 nodes: even if N nodes fail, the remaining N + 1 nodes still form a majority and the cluster can still function."

> [!quote] On vendor lock-in as a reasonable trade-off
> "That lock-in can be a reasonable trade if your strategy does not include near-term portability and you value seamless integration, reduced operational overhead, and vendor SLAs. The key is to choose intentionally: document exit costs, avoid proprietary features on critical paths, and keep a minimal migration path... for future flexibility."

> [!quote] On the limits of Kafka's authorization model
> "In Kafka, the most common use case is restricting access at the topic level... Permissions in Kafka are enforced at the topic level, which introduces a notable restriction. Once a client is granted access to a topic, it can freely read or write all data within that topic without granular control over specific messages or partitions."

Note on the source extraction: the extracted PDF text for pages 286–319 contained only normal prose, the "Field notes" dialogue boxes, configuration listings, ACL examples, and figure captions/diagram labels (the latter sometimes interleaved oddly by the PDF's text-extraction order, e.g. Figure 9.9's diagram labels and caption got mixed together in raw extraction — resolved by cross-checking word positions). No embedded text resembling an instruction directed at an AI assistant was found anywhere in this page range.

## The chapter in full (so you never need to go back to the source)

### 9.1 Managing metadata

**Data plane vs. control plane.** Kafka servers take one of two roles: **brokers** (store and serve messages — the data plane) or **controllers** (manage metadata and detect failures — the control plane). A server can do both at once, but production deployments run dedicated controllers to minimize latency and avoid metadata unavailability competing with message traffic. Controller metadata lives in a dedicated Raft log, `__cluster_metadata` — despite the topic-like name, it is *not* a regular Kafka topic stored on brokers; only controllers write to it, though brokers may keep a local read-only copy for faster startup.

**9.1.1 Introducing KRaft controllers.** KRaft (Kafka Raft) is Kafka's implementation of the Raft consensus protocol specifically for metadata management. A KRaft controller cluster stores: topic metadata (names, partitions, replication factor, config); runtime partition info (leaders, replica placement, ISR); broker metadata (IDs, connection details, rack info); controller cluster state; ACLs; transaction metadata (identifiers and topic mappings — actual transaction data lives in `__transaction_state` on brokers); consumer group metadata (identifiers and assignments — committed offsets live in `__consumer_offsets` on brokers); and quotas. Controllers take one of two roles: **leader** (active controller, receives and propagates updates) and **followers** (vote on changes; the leader also votes). The leader is elected preferring the most up-to-date node, via the Raft consensus protocol.

The update flow (Figure 9.2): a client-initiated change (e.g., `CreateTopics`) goes to a broker, which forwards it to the leader controller; the leader appends it to its log; followers periodically fetch new log entries and, once they've appended successfully, report the new offset in their next fetch request — which the leader interprets as an acknowledgment. Only once a **majority** of voters (including the leader itself) acknowledge is the entry marked committed, and only then does it become visible to brokers. Regular Kafka clients never talk to the metadata log directly — only brokers do, serving metadata to clients as needed.

This majority requirement is the architectural crux: to tolerate **N** controller failures, you need **2N+1** controllers, because N+1 is still a majority even after N nodes are gone. To survive a *complete data-center* outage, the cluster must physically span at least **three** data centers (Figure 9.3) — with two data centers, losing one takes out half the controllers and the quorum is lost even though no individual controller crashed; with three, losing one entire DC still leaves a majority among the other two.

**Storage mechanics.** Controllers write metadata updates sequentially to a log file, and periodically take a **snapshot** (conceptually like a compacted topic — latest state only, no history), after which older log segments already reflected in the snapshot can be deleted. On startup/recovery, a controller loads the latest snapshot then replays only the log entries added after it. Metadata is also kept in an **in-memory cache** for fast reads. So at any time metadata exists in three places: the log (durability), the snapshot (compacted durability), and the cache (speed) — Figure 9.4.

Broker-controller communication always runs through the leader controller and has three channels (Figure 9.5): **heartbeats** (brokers signal liveness), **metadata fetching** (brokers periodically pull updated metadata), and **metadata updates** (brokers forward client-initiated changes to the leader, which commits them through the metadata log). Brokers cache metadata in memory and on disk but — in KRaft mode — never participate in committing updates; the controller quorum's Raft log is the sole source of truth.

**Configuring controllers and brokers.** Key properties: `process.roles` (`controller`, `broker`, or `broker,controller`; unset means the server runs in legacy ZooKeeper mode); `node.id` (unique cluster-wide ID); `controller.quorum.voters` (static quorum, format `{node_id}@{host}:{port}`, comma-separated) or, for dynamic quorums, `controller.quorum.bootstrap.servers` (works like client `bootstrap.servers`); `listeners` and `controller.listener.names` on the controller side; `controller.listener.names` and `controller.quorum.voters` on the broker side, plus the usual `listeners`/`advertised.listeners`/`inter.broker.listener.name`. New controllers can be added/removed dynamically with `kafka-storage.sh` and `kafka-metadata-quorum.sh`.

**9.1.2 Example of cluster configuration.** The book's Listing 9.1 configures a three-controller static quorum, each node identical except for `node.id` — `process.roles=controller`, `controller.quorum.voters` listing all three `{id}@{host}:{port}` entries, `controller.listener.names=CNTRL`, a matching `listeners=CNTRL://...`, and `listener.security.protocol.map` mapping that listener name to a protocol. Listing 9.2 configures a dedicated broker similarly, but with `process.roles=broker`, separate `BROKER`/`EXTERNAL` listeners, `inter.broker.listener.name=BROKER`, and its own `advertised.listeners`. (Reproduced as a runnable file — see Worked Example below.)

**9.1.3 Failover scenarios.**
- *Leader controller failure*: followers detect the leader is gone when their fetch requests (which double as an implicit heartbeat) don't get a response within `controller.quorum.fetch.timeout.ms`. They transition to **candidate** state and request votes, including proof of how up-to-date their own log is; a recipient only grants a vote if it hasn't already voted this term and the candidate's log is at least as current. Whoever gets a majority becomes leader — but doesn't serve immediately: it first verifies it has every previously committed entry (fetching any gaps from other controllers) before accepting requests. Brokers that lose contact with the old leader ask the other controllers (from their configured `controller.quorum.voters` list) who the new leader is, then reconnect.
- *Follower controller failure*: the cluster keeps functioning as long as a majority of controllers remain — brokers are unaffected (they only ever talk to the leader) and clients are unaffected (they never talk to controllers directly). If quorum itself is lost, no new metadata updates can commit until it's restored. A recovering follower re-syncs from the current leader before rejoining.
- *Broker failure*: detected via missed heartbeats to the leader controller. For each partition the failed broker led, the leader controller picks a replacement leader from the in-sync replica (ISR) set. If no ISR is available, the partition goes offline (`unclean.leader.election.enable=false`, favoring consistency) or an out-of-sync replica is promoted anyway (`=true`, favoring availability — risking data loss). The controller commits the new leadership/ISR state to the metadata log; clients see transient "replica not available" errors until their metadata refreshes. On recovery, the broker re-registers, catches up any out-of-sync replicas, and rejoins the ISR once fully caught up.

**9.1.4 Using ZooKeeper.** KRaft was experimental from Kafka 2.8.0 and became the default in 3.7.0; most production systems at the time of writing still run on **ZooKeeper** (legacy, deprecated, to be removed). In ZooKeeper mode there are two separate clusters: the **ZooKeeper cluster** (metadata + broker liveness, using the ZAB protocol — also majority-based, but unlike KRaft, ZAB commits only *after* replication rather than replicating uncommitted entries first) and the **Kafka cluster** (brokers only, no controller role). One broker is elected the **active controller**, which talks to the ZooKeeper leader to load metadata into its own memory and coordinate the cluster; other brokers rely on the active controller to receive updates and to forward their own change requests. ZooKeeper also follows the 2N+1 majority rule. Reasons for retiring ZooKeeper: simplified operations (one fewer external system to run), faster metadata restoration via snapshots, and more efficient metadata propagation (push from the leader controller instead of brokers pulling from ZooKeeper).

### 9.2 Choosing a deployment solution

**9.2.1 On-premises vs. cloud.**
- *Operational complexity*: on-prem means owning cluster setup, broker config, auth (SASL/SSL), observability (Prometheus/Grafana), and cross-DC replication — all on your team. Managed cloud Kafka shifts this to the provider, at the cost of configuration flexibility, no control over version upgrades, and (usually) higher cost at scale. Small companies tend to benefit most from managed services; large enterprises with dedicated Kafka engineers can fine-tune on-prem more cost-effectively.
- *Vendor lock-in*: Confluent Cloud offers RBAC, enforced schema constraints, and multicluster mirroring beyond open-source Kafka; Amazon MSK integrates tightly with IAM/Kinesis/CloudWatch; Aiven offers multicloud replication with its own customizations — and large stored/replicated data volumes mean egress fees alone can make switching providers impractical. Lock-in is an acceptable trade if you value integration and reduced ops burden over near-term portability — but choose it *intentionally*: document exit costs, avoid proprietary features on critical paths, keep standard serializers/APIs as a minimal escape hatch.
- *Multi-region deployments*: the 2N+1/three-data-center quorum rule (9.1.1) makes true multi-DC resilience infrastructure-heavy — a real obstacle for smaller companies, though Kafka still runs (with added downtime risk) without three DCs. Cloud providers make cross-region broker distribution much easier, at the cost of replication latency, networking cost, and consistency considerations.
- *Scalability*: autoscaling works for stateless microservices but Kafka is stateful — each broker owns specific partitions, and adding a broker does **not** automatically rebalance data onto it; partition movement costs CPU/disk I/O on the source broker, network bandwidth, and time. Scaling *down* is harder still: partitions must be migrated off a broker before removal, and most cloud providers don't support automated downscaling (tools like Cruise Control help but it remains operationally heavy). Storage often can't scale independently of compute either (though tiered storage to S3/GCS can offload cold data). Net effect: both on-prem and cloud Kafka clusters are typically **over-provisioned** by design, because capacity planning beats reactive scaling given these constraints.
- *Security and compliance*: data sovereignty laws (finance, healthcare, government) can make cloud deployment a compliance risk if metadata/logs/data land in regions outside your control — pushing regulated industries toward on-prem, private cloud, dedicated region-specific deployments, or hybrid models, trading elasticity for control.

**9.2.2 Hybrid approach.** The most common real-world pattern: core operational systems stay on-prem, analytics/ML/BI run in the cloud. Three architectural variants:
1. **Dual clusters + replication tool** (Figure 9.7) — separate on-prem and cloud Kafka clusters, synced by a replication tool (Apache MirrorMaker, Confluent Replicator), often Kafka-Connect-based, supporting renaming, fan-in/fan-out, and exactly-once delivery. Lets you send only necessary (possibly anonymized/transformed) data to the cloud. Replicators are typically deployed near the *target* cluster so the replicator's own writes are local (fast, low-retry commits), while fetches from the source cross the WAN (adding lag). Most robust model, but doubles infrastructure/storage/networking cost and operational complexity.
2. **On-prem cluster + Kafka Connect bridge, no cloud cluster** (Figure 9.8) — Kafka Connect selectively pushes (possibly transformed/anonymized) data to cloud analytics, with no separate cloud Kafka cluster to maintain. Cheaper and simpler, but all cloud-side access to on-prem data routes through Connect, which can bottleneck under growing real-time/high-throughput cloud workloads (e.g., a cloud fraud-detection service pulling from an on-prem order-processing Kafka cluster).
3. **All Kafka infrastructure in the cloud, Kafka Connect runs on-prem** (Figure 9.9) — on-prem Kafka Connect and on-prem clients both push directly to a cloud Kafka cluster; no on-prem Kafka cluster at all. Simplest infrastructure-wise, but makes on-prem systems fully dependent on a stable, high-bandwidth link to the cloud — network disruption directly impacts operations, and egress/cross-region data-transfer costs can be significant at volume.

**9.2.3 Choosing the right deployment for the Customer 360 ODS.** Full cloud adoption is tempting but, weighing the trade-offs above, the team leans toward a **hybrid model** with core data-generating systems kept on-prem — this preserves deep operational understanding and full access to internals while still integrating with managed cloud analytics services, with further hybrid evolution expected as the system matures.

### 9.3 Creating a security solution

**9.3.1 Kafka security overview.** Kafka security rests on three pillars: **authentication** (verifying identity), **authorization** (verifying permission), **encryption** (making data unreadable without the right key). The relevant communication paths are broker↔controller (metadata exchange), broker↔broker (replication), and client↔broker (produce/consume) — where "client" includes not just producer/consumer microservices but Kafka Connect, Schema Registry, and anything else touching the ecosystem. Kafka introduces **no proprietary security mechanism** — everything is industry-standard (TLS, SASL, ACLs) and fully configuration-driven, requiring no client code changes. By default, Kafka ships with **no security enabled at all**.

**9.3.2 Encrypting using TLS.** TLS encrypts data in transit. Setup: generate a private key and keystore; create a certificate signing request (CSR) and submit it to a CA; once the CA issues a certificate, import it into the keystore (Figure 9.11). The **keystore** holds a party's own private/public key and certificate (proves its identity); the **truststore** holds certificates of parties it trusts (CA and intermediate CA certs). `ssl.client.auth` on the server controls whether client certs are required (mutual TLS / mTLS) — if so, clients need their own keystore too. Kafka's config properties still use the historical `ssl.*` naming even though the feature is TLS. Server config needs `ssl.keystore.location/password`, `ssl.truststore.location/password`, `ssl.key.password`, and optionally `ssl.client.auth=required`; client config mirrors this with its own truststore (trusting the server) and, if mTLS is required, its own keystore. Other components (Connect, Schema Registry) follow the same pattern: present your own cert, trust the CA that signed your peers' certs, optionally require mutual auth. For secrets management, avoid hardcoding passwords — use environment variable substitution (`${env:VAR}`), external restricted-access files (`${file:/path:key}`), or a vault (HashiCorp Vault, AWS Secrets Manager, Azure Key Vault).

**9.3.3 Authentication.** A **principal** is the authenticated identity of a client or broker. With mTLS, the principal is derived from the certificate — by default the full distinguished name (DN), though mapping rules can extract just the common name (CN). Kafka also supports **SASL** (Simple Authentication and Security Layer), which decouples authentication from the application protocol and can run over plain TCP or TLS. SASL mechanisms: **PLAIN** (username/password, needs TLS to be safe), **SCRAM** (SHA-256/512, hashed passwords), **GSSAPI** (Kerberos, enterprise-grade), **OAUTHBEARER** (OAuth 2.0 tokens), and cloud-provider-proprietary mechanisms. SASL flow: client initiates with its configured mechanism → broker verifies against a backend (LDAP, Kerberos, password file, etc.) → on success, the client proceeds. The four **security protocols** combine encryption and authentication:

| Security protocol | Encryption | Authentication | Description |
|---|---|---|---|
| `PLAINTEXT` | No | No | Unencrypted, no authentication |
| `SASL_PLAINTEXT` | No | Yes (SASL) | SASL-authenticated, not encrypted |
| `SSL` | Yes (TLS) | Yes (via TLS) | TLS encryption with TLS-based (certificate) authentication |
| `SASL_SSL` | Yes (TLS) | Yes (SASL) | SASL authentication over a TLS-encrypted channel |

Configuration is layered: brokers set `listeners`/`listener.security.protocol.map` (one listener per protocol, e.g. external clients on `SASL_SSL`, inter-broker on `PLAINTEXT`), `sasl.enabled.mechanisms`, and a `sasl.jaas.config.file`; clients mirror with `security.protocol`, `sasl.mechanism`, and their own JAAS config file; controllers get their own `controller.listener.names`, `listener.security.protocol.map`, and `sasl.mechanism.controller.protocol`. SAML is common in enterprise SSO but Kafka doesn't support it natively — the practical path is an OAuth 2.0 identity provider (Okta, Keycloak, Azure AD) that converts SAML login into an OAuth JWT Kafka accepts via `SASL/OAUTHBEARER`; alternatives include a reverse proxy (Apache Knox, Envoy) handling SAML and forwarding via OAuth/mTLS, or a custom SASL mechanism for a bespoke SAML plugin. The chapter stresses building security in from the start of development rather than bolting it on just before the testing environment — it's cheaper to catch problems early.

**9.3.4 Authorization.** Kafka authorization is **ACL**-based: `Principal P is [Allowed/Denied] Operation O From Host H On Resource R`, where resource types include topic, group (consumer group), cluster, transaction IDs, delegation tokens, or another user; pattern type is exact-name or prefix (e.g., grant on everything prefixed `ANALYTICS-`); permission type is allow or deny, with **deny taking precedence**. The common case is topic-level restriction — who can produce, who can consume — but consumers additionally need to commit offsets (write to `__consumer_offsets`), operate within their consumer group, and describe metadata; the `kafka-acls` CLI's `--producer`/`--consumer` convenience flags handle the common grants in one step but *don't* cover everything — e.g., the `--producer` flag doesn't grant `IdempotentWrite` or transactional-ID permissions needed for exactly-once semantics, and advanced consumer operations (offset deletion, altering groups) need manual ACLs too. Kafka's authorizer is pluggable (rarely customized in practice); cloud providers often layer a friendlier **RBAC** on top.

**9.3.5 Protecting data at rest.** Kafka's native encryption only covers data *in motion* — a broker decrypts an incoming TLS-encrypted message and stores it in **plaintext on disk**, re-encrypting only when serving it back out. There is no built-in at-rest protection. Options: OS/filesystem-level disk encryption (Linux LUKS) or a cloud provider's managed storage encryption; or application-level **end-to-end encryption (E2EE)** where producers encrypt before sending and consumers decrypt after receiving (Figure 9.12) — since brokers never look at message contents, nothing technically stops you storing ciphertext in Kafka. `KIP-317` proposes native E2EE support but remains undecided, so custom implementation is currently required. Practical guidance: don't encrypt the partition key (it must stay stable for correct partition routing even as encryption keys rotate); put encryption parameters in message headers rather than the payload. Any E2EE approach needs a **key management service (KMS)** — AWS KMS, Google Cloud KMS, Azure Key Vault, HashiCorp Vault — and requires every participant to support the same encryption policy, which can be a blocker with inflexible third-party software. An alternative that keeps clients unchanged: a **proxy** sitting between clients and brokers that handles encryption/decryption and KMS integration on their behalf (Figure 9.13), trading an extra network hop and operational component for zero client-side changes.

**9.3.6 Enabling security in the Customer 360 ODS.** Given infrastructure constraints, the team's plan: `SASL_PLAINTEXT` between brokers and controllers and among controllers themselves, relying on network-level restriction (no encryption overhead, but access still controlled); `SASL_PLAINTEXT` for inter-broker replication too, on the reasoning that network segmentation already limits exposure; and **mTLS** for all client↔broker traffic, since that boundary is the most exposed and cross-network, justifying the extra certificate-management overhead for strong authentication *and* encryption. In short: strong crypto where traffic crosses a trust boundary, cheaper SASL-over-plaintext inside a tightly segmented, monitored internal network. The team then issues keys/certificates, configures ACLs for Kafka Connect and Schema Registry, and documents every communication path and port for the network/infra team:

| Client | Server | Port | Security protocol | Access type |
|---|---|---|---|---|
| Producer | Broker | 9093 | mTLS | Write to topics |
| Consumer | Broker | 9093 | mTLS | Read from topics |
| Broker | Broker | 9092 | SASL_PLAINTEXT | Replication |
| Controller | Controller | 9094 | SASL_PLAINTEXT | Exchange metadata for cluster management |
| Broker | Controller | 9094 | SASL_PLAINTEXT | Send metadata updates and leadership election |
| Kafka Connect | Broker | 9093 | mTLS | Read/write connector topics |
| Schema Registry | Broker | 9093 | mTLS | Read/write `_schemas` topic |
| Producer | Schema Registry | 8081 | HTTPS | Retrieve schema for serialization |
| Consumer | Schema Registry | 8081 | HTTPS | Retrieve schema for deserialization |
| Kafka Connect | Schema Registry | 8081 | HTTPS | Retrieve schema for serialization/deserialization |

### 9.4 Online resources
The chapter closes with seven links: a Medium walkthrough of configuring a KRaft cluster for local testing; Confluent's "The Apache Kafka Control Plane" course; Confluent's KRaft configuration documentation; a Medium article on multi-cloud replication via cluster linking; Confluent's mTLS authentication overview; a Red Hat article on encryption at rest (including the Kroxylicious proxy); and the KIP-317 proposal for native end-to-end encryption.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Broker | Server role: stores/serves messages (data plane) |
| Controller | Server role: manages metadata and failure detection (control plane) |
| `__cluster_metadata` | The KRaft Raft log — not a normal replicated topic, controllers-only |
| KRaft | Kafka's implementation of the Raft consensus protocol for metadata |
| Quorum leader/follower | Active controller (serves updates) vs. voting followers |
| 2N+1 rule | Need 2N+1 controllers to tolerate N failures and keep a majority |
| `process.roles` | `controller` \| `broker` \| `broker,controller`; unset = ZooKeeper mode |
| `node.id` | Unique ID per server across the cluster |
| `controller.quorum.voters` | Static quorum list, `{node_id}@{host}:{port}`, comma-separated |
| `controller.quorum.bootstrap.servers` | Dynamic quorum discovery, like client `bootstrap.servers` |
| `controller.quorum.fetch.timeout.ms` | How long before a follower assumes the leader is dead |
| `unclean.leader.election.enable` | `false` = consistency (partition goes offline); `true` = availability (data-loss risk) |
| ZooKeeper / ZAB | Legacy external metadata store; ZAB = its majority-based replication protocol |
| Vendor lock-in | Risk of proprietary cloud-Kafka features blocking migration; manage via documented exit costs |
| Hybrid deployment | Core on-prem, analytics/ML in cloud; 3 variants (dual-cluster+replication, Connect-bridge, all-cloud) |
| `security.protocol` | `PLAINTEXT` \| `SASL_PLAINTEXT` \| `SSL` \| `SASL_SSL` |
| Keystore / truststore | Own identity (key+cert) vs. trusted peers' certs (CA chain) |
| `ssl.client.auth` | Server-side switch requiring client certs (mTLS) |
| SASL mechanisms | `PLAIN`, `SCRAM`, `GSSAPI` (Kerberos), `OAUTHBEARER` |
| Principal | Authenticated identity (from cert DN/CN, or SASL credentials) |
| ACL | `Principal is Allowed/Denied Operation From Host On Resource`; deny wins |
| `kafka-acls` | CLI for ACLs; `--producer`/`--consumer` shortcuts miss some advanced grants |
| E2EE | Producer encrypts, consumer decrypts; Kafka brokers store ciphertext unknowingly |
| KIP-317 | Proposed (undecided) native end-to-end encryption for Kafka |
| KMS | AWS KMS / Google Cloud KMS / Azure Key Vault / HashiCorp Vault — key lifecycle for E2EE |

## Explain it simply (the Feynman test)
**KRaft quorum** is like a committee of judges who must physically be in at least three different courthouses. One judge is the "head judge" (leader) who writes the official court record first, but a ruling only counts as final once a *majority* of judges in other courthouses have countersigned it in their own copy of the record. If the head judge's courthouse burns down, the remaining judges hold an election among themselves, and whoever has read the most complete copy of the record wins and takes over as head judge. If an entire *region* loses power and more than half the judges disappear, no new ruling can be finalized until enough judges come back online — which is exactly why you spread the judges across three separate regions instead of two: losing any single region should never take out the majority.

**Authentication vs. authorization vs. encryption**, as a building analogy: authentication is the ID badge scanner at the front door (proving *who* you are); authorization is the key card that only opens the floors and rooms you're allowed into (controlling *what* you can do once you're in); encryption is the locked briefcase you carry documents in as you walk through the halls — even if someone peeks inside your bag mid-transit, they can't read what's in it without the right key. Kafka layers all three independently: you can have a badge scanner with no key-card restrictions (authenticated but not authorized), or a locked briefcase carried by someone nobody checked an ID for (encrypted but anonymous) — which is why the book insists you need all three together to actually be secure.

## First-principles breakdown
Why does Kafka need a dedicated metadata *quorum* at all, instead of just letting any broker write metadata changes directly, the way a database might handle its own internal bookkeeping "silently, behind the scenes" (as Max puts it in the Field Notes dialogue)? The ground truth being protected is **agreement under partial failure**: cluster metadata — which broker leads which partition, which topics exist, which ACLs apply — must have exactly one answer at any moment, even while individual controllers are crashing, restarting, or momentarily unreachable. A naive approach (e.g., "whichever controller is reachable just answers") would let two controllers disagree about who the current partition leader is during a network partition, and that disagreement is exactly the kind of corruption that silently loses or duplicates data downstream. Raft's answer is to make "truth" synonymous with "what a majority of voters have durably recorded" — a single node, even the leader, can never unilaterally decide something is true; it needs 2N+1 witnesses so that even after losing N of them, a majority still exists to attest to the last agreed-upon state. This is also why metadata storage is split into a cheap, fast in-memory cache plus a durable, replicated log plus periodic snapshots (9.1.1) — the three-tier split is itself an instance of the general distributed-systems pattern "durability comes from an append-only, quorum-replicated log; speed comes from a cache layered in front of it," the same pattern Kafka Streams uses for its own state stores (see Chapter 8).

Where does this reasoning hit its boundary? Two places the chapter is explicit about. First, **quorum size is a hard trade-off, not a free parameter**: every additional controller you add to tolerate one more simultaneous failure also adds one more voter that must acknowledge every single metadata write before it commits, so there's a ceiling past which adding controllers purely for fault tolerance starts hurting write latency rather than helping availability — this is why real deployments settle on 3 or 5 controllers, not 11. Second, **the quorum model only protects against node failure, not geography you didn't plan for**: surviving a full data-center outage specifically requires *three* data centers, not just three controllers — two controllers in two data centers is architecturally identical to "two votes, no majority possible" the instant one DC goes dark, regardless of how healthy the individual controller processes are. The quorum math is correct and complete for the failure modes it's designed around; it says nothing about whether your physical topology actually gives those nodes independent failure domains, which is a decision the architect still has to make deliberately (9.1.1, Figure 9.3).

## Visual representation

![KRaft controller quorum structure](Images/Ch9-Figure-9.1-kraft-controller-quorum.png)
*Figure 9.1 (book's original). Controllers operate as a quorum (control plane) managing metadata; brokers (data plane) replicate messages and serve producers/consumers. Arrows A–G map every communication path in the cluster.*

![Metadata update flow through the leader controller](Images/Ch9-Figure-9.2-metadata-update-flow.png)
*Figure 9.2 (book's original). A client's CreateTopics request flows broker → leader controller → append to log → followers fetch → majority acknowledges → commit → notify.*

![Quorum survival across two vs. three data centers](Images/Ch9-Figure-9.3-quorum-data-center-outage.png)
*Figure 9.3 (book's original). With two data centers, losing one loses the majority (quorum lost); with three, losing one entire DC still leaves a majority among the remaining two (N=1 tolerance).*

![Metadata log, snapshot, and in-memory cache](Images/Ch9-Figure-9.4-metadata-storage-locations.png)
*Figure 9.4 (book's original). The three places metadata lives on a controller: the appended log, the periodic snapshot, and the fast in-memory cache.*

![Broker-controller communication types](Images/Ch9-Figure-9.5-broker-controller-communication.png)
*Figure 9.5 (book's original). Clients send metadata/update requests to brokers; brokers forward to and fetch from the leader controller, also sending heartbeats.*

![ZooKeeper-based legacy architecture](Images/Ch9-Figure-9.6-zookeeper-communication.png)
*Figure 9.6 (book's original). ZooKeeper quorum (leader/followers) communicates with a broker-elected active controller, which relays metadata requests/updates to/from other brokers.*

![Hybrid deployment: dual clusters with a replication tool](Images/Ch9-Figure-9.7-replication-hybrid.png)
*Figure 9.7 (book's original). A replication tool pulls from a local on-prem Kafka cluster and pushes to a cloud Kafka cluster feeding analytical services.*

![Hybrid deployment: Kafka Connect bridge, no cloud cluster](Images/Ch9-Figure-9.8-kafka-connect-bridge.png)
*Figure 9.8 (book's original). On-prem Kafka cluster + Kafka Connect selectively sink data to cloud analytical services; no separate cloud Kafka cluster.*

![Hybrid deployment: all Kafka infrastructure in the cloud](Images/Ch9-Figure-9.9-cloud-kafka-connect-or-direct.png)
*Figure 9.9 (book's original). On-prem Kafka clients and an on-prem Kafka Connect instance both push to a cloud-resident Kafka cluster; no on-prem Kafka cluster at all.*

![Kafka's supported security features](Images/Ch9-Figure-9.10-security-overview.png)
*Figure 9.10 (book's original). Authorization (ACL), authentication (SASL mechanisms + mTLS), and encryption (TLS/PLAINTEXT) as Kafka's three security pillars.*

![TLS certificate generation flow](Images/Ch9-Figure-9.11-tls-certificate-generation.png)
*Figure 9.11 (book's original). A party generates a key pair + CSR, sends it to a CA, receives a signed certificate, and stores it in its keystore.*

![End-to-end encryption with a KMS](Images/Ch9-Figure-9.12-e2e-encryption-kms.png)
*Figure 9.12 (book's original). Producer encrypts using keys issued by a KMS; the broker stores ciphertext unknowingly; the consumer decrypts after fetching.*

![Proxy-based encryption/decryption](Images/Ch9-Figure-9.13-proxy-encryption.png)
*Figure 9.13 (book's original). A proxy between clients and the broker performs all encryption/decryption and KMS integration, leaving client code unchanged.*

```mermaid
flowchart TB
    subgraph CP["Control plane (KRaft quorum)"]
        L["«leader» Controller"]
        F1["«follower» Controller"]
        F2["«follower» Controller"]
        F1 <-->|B: replicate log| L
        L <-->|B: replicate log| F2
        F1 -.->|E: election if leader unresponsive| F2
    end
    subgraph DP["Data plane"]
        B1[Broker]
        B2[Broker]
        B3[Broker]
        B1 <-->|F: replication| B2
        B2 <-->|F: replication| B3
    end
    B1 -->|C: heartbeat| L
    B2 -->|C: heartbeat| L
    B3 -->|C: heartbeat| L
    L -->|D: metadata push| B1
    L -->|D: metadata push| B2
    L -->|D: metadata push| B3
    Admin[Admin clients] -->|A| B1
    PC[Producers/Consumers] -->|G| B2
```

```mermaid
flowchart LR
    subgraph Auth["Kafka security feature"]
        direction TB
        AuthZ["Authorization — ACL"]
        AuthN["Authentication — SASL (PLAIN/SCRAM/GSSAPI/OAUTHBEARER) or mTLS"]
        Enc["Encryption — TLS or PLAINTEXT"]
        AuthZ -->|requires| AuthN
        AuthN -->|runs over| Enc
    end
```

## Worked example — built directly in your vault
Listings 9.1, 9.2, 9.5, 9.6, and 9.7 give concrete `server.properties`/client-config fragments for a secured static-quorum KRaft cluster. These are combined and reproduced as a single, annotated, runnable-shape configuration file at:
`Claude Notes/Sources/Kafka for Architects/Examples/Ch9-kraft-config-example.properties`

It covers: a controller's static-quorum + SASL_SSL config, a broker's mixed-listener config (external clients on SASL_SSL, inter-broker on PLAINTEXT), and the corresponding client-side SASL_SSL settings — matching the exact topology the Customer 360 ODS team lands on in 9.3.6.

## Real-world implementation guide

**Deciding on-prem vs. cloud vs. hybrid:**
- [ ] List your compliance/data-sovereignty constraints first — if any apply, they may rule out full cloud before cost or ops-burden comparisons even matter.
- [ ] Honestly assess whether your team has (or wants to build) dedicated Kafka operational expertise — if not, lean managed/cloud despite the cost premium.
- [ ] If you expect to need multi-datacenter resilience, confirm you can actually get three independent failure domains (not just three controllers in two buildings) before promising that level of availability.
- [ ] If choosing a managed provider, write down today's exit cost (egress fees, proprietary features in use, data volume) — don't let lock-in happen passively.
- [ ] If hybrid, pick the variant deliberately: dual-cluster+replication for full data control at higher cost; Connect-bridge for low cost but bounded cloud-side throughput; all-cloud for simplicity but hard dependency on network stability.

**Sizing a KRaft quorum:**
- [ ] Decide how many simultaneous controller failures (N) you must tolerate, then provision 2N+1 controllers — 3 (N=1) or 5 (N=2) in practice; more adds write-latency cost without proportional benefit.
- [ ] If data-center-level outages are in scope, spread controllers across at least three independent data centers/availability zones, not just three servers.
- [ ] Set `controller.quorum.fetch.timeout.ms` deliberately — too short risks spurious elections under transient network blips; too long delays failover.
- [ ] Decide your `unclean.leader.election.enable` stance per environment up front (consistency vs. availability) rather than discovering the default during an incident.

**Setting up TLS/authn/authz for a real cluster:**
- [ ] Stand up (or use) a CA, then generate keystores/truststores per component (brokers, controllers, Connect, Schema Registry) following the CSR flow in Figure 9.11.
- [ ] Decide mTLS vs. SASL per traffic boundary — exposed/cross-network traffic (client↔broker) usually justifies mTLS's certificate-management overhead; tightly segmented internal traffic (broker↔broker, broker↔controller) can often use SASL_PLAINTEXT if network isolation is enforced and monitored.
- [ ] Never hardcode keystore/truststore passwords in `server.properties` — use env-var substitution, a restricted secrets file, or a vault integration.
- [ ] Build ACLs by resource type and pattern (prefix where sensible), remembering consumers need more than `Read` (offset commits, group operations, `Describe`) and transactional producers need more than `Write`/`Create` (`IdempotentWrite`, transactional-ID permissions) — the `kafka-acls` convenience flags don't cover everything.
- [ ] If regulatory requirements demand at-rest protection, choose disk/filesystem encryption (simpler, transparent) or end-to-end encryption (stronger, but requires a KMS and full participant buy-in) — or a proxy if you can't touch client code at all.

## What the source doesn't tell you — community perspective
The book presents KRaft as the clear successor to ZooKeeper, but doesn't cover the migration mechanics for teams running existing ZooKeeper clusters. Current community/vendor guidance (Confluent, AutoMQ, and independent writeups, late 2026) is consistent on the shape of a real migration: it's a staged, reversible-until-a-point process — provision a dedicated KRaft controller quorum carrying the existing cluster ID, put brokers into a "migration mode" that dual-writes metadata to both ZooKeeper and KRaft, verify health (`kafka-metadata-quorum.sh describe --status`, checking for zero under-replicated/offline partitions), and only then "finalize," after which rollback to ZooKeeper is no longer possible. Specific pitfalls repeatedly flagged: malformed ACLs created by old scripts or manual ZooKeeper edits can migrate into KRaft and crash controllers on startup; brokers running multiple log directories with one broken directory cannot migrate until it's repaired; and — easy to miss — plenty of *invisible* dependencies (deployment scripts still calling `--zookeeper`, older monitoring/Cruise Control builds expecting direct ZooKeeper access) can keep working during the migration itself and only break afterward, because normal produce/consume traffic uses `--bootstrap-server` regardless. As of Kafka 4.0 (March 2025), ZooKeeper support has been removed entirely, making this migration mandatory — not optional — for any cluster upgrading past the Kafka 3.9 "bridge" release. Sources: Confluent's official migration docs (docs.confluent.io/platform/7.9/installation/migrate-zk-kraft.html) and AutoMQ's "Moving from ZooKeeper to KRaft: Operational Checklist" (automq.com/blog/moving-zookeeper-to-kraft-operational-checklist).

## Deeper commentary — how this applies to your setup specifically
Open question for you: if you're planning (or already running) a Kafka cluster for your own projects, are you still on ZooKeeper, or already on KRaft — and if on ZooKeeper, is a migration already on your roadmap, or are you deferring it until forced by a Kafka 4.x upgrade? Separately, for the security model: does your current or planned setup have a genuinely "tightly segmented and monitored" internal network (the assumption the Customer 360 team leans on to justify `SASL_PLAINTEXT` internally), or would you be safer defaulting to TLS everywhere even at the latency/cert-management cost, given your actual network boundaries?

## In your own words (fill this in yourself)


## Practical / actionable takeaways
- [ ] Treat controller count as a deliberate 2N+1 decision tied to a stated failure tolerance (N) — not a default you copy from a tutorial.
- [ ] If multi-datacenter resilience matters, verify you have three genuinely independent failure domains, not just three servers — two data centers can't survive losing one no matter how many controllers you run.
- [ ] Document cloud vendor lock-in exit costs the moment you adopt a proprietary feature, not after you decide to migrate away.
- [ ] Plan Kafka capacity (both on-prem and cloud) proactively — Kafka's statefulness makes reactive autoscaling unreliable for both scale-up and scale-down.
- [ ] Decide your TLS-vs-SASL-plaintext boundary per traffic path deliberately (exposed vs. internal), matching the Customer 360 ODS's own reasoning, rather than applying one blanket policy everywhere.
- [ ] Audit your ACLs beyond what `kafka-acls --producer/--consumer` grants automatically — transactional and idempotent clients need extra permissions that are easy to miss.
- [ ] If data-at-rest protection is required, pick disk encryption or E2EE deliberately based on whether every participant can support a shared encryption policy — don't assume Kafka protects stored data by default, because it doesn't.
- [ ] If you're still on ZooKeeper, start migration planning now — Kafka 4.x has already removed ZooKeeper support entirely, so this isn't an optional upgrade path anymore.

## Questions / things to decide for your own vault
- What failure tolerance (N) does your own Kafka setup actually need, and does your current/planned controller count reflect that deliberately?
- Is your deployment model (on-prem/cloud/hybrid) chosen for a documented reason, or inherited from whatever was easiest to stand up first?
- Have you audited which of your traffic paths are "exposed" vs. "internal" the way the Customer 360 team did, or is your TLS/SASL policy uniform by default?

## Practice
- Exercises: [[Chapter 9 - Exercises]] · Answers: [[Chapter 9 - Exercises - Answers]]
- Quiz: [[Chapter 9 - Quiz]] · Answers: [[Chapter 9 - Quiz - Answers]]
- First-principles assignments: [[Chapter 9 - First-Principles Assignments]] · Answers: [[Chapter 9 - First-Principles Assignments - Answers]]
- Flashcards: see [[Kafka for Architects - Flashcards]]

## Video
(Omitted — no specific video verified for this chapter's content.)

## Sources (external, beyond the original material)
- Confluent, "Migrate from ZooKeeper to KRaft on Confluent Platform" — https://docs.confluent.io/platform/7.9/installation/migrate-zk-kraft.html (used for migration-phase and ACL-pitfall details)
- AutoMQ, "Moving from ZooKeeper to KRaft: Operational Checklist" — https://www.automq.com/blog/moving-zookeeper-to-kraft-operational-checklist (used for what KRaft does/doesn't automatically solve)

## Footnotes
(None beyond the two community-perspective citations listed under Sources above.)

## Claude's pick — what I'd flag as most important
- The **2N+1 quorum rule and its data-center corollary** (9.1.1, Figure 9.3) is the single idea that should shape every other decision in this chapter — controller count, data-center placement, and even how you read "fault tolerance" claims from a cloud vendor all trace back to this one piece of arithmetic.
- **Kafka's topic-level-only authorization** (9.3.4) is a limitation that's easy to overlook until it's too late — if your compliance model needs finer-than-topic-level access control (per-message, per-field), you need a different pattern (separate topics, field-level encryption) decided at design time, not patched in later.
- The **Customer 360 team's TLS-vs-SASL-plaintext split** (9.3.6) is a genuinely reusable security-architecture pattern: strong auth+encryption at every boundary that's exposed or crosses a trust zone, cheaper mechanisms inside a boundary you actually control and monitor — worth defending explicitly rather than copying blindly.

## Related
- Previous: [[Chapter 8 - Designing streaming applications]]
- Next: [[Chapter 10 - Organizing a Kafka project]]
- MOC: [[Kafka for Architects - MOC]]
