---
title: "Chapter 3.4 — Hash Tables"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 3.4
tags: [book-notes, algorithms, java, hashing]
status: done
---

# Chapter 3.4 — Hash Tables

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 3 "Searching," Section 3.4 "Hash Tables," pp. 458–485.

> [!summary] One-line takeaway
> Hashing converts any key into an array index via a hash function, then resolves the inevitable collisions either with **separate chaining** (a linked list of colliding entries per bucket) or **linear probing** (scan forward to the next open slot in one big array) — both give expected constant-time search/insert, at the cost of losing all key-order information entirely.

## Why this matters
Hash tables are the most widely used symbol-table implementation in practice (Java's `HashMap`/`HashSet`). This section explains *why* a good `hashCode()` matters, what Assumption J actually buys you, and the real mathematics behind "hash tables are O(1) on average."

## Direct quotes from the source
> [!quote] On the time-space tradeoff
> "Hashing is a classic example of a time-space tradeoff... it turns out that we can trade off time and memory in hashing algorithms by adjusting parameters, not by rewriting code."

> [!quote] On Assumption J
> "The hash functions that we use uniformly and independently distribute keys among the integer values between 0 and M-1... Few programmers check for independence, however, and this property is rarely satisfied."

> [!quote] On hash function requirements
> "A bad hash function is a classic example of a performance bug: everything will work properly, but much more slowly than expected."

> [!quote] On the cost of losing order
> "The whole point of hashing is to uniformly disperse the keys, so any order in the keys is lost when hashing... if you need to quickly find the maximum or minimum key... hashing is not appropriate."

## The chapter in full (so you never need to go back to the source)

### 1. The two-part problem: hash function + collision resolution
A **hash function** converts a key into an array index `[0, M-1]`. Ideally, different keys map to different indices, but this is generally impossible to guarantee, so a **collision-resolution** strategy is also needed.

**Modular hashing** (for integers): choose table size `M` **prime**, compute `k % M`. Using a prime matters — e.g. if keys are US area codes (historically clustered with middle digit 0/1) and `M=100`, a non-prime table size fails to disperse them; `M=97` (prime) does far better, since a prime modulus is far less likely to share structure with patterns in the keys. The same logic applies to IP addresses and other non-random-but-structured key sources: always use a table size that's prime, not a power of 2, if relying on modular hashing's dispersion.

**Strings** (and by extension any multi-part key): treat as a huge base-R integer and apply Horner's method: `hash = (R*hash + s.charAt(i)) % M` across all characters — N multiplications/additions/mods total, using a small prime `R` (e.g. 31) so all character bits contribute. **Compound keys** (e.g. a `Date` with day/month/year) use the same idea: `hash = (((day*R + month) % M)*R + year) % M`.

**Java's `hashCode()` convention**: every object inherits a `hashCode()` (32-bit int). Consistency requirement: `a.equals(b)` implies `a.hashCode() == b.hashCode()` (the converse is *not* required — different objects may share a hash code, which is exactly what collision resolution handles). Default `hashCode()` returns the object's machine address (rarely useful) — any custom key type needs to override **both** `hashCode()` and `equals()` together. Standard pattern for combining several fields (shown for a `Transaction` with `who`/`when`/`amount`):
```java
public int hashCode() {
    int hash = 17;
    hash = 31 * hash + who.hashCode();
    hash = 31 * hash + when.hashCode();
    hash = 31 * hash + ((Double) amount).hashCode();
    return hash;
}
```
To convert any `hashCode()` into a valid array index: `(x.hashCode() & 0x7fffffff) % M` — masks off the sign bit, then applies modular hashing.

**Software caching**: if hashing is expensive, cache the computed hash in an instance variable after first computation (Java does exactly this for `String`).

Three requirements for a good hash function: **consistent** (equal keys → equal hashes), **efficient**, **uniform** (disperses keys evenly). **Assumption J** (uniform hashing assumption) — the idealized, never-fully-verifiable assumption that hash functions uniformly and independently distribute keys — underlies essentially all of the chapter's performance analysis, even though it's acknowledged to be unachievable in the strict mathematical sense and rarely actually checked by working programmers.

### 2. Separate chaining
Build, for each of the `M` array indices, a symbol table (the book reuses `SequentialSearchST`) of the keys that hash there. `get()`/`put()` both: compute `hash(key)`, then delegate to that bucket's `SequentialSearchST.get()`/`.put()`.

```java
public class SeparateChainingHashST<Key, Value> {
    private int N, M;
    private SequentialSearchST<Key, Value>[] st;
    public SeparateChainingHashST() { this(997); }
    public SeparateChainingHashST(int M) {
        this.M = M;
        st = (SequentialSearchST<Key, Value>[]) new SequentialSearchST[M];
        for (int i = 0; i < M; i++) st[i] = new SequentialSearchST();
    }
    private int hash(Key key) { return (key.hashCode() & 0x7fffffff) % M; }
    public Value get(Key key) { return st[hash(key)].get(key); }
    public void put(Key key, Value val) { st[hash(key)].put(key, val); }
}
```
Average list length is always exactly `N/M`, *regardless* of key distribution (a basic counting fact — total keys divided by total lists). **Proposition K** (under Assumption J): the probability that any given list's length is within a small constant factor of `N/M` is extremely close to 1, via a binomial/Poisson-distribution argument (Knuth-style analysis) — concretely, if average list length is 10, the probability any specific list exceeds 20 keys is < 0.0084; if average length is 20, probability of exceeding 40 is < 0.0000016. **Property L**: search miss/insert cost is `~N/M` compares — validated empirically (not just theoretically) across decades of real-world hash table usage, even with hash functions that are not perfectly uniform in the strict technical sense.

**Deletion**: hash to the right bucket, then call that bucket's own `delete()` — reusing existing linked-list code rather than reimplementing deletion logic.

**Table size `M`**: not a critical choice for separate chaining — too small just means slightly longer lists (graceful degradation), too large wastes some empty-bucket space. Default `M = 997` (prime) gives roughly 1000x speedup over `SequentialSearchST` for large tables. Can also resize dynamically (see below) if the key count isn't known ahead of time.

**Ordering is lost**: hashing deliberately scrambles key order for uniform dispersal, so none of `min`/`max`/`floor`/`ceiling`/range-query operations can be supported efficiently — any such operation on a hash table costs `O(N)` (must scan everything), making hash tables fundamentally unsuitable whenever order-based queries matter.

### 3. Linear probing (open addressing)
Store `N` key-value pairs in a table of size `M > N`, using the table's *own empty slots* for collision resolution (no linked lists at all — hence "open addressing"). On collision, just check the **next** slot (`(i+1) % M`, wrapping around), continuing until finding either the key (hit) or a null slot (miss).

```java
public class LinearProbingHashST<Key, Value> {
    private int N, M = 16;
    private Key[] keys; private Value[] vals;
    private int hash(Key key) { return (key.hashCode() & 0x7fffffff) % M; }
    public void put(Key key, Value val) {
        if (N >= M/2) resize(2*M);
        int i;
        for (i = hash(key); keys[i] != null; i = (i+1) % M)
            if (keys[i].equals(key)) { vals[i] = val; return; }
        keys[i] = key; vals[i] = val; N++;
    }
    public Value get(Key key) {
        for (int i = hash(key); keys[i] != null; i = (i+1) % M)
            if (keys[i].equals(key)) return vals[i];
        return null;
    }
}
```

**Deletion is genuinely tricky**: you cannot simply null out the deleted key's slot, because that could prematurely terminate the probe sequence for a *different* key that was inserted later into the same cluster, making it unfindable. The correct approach: find and remove the key, then **re-insert every subsequent key in that cluster** (walking forward until hitting a null slot) — each one via a full `put()` call, since its own correct position might now shift.

**Clustering**: contiguous runs of occupied slots. Crucially, under Assumption J, **long clusters tend to get longer faster than short ones** (any new key hashing anywhere into an existing cluster extends it), so clustering is a genuine, self-reinforcing risk as the table fills.

**Load factor** `α = N/M` means something different here than for chaining: it's the *fraction of occupied slots*, and **must stay below 1** (a full table makes a search miss loop forever) — in practice the book keeps it below 1/2.

**Proposition M** (Knuth, 1962 — a landmark analysis): average probes for a search hit ≈ `½(1 + 1/(1-α))`; for a search miss/insert ≈ `½(1 + 1/(1-α)²)`. At `α = 1/2`: ~1.5 probes for a hit, ~2.5 for a miss — fast. As `α → 1`, both blow up.

### 4. Array resizing and amortized analysis
Both schemes support dynamic resizing (Chapter 1's doubling/halving technique): for linear probing, `resize(2M)` when `N >= M/2` (keeps load factor ≤ 1/2), and `resize(M/2)` when `N <= M/8` after a deletion (keeps load factor ≥ 1/8) — resizing rebuilds a fresh table and re-inserts every key (since hash values depend on `M`). For separate chaining, resizing is the same idea but optional (chaining degrades gracefully even without it; linear probing **requires** it, since an unresized, overfull probing table risks an infinite loop).

**Proposition N**: with array resizing, any sequence of `t` operations from an empty hash table runs in **expected time proportional to t**, with memory usage always within a constant factor of the actual key count — this is the hash-table analogue of Chapter 1's amortized array-doubling argument, combined with Propositions K and M.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Hash function | Converts key → index `[0, M-1]`; modular hashing (`k % M`, prime M) for integers |
| hashCode() contract | `a.equals(b)` ⟹ `a.hashCode() == b.hashCode()` (not the converse) |
| Assumption J | Idealized uniform, independent key dispersal — never fully verified, but guides design |
| Separate chaining | Array of buckets, each a linked list/ST; avg list length always N/M |
| Proposition K | List lengths concentrate tightly around N/M (binomial/Poisson) |
| Linear probing | One big array; collisions resolved by scanning to next open slot |
| Load factor α | Chaining: avg keys/list (can exceed 1). Probing: fraction full (must stay <1, keep ≤1/2) |
| Proposition M | Avg probes ≈ ½(1+1/(1-α)) hit, ½(1+1/(1-α)²) miss |
| Deletion (probing) | Must re-insert the rest of the cluster after removing a key — nulling the slot breaks later lookups |
| Ordered ops | Not supported efficiently by any hash table — order is deliberately destroyed |

## Explain it simply (the Feynman test)
A hash table is like a huge wall of labeled mailboxes, and the **hash function** is a (deliberately scrambling) formula that turns any name into a mailbox number — so you can go straight to roughly the right box instead of searching every box. The problem: two different names can scramble to the *same* box number (a **collision**).

**Separate chaining** solves this by letting each mailbox hold a small stack of letters instead of just one — if two names land on the same box, both letters just go in that box's little pile, which you then search through (a short, cheap search, if the piles stay small).

**Linear probing** solves it differently: there's only ever one letter per box, so if your box is taken, you just try the next box over, then the next, until you find an empty one. The catch: if a lot of boxes near each other fill up, you get a "traffic jam" (a **cluster**) that makes nearby insertions and searches slower and slower.

The one real cost of either approach: once everything's scrambled into mailbox numbers, you've thrown away any sense of alphabetical order — there's no way to quickly ask "who comes right before Smith?" anymore. That's the price hashing pays for its speed.

## First-principles breakdown
**Claim: hash tables give expected O(1) search/insert, but this is fundamentally a probabilistic guarantee, not an absolute one.**
1. *Plain statement*: hashing's speed comes from spreading keys evenly across many "buckets" so each bucket stays small — but "evenly" is a statement about probability/distribution, not a hard guarantee for any specific set of keys.
2. *Assumption*: Assumption J — that the hash function disperses keys as if uniformly and independently random. This is explicitly, honestly flagged by the book as unverifiable in the strict sense and routinely un-checked by working programmers.
3. *Ground truth*: no fixed, deterministic hash function can be uniform for *every possible* input set simultaneously — for any fixed hash function, there exists some pathological key set that collides it into a single bucket (a basic pigeonhole-style fact about deterministic functions), so "expected O(1)" is only meaningful when the actual keys used resemble "typical"/non-adversarial input.
4. *Rebuild*: the entire performance story (Propositions K and M) is conditional on Assumption J holding approximately — when it does (the overwhelmingly common case for real-world string/integer keys with decent hash functions), the probabilistic concentration results kick in and give genuinely excellent average performance; when it doesn't (a bad or exploitable hash function, or adversarially chosen keys), performance can silently degrade to `O(N)` with zero errors or warnings — exactly the "performance bug" framing the book uses.
5. *Boundary*: this is precisely why hash-flooding/denial-of-service attacks against naive hash tables are a real, documented security concern in practice (an attacker who can predict or control a weak hash function's collisions can force a server's hash table into worst-case linear behavior) — the book's purely algorithmic framing doesn't mention this security angle explicitly, but it's a direct, real-world consequence of Assumption J being an assumption, not a guarantee.

## Visual representation

```mermaid
flowchart LR
    Key["key"] --> Hash["hash(key) = (key.hashCode() & 0x7fffffff) % M"]
    Hash --> Bucket0["bucket 0: []"]
    Hash --> Bucket1["bucket 1: [A, X]"]
    Hash --> BucketM["bucket M-1: [B]"]
```

```mermaid
flowchart TD
    Insert["insert key, hash = i"] --> Check{"keys[i] == null?"}
    Check -->|yes| Place["place key at i"]
    Check -->|no, keys[i] == key| Update["update value at i"]
    Check -->|no, different key| Next["i = (i+1) % M, try again"]
    Next --> Check
```

## Worked example — built directly in your vault
Implemented and verified both hash table variants in `Examples/`:
- `Examples/SeparateChainingHashST.java` — array of `SequentialSearchST` buckets.
- `Examples/LinearProbingHashST.java` — parallel `keys[]`/`vals[]` arrays with probing and array-doubling resize.
- `Examples/HashTableDemo.java` — builds both from `"S E A R C H E X A M P L E"`, confirms correct lookups (`E -> 12`), inserts 2,000 random integer keys into each, confirms all are retrievable, and for `LinearProbingHashST` specifically confirms the load factor never exceeds 1/2 (resize is working) and that delete-then-reinsert-cluster correctness holds by deleting several keys mid-cluster and confirming every surviving key is still findable afterward.

## Real-world implementation guide
1. Default to your language's built-in hash map (`java.util.HashMap`) for ordinary key-value lookup — it is essentially `SeparateChainingHashST` (actually a hybrid with tree-based buckets for pathological cases since Java 8) with a well-tested `hashCode()`/`hash()` pipeline.
2. If you define a custom key type, **always override `hashCode()` and `equals()` together**, and keep them consistent — this is the single most common source of "my HashMap silently doesn't find keys I just inserted" bugs.
3. Never use a hash table when you need ordered operations (`floor`, `ceiling`, range queries, min/max) — reach for `TreeMap` (3.3) instead; a hash table will force you into `O(N)` for these.
4. If you're hashing user-controlled or adversarial input in a security-sensitive context (e.g., a public-facing server keyed by request data), be aware of hash-flooding risk — most modern language hash-map implementations mitigate this with randomized seeding, but it's worth confirming for anything genuinely exposed to untrusted input.

Checklist:
- [ ] Audit any custom key class in your code: does it override both `hashCode()` and `equals()`, consistently?
- [ ] Confirm you're not accidentally relying on hash-table iteration order anywhere (it's unspecified and can change between runs/versions).

## What the source doesn't tell you — community perspective (2024–2025)
- Since Java 8, `HashMap` buckets that grow too large (default threshold 8) are converted internally from linked lists to **red-black trees** (3.3's structure!) specifically to guard against the worst-case `O(N)` degradation from pathological collisions — a real-world hybrid of this section and the previous one, not described in this 2011-published edition of the book.
- Hash-flooding denial-of-service attacks (exploiting predictable/weak hash functions to force worst-case collision chains) are a well-documented real-world security issue (e.g., the widely cited 2011 "Efficient Denial of Service Attacks on Web Application Platforms" research, and subsequent mitigations like randomized hash seeds in PHP, Python, and the JVM) — a direct practical consequence of Assumption J failing against an adversary rather than random data.
- Community discussion of `HashMap` vs `TreeMap` vs `LinkedHashMap` in Java consistently centers on exactly this section's tradeoff: raw average-case speed with no order (`HashMap`) vs. guaranteed order with `O(log N)` (`TreeMap`) vs. insertion-order preservation at a small constant overhead (`LinkedHashMap`, not covered in this book).

## Deeper commentary — how this applies to your setup specifically
Any code using `HashMap`/`HashSet`/dictionary-style collections is implicitly relying on everything in this section — the practical takeaway is mostly about correctly implementing `hashCode()`/`equals()` for custom types and recognizing when you've accidentally needed ordered operations from a structure that fundamentally can't provide them efficiently.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory.

## Practical / actionable takeaways
- [ ] Always override `hashCode()` and `equals()` together for custom key types, never just one.
- [ ] Use a prime table size for modular hashing to avoid structural key patterns causing poor dispersion.
- [ ] Reach for `TreeMap` instead of `HashMap` the moment you need any order-based query.
- [ ] Remember that hash table performance guarantees are *probabilistic* (Assumption J), not absolute — be alert to pathological/adversarial key sets in security-sensitive contexts.

## Questions / things to decide for your own vault
- Worth a short cross-link note connecting this section's Assumption J to the hash-flooding security research mentioned above, since the book itself (written before these attacks were widely publicized) doesn't connect the dots?

## Practice
- Exercises: [[Chapter 3.4 - Exercises]] · Answers: [[Chapter 3.4 - Exercises - Answers]]
- Quiz: [[Chapter 3.4 - Quiz]] · Answers: [[Chapter 3.4 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3.4 - First-Principles Assignments]] · Answers: [[Chapter 3.4 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch3-4` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
- [Efficient Denial of Service Attacks on Web Application Platforms (2011, Alexander Klink & Julian Wälde)](https://events.ccc.de/congress/2011/Fahrplan/attachments/2007_28C3_Effective_DoS_on_web_application_platforms.pdf) — the real-world hash-flooding vulnerability stemming from predictable hash functions, a direct practical consequence of Assumption J failing against an adversary.

## Footnotes
No book endnotes correspond specifically to this section; Knuth's 1962 linear-probing analysis (Proposition M) is cited inline in the text itself.

## Claude's pick — what I'd flag as most important
- Assumption J, explicitly flagged by the authors as unverifiable yet foundational, is the honest core of this whole section — nearly every hash table performance claim you've ever heard ("O(1) average case") rests on it quietly holding in practice.
- The deletion subtlety in linear probing (nulling a slot can break later lookups) is a genuinely easy bug to introduce if implementing this from scratch, and a good concrete example of a data structure where the "obvious" operation is wrong.
- Losing all key order is the one unavoidable cost of hashing — worth remembering as a fast heuristic for "do I even want a hash table here?" before reaching for one.

## Related
- Previous: [[Chapter 3.3 - Balanced Search Trees]]
- Next: [[Chapter 3.5 - Applications]]
- MOC: [[Algorithms, 4th Edition - MOC]]
