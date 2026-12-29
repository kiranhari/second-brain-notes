---
title: "Chapter 5 — First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 5 — First-Principles Assignments

Linked from: [[Chapter 5 - Kafka in real-world use cases]] · Answers: [[Chapter 5 - First-Principles Assignments - Answers]]

For each assignment: restate the claim plainly, name one assumption it depends on, identify the ground truths that would have to hold, rebuild the argument in your own words without the book's terminology, and find one realistic boundary where it breaks.

### Assignment 1 — "Kafka has no broker-side logic"
The book claims Kafka brokers never inspect, validate, or route by message content — all of that logic must live on the client side.
1. Restate this claim in one sentence, with no reference to "smart/dumb endpoints/pipes."
2. Name one assumption this design depends on (about what producers/consumers are willing or able to do).
3. What would have to be true about CPU, memory, or disk I/O for "the broker does nothing with content" to actually translate into higher throughput, rather than just being a stylistic choice?
4. Rebuild the argument for why this trade-off is "worth it" using only concepts of resource allocation, not Kafka's own vocabulary.
5. Find one realistic scenario where skipping broker-side validation causes real operational pain, and name the mitigation.

### Assignment 2 — "Kafka guarantees order only within a partition"
1. Restate the claim plainly.
2. Name the assumption about producers/consumers that this guarantee silently depends on (hint: think about what "order" even means without a shared global clock).
3. What ground truth about distributed systems and network latency makes "global ordering across producers" fundamentally expensive to achieve, not just an engineering oversight?
4. Rebuild, from those ground truths, why adding more partitions to a topic necessarily weakens any global ordering guarantee, without quoting the book directly.
5. Find the boundary: describe one use case where per-partition ordering is actually *sufficient* (i.e., global ordering was never needed in the first place) and explain why the distinction doesn't matter there.

### Assignment 3 — "Kafka Connect eliminates the need for custom integration code"
1. Restate the claim plainly.
2. Name one assumption about the source/destination systems this depends on (hint: what has to already exist for a connector to work with zero custom code).
3. What ground truth about "every system exposes a stable external interface" would have to hold for this claim to generalize to *any* two systems, not just well-supported ones?
4. Rebuild the argument for why Kafka Connect's "no custom code" promise actually means "no code *if* a maintained connector already exists for both ends."
5. Find the boundary: name a realistic source or destination system (per the chapter's own example of mainframes) where this claim breaks down, and what you'd have to do instead.

### Assignment 4 — "Apache Pulsar's stateless-broker design is more scalable than Kafka's stateful-broker design"
1. Restate the claim plainly, without the words "stateless" or "stateful."
2. Name the assumption buried in "more scalable" (scalable along which specific axis — compute, storage, operational complexity?).
3. What ground truth about distributed systems says that separating two concerns (processing and storage) generally trades independent scalability for an extra network hop and extra coordination? State it generally, not Pulsar-specifically.
4. Rebuild the argument for when Pulsar's separation is genuinely worth that added hop/coordination cost, and when it might not be.
5. Find the boundary: name one realistic situation where Kafka's simpler, single-tier stateful design would actually out-perform or out-operate Pulsar's split design, even though Pulsar is "more scalable" on paper.
