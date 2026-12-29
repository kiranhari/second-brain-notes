---
title: "Chapter 3.4 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 3.4 — Quiz — Answers
Questions: [[Chapter 3.4 - Quiz]]

**M1. B.** A hash function's entire purpose is transforming a key into a usable array index within bounds. (A) describes sorting, unrelated. (C) describes only part of collision resolution (equality testing happens after hashing, not instead of it). (D) is fabricated.

**M2. B.** The book's stated contract: equal objects (per `equals()`) must produce equal hash codes — this is required for hashing-based lookup to work at all. (A) is the exact opposite of the requirement. (C) conflates object identity with logical equality (equals() may consider different objects equal). (D) contradicts the explicitly stated requirement.

**M3. B.** Average list length is always exactly N/M — a direct arithmetic consequence of total keys divided by total lists, true regardless of how keys happen to be distributed among the lists. (A), (C), (D) misstate this basic relationship.

**H1. B.** A non-prime M, especially a power of 2, means `k % M` depends only on a subset of the key's bits (e.g., only the low-order bits for M=2^k), so any structure in the ignored bits (common in area codes, IP addresses, and other non-random-by-history key sources) is completely lost, producing poor dispersion. (A), (C), (D) are all false or irrelevant claims.

**H2. B.** Proposition M's formulas show the average probe count climbing sharply as α→1 (both for hits and especially for misses/inserts), and a completely full table (α=1) makes a search miss loop forever (no null slot to terminate on) — the book caps operation at α≤1/2 specifically to stay in the regime where probe counts remain small (~1.5–2.5). (A), (C), (D) are fabricated or misattributed claims.

**H3. B.** Hashing's entire mechanism is designed to scramble keys into a uniform spread across table indices — by design, this destroys any notion of "what comes before/after" a given key in the table's physical layout, so answering an order-based query requires scanning every entry, with no shortcut. (A) is not actually the limiting factor (the key type could still be Comparable; hashing just doesn't use that interface). (C) is false — linear probing has exactly the same limitation as chaining. (D) is a fabricated and irrelevant constraint.

**V1. B.** This is a direct, real consequence of Assumption J being an unverified assumption rather than a guarantee: if an attacker can choose or predict inputs that collide under the actual hash function in use, they can force many keys into the same bucket or cluster, pushing that table's performance toward the chapter's worst-case bounds (`O(N)` per operation) rather than the expected-case bounds the book spends most of its analysis on — this is exactly the real-world "hash-flooding" denial-of-service class of vulnerability. (A) dismisses a documented real-world concern; (C) is false (standard hashCode() implementations are not designed to be cryptographically unpredictable); (D) incorrectly limits the concern to only one of the two schemes, when both rely on the same Assumption J.

**V2. A.** Proposition K describes chaining's *independent* buckets, where one bucket's length has no direct effect on any other bucket's length — concentration around N/M holds cleanly. Linear probing's clusters, by contrast, compete for the *same shared array space*: a cluster growing by one slot can encroach on or merge with a neighboring cluster, creating a feedback dynamic (longer clusters attract more growth) that chaining's independent-bucket model simply doesn't have — this is precisely why the book treats clustering in open addressing as a separate, more delicate phenomenon requiring Knuth's more intricate Proposition M analysis. (B), (C), (D) are all false or unsupported by the text.
