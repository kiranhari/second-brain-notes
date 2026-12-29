---
title: "Chapter 2 — First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 2 — First-Principles Assignments

Derive and defend, don't just recall. Answers: [[Chapter 2 - First-Principles Assignments - Answers]]

**A1. Claim to interrogate:** "A pub/sub message bus is 'stateless' in terms of message payloads, but the cluster hosting it is effectively stateful and must be scaled with the same operational care as a storage cluster."
1. Restate this claim in one jargon-free sentence.
2. Name one assumption it depends on, and argue what would change if that assumption were false.
3. What are the more basic ground truths (about what a subscription fundamentally is) that have to hold for this claim to be true?
4. Rebuild the argument in your own words, without using the words "pub/sub," "Redis," or "channel."
5. Find one realistic situation where this general principle would stop applying, or apply much less strongly.

**A2. Claim to interrogate:** "A hard cap on friend count (e.g., 5,000) prevents any single user from becoming a performance hotspot in this design."
1. Restate the claim plainly.
2. What assumption about the relationship model (bidirectional vs. one-directional) does this depend on?
3. What's the ground truth about how load gets distributed across servers that makes a cap meaningful here?
4. Rebuild the argument in your own words.
5. Find the boundary — describe a relationship model or usage pattern where a friend cap alone would NOT be enough to prevent a hotspot.
