---
title: "Lecture 19 — Quiz"
tags: [book-notes, practice, mit-6824, lecture19]
---

# Lecture 19 — Quiz

Tiered multiple-choice quiz for [[Lecture 19 - Bitcoin]]. No answers here — see [[Lecture 19 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, why did the Bitcoin designers reject the simplest solution of having one universally trusted entity maintain the ledger?
A. It would be too slow to process transactions in real time
B. No single entity is trusted worldwide, and any candidate (e.g. a government) is distrusted by many others
C. A single entity would be too easy to hack remotely
D. Regulations in most countries forbid centralized ledgers

**M2.** What is the specific resource that proof-of-work mining requires a miner to genuinely expend, making it hard to fake?
A. Network bandwidth
B. Disk storage space
C. Real CPU/computational time
D. A registered, verified real-world identity

**M3.** In the lecture's description of a block, what does the nonce field actually do?
A. It records the current timestamp of block creation
B. It is the value miners vary by brute force to make the block's hash meet the leading-zero requirement
C. It counts how many transactions are in the block
D. It stores the public key of the miner who found the block

**M4.** Per the lecture, what happens to the transactions in a fork that ultimately loses to a longer competing fork?
A. They are automatically merged into the winning fork
B. They are queued and retried automatically in the next block
C. They are discarded entirely, with no merge attempt
D. They are stored permanently in a separate "orphan ledger"

**M5.** Why can't an attacker safely modify a single already-buried block in the middle of a long-established chain?
A. Blocks are encrypted with a key only the original miner has
B. Each subsequent block contains a hash of its predecessor, so modifying a block changes its hash and breaks the chain of hash references in every later block
C. The Bitcoin protocol detects modified blocks instantly over the network
D. Blocks are digitally notarized by a trusted third party

## Hard

**H1.** The lecture explains that Bitcoin difficulty is adjusted so blocks appear roughly every 10 minutes. Why, per the lecture, is this interval not simply made much shorter (e.g. 10 seconds)?
A. Shorter intervals would require larger nonces that overflow the 32-bit field
B. Shorter intervals would make transaction fees mathematically impossible to calculate
C. Block propagation time across the network would start to rival the interval itself, wasting most mining effort on blocks that are already superseded by the time they're found
D. The Bitcoin protocol hard-codes exactly 10 minutes at the cryptographic level and cannot be changed without breaking all signatures

**H2.** A new peer's Bitcoin software is tricked (via a modified binary with a poisoned peer list) into connecting only to an attacker's machines. What does the lecture identify as a partial, but not complete, mitigation against this specific attack?
A. The attacker's network connection will time out automatically after a fixed period
B. Correct Bitcoin software has hashes of real historical blocks built in, so even an attacker-fed chain must agree with real history for a long initial stretch — but this only helps if the victim's software itself is genuinely unmodified
C. Bitcoin requires peers to be cryptographically signed by MIT before accepting connections
D. The victim's wallet automatically detects a fake chain because fake blocks always fail the proof-of-work check

**H3.** How does the lecture explain that all peers come to agree on the exact same mining difficulty (number of required leading zero bits), without any extra voting or communication?
A. Difficulty is fixed permanently at network launch, so there's nothing to agree on
B. A trusted central authority publishes the current difficulty periodically
C. Difficulty is a deterministic function computed over the blockchain's own already-agreed contents (e.g. block timestamps), so every peer looking at the same chain independently derives the identical value
D. Peers broadcast their locally-computed difficulty value and take the median of the last 100 received values

**H4.** Contrast this lecture's "wait for confirmations" transaction-safety model with Raft's majority-overlap safety property (Lecture 6). Which statement best captures the real difference?
A. They are mathematically identical — both provide an absolute, zero-probability-of-reversal guarantee once the condition is met
B. Raft's majority-overlap guarantee is an absolute mathematical certainty given a fixed server count; Bitcoin's confirmation-depth guarantee is a probabilistic one that only becomes practically certain as more confirmations accumulate
C. Bitcoin's guarantee is strictly stronger than Raft's because it accounts for malicious participants, which Raft does not
D. Raft provides no safety guarantee at all; only liveness

**H5.** Per the lecture, what is the one assumption the entire double-spending defense ultimately rests on?
A. That cryptographic hash functions can never collide
B. That the majority of a transaction's recipients will manually verify signatures
C. That most of the CPU/mining power in the system is controlled by non-malicious participants
D. That the Bitcoin core developers can intervene to reverse fraudulent transactions

## Very Hard

**VH1.** Suppose an attacker controls exactly 50.0% of total network hashpower (not 50%+1, but exactly half, with the rest held by honest miners who always extend the longest chain they see). Based on the lecture's reasoning about race dynamics, what is the most accurate characterization of the attacker's long-run ability to rewrite an arbitrarily deep, already-confirmed transaction?
A. The attacker succeeds with certainty on every attempt, since 50% ties the honest network exactly
B. The attacker has a non-trivial but less-than-certain chance of eventually catching up and overtaking any fixed lead, since the race is roughly an even contest, rather than a clearly losing one as with a minority share
C. The attacker has zero chance, since any share at or below 50% is defined as a minority in the lecture's terms
D. The outcome depends only on the number of confirmations, not on the attacker's hashpower share at all

**VH2.** The lecture notes that a handful of the largest real-world Bitcoin mining operations might together control a share "not that far from 50%." Combine this with the lecture's point about CPU power being an unforgeable resource (unlike IP addresses) to identify the real, hidden assumption this exposes.
A. That proof-of-work completely solves the Sybil-identity problem this lecture raises, with no remaining vulnerability of any kind
B. That unforgeability of the resource (CPU time) does not by itself guarantee decentralization of who owns that resource — the "most CPU power is honest" assumption can quietly fail even without any single party faking an identity, simply through market-driven concentration of real mining hardware ownership
C. That mining pools are illegal under the original Bitcoin design and therefore cannot occur in practice
D. That the 10-minute block interval mathematically prevents any single entity from exceeding 25% of network hashpower

**VH3.** A brand-new cryptocurrency, launched yesterday using Bitcoin's exact design, has very little honest mining power online yet. Combining this lecture's points about (a) why proof-of-work is secure only under an honest-majority assumption and (b) why new cryptocurrencies are described as "easy to shoot down," which boundary condition does this reveal about proof-of-work's security guarantee in general?
A. Proof-of-work's security is a fixed, timeless mathematical property independent of network size or age
B. Proof-of-work's security is fundamentally relative and dynamic — it depends on the real-world economic cost of acquiring majority hashpower *at the current moment*, which scales with a network's accumulated size/age, not on any property guaranteed by the algorithm itself
C. Proof-of-work only works for currencies with a fixed total coin supply, unlike this new currency
D. New cryptocurrencies are vulnerable only because they use weaker, non-SHA-256 hash functions

**VH4.** Combine the lecture's discussion of (a) peers needing to remember "every unspent transaction forever" and (b) the block-size/throughput ceiling, to identify the deepest structural tension this creates for Bitcoin's long-term scalability, beyond simply "it's slow."
A. There is no tension — storage and throughput are entirely independent problems with independent fixes
B. The requirement to retain a permanently-growing, globally-replicated authoritative state (to prevent double-spending of old coins) directly conflicts with the practical goal of keeping that same state cheap enough for ordinary peers to store and verify indefinitely, meaning scaling transaction volume also scales a cost every single honest participant must bear forever, not just a one-time engineering fix
C. The tension is resolved entirely by the proof-of-work difficulty adjustment mechanism, which automatically compresses old data
D. The tension only affects miners, never ordinary wallet-holding users, since wallets don't need the full history

**VH5.** The lecture states Bitcoin is "reasonably anonymous" against amateurs but not against determined adversaries, citing real-world identity leaks (e.g. shipping addresses). Combining this with the earlier point that transactions are permanently public on the chain, what is the deepest implication for someone relying on Bitcoin for privacy over a long time horizon?
A. Privacy risk is static and limited to the moment of each transaction, so old transactions become safer over time as attention moves on
B. Because the ledger is permanent and public, a single future deanonymization of one address can retroactively compromise the privacy of every past transaction linked to that address, not just future ones — privacy risk is cumulative and never resets
C. Using a new public key per transaction eliminates this risk completely and permanently, per the lecture
D. Only transactions above the high-value confirmation threshold (5-6 blocks) carry any privacy risk
