---
title: "Chapter 5.2 — Tries"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 5.2
tags: [book-notes, algorithms, java, strings, tries]
status: done
---

# Chapter 5.2 — Tries

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 5 "Strings," Section 5.2 "Tries," pp. 730–757. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> A trie is a search tree built from the *characters* of string keys rather than whole-key comparisons, giving search-hit cost proportional only to the key's length and search-miss cost that barely depends on the number of keys at all — at the cost of significant space, which a ternary search trie (TST) trades back for a logarithmic search-cost factor.

## Why this matters
Chapter 3's BSTs/hash tables treat keys as atomic, comparable blobs. Tries extend the "exploit string structure" idea from 5.1's sorting into *searching*: the same character-by-character branching that made MSD string sort fast becomes, here, the actual shape of a search data structure. This section also introduces string-specific operations (`longestPrefixOf`, `keysWithPrefix`, `keysThatMatch`) that no ordinary symbol table can efficiently offer.

## Direct quotes from the source
> [!quote] On trie performance
> "Search hits take time proportional to the length of the search key. Search misses involve examining only a few characters... one of the crowning achievements of algorithmic technology and a primary factor in enabling the development of the computational infrastructure we now enjoy."

> [!quote] On the key invariant
> "Nodes with null values exist to facilitate search in the trie and do not correspond to keys."

> [!quote] On trie optimality
> "Tries are optimal for search hit—we could not expect to do better than search time proportional to the length of the search key. Whatever algorithm or data structure we are using, we cannot know that we have found a key that we seek without examining all of its characters."

> [!quote] On the space/alphabet tradeoff
> "If space is available, R-way tries provide the fastest search, essentially completing the job with a constant number of character compares. For large alphabets, where space may not be available for R-way tries, TSTs are preferable."

## The chapter in full (so you never need to go back to the source)

### 1. The extended string symbol-table API
Beyond the ordinary `put`/`get`/`delete`/`contains`/`isEmpty`/`size`/`keys` operations from Chapter 3, string keys support three genuinely new, character-aware operations:
- `longestPrefixOf(s)` — the longest key in the table that is a prefix of `s`. With keys `she sells sea shells by the sea shore`: `longestPrefixOf("shell")` → `"she"`; `longestPrefixOf("shellsort")` → `"shells"`.
- `keysWithPrefix(s)` — every key having `s` as a prefix. `keysWithPrefix("she")` → `she, shells`; `keysWithPrefix("se")` → `sells, sea`.
- `keysThatMatch(s)` — every key matching `s`, where `.` is a wildcard matching any single character. `keysThatMatch(".he")` → `she, the`; `keysThatMatch("s..")` → `she, sea`.

### 2. Basic trie structure and anatomy
A **trie** (coined by E. Fredkin, 1960, from "re**trie**val," pronounced "try") is a tree where each node has **R links** (R = alphabet size), each link corresponding to one possible character, plus a **value** field. Each link is labeled implicitly by its *array index*, not stored explicitly — "characters and keys are implicitly stored in the data structure." A node's value is non-null only if some key's *last* character lands there; a node with a null value still exists purely to route the search deeper (it is not itself a key).

Keys drawn with lowercase letters: each node has 26 links; the `i`-th link points to the subtrie for keys whose next character is the `i`-th letter. Diagrams typically omit null links (there are usually many).

### 3. Search in a trie
Follow the link for each successive character of the search key, starting at the root. One of three outcomes:
1. **Search hit**: reach the node for the key's last character, and its value is non-null.
2. **Search miss (null value)**: reach the node for the key's last character, but its value is null (the key is a prefix of something stored, or an internal routing node, but not itself a stored key — e.g. `get("shell")` when only `shells`/`she` are stored).
3. **Search miss (null link)**: hit a null link before exhausting the key's characters (e.g. `get("shore")` when there's no `o`-branch after `sh`).

### 4. Insertion
Search using the key's characters; at the end, either (a) you hit a null link before exhausting the key — create new nodes for each remaining character, setting the last one's value — or (b) you reach the key's last character node directly (it already existed as a routing node, or already held this key) — just (re)set its value.

**Proposition F**: the shape of a trie is independent of insertion/deletion order — there is a **unique** trie for any given key set. (Proof: immediate by induction on subtries.) This is a fundamental difference from every other search tree the book covers (BSTs, red-black trees) — those depend on both the key set *and* the insertion order.

