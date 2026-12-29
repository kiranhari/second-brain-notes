---
tags: [algorithms, searching, symbol-tables, applications]
source: "Algorithms, 4th Edition — Sedgewick & Wayne"
chapter: "3.5"
---

> [!cite] Citation
> Sedgewick, R., & Wayne, K. (2011). *Algorithms* (4th ed.), Section 3.5 "Applications," pp. 485–512. Addison-Wesley.

> [!summary] Summary
> This section is the payoff for the whole chapter: it takes the symbol-table implementations built in 3.1–3.4 and shows them put to work. It introduces the **SET** API (a symbol table stripped of values), filter clients (`DeDup`, `WhiteFilter`, `BlackFilter`), dictionary clients (`LookupCSV`), indexing clients (`LookupIndex`, `FileIndex`), and `SparseVector`, a symbol-table-backed sparse vector that turns an O(N²) matrix-vector multiply into an O(N + nonzeros) one — the trick that made PageRank (and early Google) computationally possible.

## Why this matters

Every one of the last four sections built a data structure. This section is where you learn to *think* in symbol tables — to recognize, in an unrelated problem, that what you actually need is a `get()`/`put()`/`contains()` interface. That recognition skill transfers directly to interview problems (dedup, inverted index, LRU cache, sparse matrix) and to real systems (DNS, routers, compilers, search engines).

## Direct quotes

> [!quote] On the universality of the abstraction
> "Whenever you specify something by name, there is a symbol table at work. Your computer's file system or the web might do the work for you, but there is still a symbol table there somewhere." (p.391/499 area)

> [!quote] On hashing vs. BSTs as the real decision
> "It is clear from the table that, for typical applications, your decision comes down to a choice between hash tables and binary search trees." (p.487)

> [!quote] On sparse vectors and scale
> "Programmers who do not take advantage of the potential to save time and space in this way severely limit their potential to solve practical problems, while programmers who do take factor-of-a-billion speedups when they are available are likely to be able to address problems that could not otherwise be contemplated." (p.504–505)

## The chapter in full

### Which symbol-table implementation should I use?

The book closes out Chapter 3 with a summary table comparing every implementation built so far:

| Algorithm | Key interface | Worst search | Worst insert | Avg search hit | Avg insert |
|---|---|---|---|---|---|
| Sequential search (unordered list) | `equals()` | N | N | N/2 | N |
| Binary search (ordered array) | `compareTo()` | lg N | N | lg N | N/2 |
| BST | `compareTo()` | N | N | 1.39 lg N | 1.39 lg N |
| Red-black BST (2-3 tree) | `compareTo()` | 2 lg N | 2 lg N | 1.00 lg N | 1.00 lg N |
| Separate chaining† | `equals()`+`hashCode()` | <lg N | <lg N | N/(2M) | N/M |
| Linear probing† | `equals()`+`hashCode()` | c·lg N | c·lg N | <1.50 | <2.50 |

† assumes a uniform, independent hash function.

For typical applications the real decision is **hash table vs. red-black BST**:

- **Hashing wins** when keys are a standard or simple type, search needs to be as fast as possible, and you don't need ordering operations. Code is simpler; no `compareTo()` design burden.
- **Red-black BSTs win** when you need `rank()`, `select()`, range search, sorted iteration, or guaranteed worst-case performance (hashing's worst case, from adversarial inputs, is unbounded without defenses — see [[Chapter 3.4 - Hash Tables]]'s hash-flooding discussion).

**Java library mapping** (this matters for reading real code):
- `java.util.TreeMap` / `TreeSet` → red-black BST. Doesn't expose `rank()`/`select()` directly but supports operations (`higherKey`, `headMap`, etc.) that let you build them.
- `java.util.HashMap` / `HashSet` → separate chaining, resized to keep load factor ≈ 0.75 (and since Java 8, buckets that grow past a threshold treeify into red-black trees — a hybrid defense against the worst case).

The book's own convention for the rest of the text: use the name **ST** to mean "red-black BST symbol table" and **HashST** to mean "linear-probing hash symbol table" in client code, so client code doesn't commit to one underlying implementation.

### Primitive types and duplicate keys (design notes, not built here)

Two practical adaptations the book flags but doesn't fully implement in this section:

