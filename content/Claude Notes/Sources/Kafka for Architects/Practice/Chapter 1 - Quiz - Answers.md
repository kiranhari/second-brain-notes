---
title: "Chapter 1 - Quiz - Answers"
tags: [book-notes, kafka, quiz, answers]
---

# Chapter 1 — Quiz — Answers

Answers to [[Chapter 1 - Quiz]].

## Medium

**M1. B — OrderService.** Correct: the book states "the OrderService would send a request to the CustomerService with the customer identifier." A is wrong because CustomerService is the responder, not the initiator. C is wrong — BillingService isn't part of this example. D is wrong — there's no broker in the request-response example at all; that's the point of contrast with EDA.

**M2. B.** Correct, verbatim from 1.3.1: "consumers need to actively subscribe to specific topics and request messages." A describes a push model, the opposite of Kafka's design. C and D invert the actual relationships described in the chapter.

**M3. B — Northwind Insurance.** The other names are not used anywhere in the chapter; they're distractors.

**M4. C.** Correct — a schema registry stores "formal definitions of what particular message types look like." A and D are broker/controller responsibilities, not Schema Registry's. B (consumer offsets) is a Kafka client-tracking concept not covered in this chapter and unrelated to schemas.

**M5. B.** Correct — Kafka Connect is explicitly "integrating systems through configuration, not code." A is the opposite of Connect's value proposition. C is wrong — the chapter says Connect "can't perform complex logic" (that's what streaming frameworks are for). D describes controllers, not Connect.

**M6. B.** Correct per 1.7.1 — the event "becomes irrelevant to the consumers" once processed, but is still retained per configuration so a failed subscriber can catch up. A is wrong because deletion follows retention settings, not immediate consumption. C and D are unrelated fabrications.

## Hard

**H1. B.** Correct — the chapter lists exactly these two: "storing and replicating metadata" and "detecting broker failures." A, C, and D describe functions never attributed to controllers in this chapter (load balancing/compression are not controller jobs; Connect/Schema Registry are separate systems; producers aren't elected).

**H2. C.** Correct — "If the acknowledgment is not received, the producer retransmits the message," shown in Figure 1.6's "3. Resend message" step. A contradicts the whole point of the ack mechanism. B and D aren't described anywhere in the acknowledgment flow.

**H3. B.** Correct, directly from the text: "clients would need to read, deserialize, and then apply business logic to messages from the broker" — there's no query engine over content. A, C, and D are unsupported fabrications not mentioned in the chapter.

**H4. B.** Correct — "connector plugins (Java libraries specific to external systems), from which connectors (instances with specific configurations) are created." A reverses the definitions. C is wrong because the book explicitly distinguishes them. D is a fabricated restriction not stated in the text.

**H5. D.** Correct — hardware procurement/physical security is listed as a cost of **on-premises** deployment (1.6.2, first paragraph), not a limitation of the **managed cloud** option — managed services exist precisely to eliminate that burden. A, B, and C are all explicitly listed as real managed-service limitations in the bulleted list.

## Very Hard

**VH1. B.** Correct — this is the chapter's own explanation: "there's a delay between when the address is updated and when the new address is received... Could the order be sent to the old address? Can we ensure that events arrive in the correct order?... Could the same message be processed multiple times?" A, C, and D invert or fabricate guarantees the chapter never claims (Kafka's schema registry handles structure, not consistency timing).

**VH2. B.** Correct, directly from the NOTE box in 1.4.3. A is wrong — the book explicitly draws a distinction, it doesn't equate the terms. C and D are fabrications with no textual support.

**VH3. A.** Correct — the causal chain in the text is: brokers treat messages as opaque bytes (for speed/flexibility) → therefore Kafka itself "doesn't enforce structure" → therefore "that structure must be defined and managed elsewhere," i.e., the Schema Registry. B, C, and D mischaracterize or fabricate the reasoning — nothing in the text suggests a legal mandate or a JSON-only limitation.

**VH4. B.** Correct, directly from 1.5.3's bullet list: "that's inefficient because many services must handle irrelevant data." A and C are factually false relative to the chapter (consumers absolutely can filter/deserialize — that's the described-but-rejected option). D is an unsupported claim about the pull-based model.

**VH5. B.** Correct — this is the architectural payoff of the commit-log design repeatedly emphasized across 1.4.3 and 1.7.2–1.7.3: messages remain available for replay within the retention window, rather than disappearing once delivered, which is what a traditional queue-and-delete broker lacks. A, C, and D describe unrelated mechanics (acks, compression, transport protocol) not tied to the commit-log distinction the book is making.
