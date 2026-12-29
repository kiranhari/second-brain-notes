---
title: "Chapter 13 — Where to Go Next"
book: "[[Grokking Algorithms - MOC|Grokking Algorithms]]"
chapter: 13
tags: [book-notes, algorithms, python, linear-regression, bloom-filters, map-reduce, cryptography, priority-queues]
status: done
---

# Chapter 13 — Where to Go Next

> [!cite] Source reference
> *Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava. Chapter 13, "Where to Go Next" (pp. 247–264 of the chapter / PDF pages 272–289). Final chapter of the book — a breadth-first survey of 10 algorithms/topics the book didn't have room to cover, plus a closing epilogue. Source: user's uploaded PDF (`Grokking Algorithms, Second_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> This closing chapter is deliberately an "appetizer tray," not a tutorial — eleven quick tastes (linear regression, inverted indexes, Fourier transforms, parallel algorithms, map/reduce, Bloom filters/HyperLogLog, Diffie–Hellman/HTTPS, locality-sensitive hashing, min heaps/priority queues, linear programming, and a short epilogue) meant to point you toward whichever rabbit hole matches your own interests.

## Why this matters
Every other chapter in this book taught one algorithm in depth, with a worked example and a Big O analysis. This chapter flips that: it's intentionally shallow across many topics, because its job isn't to teach you these algorithms — it's to give you just enough of a mental model of each one that you recognize it by name later, and know which corner of computer science to dive into next depending on what you're curious about (statistics/ML → linear regression; search → inverted indexes; signals → Fourier; scale → parallel/map-reduce/Bloom filters; security → Diffie–Hellman; optimization → linear programming). Skipping this chapter costs you nothing about the book's core content, but it's the chapter most likely to hand you the one keyword that unlocks your next six months of learning.

## Direct quotes from the source
> [!quote] On the chapter's own framing
> "In this chapter: You get a brief overview of 10 algorithms that haven't been covered in this book and why they're useful. You get pointers on what to read next, depending on what your interests are."

> [!quote] On Bloom filters' honesty about being wrong
> "Bloom filters are probabilistic data structures. They give you an answer that could be wrong but is probably correct... False positives are possible... False negatives aren't possible. If the bloom filter says, 'You haven't crawled this site,' then you definitely haven't crawled this site."

> [!quote] On Diffie–Hellman's core trick
> "Somehow we have both agreed on a key without ever sending the key to each other. This key we have agreed on is called the shared secret, and that's how the Diffie–Hellman key exchange works."

> [!quote] On Amdahl's law, via the painting analogy
> "Amdahl's law says that when you optimize one part of the system, the performance gain is limited by how much time that part actually takes... When you are speeding up your algorithm by parallelizing it, think about which part to parallelize."

> [!quote] On the book's closing note
> "I hope this quick tour of 10 algorithms showed you how much more is left to discover. I think the best way to learn is to find something you're interested in and dive in. This book gives you a solid foundation to do just that."

## The chapter in full (so you never need to go back to the source)

### 1. Linear regression
The book opens with a concrete scenario: you need to price a 3,000 ft² house, so you look at recently sold homes in your neighborhood, plot square footage against sale price, and eyeball a line through the scattered points. Wherever 3,000 ft² lands on that line gives you a reasonable starting price. That is linear regression in miniature: given a set of points, fit a line to them, then use the line to predict a value for a new point that wasn't in your original data. It's been a statistics staple for a long time and is now a default first technique in machine learning, specifically because it's simple and fast to try. It only applies when the value you're predicting is **continuous** (a price, a temperature, a weight) rather than a category — which is exactly where it differs from the **k-nearest-neighbors (KNN) regression** from chapter 12: KNN regression predicts a continuous value too, but by averaging the k most similar historical points rather than fitting a single global line, so it can capture nonlinear patterns a straight line can't, at the cost of needing to search for neighbors at prediction time rather than just evaluating `y = mx + b`.

### 2. Inverted indexes
The book builds a toy search engine from three short web pages. A hash table is constructed where each **key is a word** and each **value is the list of pages that word appears on**. Searching for "hi" becomes a single hash lookup that returns exactly the pages containing it — no scanning every page's text. This word-to-pages-containing-it hash is called an **inverted index**, and it's the core data structure behind real search engines: instead of indexing by document ("page A contains these words"), you index by word ("this word appears in these pages"), inverting the natural direction, which turns "find pages containing X" from an O(all pages × all words) scan into an O(1)-ish hash lookup per query term.

### 3. The Fourier transform
The book's chosen analogy (borrowed, with credit, from the "Better Explained" website) is a smoothie: given the finished smoothie, the Fourier transform tells you what ingredients went into it. Applied to a song, it decomposes a single waveform into its **individual constituent frequencies**. Once you can see a signal as separated frequencies, you can selectively boost or discard specific ones — boost the bass, hide the treble — and, crucially, you can identify which frequencies/notes contribute the *least* to how the song actually sounds and discard them for compression; that's literally how the MP3 format works (and, by the same signal-decomposition logic applied to 2D image data, how JPG works too). Beyond audio/image compression, the book name-checks earthquake prediction, DNA analysis, and song-identification apps like Shazam as real applications — the common thread is any domain where "this complex signal is secretly a sum of simpler periodic pieces" is true and useful to exploit.

### 4. Parallel algorithms
This is the first of three back-to-back topics about handling scale. The historical backdrop: single-core CPU clock speeds used to improve every year for free ("wait a few months, computers get faster"), but that era is largely over — modern speedups increasingly come from adding more cores rather than faster ones, so algorithms themselves must be rewritten to exploit multiple cores running **in parallel**. The book's headline example: comparison-based sorting is famously bounded at O(n log n) on a single core — but a parallel version of quicksort can sort in O(n) time by spreading the work across cores. The catch, stated plainly: doubling your core count essentially never doubles your actual speed, for three concrete reasons. (a) **Overhead of managing the parallelism** — splitting work across cores and then merging the results back together (e.g., merging two sorted halves into one sorted whole) itself costs time that a single-core algorithm never had to pay. (b) **Amdahl's law** — illustrated with a painter who optimizes only the sketching phase of a 20-hour painting (cutting it from 1 hour to 5 minutes) but is stunned that the whole painting still takes 19 hours 5 minutes, because the painting phase — the part that actually dominated the total time — was never touched; the lesson is that your overall speedup is capped by how much time the *parallelized* portion actually represented in the original, serial total. (c) **Load balancing** — if work is split unevenly (core A gets 10 seconds of easy tasks, core B gets a full minute of hard ones), the faster core sits idle waiting, so the real-world speedup is bounded by whichever core finishes last, not by the average.

### 5. map/reduce
Where "parallel algorithms" meant spreading work across the handful of cores on one machine, **map/reduce** (popularized by Google, under the name MapReduce) is the same idea scaled out across potentially *hundreds of separate machines* — a **distributed algorithm**. The book frames the need concretely: a single-instance relational database like MySQL starts to genuinely struggle once a table reaches a few billion rows, so a complex SQL-style query against it needs a different execution model; map/reduce splits the data and the computation across many machines running in parallel. A second illustration: 1 million jobs that each take 10 seconds would take *months* run serially on one machine, but spread across 100 machines, the same work finishes in days. The general shape — apply a "map" step to transform/filter chunks of data independently and in parallel, then a "reduce" step to combine those partial results into a final answer — is the pattern underlying the Hadoop ecosystem and, more broadly, most modern big-data batch-processing systems (see Sources below for how this has evolved since the book's own framing).

### 6. Bloom filters and HyperLogLog
Both are **probabilistic data structures** introduced through the same family of real problems: Reddit checking "has this link been posted before?", Google checking "have I already crawled this page?", and bit.ly checking "is this URL on my malicious-site blocklist?" All three are instances of one underlying question — "is this new item already a member of a giant existing set?" — which a plain hash table answers exactly but at a cost of storing every single item, which becomes impractical at the scale of trillions of URLs.

A **Bloom filter** trades perfect accuracy for a dramatic space savings: it answers "have I seen this before?" with a result that is *allowed to be wrong in one specific direction*. **False positives are possible** (it might say "yes, seen it" for something it hasn't actually seen); **false negatives are impossible** (if it says "no," that's a guaranteed, certain "no"). This one-directional error guarantee is exactly why it's safe to use for things like malicious-URL pre-filtering — a false positive just means "do one extra, slower, authoritative check," while a false negative would mean missing a real threat, which the structure is mathematically guaranteed never to do.

**HyperLogLog** solves a related but different problem: not "is X in the set," but "**how many distinct items** are in this (possibly enormous) set?" — e.g., Google estimating the number of unique search queries in a day, or Amazon estimating unique items viewed. Keeping an exact log of every unique item seen would itself require massive memory; HyperLogLog instead gives a close **approximate** cardinality (distinct-count) estimate using only a tiny fraction of that memory, the same underlying trade — approximate answer, radically smaller footprint — applied to counting instead of membership.

### 7. HTTPS and the Diffie–Hellman key exchange
The book frames HTTPS's core job as encrypting messages between a browser and a server using a shared secret key: a message plus a key goes into an encryption function and produces ciphertext; the same key plus that ciphertext, run through the decryption function, recovers the original message. The hard problem this leaves unsolved: **how do the browser and server agree on that same shared key in the first place**, over a connection that anyone could be eavesdropping on, without ever transmitting the key itself (which an eavesdropper could simply copy)?

The **Diffie–Hellman key exchange** solves exactly this, in four conceptual steps the book walks through visually (reproduced below): (1) each side independently generates its own **private key**, known only to itself; (2) both sides agree on one shared **public pattern** — this is sent in the clear, and it's fine if an eavesdropper sees it, because it alone is useless without a private key; (3) each side combines ("overlays") that shared public pattern with its own private key to produce its own **public key**, which it then sends to the other side (again, safe to expose publicly); (4) each side takes the *other* side's public key and combines it with its *own* private key — and because of the mathematical structure of the combination (in real Diffie–Hellman, this is modular exponentiation: both sides land on `g^(a·b) mod p` regardless of which private exponent, a or b, gets applied first), both sides independently arrive at the exact same final value: the **shared secret**. No one who only observed the public pattern and both public keys can feasibly reconstruct that shared secret, because doing so would require solving the discrete-logarithm problem (recovering the private exponent from a public value) — believed to be computationally infeasible for well-chosen parameters.

The book ties this to real HTTPS vocabulary: **TLS** (Transport Layer Security) is the modern protocol name for this secure handshake; **SSL** is the deprecated older name people still often use loosely, but every pre-TLS SSL version is now considered broken; the book's own example used **symmetric key encryption** (both sides end up sharing one identical key), as opposed to asymmetric encryption (different keys per side); and real HTTPS specifically uses the **ephemeral** Diffie–Hellman variant, where fresh private keys are generated for *every single connection*, so that even if one connection's private key were somehow later compromised, only that one connection's traffic would be exposed — all other past and future connections stay safe. (See the first-principles breakdown below, and the Sources section, for how this "ephemeral" property maps to the modern term **forward secrecy**, now mandatory in TLS 1.3.)

### 8. Locality-sensitive hashing
Most hash functions you use day to day (the book names SHA-256 specifically) are deliberately **locality-insensitive**: changing even one character of the input produces a completely different, unrelated-looking hash. That's a *feature* for security — it's exactly why an attacker can't compare password hashes to see how "close" a guess is to the real password; any near-miss looks as different as a total miss.

Sometimes, though, you want the opposite property — a hash that stays *similar* when the input is only slightly changed — and that's the point of **locality-sensitive hashing**, with **Simhash** as the book's named example: a small edit to the input string produces only a small change in the resulting hash, so comparing two hashes gives you a usable measure of how similar the two original inputs are, without ever comparing the full original strings directly. The book gives three real motivating use cases: Google uses Simhash to detect near-duplicate pages while crawling the web; a teacher could use it to detect whether a student's essay was copied, near-verbatim, from an existing web page; and Scribd (a document-sharing site) could use it to flag an uploaded document as suspiciously similar to a copyrighted book (its own example: Harry Potter) and auto-reject it. The general pattern — approximate-similarity search at scale, where exact comparison of every pair would be too slow — is also the backbone of modern approximate-nearest-neighbor search systems used for large-scale embedding/vector search.

### 9. Min heaps and priority queues
A **min heap** is a tree-shaped data structure (the book shows a small example with values 2, 4, 7, 10, 12) with one defining invariant: the smallest value in the whole structure is always sitting at the **root**. That invariant gives you two very fast, very specific operations: "peek" at the smallest element in **O(1)** time (it's always right there at the root — no searching needed), and "remove the smallest and restore the invariant" (extract-min) in **O(log n)** time, since removing the root requires the tree to re-settle into a new valid min-heap shape, which only takes work proportional to the tree's height.

Repeatedly extracting the minimum and appending each result to an output list is itself a complete, self-contained sorting algorithm — **heapsort** — because by construction each extraction is guaranteed smaller than everything still left in the heap. A **max heap** is the mirror image: same structure, but the root always holds the *largest* value instead.

Heaps are the standard way to implement a **priority queue** — conceptually a queue (FIFO: first in, first out, as introduced with regular queues back in chapter 6; contrasted with a stack's LIFO ordering), except that instead of "whoever's been waiting longest goes next," it's "whoever has the highest priority goes next," regardless of arrival order. The book's own example is a to-do list app: you add tasks freely, and whenever you ask "what should I work on next?", the structure hands you the currently-highest-priority task. The book explicitly calls out that priority queues (via min heaps) are also the standard way to implement **an efficient version of Dijkstra's algorithm** (chapter 9) — rather than linearly scanning for the unvisited node with the smallest known distance at every step (which is what the book's own simplified chapter 9 implementation did), a min-heap-backed priority queue gets you that minimum in O(log n) instead of O(n) per step, which is the single biggest practical speedup available for that algorithm.

### 10. Linear programming
The book calls this "the coolest thing I know" and saves it for last. **Linear programming** is a general framework for **maximizing (or minimizing) some linear objective, subject to a set of linear constraints**. Two worked scenarios: (a) a company making shirts (1 m fabric + 5 buttons each, $2 profit) and totes (2 m fabric + 2 buttons each, $3 profit) with only 11 m of fabric and 20 buttons total — how many of each should it produce to maximize profit, given those material constraints? (b) a politician trying to maximize total votes earned across two cities with different cost-per-vote and time-per-vote figures, under a fixed budget and fixed number of working days — maximize votes subject to time and money constraints.

The book's genuinely mind-bending closing claim: **every graph algorithm covered earlier in the book can also be expressed and solved as a linear programming problem** — linear programming is a strictly more general optimization framework, and the shortest-path, minimum-spanning-tree, and greedy/knapsack-style problems from chapters 9–11 are all special cases that happen to be solvable by their own specialized, faster algorithms, but could in principle all be formulated and solved as one linear program instead. Real-world linear programming solvers use the **Simplex algorithm**, which the book explicitly says was too complex to include as a full chapter — "if you're interested in optimization, look up linear programming" is its own pointer forward, exactly matching this chapter's overall "appetizer tray" spirit. This directly connects back to the greedy algorithms (chapter 10, the knapsack problem) and dynamic programming (chapter 11) — both of those earlier techniques solve specific optimization problems using hand-crafted logic for that one problem's shape, whereas linear programming solves a far broader *class* of optimization problems with one general-purpose method, at the cost of needing the problem's objective and constraints to actually be expressible as linear equations/inequalities (which many real-world objectives aren't — hence why the book-specific, specialized algorithms still matter and still get their own chapters).

### 11. Epilogue
The book closes in four sentences: the "quick tour of 10 algorithms" was meant to demonstrate how much more there is to discover beyond this book's own scope; the author's own recommended strategy for what to do next is to find whichever of these (or other) topics you're personally curious about and dive directly into it, rather than trying to systematically master everything; and the book's explicit self-assessment is that it has given you "a solid foundation" — the fundamentals (Big O thinking, the core data structures, the core algorithmic techniques: divide-and-conquer, greedy, dynamic programming, graph traversal) — specifically so that diving into any one of these eleven follow-up topics will feel like a natural next step rather than starting from zero.

## Core concepts (quick-scan version)

| Sub-topic | Key fact |
|---|---|
| Linear regression | Fits a line to points to predict a new **continuous** value; contrast with chapter 12's KNN regression (averages neighbors instead of fitting one global line) |
| Inverted index | Hash table keyed by **word → list of documents containing it**; the core data structure behind search engines |
| Fourier transform | Decomposes a signal into its constituent frequencies ("smoothie → ingredients"); underlies MP3/JPG compression, earthquake prediction, Shazam |
| Parallel algorithms | Spreading work across multiple cores; speedup is capped by coordination overhead, Amdahl's law, and load balancing — never simply "N cores = N× faster" |
| map/reduce | Parallelism scaled across many *machines* instead of cores; map step transforms chunks independently, reduce step combines results; Google/Hadoop's original use case |
| Bloom filter | Probabilistic set-membership test; false positives possible, false negatives impossible; massive space savings vs. a hash table |
| HyperLogLog | Probabilistic **distinct-count** (cardinality) estimator; approximate, tiny memory footprint vs. an exact unique-items log |
| Diffie–Hellman key exchange | Two sides combine a shared public pattern with their own private key, then combine the other side's public key with their own private key, and land on an identical shared secret neither ever transmitted |
| Ephemeral Diffie–Hellman | Fresh private keys generated per-connection; compromising one connection's key never exposes any other connection — the modern term is **forward secrecy** |
| Locality-sensitive hashing (Simhash) | A hash where small input changes produce only small hash changes — the opposite of SHA-256 — used for approximate similarity / near-duplicate detection |
| Min heap | Tree where the smallest value is always the root; O(1) peek-min, O(log n) extract-min; basis of heapsort and of priority queues |
| Priority queue | Like a FIFO queue, but always serves the highest-priority item next regardless of arrival order; typically implemented with a heap; speeds up Dijkstra's algorithm (ch. 9) from O(n) to O(log n) per step |
| Linear programming | Maximize/minimize a linear objective subject to linear constraints; strictly more general than the graph/greedy/DP techniques from chapters 9–11, which are special cases; solved via the Simplex algorithm |

## Explain it simply (the Feynman test)

**Diffie–Hellman**, as a kitchen-paint analogy: imagine you and a friend each secretly pick your own favorite paint color (your private keys) that you never show anyone. You both agree out loud, in front of everyone, on one common "base" paint color (the public pattern) — it's fine if the whole room hears which base color you picked. Each of you privately mixes your own secret color into the base color and shows the *resulting mixture* to everyone (your public key) — mixed paint can't be un-mixed back into its two ingredients, so showing the mixture doesn't reveal your secret color. Now you take your friend's shown mixture and privately stir in your own secret color again; your friend does the same with your mixture and their own secret color. Because mixing is "commutative" in the right mathematical sense, you both land on the exact same final three-ingredient color — a shared secret neither of you ever had to say out loud, even though everyone in the room watched every public step.

**Bloom filters**, as a bouncer with a bad memory for faces but a great memory for "definitely never seen": imagine a bouncer who, instead of remembering every face from last night's guest list exactly, just remembers a blurry composite impression. If your face doesn't match *any* part of that blurry impression, the bouncer is 100% certain you weren't on the list — no exceptions. But if your face does vaguely match, the bouncer isn't fully sure — you *might* be on the list, or you might just resemble it closely enough to trigger a "maybe," and they'll ask you to show ID for a definite check. That's a Bloom filter exactly: a guaranteed "definitely not here" and a "probably here, go double-check" — never a wrongly-confident "definitely here" that turns out false.

## First-principles breakdown

**Claim: the Diffie–Hellman key exchange lets two parties agree on an identical shared secret over a channel a third party can fully observe, without that secret ever being transmitted in any recoverable form.**

1. **Plain statement**: if combining things with a private ingredient is easy to do but hard to undo without that private ingredient, two people can each do a one-way "mixing" step in public and still end up holding the same final mixture, without anyone watching being able to reproduce it.
2. **Decomposition into fundamentals**: this depends on exactly one deep mathematical property — a function that is easy to compute in one direction but computationally infeasible to invert (a "one-way function" with an extra algebraic structure). Concretely, Diffie–Hellman uses modular exponentiation over a large prime: computing `g^a mod p` from `g`, `a`, and `p` is fast, but recovering `a` from `g^a mod p` (the discrete logarithm problem) is believed to require infeasible amounts of computation for well-chosen large `p`. Crucially, this function is also **commutative in the exponent**: `(g^a)^b mod p = (g^b)^a mod p`, which is the entire mechanical reason both sides land on the same value despite applying their private exponents in a different order relative to each other.
3. **Empirically grounded vs. merely asserted**: this isn't a story the book tells once and expects trust in — the security rests on a decades-old, heavily studied, unsolved computational hardness assumption (discrete log hardness), not on an untested claim. It is, however, *not* a mathematical proof of security in the absolute sense — it's a widely-trusted hardness *assumption*, and (per the Sources section below) this exact assumption is specifically the one believed to be breakable by a sufficiently large quantum computer running Shor's algorithm, which is why hybrid post-quantum key-exchange schemes are now being standardized alongside it.
4. **Rebuild in plain language, independent of the book's framing**: any two parties that (a) can agree on one public starting value, (b) can each privately combine their own secret with that public value using an operation that's easy forward but hard to reverse, and (c) are using an operation where the *order* of combining private secrets doesn't change the final combined result, can derive a shared secret in public without ever sending that secret. Diffie–Hellman is simply the first, and still most widely deployed, concrete instantiation of that general template.
5. **Hidden assumption / boundary this reveals**: the entire guarantee depends on (i) the discrete-log problem staying computationally hard against anyone intercepting the exchange — a purely computational, not information-theoretic, guarantee, meaning sufficient future computing power (classical or quantum) could in principle break it retroactively if the traffic was recorded; and (ii) **authentication being handled separately** — Diffie–Hellman on its own only guarantees that *whoever you exchanged public keys with* now shares a secret with you; it says nothing about *who* that was, which is exactly why real HTTPS layers a signature/certificate scheme on top of the exchange (the server's long-term key signs its ephemeral public value) to prove identity, rather than relying on the key exchange alone. Without that separate authentication layer, a man-in-the-middle could run the *entire* Diffie–Hellman exchange twice — once pretending to be the server to the client, once pretending to be the client to the server — and derive two separate shared secrets, each party believing it's talking directly to the other.

## Visual representation

The book's own original figures for this chapter, extracted directly from the PDF:

![The Diffie-Hellman shared secret: each side combines the other's public key with their own private key, both landing on the same final combined pattern.](../Grokking%20Algorithms/Images/Ch13-Fig-diffie-hellman-shared-secret.png)
*Figure (book, p. 258) — step 4 of the Diffie–Hellman exchange: the client combines the server's public key with its own private key, the server does the mirror operation, and both land on the identical shared secret.*

![A min heap tree: root 2, children 4 and 7, with 4's children 12 and 10.](../Grokking%20Algorithms/Images/Ch13-Fig-min-heap-tree.png)
*Figure (book, p. 261) — a min heap: the smallest value (2) always sits at the root, which is exactly what gives O(1) peek-min and O(log n) extract-min.*

```mermaid
sequenceDiagram
    participant C as Client (private key a)
    participant S as Server (private key b)
    Note over C,S: Step 2 — agree on a public pattern g (sent in the clear)
    C->>S: public key A = g combined with a
    S->>C: public key B = g combined with b
    Note over C: shared secret = B combined with a
    Note over S: shared secret = A combined with b
    Note over C,S: Both land on the SAME shared secret — never transmitted directly
```

```mermaid
flowchart TD
    Root(("2<br/>root = min")) --> N4(("4"))
    Root --> N7(("7"))
    N4 --> N12(("12"))
    N4 --> N10(("10"))
    style Root fill:#cdeccd
```

## Worked example — built directly in your vault
Built a small, runnable Python demo at `Examples/where_to_go_next.py` covering the three most directly codeable sub-topics in this chapter: a toy Bloom filter (bit array + two hash functions), a min heap via the standard-library `heapq` module, and a tiny Diffie–Hellman key exchange simulation using small, human-checkable numbers (not cryptographically secure — purely for intuition):

```python
# Examples/where_to_go_next.py
# shortcut: toy-scale demos only (small bit array, tiny DH primes) — not production-grade or cryptographically secure.

import hashlib
import heapq


# ---- 1. Bloom filter (membership test, false positives possible, false negatives impossible) ----

class BloomFilter:
    def __init__(self, size=64, num_hashes=2):
        self.size = size
        self.num_hashes = num_hashes
        self.bits = [0] * size

    def _hash_positions(self, item):
        positions = []
        for i in range(self.num_hashes):
            digest = hashlib.sha256(f"{i}:{item}".encode()).hexdigest()
            positions.append(int(digest, 16) % self.size)
        return positions

    def add(self, item):
        for pos in self._hash_positions(item):
            self.bits[pos] = 1

    def might_contain(self, item):
        return all(self.bits[pos] == 1 for pos in self._hash_positions(item))


# ---- 2. Min heap / priority queue via heapq (peek O(1)-ish via index, extract-min O(log n)) ----

def heapsort(values):
    heap = list(values)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]


