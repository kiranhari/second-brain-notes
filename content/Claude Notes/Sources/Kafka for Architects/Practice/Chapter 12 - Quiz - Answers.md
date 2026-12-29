---
title: "Chapter 12 — Quiz — Answers"
tags: [book-notes, kafka, quiz]
---

# Chapter 12 — Quiz — Answers

Source chapter: [[Chapter 12 - What's next for Kafka]]
Quiz: [[Chapter 12 - Quiz]]

## Medium

**M1.** B) Highly handcrafted, with repeated custom wiring for consumption, retries, and schema management — the book states "most implementations today feel highly handcrafted," with developers "reimplement[ing] message consumption, correlation, retries, error handling, and schema management—often from scratch."

**M2.** B) Nussknacker and Quix — named explicitly as platforms that "use Kafka as the underlying integration backbone."

**M3.** C) Kafka uses a binary protocol over raw TCP, which browsers cannot open directly — "Kafka communicates over its own binary protocol on the TCP layer, and browsers inherently do not support raw TCP connections."

**M4.** B) An HTTP request arriving via AWS API Gateway — figure 12.3 shows: browser sends HTTP request → AWS API Gateway → triggers Lambda function → converts and publishes to Kafka.

## Hard

**H1.** B) Edge Kafka runs close to the event source under constrained resources and forwards data centrally when connectivity allows — this matches the chapter's defining characteristics list for "Kafka at the edge" directly.

**H2.** B) The batch coordinator, which tracks batch locations and assigns offsets — "A new component called the batch coordinator tracks where each batch is stored and assigns offsets."

**H3.** B) Because storage is now shared and accessible, so any broker can serve read requests — "Since storage is now shared and accessible, any broker can serve read requests, eliminating the need for partition leaders."

**H4.** B) Compacted topics retain only the latest value per key, giving low-latency access to current feature values by entity — "Compacted topics, in particular, can serve as a reliable and up-to-date repository of the latest feature values keyed by entity... enabling low-latency access for real-time inference."

## Very Hard

**V1.** B) No log compaction and no transactional writes — stated directly: "Log compaction will not be supported" and "Transactional writes will be disabled," both flagged as initial, expected-to-be-temporary limitations.

**V2.** B) Kafka's model depends on long-lived consumers with stable partition ownership, which conflicts with short-lived, stateless function instances — "Kafka's internal model is built around long-lived consumers that maintain partition ownership and manage offsets. Serverless functions, being short-lived and stateless, are not well suited for this model."

**V3.** B) The agent's observe-decide-act loop maps onto the same consume-process-produce pattern underlying Kafka Streams applications — "this is the classic consume-process-produce flow that underpins streaming applications. In this sense, an AI agent fits naturally into the stream-aware paradigm."
