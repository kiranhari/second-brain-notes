---
title: "Chapter 5 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 5 quiz — answers

Quiz: [[Claude Notes/Books/System Design Interview/Practice/Chapter 5 - Quiz]].

## Medium

1. **B.** Consistent hashing exists specifically to prevent the rehashing storm that occurs under plain modulo hashing when the server count changes. (A), (C), (D) are unrelated problems this chapter does not address.

2. **B.** The lookup rule is: walk clockwise from the key's position until the first server is found. (A) describes the old modulo approach this chapter replaces. (C) and (D) are not how the ring works.

3. **B.** A virtual node is one of several points on the ring representing a single physical server, used to smooth out distribution. (A), (C), (D) describe unrelated concepts.

4. **B.** Only keys between the new server and the previous server clockwise get redistributed, moving to the new server. (A) describes the modulo-hashing failure mode this chapter fixes. (C) and (D) are not accurate.

5. **C.** The book's example uses SHA-1, with an output space from 0 to 2^160 - 1. (A), (B), (D) are real hash functions but not the one used in the book's example.

## Hard

6. **B.** Uneven partitions arise purely from where server hashes happen to land on the ring; this is a function of chance, not of the hash function being broken. (A) is false, the hash function is still deterministic. (C) and (D) are unrelated.

7. **C.** The book's cited research shows standard deviation decreases as virtual node count increases (roughly 10% at 100 vnodes, roughly 5% at 200). (A), (B), (D) contradict the cited data.

8. **B.** Only the removed server's own keys move, and they move to the next server clockwise from the removed server's position, the first server now encountered going clockwise from each of those keys. (C) reverses the direction; the lookup rule is always clockwise. (A) and (D) are false.

9. **D.** The chapter names Amazon's Dynamo, Apache Cassandra, Discord, Akamai's CDN, and Google's Maglev as the five systems. PostgreSQL's query planner is unrelated to consistent hashing and is not named in the chapter.

10. **B.** More virtual nodes means more ring entries, which costs more memory to store virtual-node metadata per server. (A), (C), (D) are not costs the chapter or community research names.

## Very Hard

11. **B.** Virtual node names map back to their real physical server; `s1_1` is one of server 1's virtual nodes, so the key belongs to server 1. (A) misreads the naming convention. (C) and (D) are fabricated.

12. **B.** As this chapter note's first-principles breakdown argues, virtual nodes do not alter the ring's fundamental locality-of-change property (that property exists even with a single point per server); they exist purely to reduce the variance in how evenly load distributes across servers, a tuning knob layered on top of a correctness guarantee the plain ring already provides.

13. **B.** Rendezvous hashing's reported cost is that lookup time scales with node count, since the algorithm must compute `hash(key, server)` against every single server on every lookup; at 5,000 nodes this was reported at roughly 7,300 microseconds, over 2,000 times slower than a ring lookup. (A), (C), (D) are not accurate descriptions of its real limitation.

14. **B.** Jump consistent hash fits this exact use case: it needs no stored state and achieves near-perfect balance, but its constraint is that it only supports adding or removing buckets at the end of a sequential range, matching a system that only ever grows. (A) rendezvous hashing needs no stored state either but does not have this same growth-only constraint as its defining trait, and its lookup cost grows with node count regardless of growth pattern. (C) Maglev requires stored state (the permutation table). (D) is the problem this whole chapter replaces.

15. **B.** Because virtual nodes mean several ring positions can map back to the same physical server, naively picking the first N ring positions clockwise could select fewer than N distinct physical machines, defeating the purpose of replicating data across N genuinely separate servers for fault tolerance. (A) is false precisely because virtual nodes break the one-position-per-server assumption. (C) and (D) are fabricated and unsupported by the chapter.
