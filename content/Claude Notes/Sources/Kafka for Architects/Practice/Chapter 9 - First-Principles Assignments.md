---
title: "Chapter 9 — First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 9 — First-Principles Assignments

Source chapter: [[Chapter 9 - Managing Kafka within the enterprise]]
Answers: [[Chapter 9 - First-Principles Assignments - Answers]]

1. **Restate the claim.** The chapter claims that "to maintain a quorum, more than half of the voters must be available, which is why the voting set is sized to 2N+1 nodes." Restate this in your own words, being precise about what N actually represents and why "more than half" rather than "at least one" or "all" is the threshold Raft chooses.

2. **Name the hidden assumption.** The chapter's claim that three data centers are enough to survive a complete data-center outage (Figure 9.3) depends on a further assumption about how controllers are distributed across those three data centers. Name that assumption explicitly, and describe what silently goes wrong if it's false (hint: what if the distribution isn't even?).

3. **Ground truths.** What are the two or three irreducible ground truths that force Kafka to separate "data plane" (brokers) from "control plane" (controllers) at all, rather than letting any broker also independently decide and commit metadata changes the way each broker decides its own message storage?

4. **Rebuild the argument.** Rebuild, from scratch and without the book's wording, the argument for why the Customer 360 ODS team chose mTLS for client-to-broker traffic but SASL_PLAINTEXT for broker-to-controller and inter-broker traffic. What specific property does mTLS provide that SASL_PLAINTEXT cannot, and why does the team judge that property unnecessary on the internal paths?

5. **Find the boundary.** The chapter frames TLS as the solution to "intercepted data remains unreadable to unauthorized parties." Identify specifically where this protection breaks down — i.e., at what point in a message's lifecycle does TLS stop protecting it — and state what would have to change about the system's design (not just enabling more TLS) to close that gap.
