---
title: "Chapter 13 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 13 — Quiz — Answers

Answer key and explanations for [[Chapter 13 - Quiz]].

## Medium

**M1. B — A continuous numeric value.**
The chapter's house-pricing example predicts a dollar amount (continuous), explicitly distinguishing linear regression's use case from categorical/classification problems. A, C, and D describe other kinds of problems (classification, boolean logic, sorting) not addressed by linear regression.

**M2. B — A word.**
The chapter's inverted-index example builds a hash where "the keys of the hash table are the words, and the values tell you what pages each word appears on." A describes the opposite (non-inverted) indexing direction. C and D aren't what the hash's keys represent.

**M3. A — It decomposes the signal into its individual constituent frequencies.**
Directly from the chapter's smoothie analogy: "given a smoothie, the Fourier transform will tell you the ingredients... given a song, the transform can separate it into individual frequencies." B, C, and D describe compression, encryption, and sorting respectively — related but distinct operations not described as what the Fourier transform itself does.

**M4. B — False positives are possible; false negatives are impossible.**
Direct quote from the chapter: "False positives are possible... False negatives aren't possible. If the bloom filter says, 'You haven't crawled this site,' then you definitely haven't crawled this site." A and C get the direction backwards or wrong; D describes a plain hash table's exact-answer behavior, not a Bloom filter's.

**M5. B — At the root.**
The chapter states plainly: "the smallest value is always the root." This is the defining invariant that gives O(1) peek-min. A, C, and D all contradict this core property.

## Hard

**H1. B — Amdahl's law.**
This is exactly the chapter's painting analogy: optimizing (or adding capacity to) only part of a system caps your total speedup at how much of the original total time that part represented — adding a second core doesn't help much if the job's bottleneck is a serial portion that can't be parallelized at all. A is false (Big O still applies, just differently to parallel algorithms). C is an unwarranted leap. D is nonsensical — cores handle any computation, not specifically Fourier transforms.

**H2. B.**
The chapter's underlying math (modular exponentiation, `g^a mod p`) is commutative in the exponent: `(g^a)^b mod p = (g^b)^a mod p`, which is the precise mechanical reason both sides land on the same value despite combining things in a different order relative to each other. A is false — private keys are never transmitted, that's the entire point. C describes a fundamentally different (and insecure) key-distribution model, not Diffie–Hellman. D is not how the math actually works.

**H3. B.**
The chapter introduces both as probabilistic data structures solving different problems: Bloom filters answer "is this specific item in the set?" (membership), while HyperLogLog answers "how many distinct items are in this set?" (cardinality estimation). A and C reverse or conflate their actual purposes. D is false — neither is a cryptographic key-exchange primitive (that's Diffie–Hellman, covered separately in this chapter).

**H4. B.**
A min heap's extract-min only has to repair a single root-to-leaf path (bounded by the tree's height, O(log n)) to restore the heap invariant — it never needs to locate an arbitrary "middle" element the way binary search does, which is exactly why a heap doesn't face the same sequential-access problem a linked list would face for true binary search. A is false (linked lists can be sorted). C is false — O(log n) extract-min is a real, well-established property of heaps. D is false; the two structures have very different performance characteristics for different operations.

**H5. B.**
The chapter states this explicitly in contrast: SHA-256 changes completely with a one-character input change ("locality-insensitive"), while Simhash is specifically designed so "a small change to a string" produces "a hash that's only a little different" ("locality-sensitive"). A is an irrelevant property (output length) not what distinguishes them. C is false — Simhash is demonstrated on text (essays, web pages) in the chapter. D reverses the actual relationship.

## Very Hard

**V1. B — Forward secrecy.**
Per the chapter's own framing (expanded in this note's community-research section): generating fresh private keys per connection means that even if one connection's private key is later compromised, "they can only decrypt the messages from one connection" — this property is now called forward secrecy in modern TLS terminology. A is not the reason ephemeral keys exist (they add, not remove, computation). C overstates the guarantee — classical Diffie–Hellman (ephemeral or not) remains vulnerable to a sufficiently powerful quantum computer; forward secrecy protects against key compromise, not against cryptographic breaks of the algorithm itself. D is false — ephemeral DH is itself a form of public-key cryptography.

**V2. B.**
The chapter's own closing claim on linear programming is explicit: "All the graph algorithms we have discussed in this book can be done through linear programming instead. Linear programming is a much more general framework, and the graph problems we have seen are a subset of that." A inverts the relationship. C contradicts the chapter's explicit claim of overlap. D ignores that the chapter itself gives a second, non-manufacturing example (the politician/votes scenario) and the explicit graph-algorithm connection.

**V3. B.**
A Bloom filter that's undersized relative to the number of inserted items has more bit collisions — multiple distinct items end up setting (and later matching against) the same limited set of bit positions, which increases the rate of **false positives** ("probably present" triggering incorrectly). The false-negative guarantee is structurally impossible to violate in a standard Bloom filter regardless of sizing (A is wrong for that reason). C is false — a Bloom filter degrades gracefully (more false positives) rather than refusing further insertions. D is false — a Bloom filter isn't designed as a cryptographic primitive and this sizing issue has nothing to do with reversibility.

**V4. A.**
Classic Hadoop MapReduce writes intermediate results to disk between the map and reduce stages (and between successive jobs), which is more fault-tolerant but slower; Apache Spark's defining innovation is keeping intermediate data in memory across an optimized execution graph (a DAG), which is why it can be one to two orders of magnitude faster for iterative workloads — exactly matching this chapter's map/reduce discussion and its real-world evolution described in the community-research section. B reverses the pairing. C and D ignore the well-documented, real architectural distinction between the two systems.

**V5. B.**
Diffie–Hellman alone only guarantees that whoever completed the exchange with you now shares a secret with you — it says nothing about *who* that was. An attacker positioned in the middle of the connection can run the full exchange separately with each party, impersonating the other side to each, and end up holding two separate shared secrets — one with the client, one with the server — relaying and decrypting/re-encrypting traffic between them without either party detecting it, unless an additional authentication step (e.g., a certificate signed by a trusted authority) verifies identity. A is false — this is precisely the gap Diffie–Hellman alone does not close. C mischaracterizes the threat (quantum attacks are a separate, unrelated concern from MITM). D is false — key exchange protocols are a primary target for MITM attacks specifically.