1. **Primitive types.** Boxing `int`/`double` keys and values as `Integer`/`Double` costs two extra memory references per entry. For billion-scale tables this matters; the book defers a primitive-specialized implementation to Exercise 3.5.4/3.5.5.
2. **Duplicate keys.** The book's ST/SET convention disallows duplicate keys — "last write wins," and it's the client's job to layer multiplicity on top (e.g., storing a `Queue` of values per key, exactly what `LookupIndex` does below). Modifying BST/red-black-BST/hash tables to natively store duplicates is possible but is left to exercises (3.5.8–3.5.10).

### The SET API

Some clients never need values — just "is this key present?" That's the **SET** API:

```java
public class SET<Key>
    SET()                     create an empty set
    void add(Key key)         add key into the set
    void delete(Key key)      remove key from the set
    boolean contains(Key key) is key in the set?
    boolean isEmpty()         is the set empty?
    int size()                number of keys in the set
```

Any symbol-table implementation becomes a SET by ignoring values (or by wrapping it with a dummy value, which is what [`SET.java`](Examples/SET.java) and [`HashSET.java`](Examples/HashSET.java) in this vault actually do — see the worked example). Ordered sets (built on red-black BST) are named `SET`; unordered (built on hashing) are named `HashSET`, mirroring the ST/HashST convention above.

### Filter clients

These are "early internet" programs: read a stream of strings from standard input, decide which to keep, write only those to standard output. They matter because they run in constant memory relative to the *distinct* key count, not the total input length — critical when input is an unbounded stream (e.g., live traffic) rather than a file you can load wholesale.

- **Dedup**: keep a `HashSET` of keys seen so far; print a key the first time it's seen, skip it every time after. Output preserves input order, with duplicates removed.
- **WhiteFilter**: build a `HashSET` from a *separate* list file; pass through only words from standard input that are *in* that set (an allowlist — "let my friends' email through").
- **BlackFilter**: the same code with the test negated — block words that are in the set (a denylist — "block known spammers"). Real systems: credit-card fraud blacklists, router/firewall allowlists.

### Dictionary clients

A **dictionary client** builds a symbol table once (from a file) and then answers `get()` queries against it. The book's list of real-world "symbol table in disguise" examples is worth internalizing as a checklist: phone book, dictionary, stock ticker → price, genomics (codon → amino acid), compiler (variable name → memory location), file system (filename → disk location), and DNS (hostname → IP address).

`LookupCSV` is the generic version: given a `.csv` file and two column indices (key field, value field), it builds an `ST<String,String>` and then answers queries from standard input. The field-index parameterization is what makes one program work for amino-acid tables, Dow Jones history, IP lookups, and UPC codes — same code, different column choices.

### Indexing clients — when one key maps to many values

A **dictionary** has one value per key. An **index** has *many* values per key (e.g., amino acid → list of codons; account number → list of transactions; search term → list of matching pages). You get there by storing a `Queue` (or `SET`) as the *value* in an `ST<Key, Queue<Value>>` — this is the single idea `LookupIndex` and `FileIndex` both exploit.

`LookupIndex` goes one step further: it builds **both** the index and its own **inverted index** in the same pass, by populating two symbol tables (`st` for key→values, `ts` for value→keys) inside one loop. Query either `st` or `ts` with the same input and you get "forward" or "inverted" lookup for free. In the amino-acid file this gives you both directions (codon → amino acid, and amino acid → list of codons) from code that never special-cased either direction.

**Inverted index** is the general name for "look up by the *thing that's normally a value* and get back the keys that reference it" — book index (term → pages), compiler symbol table (identifier → places used), file search (term → matching files), IMDB (performer → movies, inverted from movies → performers). `FileIndex` builds exactly this: for each file, read every word, and for every word add that file to a `SET<File>` keyed by the word. Query a word, get back every file containing it — which is literally how early desktop/file search and the core of web search both work.

### Sparse vectors — the idea behind PageRank

The chapter's most consequential example. Ordinary matrix-vector multiplication (`b[i] = Σⱼ a[i][j]·x[j]`) costs **O(N²)** time and space for an N×N matrix. For the web graph that underlies PageRank — N in the tens of billions at the time Brin and Page built it, far more since — N² is astronomically infeasible (>10²⁰).

The fix: almost all of that matrix is zero (each web page links to only a handful of others). Represent each row as a `SparseVector`, a thin wrapper around a hash symbol table (`HashST<Integer, Double>`) that stores only the nonzero entries:

```java
public double dot(double[] that) {
    double sum = 0.0;
    for (int i : st.keys()) sum += that[i] * this.get(i);
    return sum;
}
```

