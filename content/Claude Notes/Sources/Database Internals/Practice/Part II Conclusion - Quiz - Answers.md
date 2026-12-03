---
title: "Part II Conclusion - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Part II Conclusion — Quiz — Answers

Questions in [[Part II Conclusion - Quiz]].

1. **B.** The storage engine (Part I's subject) primarily drives local request-processing performance; cluster communication and coordination (Part II's subject) primarily drives scalability.
2. **B.** Failure detection, leader election, dissemination, anti-entropy, distributed transactions, and consensus.
3. **B.** Local performance and cluster scalability are independent bottlenecks — improving one doesn't relieve the other — so overall system usefulness is capped by whichever bottleneck binds first, no matter how fast the other half is.
4. **B.** The theoretical mechanisms this book covers are necessary but not sufficient for actually running these systems reliably in production; operating databases is a distinct additional discipline the conclusion explicitly points to without covering it itself.
