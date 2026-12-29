---
title: "Lecture 19 — First-Principles Assignments"
tags: [book-notes, practice, mit-6824, lecture19, first-principles]
---

# Lecture 19 — First-Principles Assignments

Derive and defend this lecture's core claims from fundamentals, mirroring [[Lecture 19 - Bitcoin]]'s "First-principles breakdown" section — but now it's your turn. Answers: [[Lecture 19 - First-Principles Assignments - Answers]].

### Assignment 1 — Proof-of-work as a vote substitute
1. Restate, in one jargon-free sentence, the claim that "proof-of-work substitutes for majority voting."
2. Name one assumption this claim depends on.
3. Argue what would happen to Bitcoin's security model if that assumption turned out to be false.
4. Identify the ground truths (more basic facts about computation, cost, or verification) that would have to hold for the claim to be true at all.
5. Rebuild the argument in your own words, without using the words "proof," "work," "mining," or "vote."
6. Find one realistic boundary condition where this substitution stops working or backfires.

### Assignment 2 — The longest-chain rule as a convergence mechanism
1. Restate, in one sentence, the claim that "the longest-chain rule causes network-wide agreement."
2. Name one assumption this claim depends on.
3. Argue what would happen if that assumption were false.
4. Identify the ground truths that would have to hold.
5. Rebuild the argument in your own words.
6. Find the boundary condition where this guarantee weakens or fails.

### Assignment 3 — Confirmations as probabilistic finality
1. Restate, in one sentence, the claim that "waiting for more confirmations makes a transaction safer."
2. Name one assumption this claim depends on.
3. Argue what would happen if that assumption were false.
4. Identify the ground truths that would have to hold.
5. Rebuild the argument in your own words.
6. Find the boundary condition where waiting longer stops meaningfully helping.

### Assignment 4 — The honest-majority assumption as the system's single load-bearing premise
1. Restate, in one sentence, the claim that Bitcoin's entire double-spend defense rests on one assumption about who controls mining power.
2. Name one assumption embedded inside that assumption (i.e., what does "honest majority" itself quietly assume about how that majority is composed or behaves?).
3. Argue what would happen if that embedded assumption were false even while the raw "more than half the hashpower is non-malicious" statement remained technically true.
4. Identify the ground truths that would have to hold for the whole chain of reasoning to be sound.
5. Rebuild the argument in your own words.
6. Find the boundary condition — a realistic situation where "majority is honest" stops being enough.

### Assignment 5 — Open membership as the thing that breaks closed-membership consensus
1. Restate, in one sentence, why Raft/Paxos-style majority-overlap consensus (Lecture 6) cannot simply be reused for Bitcoin's setting.
2. Name one assumption Raft's safety argument depends on that Bitcoin's setting violates.
3. Argue what would happen if someone tried to run literal Raft-style voting directly on Bitcoin's open peer network, unmodified.
4. Identify the ground truths about identity, counting, and trust that Raft silently assumes and Bitcoin cannot assume.
5. Rebuild, in your own words, why "majority" is a well-defined concept in one setting and not the other.
6. Find a boundary case where the two settings' assumptions might actually converge (i.e., where an "open" system behaves enough like a closed one that Raft-style reasoning becomes viable again).