Because the loop only visits `st.keys()` — the nonzero indices — the cost of a dot product (and hence a full matrix-vector multiply) drops to **O(N + nonzeros)**. For PageRank's web-scale matrices, this is a speedup "by a factor of 10 billion or 100 billion or more," in the book's own words — not an incremental optimization, but the difference between a computation being possible at all or not.

## Core concepts

| Concept | One-line definition |
|---|---|
| SET | A symbol table API with values dropped — just membership, insert, delete |
| Filter client | Reads a stream, writes a subset of it, using a SET to decide "keep or drop" |
| Dictionary client | Builds an ST once from a file, then answers one-value-per-key queries |
| Index | An ST where each key maps to *many* values (stored as a Queue or SET) |
| Inverted index | An index built with keys and values swapped — "who references this?" |
| Sparse vector/matrix | A vector/matrix represented as a symbol table of its nonzero entries only |

## Explain it simply (Feynman test)

Imagine your contacts app. A normal address book (dictionary) maps one name to one phone number. Now imagine a *group chat app* that needs to know, for every person, which group chats they're in — that's an index, because one person maps to *many* groups. Now flip it: for every group chat, who's in it? That's the exact same data, just read backwards — the inverted index. A search engine's "find pages with this word" is doing nothing more exotic than that flip: for every word, which pages contain it, built by reading every page once and noting every word it has.

The sparse vector trick is just: don't write down the zeros. If you're taking attendance in a 10,000-seat stadium and only 40 people showed up, you don't write "seat 1: absent, seat 2: absent, ... seat 9999: absent, seat 10000: present" — you just write down the 40 names that are present. Multiplying two mostly-empty lists together only requires checking the few spots where both have something — everything else is 0×anything = 0, so skip it.

## First-principles breakdown

**Claim:** representing a sparse matrix as per-row symbol tables makes matrix-vector multiplication fast.

1. **Name the assumption:** "fast" has to be measured against what work is actually unavoidable — you cannot compute a dot product without touching every *nonzero* pair of entries, full stop.
2. **Ground truths:**
   - A dot product's true information requirement is: visit every index where *either* operand could contribute something nonzero (since `0 × x = 0` contributes nothing).
   - A symbol table lets you iterate over "the indices I have a value for" in time proportional to how many such indices exist, not how many indices are *theoretically possible*.
3. **Rebuild from there:** if a row has `k` nonzero entries, the minimum possible work for a dot product against that row is O(k) (you must at least look at each nonzero entry once). `SparseVector.dot()` does exactly O(k) work (one hash lookup/key-visit per stored entry) — it is not an approximation of the optimal algorithm, it *is* the optimal algorithm, given the sparsity.
4. **Find the boundary:** this stops being a win the moment the matrix stops being sparse. If every row has N/2 nonzero entries, `SparseVector` costs the same as a dense array but with hash-table constant-factor overhead on top — strictly worse. The technique's entire value proposition is conditional on `nonzeros ≪ N²`; sparsity isn't a nice-to-have, it's the premise the whole speedup depends on.

## Visual representation

```mermaid
flowchart TD
    A["ST / SET family"] --> B["Filter clients<br/>(SET only, no values)"]
    A --> C["Dictionary clients<br/>(ST, one value per key)"]
    A --> D["Indexing clients<br/>(ST&lt;Key, Queue&lt;Value&gt;&gt;)"]
    A --> E["Sparse vector/matrix<br/>(HashST&lt;int, double&gt;)"]

    B --> B1[DeDup]
    B --> B2[WhiteFilter / BlackFilter]

    C --> C1[LookupCSV]

    D --> D1["LookupIndex<br/>(builds index + inverted index together)"]
    D --> D2["FileIndex<br/>(inverted index of word → files)"]

    E --> E1["SparseVector.dot()<br/>O(N + nonzeros) instead of O(N²)"]
    E1 --> E2["PageRank / early Google"]
```

```mermaid
flowchart LR
    subgraph "LookupIndex — one pass builds both directions"
        F["Line: Serine,TCT,TCA,TCG"] --> G["st: Serine -> [TCT,TCA,TCG]"]
        F --> H["ts: TCT -> [Serine]<br/>ts: TCA -> [Serine]<br/>ts: TCG -> [Serine]"]
    end
```

## Worked example — built directly in your vault

This section's worked example is unusually broad because the content itself is "a tour of clients," not one data structure. Every client below is a real, compiled, and executed Java program in [Examples/](Examples/):

