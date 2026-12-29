---
title: "Chapter 11 - Quiz - Answers"
chapter: 11
tags: [practice, quiz, answers, sources/system-design-interview-vol2, chapter/11]
---

Quiz: [[Chapter 11 - Quiz]].

## Medium
- **M1: B.** It shows throughput isn't the challenge, so the interview's focus should be correctness instead.
- **M2: B.** Floating-point precision varies across platforms and can cause rounding errors; amounts can also be extremely large or small.
- **M3: B.** It lets the PSP collect and store sensitive card data directly, so the company never handles it and avoids PCI DSS compliance burden.
- **M4: B.** The sum of all debit and credit entries across the system must equal zero.

## Hard
- **H1: B.** Exactly-once = at-least-once (via retry) AND at-most-once (via idempotency).
- **H2: B.** By using it as, or enforcing it via, a primary key or unique constraint, so a duplicate insert fails automatically at the database level.
- **H3: A.** Idempotency only prevents duplicate processing of a known repeated request; it doesn't catch silent divergence like a lost webhook or an incorrect PSP-side record.

## Very Hard
- **VH1: B.** Payment retries are comparatively low-volume and low-throughput, making a database uniqueness constraint cheap enough to bear the full correctness burden, whereas Chapter 6's high-volume streaming pipeline needed atomicity spanning multiple systems to avoid the cost of a much higher retry/duplicate rate.
- **VH2: B.** At only 10 TPS, performance is a non-issue, so the deciding factors for a correctness-critical, long-lived financial system are instead how provably reliable and well-supported the technology is over years of operation.
