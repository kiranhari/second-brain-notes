---
title: "Chapter 12 — First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 12 — First-Principles Assignments

Source chapter: [[Chapter 12 - What's next for Kafka]]
Answers: [[Chapter 12 - First-Principles Assignments - Answers]]

1. **Restate the claim.** The chapter claims that in diskless Kafka, "the Kafka client API remains unchanged, so producers and consumers interact with diskless topics exactly as they would with traditional ones." Restate what this claim does and does not promise — specifically, what stays identical for a client application versus what changes underneath it that the client never sees directly.

2. **Name the hidden assumption.** The chapter's argument for "Kafka and AI agents" rests on mapping the agent's observe-decide-act loop onto Kafka's consume-process-produce pattern, concluding Kafka is a natural fit as agents' coordination layer. Name the assumption this argument quietly makes about what "coordination" requires, and describe a concrete agent scenario where that assumption breaks down.

3. **Ground truths.** What are the two or three irreducible physical/economic facts that make diskless Kafka's core trade-off (lower cost and elasticity, higher read latency) unavoidable rather than an engineering oversight that could be optimized away?

4. **Find the boundary.** The chapter frames serverless event processing as well-suited to "stateless processing, where each event can be handled independently." Identify specifically where this framing breaks down — under what real workload characteristics does "stateless" stop being a safe simplification — and state what would have to be added to the architecture to handle that case.
