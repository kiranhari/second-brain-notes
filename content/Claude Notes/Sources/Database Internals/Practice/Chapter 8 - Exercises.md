---
title: "Chapter 8 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 8 — Exercises

No answers here — see [[Chapter 8 - Exercises - Answers]].

1. A client sends a request and gets no response within the timeout window. List every distinct underlying cause this silence could have, and explain why the client cannot distinguish between them using timing information alone.

2. Explain, step by step, why adding acknowledgments to a fair-loss link does not by itself produce a perfect link.

3. A payment service retries a "charge $50" request three times after not receiving acknowledgments, due to network issues, while all three charges actually succeeded on the server. Explain what specifically prevents this from resulting in a $150 charge, assuming proper engineering.

4. Explain why the Two Generals' Problem has no solution even if the generals are allowed to exchange an arbitrarily large (but still finite) number of acknowledgments.

5. A system assumes a synchronous timing model and builds a leader-election algorithm using timeouts. Describe a concrete scenario where the synchrony assumption is violated and explain the resulting incorrect (but bounded and explainable) behavior.

6. Explain why Byzantine fault tolerance is considered harder to achieve than crash-fault tolerance, using the specific property that distinguishes the two failure models.
