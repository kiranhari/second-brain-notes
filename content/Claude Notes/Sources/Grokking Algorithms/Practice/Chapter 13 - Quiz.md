---
title: "Chapter 13 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 13 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 13 - Where to Go Next]]. No answers here — see [[Chapter 13 - Quiz - Answers]].

## Medium

**M1.** What kind of value does linear regression predict?
A. A categorical label (e.g., "cat" or "dog")
B. A continuous numeric value
C. A boolean yes/no answer
D. A sorted list of items

**M2.** In an inverted index, what does each hash table key represent?
A. A document ID
B. A word
C. A page's total word count
D. A user's search query

**M3.** What does the Fourier transform do to a signal, according to the chapter's own analogy?
A. It decomposes the signal into its individual constituent frequencies
B. It compresses the signal by discarding half its data randomly
C. It encrypts the signal so only the intended recipient can read it
D. It sorts the signal's frequencies from loudest to quietest

**M4.** Which statement correctly describes a Bloom filter's error behavior?
A. False positives and false negatives are both possible
B. False positives are possible; false negatives are impossible
C. False negatives are possible; false positives are impossible
D. Neither false positives nor false negatives are possible

**M5.** In a min heap, where is the smallest value always located?
A. At a leaf node
B. At the root
C. At the second-to-last level
D. It can be anywhere; min heaps don't guarantee a location

## Hard

**H1.** A company adds a second CPU core to a job and expects roughly double the speed, but sees only a small improvement. Which concept from the chapter best explains why?
A. Big O notation doesn't apply to parallel algorithms
B. Amdahl's law — the speedup is capped by how much of the total time the parallelized portion actually represented
C. The job must have a bug, since more cores always means proportionally more speed
D. CPU cores can only be used for Fourier transforms, not generic tasks

**H2.** What is the core mechanical reason both sides of a Diffie–Hellman exchange arrive at the identical shared secret?
A. They both send their private keys to each other over an encrypted channel first
B. The combining operation is commutative in the exponent, so applying each side's private exponent in either order yields the same result
C. A trusted third-party server computes the shared secret and distributes it to both sides
D. The shared secret is simply the sum of both public keys

**H3.** Which best describes the difference between a Bloom filter and HyperLogLog?
A. They solve the same problem; HyperLogLog is just a faster Bloom filter
B. A Bloom filter tests set membership for a specific item; HyperLogLog estimates the number of distinct items in a set
C. HyperLogLog tests set membership; a Bloom filter estimates cardinality
D. Both are cryptographic primitives used for key exchange

**H4.** Why is a singly linked list a poor fit for binary-search-style halving, while a min heap's array-backed implementation supports O(log n) extract-min efficiently?
A. Linked lists can't be sorted at all
B. A min heap's extract-min only needs to fix a bounded path from root to leaf (tree height), not locate an arbitrary middle element requiring sequential traversal
C. Min heaps don't actually achieve O(log n); that claim is incorrect
D. Linked lists and heaps are mathematically identical in every performance respect

**H5.** What specifically makes locality-sensitive hashing (e.g., Simhash) different from a typical cryptographic hash function like SHA-256?
A. Simhash produces a shorter output than SHA-256
B. Simhash produces similar hashes for similar inputs, while SHA-256 produces unrelated-looking hashes for even a one-character input change
C. Simhash is only usable for numeric data, not text
D. SHA-256 is locality-sensitive, and Simhash is locality-insensitive

## Very Hard

**V1.** Ephemeral Diffie–Hellman generates a fresh private key for every connection. What property does this specifically provide, in modern TLS terminology?
A. Faster handshake speed compared to static keys
B. Forward secrecy — compromising one connection's key doesn't expose any other connection's traffic
C. Guaranteed protection against all future quantum computing attacks
D. Elimination of the need for any public-key cryptography at all

**V2.** The chapter states that all of the book's earlier graph algorithms (shortest path, minimum spanning tree, greedy/knapsack-style problems) could in principle be solved via linear programming instead. What is the most accurate characterization of this relationship?
A. Linear programming is a narrower, less capable framework than any single graph algorithm
B. Linear programming is a more general optimization framework; the book's graph/greedy algorithms are specialized, typically faster solutions to specific cases that linear programming could also solve
C. Graph algorithms and linear programming solve entirely unrelated classes of problems with no overlap
D. Linear programming can only be applied to the shirts-and-totes manufacturing example, not to graph problems

**V3.** A Bloom filter configured with too few hash functions and too small a bit array, relative to the number of items inserted, will primarily suffer from which problem?
A. An increased false negative rate, causing it to wrongly report "definitely not present" for items that were actually added
B. An increased false positive rate, since more items sharing the same limited bit positions makes "probably present" wrongly trigger more often
C. It will stop supporting insertions entirely once the array is full
D. It becomes cryptographically insecure and can be reverse-engineered to recover original items

**V4.** You're told that Algorithm X is O(n log n) and used for distributed batch processing by reading/writing intermediate results to disk between every stage, while Algorithm Y achieves similar results but keeps intermediate data in memory across an optimized execution graph. Based on this chapter's own map/reduce discussion and its real-world evolution, which pairing is most accurate?
A. X describes classic Hadoop MapReduce; Y describes Apache Spark's in-memory model
B. X describes Apache Spark; Y describes classic Hadoop MapReduce
C. Both X and Y describe the exact same underlying system under different names
D. Neither X nor Y has anything to do with the map/reduce pattern described in this chapter

**V5.** Why does Diffie–Hellman alone (without an additional authentication layer, such as certificates) fail to protect against a man-in-the-middle attacker who can intercept and relay all traffic between client and server?
A. It doesn't — Diffie–Hellman alone cryptographically guarantees you know who you're talking to
B. The attacker could run the entire exchange twice, once impersonating the server to the client and once impersonating the client to the server, deriving two separate valid shared secrets with each party none the wiser
C. Diffie–Hellman is only vulnerable to quantum attacks, not man-in-the-middle attacks
D. Man-in-the-middle attacks are only possible against symmetric encryption, not key exchange protocols
