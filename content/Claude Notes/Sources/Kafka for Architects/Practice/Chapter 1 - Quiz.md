---
title: "Chapter 1 - Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 1 — Quiz

Based on [[Chapter 1 - Getting to know Kafka as an architect]]. No answers here — see [[Chapter 1 - Quiz - Answers]].

## Medium

**M1.** In the request-response example from section 1.1, which service initiates the call for a customer's shipping address?
A. CustomerService
B. OrderService
C. BillingService
D. The Kafka broker

**M2.** What is the pull-based model in Kafka, as described in section 1.3.1?
A. Brokers push messages to consumers as soon as they arrive
B. Consumers actively subscribe to topics and request messages
C. Producers pull acknowledgments from brokers
D. Controllers pull metadata from consumers

**M3.** Which company/case study does the book use as its running example?
A. Acme Logistics
B. Northwind Insurance
C. Maple Street Bank
D. Confluent Corp

**M4.** What does a schema registry primarily manage?
A. Broker heartbeats
B. Consumer offsets
C. Formal definitions of message structure
D. Partition replication factors

**M5.** What is the main role of Kafka Connect, per section 1.5.2?
A. Writing custom producer/consumer code for every integration
B. Moving data between Kafka and external systems via configuration, not code
C. Transforming messages using complex stateful logic
D. Managing cluster metadata

**M6.** According to section 1.7.1, what happens to an event once all subscribers have consumed and processed it?
A. It is immediately deleted regardless of retention settings
B. It becomes irrelevant to consumers (though it may still be retained for its configured period)
C. It is converted into a schema
D. It is replicated to every broker a second time

## Hard

**H1.** What are the two primary responsibilities of KRaft controllers, per section 1.3.2?
A. Load balancing consumers and compressing messages
B. Storing/replicating metadata and detecting broker failures
C. Running Kafka Connect and Schema Registry
D. Electing producers and revoking consumer subscriptions

**H2.** In the acknowledgment flow described in section 1.4.2 (Figure 1.6), what does the producer do if no acknowledgment is received?
A. It assumes success and moves on
B. It queries the controller for broker status
C. It retransmits the message
D. It switches to a different partition

**H3.** Why does the book say Kafka is a poor fit for queries like "select all customer addresses near a location" (section 1.7.2)?
A. Kafka doesn't support the JDBC protocol
B. Clients would need to read, deserialize, and apply business logic themselves — Kafka has no query engine over message content
C. Kafka messages are encrypted by default
D. Kafka brokers can only store numeric data

**H4.** What distinguishes a connector plugin from a connector in Kafka Connect terminology (section 1.5.2)?
A. A plugin is a configured instance; a connector is the underlying Java library
B. A plugin is a Java library specific to an external system; a connector is a configured instance created from a plugin
C. They are the same thing, used interchangeably
D. A plugin only works with sink systems; a connector only works with source systems

**H5.** According to section 1.6.2, which of the following is NOT listed as a limitation of using Kafka as a managed cloud service?
A. You are stuck with the provider's supported Kafka version
B. Some ecosystem components under commercial license may not be available
C. You cannot fine-tune low-level broker configuration
D. You must manage your own hardware procurement and physical security

## Very Hard

**VH1.** The chapter states that in EDA, "consistency concerns... shift toward managing eventual consistency, idempotency, and out-of-order events" rather than being eliminated. Which statement best captures why EDA does NOT eliminate consistency concerns?
A. EDA removes the need for any consistency handling because events are always delivered instantly
B. Decoupling introduces a delay between an event occurring and a subscriber processing it, so different parts of the system can temporarily disagree, and delivery can be duplicated or reordered
C. EDA is only usable with a single consumer, so consistency is trivially guaranteed
D. Kafka's schema registry automatically resolves all consistency issues

**VH2.** Section 1.4.3 draws an analogy between Kafka's commit log and a database commit. What is the key difference the book draws out in its NOTE?
A. There is no difference — both terms mean exactly the same thing
B. A database commit finalizes a transaction and makes it visible; in Kafka, "commit" means the cluster confirms safe storage, or a consumer has processed messages and moved past them
C. Database commits are reversible; Kafka commits are not
D. Kafka commits only apply to controllers, never to brokers

**VH3.** Why, architecturally, does the book argue that Kafka's "opaque array of bytes" treatment of messages (section 1.5.1) is what necessitates a separate Schema Registry rather than Kafka enforcing structure itself?
A. Because brokers deliberately avoid deserializing/interpreting message content to stay fast and flexible, structure enforcement must happen in a companion service that producers/consumers opt into
B. Because Kafka brokers are incapable of reading any binary data
C. Because Schema Registry is a legally mandated separate product
D. Because Kafka only supports JSON natively and needs a registry for anything else

**VH4.** Given the three options for where to put transformation logic (producer, consumer, processing layer — section 1.5.3), which factor does the book use to argue AGAINST putting the logic "in each consumer"?
A. Consumers cannot technically filter messages
B. It's inefficient because many services would have to receive and handle irrelevant data just to discard it
C. Consumers are not allowed to deserialize messages
D. It would violate Kafka's pull-based model

**VH5.** The book claims Kafka was "conceived as a distributed commit log" (section 1.7.3) as a key differentiator from "most other brokers." What underlying architectural property does this enable that a typical queue-and-delete broker would lack?
A. The ability to send acknowledgments
B. The ability to replay/reprocess historical messages because they remain available (within retention) rather than being removed once consumed
C. The ability to compress messages before transmission
D. The ability to use TCP instead of UDP
