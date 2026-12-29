---
title: "Chapter 12 — Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 12 — Exercises

Source chapter: [[Chapter 12 - What's next for Kafka]]
Answers: [[Chapter 12 - Exercises - Answers]]

1. A frontend team wants their React app, compiled partly to WebAssembly for performance, to subscribe to a Kafka topic directly from the browser. Explain the specific technical obstacle that makes this impossible with a plain Kafka client, and name two approaches the chapter mentions that work around it.

2. Your team is deciding between a dedicated, provisioned Kafka cluster and a serverless Kafka offering for a workload that is mostly idle but spikes heavily during a two-hour nightly batch window. Using the cost/usage model described in 12.2.2, argue for which one fits better and why.

3. A platform team proposes handling real-time fraud scoring with AWS Lambda functions subscribed to a Kafka topic, each maintaining a running risk score per user across events. Identify the specific architectural mismatch this creates, citing the two guarantees Kafka's consumer model normally provides that serverless functions struggle with.

4. Explain, using the components introduced in 12.3, exactly how a consumer would retrieve a record from a diskless topic, in order, from the moment it issues a fetch request to receiving the record.

5. A churn-prediction team currently retrains their model weekly on a batch export from a data warehouse. They are considering a move to incremental learning fed directly from a Kafka topic. Identify one concrete operational risk this introduces that batch retraining did not have, and propose a mitigation consistent with the chapter's cautions.
