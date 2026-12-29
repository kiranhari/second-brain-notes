---
title: "Lecture 19 — Quiz — Answers"
tags: [book-notes, practice, mit-6824, lecture19, answers]
---

# Lecture 19 — Quiz — Answers

Answer key for [[Lecture 19 - Quiz]].

## Medium

**M1. B.** The lecture is explicit: in a worldwide system there's "unlikely to be any single entity that everyone trusts," using the US government as the running example of an entity other countries' citizens wouldn't trust. (A) speed, (C) hacking, and (D) regulation are never the lecture's stated reason.

**M2. C.** Proof-of-work specifically requires real CPU time — "it requires a lot of CPU time to produce a new block... essentially proves that you control a real live CPU." (A), (B), and (D) are all things an attacker *can* cheaply fake or avoid, which is exactly why they wouldn't work as the scarce resource.

**M3. B.** The nonce is the only field miners can freely vary; they brute-force it until the resulting block hash has enough leading zeros. (A) is a separate field ("current time"), (C) and (D) are not described as the nonce's role at all.

**M4. C.** The lecture is explicit: "there's no attempt in the sort of blockchain system itself to try to carry over these transactions... there's no attempt to kind of directly merge the two forks" — losing-fork transactions simply vanish and must be resubmitted if still desired. (A) and (B) directly contradict this; (D) invents a mechanism never described.

**M5. B.** Each block's hash is referenced by the next block; changing an old block's content changes its hash, breaking the reference chain for every subsequent block — the attacker would have to re-mine everything forward from that point. (A), (C), and (D) describe mechanisms the lecture never mentions.

## Hard

**H1. C.** The lecture's stated reason is specifically about propagation time versus block interval: shortening the interval toward the time it takes to flood a block to the whole network would cause most peers to waste most of their mining effort on blocks already superseded. (A) and (D) are fabricated technical claims; (B) misstates the actual concern (fees are about transaction value, not interval length).

**H2. B.** The lecture's own stated partial mitigation is built-in hashes of real historical blocks, explicitly caveated: "if you download absolutely wrong software modified by the attacker then there's just nothing Bitcoin can do to help you." (A), (C), and (D) are not mechanisms the lecture describes.

**H3. C.** The lecture explains peers "are all looking at the same blockchain... Bitcoin just defines a deterministic function that takes the current blockchain as its argument" (using recent block timestamps) to compute difficulty — no voting or extra communication needed, because everyone computes the same function over the same already-agreed data. (B) and (D) invent mechanisms not in the lecture; (A) is false — difficulty does change.

**H4. B.** This is the key cross-lecture distinction: Raft's majority-overlap (Lecture 6) is a mathematical certainty given a known, fixed server count (any two majorities of more-than-half must overlap — pure arithmetic). Bitcoin's confirmation-based safety is fundamentally probabilistic — deeper confirmations make reversal exponentially less likely but never literally impossible. (A) falsely equates the two; (C) mischaracterizes the comparison; (D) is simply false, Raft does provide safety guarantees.

**H5. C.** The lecture states this directly: "if most of the participants or most of the CPU power in the system is controlled by non-malicious people then most of the new blocks will be found by non-malicious people... that's the key to the double-spending defense." (A), (B), and (D) are not the load-bearing assumption the lecture identifies.

## Very Hard

**VH1. B.** At exactly 50%, the race between the attacker and the honest network is an unbiased random walk (not a biased one favoring either side), so unlike a strict minority (whose deficit grows in expectation the longer the race runs), the attacker's chance of eventually overtaking any fixed lead does not shrink toward zero as the race lengthens — it remains a genuine, non-trivial probability, though not a certainty either. This directly follows from the lecture's framing that the honest side's advantage (and thus the attacker's disadvantage) comes specifically from the honest side having a *majority* — remove that majority margin entirely and the asymmetry driving VH-exercise-4's "exponentially shrinking" result for minority attackers disappears. (A), (C), and (D) all misstate the actual probabilistic mechanics.

**VH2. B.** The lecture's own security case (section 5/9) rests entirely on CPU time being unforgeable *per unit*, but says nothing that guarantees *who* ends up owning most of that unforgeable resource — real-world capital concentration (a few large, well-funded mining operations) can erode the "most power is honest" assumption through ordinary market dynamics, with zero identity-faking involved. This is precisely the gap the lecturer flags when worrying aloud about the largest miners' combined share approaching 50%. (A) overclaims proof-of-work's completeness; (C) is factually wrong (mining pools are a real, legal, common Bitcoin phenomenon); (D) invents a nonexistent mathematical guarantee.

**VH3. B.** The lecture's "easy to shoot down" comment about new cryptocurrencies, combined with "once Bitcoin grew big... expensive for an attacker to assemble more CPU power," reveals that proof-of-work's security is not a fixed algorithmic property at all — it's a *relative, economic* guarantee that scales with how much real-world capital investment (accumulated over time, as a network grows) an attacker would need to overcome right now. The same algorithm is weak on day one and strong after a decade of accumulated honest investment. (A) directly contradicts this; (C) and (D) invent irrelevant mechanisms.

**VH4. B.** The lecture's "remember every unspent transaction forever" (to prevent double-spends no matter how old the coin) and its throughput/block-size ceiling are not independent problems — together they mean that any attempt to scale transaction volume also permanently scales the storage/verification burden every single honest peer must carry forever, not a one-time cost. This is a structural tension between "more capacity" and "cheap enough for ordinary participants to keep verifying independently," which is exactly why the lecture says Bitcoin "could not run the entire financial system of the world... as it exists today." (A) denies a real tension the lecture itself raises; (C) and (D) invent mechanisms/exemptions the lecture never describes (lightweight wallets still rely on full nodes existing somewhere to maintain the state).

**VH5. B.** Because the blockchain is permanent and fully public, any future deanonymization event (a shipping address leak, an exchange KYC record, a clustering analysis breakthrough) doesn't just compromise privacy going forward — it retroactively exposes every past transaction tied to that now-identified address, since all of that history was sitting in public view the entire time, simply unlinked to a name until that one link is found. This makes privacy risk cumulative and one-directional (toward less privacy over time), never resettable. (A) is the opposite of the real dynamic; (C) overstates what fresh-key-per-transaction actually achieves (it raises the bar, per the lecture, but doesn't eliminate determined-adversary tracking); (D) invents a threshold-based exemption the lecture never states.
