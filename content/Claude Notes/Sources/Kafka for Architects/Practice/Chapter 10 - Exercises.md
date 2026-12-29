---
title: "Chapter 10 — Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 10 — Exercises

Source chapter: [[Chapter 10 - Organizing a Kafka project]]
Answers: [[Chapter 10 - Exercises - Answers]]

1. A new team wants to use Kafka for a "customer churn alert" feature but hasn't written anything down yet beyond "we want real-time alerts." Using the chapter's business-discovery techniques and event-catalogue attributes, list the first five concrete things you'd ask them to produce before any topic gets created.

2. Your platform team currently leaves `auto.create.topics.enable` and `auto.register.schemas` set to `true` on the shared production cluster. Explain, using the chapter's own stated failure modes, exactly what governance problems this creates — and what changes once both are set to `false`.

3. Walk through the GitOps reconciliation loop in Figure 10.1 step by step for a scenario where a developer bumps a topic's partition count from 8 to 16 in Git. What does the CI/CD pipeline do at each of the five numbered steps, and what happens if someone had manually changed the partition count directly on the cluster the day before?

4. A consumer team wants an additional field added to the `profiles` topic's schema. Per section 10.2.2's "using Git for team collaboration," whose approval is required, and what is the mechanism? Why does ownership sit where it does?

5. You're deciding between EmbeddedKafkaBroker and Testcontainers for a new Spring Boot service's integration tests. The service needs to verify Schema Registry compatibility checks during schema evolution. Which tool fits, and why does the chapter's own stated limitation of the other option rule it out?

6. Design a minimal performance-test plan (per section 10.3.3) for a topic with a nonfunctional requirement of "P99 end-to-end latency under 1 second at 100 events/sec peak." Name the specific CLI tool(s) you'd start with and the three things you must configure before running them.
