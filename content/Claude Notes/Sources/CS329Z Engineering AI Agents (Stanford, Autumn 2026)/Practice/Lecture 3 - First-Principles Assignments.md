---
title: "Lecture 3 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture3]
---

# Lecture 3 — First-Principles Assignments

No answers here — see [[Lecture 3 - First-Principles Assignments - Answers]].

1. **Restate the claim.** The lecture claims: "dense retrieval (DPR) outperforming BM25 on 4 of 5 benchmarks means dense retrieval is simply the better retriever." Restate this claim plainly in your own words, including exactly what would have to be true for it to hold as stated.

2. **Name an assumption.** The claim "hybrid search (BM25 + dense) is always worth the extra engineering cost" rests on at least one unstated assumption about the query distribution a system will actually face. Name that assumption explicitly, and describe a realistic scenario where it does not hold.

3. **Ground truths.** List the ground-truth facts from the lecture (not inferences) that support the claim "a cross-encoder cannot be used to search a 10-million-passage corpus directly, in real time, per query." Separate what the lecture states directly from what you're inferring.

4. **Rebuild the argument.** The lecture argues GraphRAG is worth its added complexity for certain question types. Rebuild this argument from first principles: start from what a flat chunk-level index structurally cannot do, and show step by step why clustering/community detection is a logically necessary (not just convenient) response to that limitation.

5. **Find a boundary.** The lecture claims contextual retrieval reduces failure rate (5.7% → 3.7%, then → 2.9% with the full hybrid combination). Identify the boundary condition under which this improvement would shrink toward zero or even reverse — i.e., describe a corpus or query distribution where prepending document-level context to each chunk would not help, or could even hurt retrieval quality.
