---
title: "Lecture 18 — Quiz — Answers"
tags: [book-notes, practice, mit-6824, lecture18]
---

# Lecture 18 — Quiz — Answers

Questions: [[Lecture 18 - Quiz]]. Source note: [[Lecture 18 - Fork Consistency Certificate Transparency]].

## Medium

**M1. Correct answer: B.**
The lecture's opening framing (section 1) is explicit: closed systems (Raft, GFS, MapReduce, etc.) are run entirely by one mutually-trusting organization, so you can simply assume correctness; open systems have no single universally-trusted authority, so every participant must be prepared for every other participant to be dishonest. A is wrong — cryptography is used in both kinds of systems. C is wrong — scale isn't the defining distinction the lecture draws. D is wrong — fault tolerance (handling crashes) is a separate concern from trust (handling malice), and closed systems like Raft handle plenty of failures.

**M2. Correct answer: C.**
Section 4-5 of the note explain exactly this: there is no reliable, universally-trusted way to verify in advance whether a certificate request is legitimate (no single clearinghouse everyone trusts exists), so CT instead makes every issued certificate public, converting secret bogus issuance into publicly observable bogus issuance. A, B, and D all describe real or invented limitations but none is the lecture's actual stated reason.

**M3. Correct answer: B.**
Section 6 describes monitors precisely this way — they poll log servers and compare against what they independently already know is correct for names they care about. A confuses monitors with CAs. C confuses CT with TLS encryption itself (a separate mechanism). D is false — CAs continue to exist and issue certificates under CT; CT adds an auditing layer on top, it doesn't replace CAs.

**M4. Correct answer: C.**
Section 7 defines the STH exactly this way: the signed Merkle root, representing an unforgeable commitment to one exact log. A describes a root-certificate store, not an STH. B confuses the log server's signing key with a CA's certificate-issuing key (different purposes). D describes a revoked certificate, an unrelated mechanism.

**M5. Correct answer: B.**
Section 8 states this directly: forging a false inclusion proof would require finding a hash collision, which is assumed infeasible for practical purposes. A is false — the whole point of inclusion proofs is to avoid downloading the full log. C and D describe mechanisms not discussed in the lecture at all.

## Hard

**H1. Correct answer: B.**
Section 10 draws exactly this distinction: legitimate growth always has the older log as a strict prefix of the newer one; a genuine fork produces two logs where neither is a prefix of the other. A is too strong — different STHs alone are ambiguous until a consistency proof is checked. C and D are fabricated conditions not mentioned anywhere in the lecture.

**H2. Correct answer: B.**
Section 11 states this is precisely the purpose of requiring a consistency proof before accepting a new STH — without it, a log server could fork a victim then quietly "heal" them back onto the real log, erasing the evidence (the browser would stop holding a divergent STH it could contribute to gossip). A and C invent unrelated bandwidth/dependency claims. D is a real TLS behavior but unrelated to this specific mechanism.

**H3. Correct answer: B.**
Section 12 explains this directly: because monitors check *all* accepted logs, a bogus certificate appearing in even one accepted log will be caught by whichever monitor is watching that name, regardless of what other logs contain. A overstates the lecture's own acknowledged (but different) limitation — that detection takes time, not that it's unsafe by design. C is false — CT specifically supplements chain-of-trust verification; it doesn't replace it. D contradicts section 12's explicit statement that there are "at least dozens" of log servers in real deployments.

**H4. Correct answer: A.**
Sections 8 and 10 define these as two genuinely distinct proofs with distinct purposes: membership-at-a-position vs. prefix-relationship-between-two-whole-logs. B, C, and D all invent distinctions not supported by the lecture (both proof types are, in fact, produced and checked using signed STHs; consistency proofs are used in both gossip and ordinary browser operation per section 11, not just gossip).

**H5. Correct answer: C.**
Section 9 and the closing synthesis (section 13, point 3) make this explicit: without gossip (communication between independent parties), a fork that only one victim ever sees has no path to being exposed — the cryptography alone produces a proof structure, but nobody triggers the comparison that would reveal the fork. A contradicts the lecture's own stated reasoning (inclusion proofs alone only prove membership, not absence of a fork). B and D are unrelated to the mechanism in question; revocation and monitor necessity are separate topics.

## Very Hard

**VH1. Correct answer: B.**
This directly follows the first-principles breakdown's Claim 2, boundary condition #5: fork consistency's guarantee is conditional on eventual communication/comparison. An isolated victim who is prevented from ever gossiping outside the attacker's control never triggers the comparison that would expose the fork, so the cryptographic machinery, while technically intact, provides that specific victim no practical protection. A overstates the guarantee as preventive rather than detective. C and D are fabricated conditions/claims not supported by the note.

**VH2. Correct answer: B.**
The supplementary SUNDR section and the first-principles breakdown's Claim 1 boundary condition converge on exactly this point: both CT's fork consistency and SUNDR's fork consistency are detection mechanisms that only function once the forked parties (or their proxies, e.g. monitors) actually compare notes — communication is the load-bearing, not-purely-cryptographic ingredient in both. A, C, and D invent mechanisms (arbitration, voting quorums, hash-collision claims) not described in either the CT lecture or the SUNDR supplement.

**VH3. Correct answer: B.**
The first-principles breakdown's Claim 1 explicitly separates this from signature forgery: an attacker attempting to substitute a different leaf value while preserving the exact same published STH needs the new content, when hashed up through the tree, to produce an identical root hash to the original — a hash collision, assumed computationally infeasible regardless of who controls any signing key. A misdiagnoses the attack as a signature problem; the signature isn't being forged, the underlying data is being swapped while trying to preserve the (unrelated) hash output, which is the actually-hard part. C and D misstate which proof mechanism is relevant — the attack is about hash preimage/collision resistance on the tree structure itself, independent of whether any proof is ever regenerated.

**VH4. Correct answer: B.**
Section 12 states the social/governance mechanism directly (browser vendors decide who stays on the accepted list based on "convincing explanations"), and the first-principles breakdown's Claim 1 boundary condition names the underlying reason: CT's guarantee is retrospective — it produces evidence, not an automatic remedy — so some actual decision-maker has to act on that evidence, and in practice that's a small number of browser vendors. A, C, and D invent unrelated technical monopolies not discussed in the lecture; the lecturer is explicit that the power is organizational/list-curation power, not a cryptographic capability unique to browser vendors.
