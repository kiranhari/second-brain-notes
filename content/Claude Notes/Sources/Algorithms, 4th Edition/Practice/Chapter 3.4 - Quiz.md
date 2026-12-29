---
title: "Chapter 3.4 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 3.4 — Quiz
Unit note: [[Chapter 3.4 - Hash Tables]] · Answers: [[Chapter 3.4 - Quiz - Answers]]

## Medium
**M1.** What does a hash function do?
A. Sorts keys into order
B. Converts a key into an array index in [0, M-1]
C. Compares two keys for equality only
D. Compresses the value, not the key

**M2.** What must be true if `a.equals(b)` is true for two objects?
A. `a.hashCode()` must differ from `b.hashCode()`
B. `a.hashCode()` must equal `b.hashCode()`
C. `a` and `b` must be the same object in memory
D. Nothing is required about hashCode()

**M3.** In separate chaining, what is the average length of each bucket's list?
A. Always N (total number of keys)
B. Always N/M, regardless of key distribution
C. Always M/N
D. Always 1

## Hard
**H1.** Why must the table size M be prime when using modular hashing (k % M) on keys with structured bit patterns (like IP addresses or area codes)?
A. Prime numbers are faster for the CPU to compute modulus with
B. A non-prime M (especially a power of 2) can cause only some of the key's bits to influence the result, producing poor dispersion for keys with non-random structure in the ignored bits
C. Java requires array sizes to be prime
D. It has no real effect; any M works equally well

**H2.** In LinearProbingHashST, why is load factor capped at 1/2 via resizing rather than allowed to approach 1?
A. Java throws an exception above 0.5
B. Per Proposition M, average probes for both hits and misses grow very large as α approaches 1, and at α=1 a search miss loops forever
C. 0.5 is an arbitrary convention with no mathematical basis
D. Separate chaining requires this, not linear probing

**H3.** Why can't a hash table efficiently support `floor()`/`ceiling()`/range queries?
A. Hash tables don't store the Comparable interface
B. Hashing deliberately scrambles keys to disperse them uniformly, destroying any relative-order information needed to answer order-based queries without scanning everything
C. Only separate chaining has this limitation; linear probing supports ordered operations
D. These operations require more memory than hash tables can allocate

## Very Hard
**V1.** Assumption J is described as "rarely fully verified" yet still foundational to the chapter's analysis. What is the practical implication of this for a client using an adversarially-chosen or attacker-controlled key set against a naive hash table implementation?
A. No implication — Assumption J is purely theoretical and doesn't affect real systems
B. If an attacker can predict or engineer collisions in the hash function, they can force many keys into one bucket/cluster, degrading that table's performance toward O(N) per operation — a real security concern (hash-flooding) despite "expected O(1)" analysis
C. This can never happen because Java's hashCode() is cryptographically secure
D. This only affects separate chaining, never linear probing

**V2.** Why does the book's Proposition K concentration result (list lengths cluster tightly around N/M) NOT contradict the existence of long clusters described later for linear probing?
A. They describe the same phenomenon in two different hash table designs; the "long clusters are more likely to grow" dynamic Proposition M's analysis addresses is specific to open addressing's single shared array, where one cluster's growth directly competes for the same space neighboring clusters need — a fundamentally different failure mode than chaining's independent per-bucket lists
B. Proposition K is wrong and has since been disproven
C. Separate chaining and linear probing use different definitions of "key," making the results incomparable
D. Long clusters only occur when Assumption J is violated, never under it
