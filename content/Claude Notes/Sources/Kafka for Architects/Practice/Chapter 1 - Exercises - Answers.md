---
title: "Chapter 1 - Exercises - Answers"
tags: [book-notes, kafka, exercises, answers]
---

# Chapter 1 — Exercises — Answers

Full worked answers to [[Chapter 1 - Exercises]].

## 1. Producers/consumers for Customer 360
Likely producers: `PolicyService` (policy created/updated/cancelled), `ClaimsService` (claim filed/status-changed/settled), `CustomerService` (profile/address/contact updated), and front-end/digital-channel services (web/app login, support-ticket opened). Likely consumers: the `Customer360` projection builder itself (subscribes to all of the above to build a consolidated view), `AnalyticalService`/reporting, `BillingService` (needs address/profile changes), and possibly a `NotificationService` (needs claim-status changes to alert customers). Three concrete events: `PolicyRenewed`, `ClaimStatusChanged`, `CustomerAddressUpdated`. This mirrors Figure 1.2/1.5's pattern of one producer, many independent subscribers.

## 2. Eventual consistency for a claim status update
When `ClaimsService` updates a claim's status (e.g., "approved"), it publishes an event. Until `Customer360`'s projection consumes and applies that event, a customer service rep looking at the Customer 360 view could still see "pending" even though the claim was approved seconds or minutes ago — the two views (source-of-truth `ClaimsService` database and the derived `Customer360` projection) are briefly out of sync. The window is bounded by how fast the consumer processes its topic (normally sub-second to a few seconds under healthy load, but can widen under consumer lag, reprocessing, or failure/restart). The key design response is to make sure nothing downstream treats the projection as instantaneously authoritative — e.g., don't block a refund on the Customer 360 view catching up; check the source system if correctness at that instant matters.

## 3. Decision memo: Kafka or not
Recommend Kafka when: (a) one event needs to fan out to multiple independent reactors (section 1.4.1), (b) you need durable, replayable history of changes (event sourcing, 1.7.2), or (c) volume/throughput of async events is high and growing (1.1.2). Recommend sticking with direct request-response or a traditional database when: (a) you need strict, immediate consistency for a single synchronous read/write (e.g., checking current inventory before confirming a sale) — Kafka's eventual consistency works against you here; (b) you need ad hoc queries over the data ("all addresses within 5 miles") — section 1.7.2 explicitly says Kafka can't do this natively; (c) the integration is one producer, one consumer, low volume, with no future fan-out expected — the operational overhead of a cluster (1.6.1) isn't worth it yet.

## 4. Where should Addresses routing logic live?
- **In the producer** (`CustomerService` emits two different topics directly): avoided here because `CustomerService` would need to know about billing/shipping distinctions that are really downstream business concerns — violates separation of concerns and adds upstream complexity exactly as the chapter warns (1.5.3).
- **In each consumer** (`BillingService`/`OrderService` each filter the single `Addresses` topic): technically simplest to implement, but inefficient — both services receive and discard the half of the stream irrelevant to them, and if a third consumer type appears, filtering logic gets duplicated again.
- **In a processing layer** (`RoutingService`, Figure 1.9): this is what the book actually implements, and for good reason — one piece of routing logic stays in one place, each downstream service gets exactly the topic it needs, and new downstream consumers can simply subscribe without re-implementing filtering. The cost is one extra moving part (the RoutingService itself) to build and operate, which is the honest trade-off versus the other two options.

## 5. Ranking managed-cloud Kafka limitations
A sample ranking (yours may differ, and the point of the exercise is justifying your own):
1. **Limited low-level tuning** — ranked highest-impact for most teams, because performance/latency issues you can't tune around directly affect SLAs you're on the hook for.
2. **Version lock-in** — matters a lot if you depend on a specific Kafka feature (e.g., a newer KRaft capability) not yet available on your provider's supported version.
3. **Licensing gaps for components like Schema Registry** — annoying but usually workaroundable (e.g., run your own Schema Registry alongside a managed broker cluster).
4. **Limited tooling choice** — lowest-impact for most teams, since most cluster-management tooling needs can be met by the provider's own console/APIs.
The justification pattern to use: rank by "how often would this actually block something I need to do," not by how it sounds in the abstract.

## 6. First concrete steps for two open questions
- **Event schema**: before writing any code, run a short workshop with each future producer team to draft the first version of 2–3 core event schemas (e.g., `ClaimStatusChanged`) in a shared, human-readable format (even just a markdown table of fields/types), and get explicit sign-off from at least one downstream consumer team that it meets their needs. This directly operationalizes section 1.5.1's point that producers own structure but should make it reusable.
- **Security**: before any data flows, decide and document the encryption-in-transit and authentication mechanism (e.g., TLS + SASL) the cluster will require from day one, since retrofitting security onto a live multi-team Kafka deployment is far more disruptive than requiring it from the first connected client.