### 5. Node representation and the core TrieST implementation (Algorithm 5.4)
```java
private static class Node {
    private Object val;
    private Node[] next = new Node[R];
}
```
`get(key)` and `put(key, val)` are both short recursive methods carrying a depth parameter `d`: `get` returns null on a null link, returns the node once `d == key.length()`, otherwise recurses into `x.next[key.charAt(d)]` with `d+1`; `put` creates a node if `x` is null, sets `x.val` once `d == key.length()`, otherwise recurses the same way, then returns `x` so the caller can relink it. (`val` must be declared `Object` because Java doesn't support arrays of generics; `get()` casts back to `Value`.)

### 6. Collecting keys, prefix match, and wildcard match
Because keys are only *implicit* in the trie's shape, iterating them requires a recursive `collect(node, prefixSoFar, queue)` that enqueues `prefixSoFar` whenever `node.val != null`, then recurses into every non-null child, appending that child's character to the accumulated prefix. `keys()` = `keysWithPrefix("")`; `keysWithPrefix(pre)` first calls `get()` to find the subtrie rooted at `pre`, then `collect()`s everything below it (prepending `pre`).

`keysThatMatch(pat)` adds a pattern argument to `collect`: at each recursion level, it only follows links for characters matching `pat.charAt(d)` — all `R` links if that position is `.` (wildcard), or just the one matching link otherwise — and never recurses past `pat.length()`.

`longestPrefixOf(s)` uses a `search(x, s, d, length)` helper that updates a running `length` variable to `d` every time it passes through a node with a non-null value, stopping at a null link or the end of `s`; the final remembered `length` is the longest matching prefix found along the way.

### 7. Deletion
Set the key's node's value to null. If that node has any non-null child link, stop — nothing more to do (it's still a useful routing node). If all its links are also null, the node is now entirely dead weight — remove it from its parent's link array, and check the parent the same way, recursively upward. The book's recursive `delete()` implements this naturally: after making the recursive call for the appropriate child, check whether `x.val` and all of `x.next[]` are null — if so, return `null` (telling the parent to drop this node too); otherwise return `x` (keep it).

### 8. Alphabet support
To handle non-default alphabets: add a constructor taking an `Alphabet`, setting `R` to the alphabet's size; use `Alphabet.toIndex()` to convert characters to `[0,R)` indices in `get`/`put`; use `Alphabet.toChar()` to convert back in `keys()`/`keysWithPrefix()`/`keysThatMatch()` (not needed in plain `get`/`put`). This saves substantial space when `R` is known to be small (e.g. DNA's 4-letter alphabet), at the cost of the index-conversion overhead.

### 9. Properties of tries: time
**Proposition G**: search or insert touches at most `1 + (key length)` array accesses — immediate from the recursion's depth parameter. This makes tries **provably optimal for search hits**: you cannot verify a key is present without examining all its characters, under any algorithm.

**Proposition H**: for `N` random keys over an `R`-character alphabet, the *average* number of nodes examined for a **search miss** is `~logᵣN`. Proof sketch: the probability a random search key shares its first `t` characters with at least one of `N` random trie keys is `1-(1-R⁻ᵗ)^N`; summing these probabilities over `t = 0,1,2,...` gives the expected search-miss cost, which works out (via the `(1-1/x)^x ≈ e⁻¹` approximation) to be sharply concentrated around `t ≈ logᵣN`. Practically: for 1 million random keys, an unsuccessful search needs only "three or four nodes," **regardless of whether the keys are 7-digit license plates or 20-digit account numbers** — search-miss cost does not depend on key length at all, only on `N` and `R`.

### 10. Properties of tries: space
**Proposition I**: the number of links in a trie is between `RN` (short/identical-prefix keys) and `RNw` (keys with all-different first characters, `w` = average key length). Rules of thumb: short keys → space near `RN`; long keys → space near `RNw`; **decreasing R saves a huge amount of space**. The book's own worked table: 1 million 7-character CA license plates with R=256 → 256 million links; 20-digit account numbers with R=256 → 4 billion links (R=10 → only 256 million); 28-character URLs with R=256 → 4 billion links; 8-character genomic sequences with R=4 (just A/C/T/G) → only 4 million links.

**One-way branching** (a long run of nodes each with exactly one non-null child) is the main space waster for long keys — fixable (exercise-level) but not always worth the complexity.

Bottom line: **don't use plain R-way tries for large numbers of long keys from large alphabets** — space is proportional to `R` times total key-character count. Otherwise, if space allows, trie performance is "difficult to beat."

### 11. Ternary search tries (TSTs)
A TST trades the R-way array per node for exactly **3 links** (`left`, `mid`, `right`) plus one explicit character `c` per node — each node is effectively a **BST node keyed on one character position**. `left`/`right` move to a smaller/larger character **at the same depth** (still comparing the same key position); `mid` moves to the **next** key character (only once the current character matched exactly). This is to tries exactly what 3-way string quicksort is to MSD string sort — and indeed the book notes the correspondence is precise: "TSTs correspond to 3-way string quicksort in the same way that BSTs correspond to quicksort and tries correspond to MSD sorting."

Algorithm 5.5 (`TST`): `get`/`put` compare `key.charAt(d)` against `x.c`; go `left`/`right` without advancing `d` if less/greater, go `mid` and advance `d` if equal (unless `d` is the last character, in which case set/return the value directly).

**Property F does NOT hold for TSTs** — like any BST, a TST's shape depends on insertion order.

**Proposition J**: a TST built from `N` keys of average length `w` uses between `3N` and `3Nw` links — a factor of `R/3` smaller than the corresponding R-way trie, a dramatic space savings, and typically even better in practice since keys sharing prefixes share nodes.

**Proposition K**: a search **miss** in a TST built from `N` random keys needs `~ln N` character compares on average; a search **hit** or **insertion** needs one character compare **per key character** (not `ln R` extra — just the base trie cost). Reasoning: you take the trie's `logᵣN` (Proposition H), then multiply by the cost of navigating each trie "node" as if it were a mini random-BST over `R` characters (cost `ln R`), giving `(logᵣN)(ln R) = (ln N / ln R)(ln R) = ln N`. Worst case, an unbalanced single node could cost up to `R`.

**Proposition L** (with multiway branching at the root): a search/insert needs roughly `ln N + t ln R` character compares, where the root does `t`-way branching over `R` values before falling into the TST proper — this is the basis of **hybrid TSTs**, which keep an explicit R-way (or R²-way) array just for the first one or two characters, then branch into per-prefix TSTs — mirroring how a person searches a phone book: multiway jump to a letter, binary narrowing within it, then sequential character matching at the end.

TSTs have two further practical virtues beyond space: (1) no need to specify or tune an alphabet — TSTs handle ASCII, Unicode, or anything else gracefully without R-dependent cost; (2) they **automatically adapt to structured keys** (e.g. CA license plates mixing letter positions and digit positions) without any special-case logic — some nodes end up as 10-way-equivalent BSTs, others 26-way-equivalent, purely as an emergent property of what characters actually appear at each position.

### 12. Comparison table and recommendation
The book's summary (rows for BST/red-black-BST/hashing included from Chapter 3 for comparison):

| Data structure | Chars examined, search miss | Memory (N keys, avg length w) | Sweet spot |
|---|---|---|---|
| BST | `c₁(lg N)²` | `64N` | randomly ordered keys |
| Red-black BST | `c₂(lg N)²` | `64N` | guaranteed worst-case performance |
| Linear probing (hashing) | `w` | `32N`–`128N` | built-in types, cached hash values |
| R-way trie | `logᵣN` | `(8R+56)N` to `(8R+56)Nw` | short keys, small alphabets |
| TST | `1.39 lg N` | `64N` to `64Nw` | nonrandom keys, general use |

Practical guidance: **if space allows, R-way tries give the fastest search** (essentially constant character compares); **for large alphabets, TSTs are preferable** (logarithmic character compares vs. hashing's logarithmic *key* compares); hashing can be competitive but can't support ordered operations or the string-specific operations (prefix/wildcard match) this whole section is built around.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Trie | Tree of R-way nodes, one link per possible character; keys implicit in path shape |
| Node value null vs. link null | Null value = "not a stored key here"; null link = "no key continues this way" |
| Search hit/miss | Hit: reach last char, non-null value. Miss: null value at last char, or a null link encountered early |
| Proposition F | Trie shape is unique for a given key set — independent of insertion order (unlike BSTs) |
| Proposition G | Search/insert cost ≤ 1 + key length — tries are provably optimal for search hits |
| Proposition H | Average search-miss cost ~logᵣN — independent of key length! |
| Proposition I | Space: between RN and RNw links — can be huge for long keys/large alphabets |
| TST | 3 links + 1 char per node; left/right = same depth, mid = next depth |
| Proposition J | TST space: 3N to 3Nw links — R/3 smaller than the R-way trie |
| Proposition K | TST search miss ~ln N compares; search hit/insert = 1 compare per key char |
| Hybrid TST | Explicit R-way (or R²-way) branching at the root, TST below — like searching a phone book |

## Explain it simply (the Feynman test)
Imagine a trie as a giant filing cabinet shaped like a tree. To file (or find) the word "cat," you open drawer "c," then within it drawer "a," then within that drawer "t" — and whatever's sitting in that final "t" slot is the value for "cat." If you open drawer "c," then "a," then "r" instead, you're now looking for "car" — a completely different slot, even though you shared two drawers' worth of the journey. The structure of the cabinet only ever depends on which words you've filed, never on the order you filed them in — unlike alphabetizing index cards in a box, where the final arrangement of cards genuinely can depend on what order you inserted them.

The catch: that filing cabinet needs 26 drawers at *every single level*, even if only one of them ever gets used. For short words or a small alphabet (like DNA's 4 letters), that's fine. For long words from a huge alphabet (say, every Unicode character), you're building an enormous cabinet with almost every drawer sitting empty.

A TST fixes this by replacing each level's "26 drawers" with a tiny 3-way signpost instead: "is your next letter before, equal to, or after 'm'?" You follow signposts (sometimes several, to narrow down within one level) until you match the current letter exactly, then step to the next level. It's a little slower per letter (you might need a few signpost-checks to resolve one character), but you only pay for the structure you actually use.

## First-principles breakdown
**Claim: tries are optimal for search hits — you can't beat "proportional to key length."**
1. *Restated*: to be sure you've truly found a stored key (not something that merely looks similar), you have to have looked at every one of its characters at some point.
2. *Assumption*: "finding" a key means being certain it's genuinely present and genuinely equal to what you searched for — not a probabilistic guess.
3. *Ground truth*: this is really a pigeonhole/information argument in disguise — if an algorithm claimed to confirm a key's presence without examining one of its characters, that character could be silently changed and the algorithm would give the same wrong answer, which is a contradiction (it must be sensitive to every character to be correct in all cases).
4. *Rebuild*: because correctness demands examining every character, and a trie examines **at most** `1 + length` characters (never more, via Proposition G), it already matches the theoretical floor — nothing can structurally improve on "one step per character."
5. *Boundary*: this result is specifically about the number of **characters examined**, not wall-clock time — a trie's "one step per character" might still be slower in practice than a hash table's O(1)-amortized lookup if the hash function itself is cheap relative to a chain of pointer dereferences; the optimality claim is about a specific cost metric (characters/array-accesses), not a universal speed guarantee.

**Claim: search-miss cost in a trie barely depends on key length at all.**
1. *Restated*: in a trie, finding out a key is *absent* is usually incredibly cheap, because you fall off the structure (hit a null link) almost immediately, rather than having to walk the whole key.
2. *Assumption*: keys are reasonably "spread out" (the random string model) — so the chance any stored key shares many leading characters with a random search key shrinks fast as you go deeper.
3. *Ground truth*: with `N` keys over an `R`-character alphabet, the number of keys matching any specific `t`-character prefix shrinks geometrically (roughly `N/Rᵗ`) — once that expected count drops meaningfully below 1, you're almost certainly about to hit a dead end.
4. *Rebuild*: this geometric shrinkage is why the expected miss-depth settles around `logᵣN` regardless of how long the actual keys are — the "running out of matching candidates" event happens at a depth governed by `N` and `R`, not by the length of whatever string you happened to be searching for.
5. *Boundary*: this breaks down badly for **non-random, highly prefix-clustered data** (e.g., many keys sharing a long common prefix, like URLs all starting `http://www.` or genomic data with long repeated motifs) — there, search misses can require walking much deeper than `logᵣN`, since the "spread out" assumption the whole proof relies on simply doesn't hold.

## Visual representation

```mermaid
flowchart TD
    Root(["root"]) -->|"'s'"| S["node: routing only"]
    Root -->|"'b'"| B["node: routing only"]
    Root -->|"'t'"| T["node: routing only"]
    S -->|"'h'"| SH["node: routing only"]
    S -->|"'e'"| SE["val=2 (sea)"]
    SH -->|"'e'"| SHE["val=0 (she)"]
    SHE -->|"'l'"| SHEL["routing"]
    SHEL -->|"'l'"| SHELL["routing"]
    SHELL -->|"'s'"| SHELLS["val=3 (shells)"]
```

```mermaid
flowchart LR
    Node["TST node, char='m'"] -->|"search char < 'm'"| L["left (same depth)"]
    Node -->|"search char > 'm'"| R["right (same depth)"]
    Node -->|"search char == 'm'"| M["mid (depth + 1)"]
```

## Worked example — built directly in your vault
Implemented `TrieST.java` (R-way trie, R=256, with `put`/`get`/`keysWithPrefix`/`longestPrefixOf`) and `TST.java` (ternary search trie, same operations) in `Examples/`, compiled and run with the book's own `she sells sea shells by the sea shore` example, verifying `get("shells")`, `get("shell")` (miss), `longestPrefixOf("shellsort")` (`"shells"`), and `keysWithPrefix("sh")` (`she, shells, shore`) all match the book's own worked traces exactly.

## Real-world implementation guide
1. Reach for a trie/TST when you need the **string-specific** operations (prefix completion, wildcard matching, longest-prefix routing) that no ordinary hash table or BST offers efficiently.
2. If your alphabet is small and known (DNA, a fixed symbol set) and keys are short, an R-way trie is both fast and reasonably space-efficient.
3. If your alphabet is large (Unicode text) or unpredictable, default to a TST — it adapts automatically to whatever character distribution shows up, without tuning.
4. `longestPrefixOf` is the classic building block for **IP routing tables** (longest-prefix match) and **autocomplete/typeahead** (`keysWithPrefix`) — recognize these as trie/TST use cases in real systems.

Checklist:
- [ ] Identify whether your application genuinely needs prefix/wildcard operations — if not, a plain hash table or BST is simpler and often sufficient.
- [ ] Estimate alphabet size R and typical key length before choosing R-way trie vs. TST.
- [ ] If building an autocomplete feature, prototype with `keysWithPrefix()` directly.

## What the source doesn't tell you — community perspective (2024–2025)
- **Modern production autocomplete/search systems** rarely implement a raw trie or TST by hand — they typically use a **finite state transducer (FST)**, as used in Lucene/Elasticsearch, which achieves trie-like prefix behavior with dramatically better compression by merging common suffixes as well as prefixes (a trie only merges shared prefixes).
- **Radix trees / Patricia tries** (compressed tries that collapse one-way branching automatically, rather than leaving it as an exercise as this book does) are the standard real-world variant used in networking (IP routing tables) and some database indexes, precisely to solve the "long tails of single-child nodes" space problem this section flags.
- On programming forums and interview-prep discussions of *Algorithms, 4th Edition*, tries/TSTs are frequently cited as a classic "know it exists, rarely hand-roll it" data structure for working engineers — most languages/frameworks that need trie-like behavior (autocomplete libraries, IP routing libraries) ship a tuned implementation, but understanding the underlying trie/TST mechanics (this section) is what makes evaluating or debugging those libraries possible.

## Deeper commentary — how this applies to your setup specifically
If you ever build a feature needing prefix search or fast "does any key start with X" queries (tag autocomplete, command palettes, URL routing), this section's `keysWithPrefix`/`longestPrefixOf` are the conceptual primitives those features are built on — recognizing "this is a trie/TST problem" is often the hardest part; the implementation itself, per Algorithm 5.4/5.5, is genuinely compact.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above.

## Practical / actionable takeaways
- [ ] Recognize prefix/wildcard-matching requirements as a signal to reach for a trie or TST, not a plain hash table.
- [ ] Default to a TST for large or unpredictable alphabets; use an R-way trie only when R is small and known.
- [ ] Remember tries have a unique shape per key set (order-independent) — unlike every BST-based structure in this book.
- [ ] Watch for one-way branching (long common prefixes/suffixes) as the main real-world space risk for both tries and TSTs.

## Questions / things to decide for your own vault
- Do you want a dedicated note comparing trie/TST/hash-table/BST tradeoffs across this whole book (pulling from 3.1-3.5 and this section) as a single decision-reference?

## Practice
- Exercises: [[Chapter 5.2 - Exercises]] · Answers: [[Chapter 5.2 - Exercises - Answers]]
- Quiz: [[Chapter 5.2 - Quiz]] · Answers: [[Chapter 5.2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 5.2 - First-Principles Assignments]] · Answers: [[Chapter 5.2 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch5-2` in [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
No external sources were needed beyond the extracted book text; the community-perspective points reflect widely known, easily-verifiable facts about FSTs (Lucene) and Patricia tries/radix trees in networking.

## Footnotes
No numbered endnotes apply specifically to this section in the book's back matter.

## Claude's pick — what I'd flag as most important
- Proposition H's result — search-miss cost barely depends on key length — is the single most counterintuitive and important fact in this section, and the real reason tries scale so well in practice.
- The TST-as-"trie-node-as-BST" framing is the cleanest mental model for understanding why TSTs save space: you're just replacing a dense R-way array with a sparse, comparison-based structure over whichever characters actually occur.
- The precise correspondence (trie:TST :: MSD-sort:3-way-string-quicksort) is a genuinely elegant unifying insight connecting this whole section back to 5.1.

## Related
- Previous: [[Chapter 5.1 - String Sorts]]
- Next: [[Chapter 5.3 - Substring Search]]
- MOC: [[Algorithms, 4th Edition - MOC]]