# ---- 3. Toy Diffie-Hellman key exchange (small numbers — NOT cryptographically secure) ----

def diffie_hellman_demo(p, g, private_a, private_b):
    public_a = pow(g, private_a, p)   # client's public key
    public_b = pow(g, private_b, p)   # server's public key
    shared_secret_client = pow(public_b, private_a, p)
    shared_secret_server = pow(public_a, private_b, p)
    return shared_secret_client, shared_secret_server


if __name__ == "__main__":
    # Bloom filter checks
    bf = BloomFilter(size=64, num_hashes=2)
    bf.add("adit.io")
    bf.add("manning.com")
    assert bf.might_contain("adit.io") is True
    assert bf.might_contain("manning.com") is True
    assert bf.might_contain("definitely-never-added.example") is False  # no guaranteed false negative

    # Heapsort check
    assert heapsort([5, 3, 8, 1, 9, 2]) == [1, 2, 3, 5, 8, 9]
    assert heapsort([]) == []  # boundary: empty input

    # Diffie-Hellman check: both sides must derive the identical shared secret
    p, g = 23, 5  # small public prime and generator, book's own toy-number spirit
    secret_client, secret_server = diffie_hellman_demo(p, g, private_a=6, private_b=15)
    assert secret_client == secret_server

    print("All Bloom filter / heapsort / Diffie-Hellman checks passed.")
    print(f"Shared secret derived by both sides: {secret_client}")
