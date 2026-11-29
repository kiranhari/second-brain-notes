---
title: "Chapter 8 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 8 quiz — answers

Quiz: [[Chapter 8 - Quiz]].

## Medium

1. **B.** The book states exactly these two requirements: every longURL hashes to one hashValue, and every hashValue maps back to its longURL. (A), (C), and (D) are not properties the book requires.

2. **B.** 62^7 is about 3.5 trillion, comfortably above the 365-billion 10-year projection. (A), (C), and (D) are not the book's actual reasoning.

3. **A.** A 301 (permanent) redirect gets cached by the browser, so future visits go straight to the long URL, skipping the shortening service. (B), (C), and (D) misdescribe redirect behavior.

4. **B.** The book moves from an in-memory hash table (acknowledged as not scalable) to a relational database table with those three columns. (A) is the rejected naive approach, (C) and (D) are not part of the design.

5. **C.** Base62 conversion encodes an already-unique ID, so collisions are structurally impossible; hash-based approaches must detect and resolve collisions after the fact. (A) is false, base62 output length can vary with ID size. (B) is backwards, base62 requires an ID generator. (D) is unrelated.

## Hard

6. **B.** Since 301s get cached by browsers, most repeat visits never reach the shortening service again, so server-side click analytics (which rely on seeing every click) become unreliable. (A), (C), (D) are unrelated to redirect type.

7. **B.** A Bloom filter speeds up checking whether a candidate shortURL already exists before paying for a full database lookup, specifically needed by the hash-based strategy's expensive existence check. (A), (C), (D) misdescribe what a Bloom filter does.

8. **B.** The system checks whether the longURL already exists; since it does, it returns the existing shortURL and does not create a new one. (A), (C), (D) contradict the chapter's explicit shortening flow.

9. **A.** The book explicitly states Chapter 7's generator already solves this hard problem (global uniqueness in a distributed environment), so reusing it avoids re-solving an already-solved problem. (B), (C), (D) are not real reasons the book gives.

10. **C.** Base62-encoded length can grow as the underlying ID (a growing counter) grows larger; a hash-plus-collision-resolution shortValue, by contrast, is truncated to a fixed length (7 characters) regardless of how large the underlying hash output is. (A), (B), (D) misstate this relationship.

## Very Hard

11. **B.** Hash-plus-collision-resolution needs an explicit detect-and-retry loop (append a predefined string, rehash, recheck) because collisions are possible with this strategy; base62 conversion never needs this, since its uniqueness is structural, not probabilistic.

12. **B.** With reads vastly outnumbering writes, the caching layer on the read path becomes the dominant factor in overall system performance, since nearly every request is now a read that should ideally be served from cache rather than the database; the hash-function choice (A) matters comparatively less, since it only affects the much rarer write path.

13. **A.** A reversible (one-to-one) permutation is a bijection: every distinct input maps to exactly one distinct output, and no two different inputs ever map to the same output, so uniqueness among IDs is fully preserved through the permutation step, unlike a hash function, which is not guaranteed to be one-to-one and can genuinely produce the same output for different inputs.

14. **B.** Since the hot-path redirect lookup is always keyed by shortURL (not longURL), sharding by shortURL (or a hash of it, reusing Chapter 5's consistent hashing) means a redirect lookup only ever needs to query the one shard holding that specific shortURL, matching the book's existing cache-then-database read path with no added cross-shard complexity.

15. **A.** Because this chapter's design performs no uniqueness re-check at the point of writing a new shortURL (it trusts the ID generator entirely), a duplicate ID would either silently overwrite an existing row or cause a database-level conflict error, depending on whether shortURL is enforced as a unique key, since nothing in the described flow independently detects or resolves such a collision.
