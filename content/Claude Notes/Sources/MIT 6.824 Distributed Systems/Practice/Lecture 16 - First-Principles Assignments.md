---
title: "Lecture 16 - First-Principles Assignments"
tags: [book-notes, practice, mit-6824, lecture16, first-principles]
---

# Lecture 16 — First-Principles Assignments

No answers here — see [[Lecture 16 - First-Principles Assignments - Answers]]. Unit note: [[Lecture 16 - Cache Consistency Memcached]].

For each assignment: (1) restate the claim in one jargon-free sentence; (2) name one assumption it depends on and argue what happens if that assumption is false; (3) identify the ground truths the claim actually rests on; (4) rebuild the argument in your own words, without the source's terminology; (5) find one realistic boundary condition where the claim stops holding or backfires.

1. **Claim: "Delete is always safe; set is not."** Is this really an unconditional truth, or does it quietly depend on something about how misses are handled elsewhere in the system?

2. **Claim: "Leases turn the thundering herd into a single database query."** What has to be true about how memcached servers communicate (or don't) with each other for this to actually work, and where might it fail?

3. **Claim: "Caching is not about latency, it's about hiding load from storage servers."** Is this actually always true, or are there realistic workloads/situations where caching's latency benefit is the dominant one instead?

4. **Claim: "A system assembled from independently-designed pieces (MySQL + memcached) is necessarily more complex than one designed from scratch."** Interrogate this directly — is integration-from-scratch actually guaranteed to be simpler, or does it just move the complexity somewhere else?

5. **Claim: "Read-your-own-writes is enough of a consistency guarantee for a social-media feed."** What is this claim actually assuming about how users interact with their own vs. others' data, and where does that assumption break down?
