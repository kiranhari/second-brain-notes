---
title: "Lecture 20 — Quiz — Answers"
tags: [quiz, answers, mit-6824, lecture20]
---

# Lecture 20 — Quiz — Answers

Questions: [[Lecture 20 - Quiz]]. Full note: [[Lecture 20 - Blockstack]].

## Medium

**M1. B — Uniqueness/global meaning, human-readability, and decentralization.**
This is the exact definition of Zooko's triangle from section 8. (A) describes distributed-systems performance tradeoffs unrelated to naming. (C) is the CIA security triad, a different framework entirely. (D) lists real Bitcoin design parameters but not a naming-system property triangle.

**M2. B — A single, globally agreed, ordered, timestamped log that hidden registration records can ride inside.**
Section 9: Bitcoin's chain gives Blockstack ordering and immutable timestamping "for free." (A) describes Gaia's job, not Bitcoin's. (C) describes the Blockstack browser's job. (D) is false — Blockstack explicitly lacks SQL-style query power, per section 6.

**M3. B — It is an address with no known private key, so registration fees paid to it are permanently destroyed.**
Section 11: the burn address provably destroys fees to deter spam/squatting, it does not fund Blockstack itself. (A) is the plausible-sounding wrong answer — the whole point is that *nobody* collects the fee. (C) and (D) describe unrelated mechanisms (key recovery and zone records).

**M4. B — Resolving an on-chain hash to the full zone-record content that is too large to store directly on-chain.**
Section 11: Atlas is purely a hash-to-zone-record resolution layer. (A) is Bitcoin miners' job. (C) is the Blockstack browser's job. (D) is the client app's job.

**M5. B — Because the ranking depends on data that isn't owned by any single user, and there's no natural place for it to live.**
Section 6: this is the "data that isn't owned by any single user" puzzle, distinct from a performance problem. (A) and (C) misattribute the issue to performance/speed, which the lecture treats as a separate, lesser concern (section 5). (D) is unrelated to the actual argument.

**M6. B — It is a trusted local program that holds the user's master private key and mints per-app derived keys.**
Section 12, directly. (A) is a plausible-sounding distractor since "browser" suggests a general web browser, but the lecture specifically describes a narrower, trust-boundary-enforcing program. (C) and (D) describe the naming servers and miners respectively.

## Hard

**H1. C — The attacker's registration is rejected by every honest server, because every server independently replays the same single ordered chain and sees Alice's valid registration first.**
Section 9's core mechanism: no coordination between servers is needed because they're all computing the same deterministic function (first-come-first-served) over the same input (the ordered chain). (A) is wrong — Blockstack enforces exclusivity, not ambiguity. (B) inverts the actual rule (it's first-come, not most-recent). (D) is wrong — the rule resolves the conflict deterministically rather than voiding both.

**H2. B — If all application logic runs on a user-editable client, any scheme that reveals another user's private bid for comparison can be defeated by a user modifying their own client to leak it.**
Section 6, the eBay puzzle: the root cause is specifically that client-side code is user-editable, not a limitation of cryptography or storage per se. (A), (C), and (D) are all technically-flavored distractors that don't match the lecture's actual argument, which is about trust in client-side code, not about data types or storage capabilities.

**H3. B — CT logs have no mechanism forcing independently-run logs to agree on a single global order, and no natural way to charge a registration fee.**
Section 13, point 1: this is the lecturer's own two-part explicit reasoning. (A) is factually wrong (CT logs are often publicly queryable, e.g. via crt.sh). (C) and (D) are not claims the lecture makes and are not the actual crux of the argument (which is about ordering/fee mechanisms, not speed or energy use).

**H4. B — Because the name carries no verified semantic content beyond "whoever registered it first," yet its readable form visually suggests a specific affiliation or identity.**
Section 10: this is the "deceptive-looking names" point — the mismatch between apparent and actual meaning is the issue, not a technical registration rule. (A) is false — such names register the same as any other string. (C) and (D) are unrelated fabricated distractors.

**H5. C — "No recovery" avoids reintroducing an attackable recovery channel at the cost of permanent lockout on key loss; "some recovery" avoids permanent lockout at the cost of a new attack surface.**
Section 12's explicit tradeoff framing. (A) is false — the choice is about recovery policy, not encryption strength. (B) inverts the tradeoff (no-recovery is actually less convenient, not more). (D) is false — both approaches still require private keys; the difference is only about what happens when one is lost.

## Very Hard

**V1. B — A substantial, independent user base willing to mine/secure the new chain and to treat its token as having real economic value, since the lecture's claim is that permissionless blockchains need an attached currency to make their ordering/fee mechanisms economically meaningful.**
Section 13's broader claim generalizes beyond "Bitcoin specifically" to "some real, valuable attached currency generally" — simply having *a* blockchain with *a* token isn't sufficient if nobody treats that token as economically meaningful, since the security of proof-of-work ordering and the deterrent effect of burn-address fees both depend on the token actually having value people don't want to lose. (A) contradicts the lecture's central claim. (C) and (D) are not implications the lecture draws.

**V2. B — It guarantees "whoever registers first keeps it forever, no appeal," lacking any dispute-resolution/arbitration mechanism that real-world systems (trademarks, domain disputes) provide.**
This is First-Principles Breakdown Claim 1, point 4 in the note, directly. (A), (C), and (D) describe properties unrelated to the specific "harsher guarantee" point the breakdown makes about the *absence of appeal*, which is the crux of the claim.

**V3. B — Because the average user still trusts some cloud storage provider, still runs client app code they can't audit, and now also bears sole, unaided responsibility for a private key whose loss is unrecoverable — trading one set of risks for a different, not obviously smaller, set.**
This synthesizes First-Principles Breakdown Claim 2 (sections and points 2-5) with section 13 point 3 directly — the strongest version of the argument requires combining *both* the trust-surface analysis and the key-management brittleness, not just one or the other. (A), (C), and (D) are fabricated technical claims the lecture never makes.

**V4. B — Introduce a trusted server/intermediary component to validate and compare private bids without exposing them to user-editable client code — this reintroduces a centralized point of trust the original architecture was designed to avoid.**
Section 6's explicit conclusion: this class of problem "would need an additional trusted server component bolted back on, re-introducing exactly the kind of centralized trust the architecture was trying to escape." (A) is a plausible-sounding but wrong answer — encrypting to one party still requires that party to be trusted to decrypt and judge honestly, which is itself a trusted-intermediary dependency, and doesn't resolve the client-editability problem for the *comparison* step. (C) and (D) both destroy bid privacy entirely, which defeats the premise of the question.