**Shared infrastructure added this section:**
- [`SET.java`](Examples/SET.java) / [`HashSET.java`](Examples/HashSET.java) — thin wrappers that store a dummy value in, respectively, [`RedBlackBST`](Examples/RedBlackBST.java) and [`LinearProbingHashST`](Examples/LinearProbingHashST.java), exposing only `add`/`contains`/`isEmpty`/`size`/iteration. (`RedBlackBST` gained a `contains()` method to support this.)
- [`In.java`](Examples/In.java) — upgraded from a static-only `readInts()` helper (all that Section 1.1 needed) to a full instance-based reader supporting `hasNextLine()`/`readLine()` (line mode) and `isEmpty()`/`readString()` (whitespace-token mode), matching what the booksite's real `In` class offers. The original static `readInts()` is preserved unchanged, so [`BinarySearch.java`](Examples/BinarySearch.java) from Section 1.1 still compiles and runs exactly as before.
- [`StdIn.java`](Examples/StdIn.java) — gained `readLine()` alongside the existing `readString()`/`isEmpty()`.

**Filter clients**, run against a `tinyTale.txt` built from the book's own tale-of-two-cities excerpt:
- [`DeDup.java`](Examples/DeDup.java) — verified it prints each of the 20 distinct words in the tale exactly once, in first-occurrence order.
- [`WhiteFilter.java`](Examples/WhiteFilter.java) against a `list.txt` of `{was, it, the, of}` — verified every line of output is exactly `it was the of`, repeated once per input line, matching the book's own sample run exactly.
- [`BlackFilter.java`](Examples/BlackFilter.java) — verified it's the exact complement: every word in the tale *except* `{was, it, the, of}`, confirming it really is `WhiteFilter` with the test negated rather than a separate implementation.

**Dictionary and indexing clients:**
- [`LookupCSV.java`](Examples/LookupCSV.java) against a small `ip.csv` — queried `128.112.136.35` and got back `www.cs.princeton.edu`, matching the book's own worked example exactly.
- [`LookupIndex.java`](Examples/LookupIndex.java) against a two-line `aminoI.txt` (`Serine,TCT,TCA,TCG,AGT,AGC,TCG`) — queried `Serine` and got the full codon list back (forward index); queried `TCG` and got `Serine` back **twice**, correctly reflecting that the book's own sample data lists `TCG` as a codon for Serine twice over (confirming the inverted index doesn't silently dedup — it's a true multi-value index).
- [`FileIndex.java`](Examples/FileIndex.java) against four small files reproducing the book's own `ex1.txt`–`ex4.txt` example — queried `age` and got `ex3.txt, ex4.txt`; queried `was` and got all four files. Both match the book's own sample output exactly.

**Sparse vector:**
- [`SparseVector.java`](Examples/SparseVector.java) plus [`SparseVectorDemo.java`](Examples/SparseVectorDemo.java) — verified `dot()` against a hand-checked 3-nonzero-entry example, then stress-tested it against a brute-force dense dot product over 2,000 entries (only ~54 nonzero) and confirmed exact agreement, proving the sparse and dense computations are mathematically identical while the sparse one does roughly 36× less work in this case.

All programs compiled with `javac` and ran with `java` — no simulated output.

## Real-world implementation guide

**Checklist for "is this problem secretly a symbol table?"**
- [ ] Am I mapping one kind of named thing to another? (name → number, term → location, ID → record) → dictionary client.
- [ ] Does one key need to map to *more than one* value? → wrap the value in a `Queue`/`SET`/list; you now have an index.
- [ ] Do I need to query in the *other* direction too (value → keys)? → build a second symbol table alongside the first, populated in the same pass (don't do two passes — `LookupIndex`'s one-pass trick is the pattern).
- [ ] Is my matrix/array/grid mostly empty? → don't allocate it densely; key it by `(row, col)` or per-row index in a hash table, and iterate only over `.keys()`.
- [ ] Do I only care about membership, not an associated value? → use a SET, not a full symbol table; it's a clearer signal of intent even if the underlying cost is the same.

**Common pitfalls:**
- Forgetting that an index's value type (`Queue<V>`) needs to be lazily created — check `contains(key)` before the first `enqueue`, or you'll NPE on the first insert for a new key (`LookupIndex` and `FileIndex` both show the idiom: `if (!st.contains(key)) st.put(key, new Queue<>())`, *then* `st.get(key).enqueue(...)`).
- Treating "sparse" as a property of the *problem* rather than something you must verify. If nonzero density climbs, a sparse representation's constant-factor overhead (hashing, boxing) can make it slower than a plain array — profile before committing, as the book itself recommends at the end of this section.

## What the source doesn't tell you — community perspective

