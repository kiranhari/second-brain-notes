---
title: "Lecture 11 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture11]
---

# Lecture 11 — First-Principles Assignments

No answers here — see [[Lecture 11 - First-Principles Assignments - Answers]]. These mirror the note's own first-principles breakdown — now it's your turn to do the derivation.

1. **Claim: "Reusing the same lock mechanism for coherence and atomicity is nearly free, not a coincidence."**
   a. Restate this claim in one sentence, with no jargon from the lecture.
   b. Name one assumption the claim depends on, and argue what would happen if that assumption were false.
   c. Identify the ground truths — the more basic facts about what a lock actually controls — that would have to hold for the claim to be true.
   d. Rebuild the argument from those ground truths in your own words, without using "coherence" or "atomicity" as unexplained terms.
   e. Find the boundary — one realistic situation where reusing the same lock mechanism for both purposes would stop working well or would become expensive.

2. **Claim: "Storing each workstation's write-ahead log in shared storage, keyed by version numbers, is what makes decentralized recovery possible without locks."**
   a. Restate this claim in one sentence, with no jargon.
   b. Name one assumption the claim depends on, and argue what would happen if that assumption were false.
   c. Identify the ground truths about durability, reachability, and ordering that would have to hold.
   d. Rebuild the argument from those ground truths in your own words.
   e. Find the boundary — a realistic situation (concurrency pattern, failure mode, or scale) where a single version number per block would no longer be enough.

3. **Claim: "A system with essentially no security design can still be a carefully engineered, correctness-focused system."**
   a. Restate this claim in one sentence.
   b. Name one assumption (about the deployment environment) this claim depends on.
   c. Identify the ground truth about trust and threat models that makes "no security design" a deliberate, defensible engineering choice here rather than an oversight.
   d. Rebuild, in your own words, why Frangipani's correctness machinery (locks, logs, version numbers) and its complete absence of access control are not in tension with each other.
   e. Find the boundary — describe the smallest change to Frangipani's deployment assumptions that would make this absence of security design actively dangerous.

4. **Claim: "A technically sound distributed-systems design can still become a historical dead end."**
   a. Restate this claim in one sentence.
   b. Name one assumption about *why* systems get adopted (beyond pure technical merit) that this claim depends on.
   c. Identify the ground truth about what actually drives large-scale adoption of a storage system, based on what the lecture says happened to Frangipani's target use case.
   d. Rebuild the argument in your own words: why can "good engineering" and "limited lasting influence" coexist without contradiction?
   e. Find the boundary — name one condition under which Frangipani's specific approach (fine-grained caching + lock-driven coherence) would become relevant again, even today.
