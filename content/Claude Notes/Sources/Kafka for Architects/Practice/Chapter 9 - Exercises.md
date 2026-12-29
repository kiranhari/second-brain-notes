---
title: "Chapter 9 — Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 9 — Exercises

Source chapter: [[Chapter 9 - Managing Kafka within the enterprise]]
Answers: [[Chapter 9 - Exercises - Answers]]

1. Your platform team wants to tolerate up to two simultaneous controller failures without losing the ability to commit new metadata. How many KRaft controllers do you need, and across how many independent data centers should they be spread if you also want to survive a full data-center outage? Justify both numbers from the chapter's reasoning, not just the formula.

2. A follower controller stops responding. Walk through, step by step, what happens from the moment its last fetch request goes unanswered to the moment (if any) it rejoins the quorum — and explain why brokers and clients are both unaffected during this specific failure.

3. Your company has strict data-sovereignty requirements (all customer data must stay within-country) but also wants to use a cloud provider's managed analytics tools. Using the chapter's three hybrid-deployment variants (9.2.2), pick the one that best fits and explain what you're trading away by choosing it over the other two.

4. A teammate configures `SASL_SSL` for inter-broker traffic and `PLAINTEXT` for client-to-broker traffic, the opposite of what the Customer 360 ODS team chose. Using the chapter's own reasoning about exposed vs. internal traffic, explain what's wrong with this choice.

5. Your consumer application has `Read` ACL granted on its topic but keeps failing with authorization errors on normal operation. Using 9.3.4, name at least two other things a consumer needs beyond `Read` on the topic itself, and explain why `kafka-acls --consumer` might still not be sufficient for every use case.

6. A compliance audit asks whether your Kafka data is "encrypted at rest." Your cluster uses `SASL_SSL` for all client traffic. Is the auditor's requirement satisfied? Explain precisely what TLS does and does not protect, and name two different architectural ways you could actually satisfy the requirement.
