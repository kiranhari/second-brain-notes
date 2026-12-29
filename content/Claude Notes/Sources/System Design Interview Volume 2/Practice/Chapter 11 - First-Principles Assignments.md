---
title: "Chapter 11 - First-Principles Assignments"
chapter: 11
tags: [practice, first-principles, sources/system-design-interview-vol2, chapter/11]
---

See [[Chapter 11 - Payment System]]. Answers: [[Chapter 11 - First-Principles Assignments - Answers]].

1. **Derive the exactly-once decomposition from scratch.** Without citing the chapter, start from the two ways a naive "just send the request once" approach can fail (it might never arrive, or it might arrive more than once) and derive why solving each failure mode independently (retry for the first, deduplication for the second) is sufficient to guarantee exactly-once, rather than needing some unified third mechanism.
2. **Challenge "idempotency key as database primary key" as a universal solution.** Derive the specific condition under which this simple mechanism works (what must be true about the operation being deduplicated), and construct a scenario involving a payment system where a unique-constraint-based idempotency check alone would NOT be sufficient to prevent an inconsistency.
3. **Re-derive why reconciliation can't be replaced by better real-time guarantees.** Even with perfect retry logic, perfect idempotency, and a PSP that never lies about its own state, derive why some class of inconsistency would still require an asynchronous, periodic reconciliation process to catch — i.e., what kind of failure is fundamentally undetectable in real time no matter how good the real-time mechanisms are.
4. **Derive why amounts must never be floats, using an adversarial example.** Construct a concrete arithmetic example (using actual decimal numbers) where naive floating-point addition of several small monetary amounts produces a result that differs from the mathematically correct sum, and explain why summing the same values as fixed-precision decimals (or strings parsed into exact decimal types) avoids this.
5. **Derive the double-entry ledger's error-detection property from its invariant.** Starting from "every transaction posts a debit and an equal credit, so the system-wide sum is always zero," derive what it means, operationally, for the reconciliation system to detect a problem — i.e., what specific kind of bug or failure would cause the system-wide sum to deviate from zero, and why a single-entry (one row per transaction) ledger would not expose that same bug as cleanly.
