---
title: "Chapter 1 - First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 1 — First-Principles Assignments

Based on [[Chapter 1 - Getting to know Kafka as an architect]]. No answers here — see [[Chapter 1 - First-Principles Assignments - Answers]].

1. **Restate the claim.** The chapter claims that Kafka's commit-log design plus independent consumers gives you "reliable, scalable, replayable data flow." Restate this claim in your own words, as precisely as you can, without using the words "commit log," "replay," or "decouple."

2. **Name an assumption.** The reliable-delivery mechanism described in 1.4.2 (producer sends, waits for ack, retransmits on failure) assumes something about how many times a message might be delivered to the broker. Name that assumption explicitly, and describe one real consequence if it turns out to be false in your system.

3. **Identify the ground truths.** For the publish-subscribe pattern (1.4.1) to actually deliver the decoupling the book promises, several physical/operational facts have to hold true (e.g., about storage, about producer/consumer knowledge of each other, about network reliability). List at least three such ground truths the argument depends on.

4. **Rebuild the argument.** Starting only from "Kafka brokers treat messages as opaque bytes" (1.5.1), rebuild — step by step — the chain of reasoning that leads to "therefore you need a separate Schema Registry." Don't skip steps.

5. **Find the boundary.** The chapter argues Kafka is a poor fit for ad hoc queries like "select all customer addresses near a location" (1.7.2). Identify the general boundary condition this example reveals — i.e., state the broader class of problems where Kafka's architecture stops being the right tool, not just this one query example.
