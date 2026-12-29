---
title: "Chapter 11 - Quiz"
chapter: 11
tags: [practice, quiz, sources/system-design-interview-vol2, chapter/11]
---

See [[Chapter 11 - Payment System]]. Answers: [[Chapter 11 - Quiz - Answers]].

## Medium

**M1.** Why does the back-of-the-envelope estimate (10 TPS) matter for this chapter's focus?
- A) It shows the system needs heavy sharding
- B) It shows throughput isn't the challenge, so the interview should focus on correctness instead
- C) It proves relational databases cannot be used
- D) It means no database is needed at all

**M2.** Why is the `amount` field transmitted as a string rather than a double?
- A) Strings are faster to parse
- B) Floating-point precision varies across platforms and can cause rounding errors; amounts can also be extremely large or small
- C) JSON does not support numbers
- D) Strings are required by PCI DSS

**M3.** What does a hosted payment page achieve?
- A) It stores card data in the company's own database for faster access
- B) It lets the PSP collect and store sensitive card data directly, so the company never handles it and avoids PCI DSS compliance burden
- C) It removes the need for a payment service entirely
- D) It eliminates the need for a webhook

**M4.** What is the double-entry ledger's core invariant?
- A) Every transaction must be under $100
- B) The sum of all debit and credit entries across the system must equal zero
- C) Every entry must be encrypted twice
- D) Each user can only have one ledger entry

## Hard

**H1.** How does the chapter formally decompose "exactly-once" delivery?
- A) Exactly-once = fast + reliable
- B) Exactly-once = at-least-once (via retry) AND at-most-once (via idempotency)
- C) Exactly-once = synchronous + asynchronous
- D) Exactly-once requires a blockchain

**H2.** How is an idempotency key typically enforced at the database level?
- A) By encrypting the key
- B) By using it as (or enforcing it via) a primary key or unique constraint, so a duplicate insert fails automatically
- C) By storing it in a separate NoSQL cache only
- D) By hashing it with the user's password

**H3.** Why is reconciliation still necessary even when the PSP supports its own idempotency mechanism?
- A) Idempotency only prevents duplicate processing of a known repeated request; it doesn't catch silent divergence like a lost webhook or an incorrect PSP-side record
- B) PSPs never actually implement idempotency correctly
- C) Reconciliation replaces the need for idempotency entirely
- D) Idempotency keys expire too quickly to be useful

## Very Hard

**VH1.** Why does this chapter's exactly-once mechanism (retry + idempotency key) suffice here, while Chapter 6's ad-click-counting system needed a full distributed transaction for the same guarantee?
- A) Payments are less important than ad clicks
- B) Payment retries are comparatively low-volume and low-throughput, making a database uniqueness constraint cheap enough to bear the full correctness burden, whereas Chapter 6's high-volume streaming pipeline needed atomicity spanning multiple systems
- C) Distributed transactions are always better and simpler
- D) Idempotency keys cannot be used in streaming systems

**VH2.** Why does the chapter frame database choice for the payment system around operational maturity (tooling, DBA hiring market, track record) rather than technical performance benchmarks?
- A) Because performance literally cannot be measured for payment systems
- B) Because at only 10 TPS, performance is a non-issue, so the deciding factors for a correctness-critical, long-lived financial system are instead how provably reliable and well-supported the technology is over years of operation
- C) Because NoSQL databases are banned by law for payments
- D) Because the interviewer explicitly forbids relational databases