```

Running `python3 Examples/where_to_go_next.py` prints `All Bloom filter / heapsort / Diffie-Hellman checks passed.` plus the derived shared secret — verifying the Bloom filter's one-directional error guarantee (no false negative on added items), that `heapq`-backed heapsort produces a correctly sorted list (including the empty-list boundary case), and that both sides of a toy Diffie–Hellman exchange independently land on the identical shared secret, exactly as the book's own four-step diagram claims.

## Real-world implementation guide
None of this chapter's topics are meant to be hand-rolled in production — the point is recognizing the pattern and reaching for a battle-tested library or managed service. Concrete steps per sub-topic:
1. **Linear regression** — reach for `scikit-learn`'s `LinearRegression`, `numpy.polyfit`, or a spreadsheet's built-in trendline for a first pass; only hand-roll the math if you're specifically learning the underlying gradient-descent/least-squares mechanics.
2. **Inverted indexes** — don't build your own; use Elasticsearch, OpenSearch, PostgreSQL's full-text search (`tsvector`), or SQLite's FTS5 extension, all of which are inverted-index-backed search engines you can drop into a real app in an afternoon.
3. **Fourier transform** — use `numpy.fft` or `scipy.fft` for the actual transform; don't implement the DFT/FFT math by hand unless you're studying it specifically.
4. **Parallel algorithms** — in Python, reach for `multiprocessing` or `concurrent.futures.ProcessPoolExecutor` for CPU-bound parallel work (not `threading`, which is limited by the GIL for CPU-bound code); always benchmark before and after, because Amdahl's law means the gain is never guaranteed.
5. **map/reduce** — for genuinely distributed, multi-machine jobs, reach for Apache Spark (see community research below) rather than a bespoke Hadoop MapReduce job; for in-process "map then aggregate" patterns at smaller scale, Python's own `map()`/`functools.reduce()` capture the conceptual pattern without any distributed-systems machinery.
6. **Bloom filters / HyperLogLog** — use the `pybloom-live` or `rbloom` libraries for Bloom filters, and Redis's built-in `PFADD`/`PFCOUNT` commands for a production-grade HyperLogLog, rather than hand-rolling the bit-array math for anything beyond learning purposes.
7. **Diffie–Hellman / HTTPS** — never hand-roll real cryptographic key exchange; rely on your TLS library (OpenSSL, or your language's standard `ssl`/`tls` module) and keep it updated — the "implementation" work in practice is choosing modern cipher suites (ECDHE, not static RSA) and keeping certificates/TLS versions current, not implementing the math yourself.
8. **Locality-sensitive hashing** — for near-duplicate detection or approximate-nearest-neighbor search at scale, use a library like `datasketch` (MinHash/LSH) or a vector database (FAISS, pgvector, Pinecone) rather than a bespoke Simhash implementation.
9. **Min heaps / priority queues** — Python's `heapq` module (used directly in this chapter's worked example) is the standard tool; reach for it any time you need "give me the smallest/highest-priority item efficiently, repeatedly."
10. **Linear programming** — use `scipy.optimize.linprog`, or the more full-featured `PuLP` / `OR-Tools` libraries, to express an objective and constraints declaratively rather than implementing the Simplex algorithm yourself.

Checklist for this week:
- [ ] Pick the one sub-topic above that maps most directly to something you're already curious about, and run its "real-world implementation guide" library locally once (even on toy data) just to see it work.
- [ ] Run `Examples/where_to_go_next.py` in this vault and read through the Bloom filter / heapsort / Diffie–Hellman code side by side with this note's explanations.
- [ ] If you work with TLS/HTTPS in your own systems, check which cipher suites your servers actually negotiate (e.g., via `openssl s_client` or an online TLS scanner) and confirm ephemeral (EC)DHE / forward secrecy is in use, per the community research below.

*See also: [[Chapter 2.4 - Priority Queues]] in the "Algorithms, 4th Edition" source — covers binary heaps and priority queues formally in Java with a full heapsort derivation, directly underlying this chapter's "min heaps" sub-topic.*

## What the source doesn't tell you — community perspective (2025–2026)
- **Ephemeral Diffie–Hellman's real name today is "forward secrecy," and it's no longer optional.** TLS 1.3 (RFC 8446) removed static RSA and static Diffie–Hellman entirely — every TLS 1.3 connection uses ephemeral (EC)DHE by default, with no configuration switch to disable it. The book's framing of "HTTPS uses a *modified*, ephemeral version of Diffie–Hellman" was accurate for its time, but the modern framing is stronger: it's now mandatory, not an enhancement. ([encryptionconsulting.com](https://www.encryptionconsulting.com/all-you-need-to-know-about-perfect-forward-secrecy/))
- **The specific vulnerability ephemeral keys defend against has a name worth knowing: "harvest now, decrypt later."** An adversary can record encrypted TLS traffic today and attempt to decrypt it years later if they ever obtain the server's long-term private key — forward secrecy (via ephemeral DH/ECDHE) is precisely what makes that attack useless, because each session's key is discarded and never derivable from the long-term key alone. This threat model is also why hybrid post-quantum key exchange (e.g., X25519MLKEM768, standardized in RFC 10024) is now being layered on top of classical ECDHE in modern TLS — classical Diffie–Hellman's discrete-log hardness assumption is specifically the one believed breakable by a large-enough quantum computer via Shor's algorithm. ([Wikipedia — Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange))
- **Bloom filters are genuinely everywhere in production, well beyond the book's bit.ly/Reddit/Google framing.** Google Chrome's Safe Browsing feature ships a local Bloom filter of known-malicious URLs so the browser can reject ~99%+ of page loads instantly without a network call, only phoning home for the rare "maybe" match; Cassandra, HBase, and Google Bigtable all use a per-SSTable Bloom filter to skip disk reads for rows that definitely don't exist in a given file; Medium uses one to avoid re-recommending an article you've already read. ([dev.to/rajkiran_389](https://dev.to/rajkiran_389/system-design-23-bloom-filters-how-chrome-checks-billions-of-malicious-urls-using-almost-no-42na), [grindengineer.substack.com](https://grindengineer.substack.com/p/bloom-filters-how-databases-skip-millions-of-disk-reads))
- **MapReduce itself is now considered legacy even inside the Hadoop ecosystem it created.** As of 2026, most teams run Apache Spark (in-memory, DAG-scheduled) on managed cloud platforms (AWS EMR, Google Dataproc, Databricks) rather than disk-based Hadoop MapReduce jobs, because Spark can be one to two orders of magnitude faster for iterative workloads by keeping intermediate data in memory between steps instead of writing it to disk after every map/reduce stage. The book's own 2016-era framing of MapReduce as *the* distributed big-data answer is now closer to "the historically important ancestor of today's default tool." ([integrate.io](https://www.integrate.io/blog/apache-spark-vs-hadoop-mapreduce/), [scalytics.io](https://www.scalytics.io/blog/apache-hadoop-vs-apache-spark-vs-apache-wayang-the-evolution-of-big-data-processing))

## Deeper commentary — how this applies to your setup specifically
This chapter's value for your own work is almost entirely as a **vocabulary map**, not a toolbox: the next time you hit a problem and think "there has to be a name for this," this chapter is where to check first. If you're doing anything with search or text lookup, "inverted index" is the keyword that unlocks Elasticsearch/FTS5 instead of hand-rolling a scan. If you're ever designing a system that needs to reject obviously-bad input fast without an expensive lookup (spam URLs, duplicate submissions, "have we seen this ID before" at scale), "Bloom filter" is the keyword. If you're touching anything TLS/HTTPS-adjacent professionally, understanding *why* ephemeral key exchange matters (forward secrecy) is worth internalizing precisely, since it's a question that comes up in real security reviews. And the min-heap/priority-queue material connects directly backward to chapter 9's Dijkstra's algorithm in your own vault — if you ever implement pathfinding for real, replacing that chapter's linear scan with a `heapq`-backed priority queue is the single highest-leverage optimization available.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Treat this chapter as a glossary, not a tutorial — the goal is recognizing each term later, not mastering all eleven topics now.
- [ ] If you need continuous-value prediction, start with linear regression (scikit-learn) before reaching for anything more complex; it's the "try this first" baseline the book itself recommends.
- [ ] Never hand-roll Diffie–Hellman or any cryptographic primitive for real systems — use your platform's TLS library and keep it current; the actual engineering work is choosing modern cipher suites, not implementing the math.
- [ ] Reach for a Bloom filter specifically when you need a fast "definitely not here" pre-filter in front of an expensive lookup, and you can tolerate occasional unnecessary double-checks but never a missed match.
- [ ] Remember the chapter 9 connection: a min-heap-backed priority queue is the standard way to make Dijkstra's algorithm efficient — this is the most directly actionable callback to earlier material in the whole chapter.

## Questions / things to decide for your own vault
- Do you want a dedicated stub note for "forward secrecy" / TLS 1.3 specifically, given how much the community research above diverges from the book's 2016-era framing of Diffie–Hellman, or is this chapter's treatment sufficient context for now?
- Now that all 13 chapters are covered, do you want the `Grokking Algorithms - MOC` and `Grokking Algorithms - Cheat Sheet` notes built as the next step, consolidating cross-references (like this chapter's heap-to-Dijkstra and KNN-to-linear-regression links) across the whole book?

## Practice
- Exercises: [[Chapter 13 - Exercises]] · Answers: [[Chapter 13 - Exercises - Answers]]
- Quiz: [[Chapter 13 - Quiz]] · Answers: [[Chapter 13 - Quiz - Answers]]
- First-principles assignments: [[Chapter 13 - First-Principles Assignments]] · Answers: [[Chapter 13 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/grokking-algorithms/ch13` — see [[Grokking Algorithms - Flashcards]]

