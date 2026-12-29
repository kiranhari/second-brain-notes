---
title: "Lecture 19 — Exercises"
tags: [book-notes, practice, mit-6824, lecture19]
---

# Lecture 19 — Exercises

Applied, open-ended practice for [[Lecture 19 - Bitcoin]]. Answers: [[Lecture 19 - Exercises - Answers]].

1. **Explain how you would** design a naive peer-to-peer ledger using majority voting (no proof-of-work), and walk through specifically why an attacker with no real resources beyond the ability to open many network connections can defeat it. Name the exact point in your design where the defense fails.

2. **Trace through** the following scenario: the blockchain is currently at block 10. Miner X broadcasts a valid block 11 containing "Y pays Z." At nearly the same instant, miner W (who never saw Y's transaction) broadcasts a different valid block 11′ containing only unrelated transactions. Half the network receives X's block first; the other half receives W's block first. Walk through, step by step, what each half of the network does next, and describe at least two different ways this fork could ultimately resolve.

3. **What would happen if** Bitcoin's difficulty-adjustment mechanism were removed entirely (i.e., the required number of leading zero bits were fixed forever at today's value), and over the next five years total global mining hardware grew 1000x? Trace the consequences for block time, transaction confirmation latency, and the practical ten-minute confirmation-based security model described in the lecture.

4. **Design/trace through** a scenario where an attacker controls exactly 40% of total network mining power (not a majority). Can they still ever succeed at rewriting a transaction that already has 1 confirmation? 6 confirmations? Explain qualitatively why the probability changes with confirmation depth even though the attacker's share of power never changes.

5. **Explain how you would** modify a single already-buried transaction inside block 7 of a long-established chain (say the chain is now at block 10,000) without anyone noticing, if you were somehow granted the ability to directly edit the stored bytes of block 7 on your own copy of the blockchain only. Walk through exactly what breaks, and why no one else's copy of the chain is affected by your edit.

6. **What would happen if** two completely independent new cryptocurrencies, A and B, both launched today using Bitcoin's exact design, and a single well-funded attacker rented enough cloud GPU/ASIC hashpower to temporarily exceed the total honest mining power of *both* currencies combined? Trace through what the attacker could and could not do to each currency, and explain why this scenario is realistic for brand-new currencies but was explicitly described in the lecture as impractical for Bitcoin itself in 2020.
