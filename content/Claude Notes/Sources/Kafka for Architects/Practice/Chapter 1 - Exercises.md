---
title: "Chapter 1 - Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 1 — Exercises

Applied, open-ended questions based on [[Chapter 1 - Getting to know Kafka as an architect]]. No answers here — see [[Chapter 1 - Exercises - Answers]].

1. Northwind Insurance's Customer 360 project aims to consolidate policy, claims, and customer-service data into one operational view. Sketch (in words or a diagram) which services would be producers and which would be consumers in an event-driven version of this system, and name at least three specific events you'd expect to flow between them.

2. Rob Routine is worried that moving from the overnight batch warehouse to an event-driven approach will introduce new consistency problems. Pick one concrete scenario (e.g., a claim status update) and describe what "eventual consistency" would look like in practice — what could a user see, and for how long, before the system catches up?

3. You're evaluating whether a new feature needs Kafka at all. Using the distinctions in section 1.7 (message delivery vs. state storage) and 1.7.3 (how Kafka differs), write a short decision memo: under what conditions would you recommend Kafka, and under what conditions would you recommend sticking with direct request-response calls or a traditional database?

4. Compare the three options from section 1.5.3 for where to put message-transformation logic (producer, consumer, or a processing layer). For the Northwind `Addresses` → `ShippingAddresses`/`BillingAddresses` routing example, argue for or against each option using the trade-offs named in the chapter.

5. Section 1.6.2 lists four limitations of managed cloud Kafka (version lock-in, licensing gaps for components like Schema Registry, limited low-level tuning, limited tooling choice). For a project you know (real or hypothetical), rank these four limitations by how much they'd actually matter to you, and justify your ranking.

6. The chapter's Field Notes close with a list of unresolved questions (data sources, event schema, performance/scalability, cluster management, security, integration, costs). Pick any two of these and describe what a first concrete step to answer them would look like, before any code is written.
