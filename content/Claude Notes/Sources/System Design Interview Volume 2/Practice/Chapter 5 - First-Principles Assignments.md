---
title: "Chapter 5 — First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 5 — First-Principles Assignments

Derive and defend, don't just recall. Answers: [[Chapter 5 - First-Principles Assignments - Answers]]

**A1. Claim to interrogate:** "Metrics workloads are fundamentally write-heavy and read-spiky, and this specific access-pattern asymmetry — not raw data volume alone — is what disqualifies general-purpose databases."
1. Restate the claim in one jargon-free sentence.
2. Name one assumption about general-purpose databases this claim depends on, and argue what would change if that assumption were false.
3. What's the ground truth about storage engine design that makes "access pattern shape" a meaningful, checkable property rather than a vague impression?
4. Rebuild the argument in your own words, without using the words "time-series," "cardinality," or "InfluxDB."
5. Find a realistic metrics workload where this reasoning would weaken or not clearly apply.

**A2. Claim to interrogate:** "A large organization typically needs to support both pull and push metrics collection, not just one."
1. Restate the claim plainly.
2. What assumption about organizational heterogeneity (variety of services/environments) does this depend on?
3. What's the ground truth about serverless/short-lived compute that makes a pull-only strategy specifically insufficient?
4. Rebuild the argument in your own words.
5. Find the boundary — describe an organization small or homogeneous enough that one model alone would genuinely be sufficient.
