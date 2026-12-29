---
title: "Chapter 11 - Exercises"
chapter: 11
tags: [practice, exercises, sources/system-design-interview-vol2, chapter/11]
---

See [[Chapter 11 - Payment System]]. Answers: [[Chapter 11 - Exercises - Answers]].

1. Explain the difference between the pay-in flow and the pay-out flow, and why the platform is described as a "custodian" rather than an owner of the money during pay-in.
2. Why does the `amount` field use a string data type rather than a double/float, and what two specific failure modes does this avoid?
3. Explain the double-entry ledger principle and its system-wide invariant.
4. Describe how a hosted payment page avoids the need for the company to handle PCI DSS compliance directly.
5. Walk through the role of the nonce and the token in the hosted payment page flow, and explain why the token can later serve as an idempotency mechanism.
6. State the formal decomposition of "exactly-once" given in the chapter, and explain how retry and idempotency each satisfy one half.
7. Describe how an idempotency key is implemented using a database unique/primary-key constraint, and walk through what happens on a duplicate request.
8. Why is reconciliation still necessary even when the PSP itself supports idempotency?
9. Compare synchronous and asynchronous communication for a payment system, and explain why asynchronous is preferred at scale.
10. Describe the retry queue / dead letter queue pattern for handling failed payments, including when a message moves from one to the other.
