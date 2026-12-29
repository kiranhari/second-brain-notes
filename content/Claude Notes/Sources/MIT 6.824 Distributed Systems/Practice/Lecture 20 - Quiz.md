---
title: "Lecture 20 — Quiz"
tags: [quiz, mit-6824, lecture20]
---

# Lecture 20 — Quiz

Multiple choice, no answers here (spoiler-free). See [[Lecture 20 - Blockstack]]. Answers: [[Lecture 20 - Quiz - Answers]].

## Medium

**M1.** What does Zooko's triangle claim is hard to achieve simultaneously in a naming system?
A. Low latency, high throughput, and strong consistency
B. Uniqueness/global meaning, human-readability, and decentralization
C. Confidentiality, integrity, and availability
D. Mining difficulty, block size, and transaction fees

**M2.** In Blockstack, what specifically does the Bitcoin blockchain provide?
A. The actual storage of users' key-value data
B. A single, globally agreed, ordered, timestamped log that hidden registration records can ride inside
C. The per-app derived private keys used by untrusted client applications
D. A built-in SQL-style query interface for application developers

**M3.** What is the role of a "burn address" in Blockstack's name-registration fee mechanism?
A. It is the address that collects all registration fees for the Blockstack company
B. It is an address with no known private key, so registration fees paid to it are permanently destroyed
C. It is the address used to recover a lost master private key
D. It is the storage location where a user's zone record is kept

**M4.** What is the "Atlas" component's specific job in Blockstack's architecture?
A. Mining new Bitcoin blocks
B. Resolving an on-chain hash to the full zone-record content that is too large to store directly on-chain
C. Holding the user's master private key
D. Running the untrusted third-party client application

**M5.** Why does the lecture argue that a Reddit-style front-page ranking algorithm is awkward to support in the generic decentralized architecture?
A. Because ranking algorithms require too much CPU for a client device
B. Because the ranking depends on data that isn't owned by any single user, and there's no natural place for it to live
C. Because Bitcoin transactions are too slow to support real-time ranking updates
D. Because public keys cannot be used to sign ranking data

**M6.** What is the Blockstack browser's specific purpose, per the lecture?
A. It is a general-purpose web browser for viewing any website
B. It is a trusted local program that holds the user's master private key and mints per-app derived keys
C. It is the server that resolves names to public keys
D. It is the component that mines new blocks containing registration records

## Hard

**H1.** A user registers the name "ALICE01" in block 500,000. An attacker later submits a transaction in block 500,050 also claiming "ALICE01" for their own public key. According to the first-come-first-served rule, what happens, and why does every honest Blockstack server agree on the outcome without additional coordination?
A. Both registrations are accepted, and the name resolves to whichever server you ask
B. The attacker's registration overwrites Alice's, since blockchains always favor the most recent valid transaction
C. The attacker's registration is rejected by every honest server, because every server independently replays the same single ordered chain and sees Alice's valid registration first
D. Neither registration is accepted, since a conflict was detected

**H2.** The lecture's eBay/secret-bid puzzle argues that the generic decentralized architecture struggles with auction-style bid comparison. What is the precise underlying reason, as the lecture frames it?
A. Public-key cryptography cannot represent numeric bid values
B. If all application logic runs on a user-editable client, any scheme that reveals another user's private bid for comparison can be defeated by a user modifying their own client to leak it
C. Bitcoin transactions cannot be used to store bid amounts
D. Storage services like Gaia do not support numeric data types

**H3.** A classmate argues Certificate Transparency (CT) could fully replace Bitcoin as Blockstack's ordering layer. Per the lecture's own assessment, what is the strongest reason this substitution is likely to fail?
A. CT logs are proprietary and cannot be queried by third parties
B. CT logs have no mechanism forcing independently-run logs to agree on a single global order, and no natural way to charge a registration fee
C. CT logs are slower to update than Bitcoin blocks
D. CT requires more energy than Bitcoin's proof-of-work mining

**H4.** Why does the lecture argue that a human-readable-looking Blockstack name (e.g., something resembling an email address) can be actively *misleading*, not just unhelpful?
A. Because such names are technically invalid under Blockstack's registration rules
B. Because the name carries no verified semantic content beyond "whoever registered it first," yet its readable form visually suggests a specific affiliation or identity
C. Because readable names always cost more in registration fees
D. Because readable names cannot be resolved by Atlas

**H5.** What distinguishes the "no recovery" key-management choice (as Blockstack makes) from a "some recovery" choice (as many mainstream systems make), per section 12 of the note?
A. "No recovery" systems use stronger encryption algorithms
B. "No recovery" is more convenient for users but less secure; "some recovery" is the opposite
C. "No recovery" avoids reintroducing an attackable recovery channel at the cost of permanent lockout on key loss; "some recovery" avoids permanent lockout at the cost of a new attack surface
D. "No recovery" systems do not require users to have private keys at all

## Very Hard

**V1.** Suppose Blockstack switched its ordering layer from Bitcoin to a brand-new, purpose-built blockchain with its own native cryptocurrency, used only to pay registration fees and secure mining. Based on the lecture's broader claim in section 13, what would this new design most likely still require to function as well as the Bitcoin-based version, and why?
A. Nothing — any blockchain works equally well regardless of whether it has an attached currency
B. A substantial, independent user base willing to mine/secure the new chain and to treat its token as having real economic value, since the lecture's claim is that permissionless blockchains need an attached currency to make their ordering/fee mechanisms economically meaningful
C. A central company to guarantee the chain's security, defeating the purpose of decentralization
D. Nothing beyond switching the programming language used to implement it

**V2.** The note's First-Principles Breakdown (Claim 1) argues that "decentralized unique naming" via Blockstack really means something narrower than ordinary human naming conventions. What is that narrower guarantee, and what real-world naming mechanism does it explicitly lack an equivalent of?
A. It guarantees names are short and memorable, lacking only international character support
B. It guarantees "whoever registers first keeps it forever, no appeal," lacking any dispute-resolution/arbitration mechanism that real-world systems (trademarks, domain disputes) provide
C. It guarantees names are free of cost, lacking only speed of registration
D. It guarantees anonymity, lacking only encryption

**V3.** Combining the lecture's key-management discussion (section 12) with the lecture's assessment of whether Blockstack is "better for users" (section 13, point 3): construct the strongest single argument for why an *average, non-technical* user's overall practical privacy/security position might not clearly improve under Blockstack compared to a conventional centralized website, even though Blockstack's architecture is structurally more decentralized.
A. Because Blockstack's cryptography is mathematically weaker than standard TLS
B. Because the average user still trusts some cloud storage provider, still runs client app code they can't audit, and now also bears sole, unaided responsibility for a private key whose loss is unrecoverable — trading one set of risks for a different, not obviously smaller, set
C. Because Blockstack requires users to personally mine Bitcoin
D. Because Blockstack transmits data in plaintext by default

**V4.** A startup wants to build an eBay-style sealed-bid auction on top of a Blockstack-like architecture while preserving bid privacy until the auction closes. Based on the lecture's own conclusion about this exact problem class, which design change is necessary, and what decentralization property does it necessarily sacrifice?
A. Encrypt all bids with the auction house's public key and decrypt only at the end — this requires no trusted party and preserves full decentralization
B. Introduce a trusted server/intermediary component to validate and compare private bids without exposing them to user-editable client code — this reintroduces a centralized point of trust the original architecture was designed to avoid
C. Store all bids in plaintext on Gaia and rely on social norms not to look — this requires no technical change at all
D. Require every bidder to publish their bid immediately upon submission — this preserves decentralization and privacy simultaneously