- **Java's own HashMap is the production version of `LinearProbingHashST`/`SeparateChainingHashST` hybrid.** Since Java 8, when a `HashMap` bucket's chain exceeds a threshold (default 8) *and* the table itself is large enough, that bucket treeifies into a red-black tree, giving O(log n) worst case for that bucket instead of O(n). This is a direct, shipped answer to the Section 3.4 hash-flooding DoS concern — if an attacker forces collisions, degradation is bounded logarithmically, not linearly. ([JEP background / `HashMap` source comments, OpenJDK](https://docs.oracle.com/javase/8/docs/technotes/guides/collections/changes8.html))
- **Inverted indexes are the foundational data structure of real search engines** (far beyond this toy `FileIndex`): production systems add relevance scoring (TF-IDF, BM25), positional information (for phrase queries), and compression (since the index itself must fit in memory/SSD at web scale). The core "word → set of documents" idea taught here is genuinely the seed of that entire field. (See the classic reference: Manning, Raghavan & Schütze, *Introduction to Information Retrieval*, free online at [nlp.stanford.edu/IR-book](https://nlp.stanford.edu/IR-book/))
- **PageRank's real iteration** is the power-iteration method for finding the dominant eigenvector of the (sparse, row-stochastic) web link matrix — repeatedly multiplying a probability vector by the sparse matrix until it converges, exactly the `SparseVector.dot()`-based loop this section gestures at. The original paper is short and readable: Brin & Page, *The Anatomy of a Large-Scale Hypertextual Web Search Engine* (1998), [the original Stanford InfoLab preprint](http://infolab.stanford.edu/~backrub/google.html).

## Deeper commentary

The quiet thesis of this entire section is that **the SET/ST abstraction is a lens, not a data structure**. Once you've internalized "a symbol table is anywhere you'd otherwise write `if (name == X) return Y`," you start seeing them everywhere: route tables, caches, memoization tables, compiler scopes, feature flags. The book's closing line of the section — that symbol tables "put us in just that position" of being able to improve costs by factors of 100 billion — is not hyperbole for the PageRank case specifically, it's a statement about what happens generally when you replace an implicit O(N) or O(N²) scan with an explicit, sparsity-aware lookup structure.

## In your own words

*(left blank intentionally for your own notes)*

## Practical / actionable takeaways

- Default to **hashing** for typical lookup-heavy code; reach for a **red-black BST** only when you need ordering operations (`rank`, `select`, range queries, sorted iteration) or a hard worst-case guarantee.
- When you catch yourself about to allocate a dense array/matrix and you suspect most of it will be unused, stop and ask whether a symbol table keyed by index is a better fit — the switch is usually a few lines.
- The "index vs. inverted index" distinction is really just "which side do I query by" — and you can build both directions in the same single pass over the data, which is cheaper than building one and inverting it afterward.

## Questions / things to decide

- At what nonzero-density threshold does `SparseVector` stop being a win over a plain `double[]` in your own workloads? (The book explicitly tells you to measure this, not assume it.)
- Would `FileIndex`'s `SET<File>` be meaningfully different if built on `HashSET` instead of `SET`? (Order of file names in output would become implementation-defined rather than sorted — worth deciding deliberately for a real tool.)

## Practice

- [[Chapter 3.5 - Exercises]]
- [[Chapter 3.5 - Quiz]]
- [[Chapter 3.5 - First-Principles Assignments]]

## Sources

- Sedgewick, R., & Wayne, K. (2011). *Algorithms*, 4th Edition, Section 3.5, pp. 485–512.
- Oracle, [*Java Collections Framework — Java 8 changes*](https://docs.oracle.com/javase/8/docs/technotes/guides/collections/changes8.html) (HashMap treeification).
- Manning, Raghavan & Schütze, [*Introduction to Information Retrieval*](https://nlp.stanford.edu/IR-book/).
- Brin, S. & Page, L. (1998), [*The Anatomy of a Large-Scale Hypertextual Web Search Engine*](http://infolab.stanford.edu/~backrub/google.html).

## Footnotes

None.

## Claude's pick

The `SparseVector` example is the single best "aha" moment in Chapter 3: the exact same `get`/`put`/`keys()` API from Section 3.1 turns out to be the load-bearing idea behind one of the most consequential algorithms of the internet era. Nothing about `SparseVector.java` is clever — it's a 15-line wrapper — and that's precisely the point worth sitting with.

## Related

- Previous: [[Chapter 3.4 - Hash Tables]]
- Next: Chapter 4 (Graphs)
- [[Algorithms, 4th Edition - MOC]]
