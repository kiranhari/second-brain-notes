---
title: "Lecture 18 — Exercises"
tags: [book-notes, practice, mit-6824, lecture18]
---

# Lecture 18 — Exercises

Applied, open-ended practice. No answers here — see [[Lecture 18 - Exercises - Answers]]. Source note: [[Lecture 18 - Fork Consistency Certificate Transparency]].

1. Explain how you would design a CT-style audit log for a company's internal "who approved this production deployment" system, where the approval server itself might be compromised by an insider. Which CT concepts (append-only, Merkle tree, STH, inclusion proof, consistency proof, gossip) map onto your design, and which don't apply at all?

2. Trace through what happens if a malicious log server tries to delete a single certificate from the *middle* of its log (not fork it — actually delete it) after already having given out a signed STH that included it. Walk through exactly which cryptographic property prevents this from going undetected, and what proof would expose it.

3. Suppose CT's gossip protocol were fully deployed and every browser gossiped with 5 random other browsers once a day. Design a back-of-envelope argument for roughly how many days it would take a forked victim to be very likely to gossip with someone on the "real" fork, given there are N browsers total and the attacker has forked only 1 of them. What assumptions does your estimate depend on?

4. A monitor is supposed to catch a bogus certificate issued for "its" domain by comparing against certificates it knows it requested. What would happen if an attacker, instead of forging a certificate for an *existing* company's domain, registered a brand-new, never-before-seen look-alike domain (e.g. `gmai1.com`) and got a perfectly legitimate certificate for it from a real CA? Does CT help here at all? Why or why not?

5. Design/trace through a scenario where a log server is **honest** but a **consistency proof still fails** due to an operational mistake (not malice). What kind of mistake would produce this, and how should browser vendors (per the lecture's own discussion of this exact ambiguity) distinguish it from genuine malice?

6. The lecture's Merkle tree example assumes the log always doubles in size. Explain, in your own words, why handling an arbitrary (non-power-of-two) number of log entries makes both inclusion proofs and consistency proofs structurally harder, and what kind of tree-shape bookkeeping a real implementation (per RFC 9162) would need that the lecture's simplified version doesn't.