## Video
- No official animation/preview video specifically for this closing chapter was found (unlike chapter 1's trailer reel) — omitted rather than substituting an unrelated video.

## Sources (external, beyond the original material)
- [What Is Perfect Forward Secrecy (PFS)?](https://my-ssl.com/learn/perfect-forward-secrecy) — explains ephemeral (EC)DHE as the mechanism behind forward secrecy, and how TLS 1.3 made it mandatory by removing static RSA/DH entirely.
- [Diffie–Hellman key exchange — Ephemeral and/or static keys (Wikipedia)](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) — reference on ephemeral vs. static DH variants and their respective forward-secrecy/authenticity trade-offs.
- [Bloom Filters: How Chrome Checks Billions of Malicious URLs Using Almost No Memory (dev.to)](https://dev.to/rajkiran_389/system-design-23-bloom-filters-how-chrome-checks-billions-of-malicious-urls-using-almost-no-42na) — concrete production walkthrough of Chrome Safe Browsing's local Bloom filter and Cassandra/Bigtable's per-SSTable filters.
- [How Databases Skip Millions of Disk Reads (grindengineer.substack.com)](https://grindengineer.substack.com/p/bloom-filters-how-databases-skip-millions-of-disk-reads) — additional detail on Bloom filter use in Cassandra/BigTable/HBase and Medium's recommendation system.
- [MapReduce vs Spark (2026) (integrate.io)](https://www.integrate.io/blog/apache-spark-vs-hadoop-mapreduce/) — explains why most 2026-era big-data teams run Spark rather than classic disk-based Hadoop MapReduce.
- [Hadoop, Apache Spark and Apache Wayang (scalytics.io)](https://www.scalytics.io/blog/apache-hadoop-vs-apache-spark-vs-apache-wayang-the-evolution-of-big-data-processing) — history of MapReduce (Dean & Ghemawat, 2004) and Spark's in-memory successor architecture.

## Footnotes
The book's own footnote in this chapter (marked `1` in the Fourier transform section, PDF p. 275) credits: Kalid, "An Interactive Guide to the Fourier Transform," *Better Explained*, http://mng.bz/dd9N — the source of the "smoothie and ingredients" analogy the book uses directly. No other numbered footnotes appear in this chapter.

## Claude's pick — what I'd flag as most important
- **The Bloom filter's one-directional error guarantee** (false positives possible, false negatives impossible) is the single most reusable mental model in this chapter — it's a pattern ("approximate but never wrong in the dangerous direction") that recurs across systems design far beyond this one data structure.
- **The min-heap → Dijkstra's algorithm connection** is this chapter's most directly actionable callback to the rest of the book — if you implement real pathfinding, swapping in a `heapq`-backed priority queue for chapter 9's linear scan is a concrete, immediately applicable upgrade.
- **Amdahl's law's painting analogy** is worth remembering specifically because it generalizes far beyond parallel computing: any time you're tempted to optimize the part of a process that's easiest to optimize rather than the part that actually dominates total time, this is the mental check that catches the mistake.

## Related
- Previous: [[Chapter 12 - K-Nearest Neighbors]]
- Next: — (last chapter of the book)
- MOC: [[Grokking Algorithms - MOC]]
- Cheat Sheet: [[Grokking Algorithms - Cheat Sheet]]
- Cross-reference: *See also: [[Chapter 2.4 - Priority Queues]] in the "Algorithms, 4th Edition" source — covers binary heaps and priority queues formally in Java with a full heapsort derivation, directly underlying this chapter's "min heaps" sub-topic.*
