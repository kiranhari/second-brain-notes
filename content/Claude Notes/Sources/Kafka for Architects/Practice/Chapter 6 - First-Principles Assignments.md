---
title: "Chapter 6 — First-Principles Assignments"
tags: [book-notes, kafka, practice, first-principles]
---

# Chapter 6 — First-Principles Assignments

Related note: [[Chapter 6 - Defining data contracts]] · Answers: [[Chapter 6 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim in one jargon-free sentence, (2) name one assumption it depends on and argue what happens if that assumption is false, (3) identify the ground truths that would have to hold for the claim to be true, (4) rebuild the argument in your own words without the book's terminology, (5) find one realistic boundary case where the claim stops holding or backfires.

1. **Claim: "Ensuring schema compatibility guarantees that no exceptions occur due to incorrect schema versions"** (6.4.4) — compatibility rules let producers and consumers evolve independently without breaking each other.

2. **Claim: "A consumer must still be written with prior knowledge of the message structure—it cannot 'discover' business semantics from the registry"** (6.1) — the Schema Registry solves structural compatibility but not meaning.

3. **Claim: fact events are "the better option" for the Customer 360 ODS "as events like financial transactions and profile updates have broad applicability and will be consumed by multiple services"** (6.2.2) — broad consumer fan-out justifies choosing fact events over delta events.

4. **Claim: "It's important to note that all validation happens on the client side. Kafka brokers do not inspect the contents of messages; they treat them as raw byte arrays"** (6.4.1) — the entire data-contract enforcement model rests on client-side-only validation.

5. **Claim: the subject concept exists because "different organizations or systems may employ different strategies to map events to topics"** (6.4.3) — decoupling a schema's identity (subject) from a topic's identity is necessary, not just a nice-to-have abstraction.
