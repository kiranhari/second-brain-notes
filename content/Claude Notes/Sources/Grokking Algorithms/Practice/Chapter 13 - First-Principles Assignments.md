---
title: "Chapter 13 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 13 — First-Principles Assignments

Derive and defend this chapter's core claims yourself, mirroring the note's own first-principles breakdown (built around Diffie–Hellman). No answers here — see [[Chapter 13 - First-Principles Assignments - Answers]].

### Assignment 1 — Diffie–Hellman's shared-secret claim
1. Restate, in one jargon-free sentence, the claim that "two parties can agree on a shared secret over a channel an eavesdropper can fully observe."
2. Name the one mathematical property this claim depends on.
3. Argue what would happen to the exchange's security if that property turned out to be false (i.e., if the underlying hard problem became easy to solve).
4. Identify the ground truths (more basic facts about one-way functions and exponentiation) that must hold for the claim to be true at all.
5. Find one realistic situation (hint: a future technology) where this claim's guarantee could eventually fail even though the math itself remains unchanged.

### Assignment 2 — Bloom filters' asymmetric error guarantee
1. Restate the claim "a Bloom filter can have false positives but never false negatives" in one plain sentence, without using the words "probabilistic" or "hash."
2. Name the assumption about how items get added to a Bloom filter that makes "no false negatives" true.
3. What ground truth about bit arrays and hash collisions explains why false positives specifically (and only false positives) become possible?
4. Rebuild the argument for why a Bloom filter's false-positive rate increases as more items are added, from those ground truths.
5. Find the boundary: describe a realistic use case where a Bloom filter's guarantee would be actively dangerous to rely on if you misunderstood which direction the error could go.

### Assignment 3 — Diffie–Hellman without authentication
1. Restate the claim "Diffie–Hellman alone doesn't protect against a man-in-the-middle attacker" in one sentence.
2. Name the assumption the basic exchange makes about who's on the other end of the channel.
3. What ground truth about public values (being visible to everyone, including an active attacker who can intercept and replace them) explains why a MITM attack is possible here, specifically?
4. Rebuild, from those ground truths, why adding a digital signature/certificate step (binding a public key to a verified identity) closes this specific gap.
5. Find a boundary case: a real scenario where even a correctly-implemented Diffie–Hellman-plus-certificates handshake could still be defeated by something outside the cryptographic protocol itself.
