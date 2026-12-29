---
title: "Chapter 4 — Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 4 — Exercises

Source chapter: [[Chapter 4 - Creating consumer applications]]

1. Your `Customer360Service` consumer group has 6 partitions on `CUSTOMER_PROFILES` and currently runs with 2 consumer instances. You plan to scale to 8 instances during a load test. What happens to the extra 2 instances, and why?

2. A consumer group has `enable.auto.commit=true` with default settings. The application crashes mid-batch, after some records were processed and written to a database but before the next auto-commit interval fires. On restart, what offset does the group resume from, and what's the practical consequence?

3. You need two topics, `Invoices` and `Profiles`, both keyed by customer ID, processed by the *same* consumer instance for a given customer. Which partition assignment strategy should you choose, and why does keying matter here?

4. During a rolling deployment, instances of a consumer group restart one at a time, each restart taking about 20 seconds. `session.timeout.ms` is set to 45 seconds. Would you expect a rebalance on each restart? What single configuration change would most directly reduce unnecessary rebalances in this exact scenario?

5. A consumer processes a message, writes the result to an external database, and only then commits the Kafka offset. Describe the specific failure mode this ordering is vulnerable to, and name the alternative ordering along with the different failure mode it introduces instead.

6. Your team is deciding whether to compress data at the producer or broker level for a topic carrying Avro-encoded binary payloads that are also encrypted at rest. What would the chapter's guidance suggest, and why?
