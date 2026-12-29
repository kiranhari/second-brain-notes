---
title: "Chapter 6 — Exercises"
tags: [book-notes, kafka, practice]
---

# Chapter 6 — Exercises

Related note: [[Chapter 6 - Defining data contracts]] · Answers: [[Chapter 6 - Exercises - Answers]]

1. The Customer 360 ODS's `ProfileService` currently emits fact events for `UserProfileUpdated`. A new requirement arrives: a high-frequency `LoginLocationChanged` event, fired on every login, carrying just the user's current city. Should this be a fact event or a delta event? Walk through the trade-offs and justify your choice.

2. A team wants to add a `middleName` field to the `UserProfile` Avro schema from this chapter's worked example (`Ch6-schema-example.avsc`). Specify exactly how the field must be declared (type, default, nullability) for the change to be legal under BACKWARD compatibility, and explain what would happen if they declared it without a default.

3. Your organization has `ClientCreated`, `ClientUpdated`, and `ClientDeleted` events, each with a different Avro schema, and a downstream consumer needs to process them in strict chronological order per client. Explain why `TopicNameStrategy` cannot satisfy this requirement, and design a solution using one of the other two subject-naming strategies, including what the key/partitioning choice must be.

4. A producer team wants to rename the field `zip` to `postalCode` in the `Address` record used across several topics. Trace through why this change is rejected under every standard compatibility mode (BACKWARD, FORWARD, FULL), and propose two different ways the team could actually accomplish this rename in production without downtime.

5. Design a dead-letter-topic strategy for a consumer reading `TRANSACTIONS` events. What should happen when a message fails deserialization? What should NOT happen? Include what you'd want your on-call engineer to see when a message lands in the dead-letter topic.

6. You're migrating a compacted `CUSTOMER_PROFILES` topic to an incompatible V2 schema. Walk through Figure 6.17's three phases as applied to this specific topic, and identify the one operational detail that, if gotten wrong during Phase 1, would silently corrupt downstream consumer state even after migration "succeeds."
