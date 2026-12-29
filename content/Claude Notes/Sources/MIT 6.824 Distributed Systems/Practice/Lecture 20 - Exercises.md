---
title: "Lecture 20 — Exercises"
tags: [exercises, mit-6824, lecture20]
---

# Lecture 20 — Exercises

Applied, open-ended questions. See [[Lecture 20 - Blockstack]] for the full note. Answers: [[Lecture 20 - Exercises - Answers]].

1. **Trace the registration race.** Alice and Bob both want the name "SAT6824." Alice's registration transaction is submitted to the Bitcoin network at roughly the same real-world moment as Bob's, but Bitcoin's mining process ends up placing Alice's transaction in block 700,000 and Bob's in block 700,001. Walk through, step by step, how every honest Blockstack naming server resolves this conflict, and explain why no further communication between those servers is required to reach the same answer.

2. **Design a per-app permission.** You are extending the Blockstack browser to support a new untrusted app, a multiplayer chess game, that needs to read and write only its own game-state files, never the user's email or photos. Describe, in your own words, what the Blockstack browser needs to generate and hand to this app, and what specifically it must withhold from the app, referencing the key-management mechanism from section 12 of the note.

3. **Why can't Reddit's front page fit this model?** Using the "data that isn't owned by any single user" problem from section 6, explain concretely what would have to change about the decentralized architecture (not about Reddit) for a Reddit-style ranking algorithm to become expressible in it. Is your proposed fix still "decentralized" in the sense Zooko's triangle cares about?

4. **Evaluate a Certificate-Transparency-based alternative.** Suppose a classmate proposes replacing Bitcoin with Certificate Transparency (CT) logs for Blockstack's naming layer, pointing out that CT requires no mining and no cryptocurrency. Using the lecturer's own closing argument (section 13, point 1), explain the two specific capabilities Bitcoin provides that CT logs do not, and why both matter for a naming system specifically (not just "blockchains are better" in general).

5. **Design a storage-provider distrust test.** A user wants to verify, without trusting Gaia at all, that the "to-do list" data their to-do app just fetched is genuinely the latest version they themselves wrote, and not a stale or forged version served by a dishonest or compromised Gaia server. Walk through exactly what cryptographic check the app can perform using only information available from the naming layer, and explain what this check can and cannot detect (e.g., can it detect a *stale but genuine* old version being replayed?).

6. **Apply the key-recovery tradeoff to a non-blockchain system.** Pick a real system you use regularly that requires you to manage a secret (an SSH key, a password manager master password, an API key). Using section 12's framing, state explicitly which side of the "no recovery (secure, brittle) vs. some recovery (convenient, attackable)" tradeoff that system chose, and what the actual attack surface of its recovery mechanism (if any) is.
