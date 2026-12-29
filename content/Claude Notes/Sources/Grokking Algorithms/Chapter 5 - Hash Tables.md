---
title: "Chapter 5 — Hash Tables"
book: "[[Grokking Algorithms - MOC|Grokking Algorithms]]"
chapter: 5
tags: [book-notes, algorithms, python, hash-tables, dictionaries]
status: done
---

# Chapter 5 — Hash Tables

> [!cite] Source reference
> *Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava. Chapter 5, "Hash Tables" (pp. 77–99 of the chapter / PDF pages 102–125, 0-indexed), covering "Hash functions" (p. 105), "Use cases" (p. 109), "Collisions" (p. 116), and "Performance" (p. 118). Source: user's uploaded PDF (`Grokking Algorithms, Second_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> A hash table is just an array plus a hash function that converts any key into an array index, giving O(1) average-case lookup, insert, and delete — but collisions are mathematically unavoidable, and the table only stays fast if a good hash function keeps the load factor low and collision chains short.

## Why this matters
Every data structure so far (arrays, linked lists, and the sorts built on them) required you to either scan linearly or keep things sorted to search efficiently. This chapter introduces the first structure with "extra logic" baked in — a hash function — that sidesteps both requirements and gets you to O(1) average-case access. It's also the first chapter to be explicit that you'll basically never implement this yourself (every language ships one), while still insisting you understand *why* it can degrade, because that failure mode (bad hash function + high load factor → O(n)) is exactly the kind of silent performance cliff you'll hit in production code using Python's `dict` without knowing why.

## Direct quotes from the source
> [!quote] On what a hash function needs
> "It needs to be consistent. For example, suppose you put in 'apple' and get back '3.' Every time you put in 'apple,' you should get '3' back. Without this, your hash table won't work... It should map different words to different numbers."

> [!quote] On what a hash table actually is
> "Put a hash function and an array together, and you get a data structure called a hash table... Hash tables are probably the most useful complex data structure you'll learn. They're also known as hash maps, maps, dictionaries, and associative arrays."

> [!quote] On the inevitability of collisions
> "I've been telling you a white lie. I told you that a hash function always maps different keys to different slots in the array. In reality, it's almost impossible to write a hash function that does this."

> [!quote] On what actually determines hash table performance
> "To avoid collisions, you need: A low load factor. A good hash function."

> [!quote] On constant time
> "In the average case, hash tables take O(1) for everything. O(1) is called constant time... It means the time taken will stay the same, regardless of how big the hash table is."

## The chapter in full

### 1. Motivation: the grocery store problem
The chapter opens with a cashier needing to look up produce prices. An unalphabetized price book means simple search — O(n). Alphabetizing it enables binary search — O(log n), "darn fast," but still requires active searching, and a real cashier can feel the customer's impatience even during a fast search. The ideal is "Maggie," an imaginary coworker who has every price memorized and can answer instantly in O(1) time, regardless of how big the book is — faster than binary search because there's no searching at all. The question the rest of the chapter answers: how do you build a "Maggie"? You could store the price book as a sorted array and binary-search it (O(log n)), but the goal is O(1) — and that's exactly what hash functions deliver.

### 2. Hash functions — the two requirements
A **hash function** takes in a string (or any sequence of bytes) and returns a number — it "maps strings to numbers." For this to be useful as the engine of a hash table, it must satisfy two properties, stated explicitly by the book:
1. **Consistency**: the same input must always produce the same output ("apple" → 3 every single time). Without this, you could store a value and then never find it again.
2. **Different inputs map to different outputs** ("in the best case, every different word should map to a different number"). A hash function that always returns the same number (e.g., always "1") is useless — it discards all the information needed to tell items apart.

There's an implicit third property the book folds into the worked example rather than stating as a numbered rule: the hash function must know the array's bounds and only return **valid indexes** for that specific array (e.g., for a 5-slot array, it must never return 100).

### 3. Building a hash table from scratch — the price-book example
Starting from an empty array, the book walks through inserting grocery items one at a time:
- Feed `"apple"` into the hash function → output `3` → store apple's price (`0.67`) at index 3.
- Feed `"milk"` into the hash function → output `0` → store milk's price (`1.49`) at index 0.
- Keep going until the whole array is full of prices.
- Later, to look up `"avocado"`, you don't search anything — you feed `"avocado"` into the same hash function, it outputs `4`, and the price is right there at index 4.

This works precisely *because* of the hash function's three behaviors: (a) it consistently maps the same name to the same index every time, so the index used to store is the same index used to retrieve; (b) it maps different strings to different indexes, so "avocado" and "milk" land in different slots; and (c) it knows the array's size and only returns valid indexes for it. Put together, a hash function plus an array **is** a hash table — "the first data structure you'll learn that has some extra logic behind it." Arrays and linked lists map straight to memory; hash tables use the hash function to *intelligently decide* where something goes. Because the underlying storage is still an array, hash tables inherit an array's O(1) access speed.

### 4. The "perfect hash function" caveat and real-world naming
The example above — every item landing in its own slot with zero overlap — is called a **perfect hash function**, and the book flags immediately that real hash functions essentially never achieve this; items will have to "share a room" (handled in the Collisions section). This one-to-one mapping, when it does happen, is technically called an **injective function** ("use that to impress your friends," per the book's own aside). The book also notes you'll almost never write a hash table yourself — every mainstream language ships one — and in Python, hash tables are called **dictionaries**, created with `book = {}`. The book's worked REPL trace:
```python
>>> book = {}
>>> book["apple"] = 0.67      # An apple costs 67 cents.
>>> book["milk"] = 1.49       # Milk costs $1.49.
>>> book["avocado"] = 1.49
>>> print(book)
{'avocado': 1.49, 'apple': 0.67, 'milk': 1.49}
>>> print(book["avocado"])
1.49
```
This introduces the vocabulary used for the rest of the chapter: a hash table has **keys** (here, produce names) and **values** (here, prices) — "a hash table maps keys to values."

### 5. Embedded exercise — which hash functions are consistent?
The book poses four candidate hash functions and asks which are consistent (same input always gives same output):
- 5.1 `f(x) = 1` (always returns 1) — consistent, trivially (though useless, since it fails the "different inputs → different outputs" requirement).
- 5.2 `f(x) = random.random()` — **not** consistent; a fresh random number every call means you could never find what you stored.
- 5.3 `f(x) = next_empty_slot()` (returns the index of the next empty slot) — **not** consistent; the same input would return a different slot depending on what else has already been inserted.
- 5.4 `f(x) = len(x)` (string length as the index) — consistent (the same string always has the same length), but a poor hash function in practice because many different strings share a length, producing heavy collisions.

### 6. Use cases — hash tables for lookups (phone book / DNS)
Hash tables excel whenever you need to **create a mapping from one thing to another** and then **look something up**. The book's first use case is a phone book: map a person's name to their phone number.
```python
>>> phone_book = {}
>>> phone_book["jenny"] = "8675309"
>>> phone_book["emergency"] = "911"
>>> print(phone_book["jenny"])
8675309
```
The book explicitly contrasts this against trying to model the same relationship using a plain array — there'd be no natural way to go from "jenny" directly to her number without a hash function doing the mapping. It then scales the same idea up to a real system: **DNS resolution** translates a web address (e.g., `adit.io`) into an IP address. Your computer's DNS cache is "one way to provide this functionality," and a hash table is a natural way to build that cache.

### 7. Use cases — preventing duplicate entries (voting booth)
The second use case: a voting booth must ensure no one votes twice. The naive approach — keep a list of everyone who's voted and scan it every time someone new arrives — degrades as the list grows (this is exactly simple search again, O(n) per check). The hash-based fix:
```python
voted = {}
def check_voter(name):
    if name in voted:
        print("kick them out!")
    else:
        voted[name] = True
        print("let them vote!")
```
Traced against `"tom"`, `"mike"`, `"mike"` again: "let them vote!", "let them vote!", "kick them out!" — the second "mike" lookup is answered instantly because checking hash-table membership (`name in voted`) doesn't require scanning anything; it's the same O(1) index computation as any other hash lookup. The book states this plainly: "Checking for duplicates is very fast with a hash table."

### 8. Use cases — caching (Facebook example)
The third use case is **caching**. The book frames it through a relatable analogy first: if your niece keeps asking "How far is the Moon?", you'd eventually just memorize the answer (238,900 miles) instead of re-Googling it every time — "this is how caching works: websites remember the data instead of recalculating it." Applied to a real system: Facebook's logged-out home page is identical for everyone, so instead of regenerating it on every request, the server computes it once and **caches** it — stored in a hash table keyed by page URL. The book's pseudocode:
```python
cache = {}
def get_page(url):
    if url in cache:
        return cache[url]              # Returns cached data
    else:
        data = get_data_from_server(url)
        cache[url] = data               # Saves this data in your cache first
        return data
```
Caching has two stated advantages: the response is faster for the user (no need to recompute, just like not re-Googling the Moon's distance), and the server does less work overall — valuable at Facebook's scale, where millions of identical requests would otherwise each cost real computation.

### 9. Recap of use cases
The book's own three-bullet summary of what hash tables are good for: **modeling relationships from one thing to another thing**, **filtering out duplicates**, and **caching/memoizing data** instead of making a server redo work.

### 10. Collisions — why they're unavoidable
The chapter now admits the "white lie" from earlier: a real hash function essentially never achieves the perfect one-to-one mapping used in the teaching examples. The book's illustration: a 26-slot array with an alphabetical hash function (name's first letter → slot). Inserting "apples" → slot 0 (fine). Inserting "bananas" → slot 1 (fine). Inserting "avocados" → slot 0 again — **collision**: two different keys assigned the same slot. This is a real problem, not a cosmetic one: naively overwriting "apples" with "avocados" at that slot would mean a later lookup for "apples" incorrectly returns the price of avocados. The book's chosen fix — "the simplest one" — is: **if multiple keys map to the same slot, start a linked list at that slot** (separate chaining). So slot 0 now holds a tiny linked list: `apples → 0.67 → avocados → 1.49`.

### 11. Collisions — why a bad hash function makes this much worse
The book escalates the example: what if your grocery store sells *only* produce starting with "A"? Then every single item hashes to slot 0, and the entire hash table degenerates into one slot holding a giant linked list containing every element — "all of these slots are wasted," as the book's own figure (reproduced below) literally labels the unused B/C/D/E slots. This is "as bad as putting everything in a linked list to begin with": you've paid for an array you aren't using, and every lookup now has to walk a long chain — O(n) in the worst case. The book draws two explicit lessons from this: **the hash function is really important** (a good one spreads keys evenly across the whole table, not into a single slot), and **long collision chains are what slow a hash table down** — but they only get long if the hash function is bad. "Hash functions are important. A good hash function will give you very few collisions."

### 12. Performance — average case vs. worst case
Having motivated *why* collisions and hash-function quality matter, the chapter formalizes the performance picture. **Average case**: hash tables achieve **O(1) — constant time — for search, insert, and delete.** The book is explicit that O(1) doesn't mean "instant" — it means the time taken **stays the same regardless of table size**, visualized as a flat line versus simple search's upward-sloping O(n) line and binary search's slower-growing O(log n) curve. This is the same constant-time behavior as array indexing (`arr[i]` costs the same whether the array has 10 or 10 million elements) — a hash table is fast precisely *because* it's built on top of an array and the hash function gets you straight to the right slot without searching. **Worst case**: if collisions pile up (as in the all-"A" degenerate example), a hash table takes **O(n) — linear time — for everything**, exactly as slow as scanning a plain list.

The book's own performance table, reproduced in the Visual representation section below, compares arrays, (singly-linked) lists, and hash tables directly:

| Structure | Search (avg) | Insert (avg) | Delete (avg) |
|---|---|---|---|
| Array | O(1) | O(n) | O(n) |
| List | O(n) | O(1) | O(1) |
| Hash table | O(1) | O(1) | O(1) |

A hash table's average case is "the best of both worlds": as fast as an array at search, and as fast as a linked list at insert/delete. But the book is explicit that in the **worst case**, a hash table degrades to O(n) for search, insert, *and* delete alike — losing every one of those advantages at once. "It's important that you don't hit worst-case performance with hash tables. And to do that, you need to avoid collisions. To avoid collisions, you need: a low load factor, a good hash function."

### 13. Load factor — the number that governs collisions
The **load factor** of a hash table is "easy to calculate": the number of occupied slots divided by the total number of slots in the underlying array. The book's worked examples: a hash table with 2 of 5 slots filled has a load factor of 2/5 = 0.4; a table with 1 of 3 slots filled has a load factor of 1/3. If you need to store 100 items in a 100-slot table, the best case gives a load factor of exactly 1 (every item its own slot, if the hash function is excellent). If the table only has 50 slots for those same 100 items, the load factor is 2 — meaning, by definition, there are *not enough slots* for every item to get its own, guaranteeing collisions. **Resizing**: once the load factor starts climbing, the fix is to allocate a bigger array (the book's rule of thumb: double the original size) and then **reinsert every existing item into the new array using the hash function again** (since the hash function's valid output range depends on table size, every item's slot can change after a resize). The book's own worked resize example brings a table down to a load factor of 3/8 after doubling — "much better." The stated **resize threshold**: "a good rule of thumb is to resize when your load factor is greater than 0.7." The book is candid that resizing itself is expensive (every element must be rehashed and reinserted) — but because it only happens occasionally as the table grows, the *amortized* cost averages out, and hash tables still take O(1) on average even accounting for the occasional resize.

### 14. A good hash function
The book keeps this section deliberately short: "a good hash function distributes values in the array evenly. A bad hash function groups values together and produces a lot of collisions." It explicitly declines to teach you how to design one yourself — "that's something you'll never have to worry about — smart folks sit in dark rooms and worry about that" — but names one real example for the curious: **CityHash**, used by Google's open-source **Abseil** C++ library, offered as evidence that CityHash is "pretty good" since it underpins a large chunk of Google's own production code.

### 15. Embedded exercise — evaluating hash-function quality
The book poses four candidate hash functions for strings and asks which would give a good distribution across a 10-slot table for specific real-world key sets (names, battery sizes, book titles):
1. Always return `"1"` — always bad (every key collides).
2. String length as the index — bad whenever the key set has many same-length strings (e.g., battery sizes "A", "AA", "AAA", "AAAA" all have *different* lengths here, so this one actually works reasonably for that specific case, but fails badly for name lists with repeated lengths).
3. First character of the string as the index — bad whenever many keys start with the same letter.
4. Sum of each letter's prime-number mapping (a=2, b=3, c=5, d=7, e=11, ...), modulo table size — the book's own worked example: for a 10-slot table, "bag" → (3 + 2 + 17) % 10 = 22 % 10 = 2. This spreads values much more evenly than the first three because it incorporates every character, not just length or the first letter.

### 16. Recap
The book's closing bullets: you'll almost never implement a hash table yourself (your language provides one, and Python's is the dictionary); hash tables are powerful because they're fast *and* let you model data differently (mapping keys to values); you build one by combining a hash function with an array; collisions are bad, so you need a hash function that minimizes them; hash tables have fast search, insert, and delete; they're good for modeling relationships between items; resize once your load factor exceeds 0.7; they're used for caching (web servers); and they're great for catching duplicates.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Hash function | Maps any string/data to a number (an array index); must be consistent and spread different inputs to different outputs |
| Hash table | A hash function + an array, used together — this *is* the data structure |
| Consistency requirement | Same input must always produce the same output, every time |
| Distribution requirement | Different inputs should map to different outputs (ideally) |
| Perfect hash function | One-to-one mapping, no collisions at all (an "injective function") — rare in practice |
| Python's hash table | Called a dictionary (`{}`); has keys and values |
| Key use case 1 | Modeling a relationship / lookup (phone book, DNS resolution) |
| Key use case 2 | Preventing duplicates (voting booth, `name in voted`) |
| Key use case 3 | Caching/memoization (Facebook page cache) |
| Collision | Two different keys hash to the same slot — mathematically unavoidable at scale |
| Collision fix (this book) | Separate chaining — start a linked list at any slot with more than one key |
| Why bad hash functions matter | A bad hash function funnels many keys into few slots, producing long chains and O(n) lookups |
| Load factor | occupied slots ÷ total slots; the number that governs collision frequency |
| Resize trigger | Rule of thumb: resize (commonly double the array) once load factor > 0.7 |
| Resize cost | O(n) to rehash every element — expensive per-event, but amortizes to O(1) average over time |
| Hash table avg-case running time | O(1) for search, insert, and delete |
| Hash table worst-case running time | O(n) for search, insert, and delete — happens with a bad hash function and/or high load factor |
| Real-world hash function example | CityHash (used in Google's Abseil C++ library) |

## Explain it simply (the Feynman test)
Imagine a huge coat-check at a concert. Instead of a person flipping through every rack to find your coat (simple search, O(n)) or even a sorted rack they can search by halving (binary search, O(log n)), the attendant has a magic formula: look at your ticket number, run it through a quick calculation, and it tells them *exactly* which hook your coat is on — no searching required. That calculation is the hash function; the wall of numbered hooks is the array; together they're the hash table. You get your coat in the same amount of time whether there are 10 coats or 10,000 — that's O(1), constant time.

Now imagine two different people get assigned the *same* hook by the formula. That's a **collision** — unavoidable once you have more possible tickets than hooks. The fix this book uses: hang a *second* coat on the same hook, chained behind the first one (a tiny linked list at that hook). If collisions are rare, this barely slows anyone down. But if the formula is bad — say it only looks at the first letter of your name, and half the concert's attendees have names starting with "M" — one hook ends up with a huge pile of coats chained together, and finding your coat on that hook means checking them one at a time, which is right back to O(n), the exact slow case the whole system was built to avoid.

**Load factor** is simply: how many coats, divided by how many hooks? If you've got 100 coats and only 50 hooks, some hook is *guaranteed* to be shared — there's no way around it, just by counting. The coat check's fix, once hooks start getting crowded (the book's rule of thumb: once it's more than 70% full), is to get a bigger wall of hooks and move every single coat over using the formula again. That's a resize — a one-time burst of work that keeps the system fast on average, the same way an occasional costly reorganization is worth it if it keeps every day-to-day coat pickup instant.

## First-principles breakdown

**Claim: hash table collisions are not a bug or an edge case to be engineered away — they are a mathematical certainty the moment you have more possible keys than array slots, and the entire design of a "good" hash table is about managing this certainty, not eliminating it.**

1. **Plain statement**: if you have more things to store than places to put them, at least two of those things *must* end up sharing a place — no hash function, however clever, can avoid this once the input space outgrows the table.
2. **Decomposition into fundamentals**: this is a direct instance of the **pigeonhole principle** — if you have *n* pigeons and *m* pigeonholes with *n* > *m*, at least one pigeonhole must contain more than one pigeon. A hash table's array has a fixed, finite number of slots (*m*), but the universe of possible keys it might need to store (every possible string, for instance) is effectively unbounded. Any function mapping an unbounded domain onto a finite range is, by the pigeonhole principle, guaranteed to produce collisions for *some* inputs — this is true independent of how the hash function is designed, which is exactly why the book calls the "no collisions ever" framing a "white lie."
3. **Empirically grounded vs. merely asserted**: this isn't a practical limitation that better engineering might someday overcome — it's a counting argument, true for any possible hash function whatsoever, the same way "you can't fit 27 pigeons into 26 holes with each hole holding at most one pigeon" is true regardless of how you sort the pigeons. The book's own all-"A" produce-store example is a *concrete illustration* of this fact (a specific bad hash function making collisions frequent), not the underlying reason collisions exist at all — the underlying reason is purely about counting, and would still apply even to the *best possible* hash function, just far less often.
4. **Rebuild in plain language, independent of the book's framing**: the real design goal of a "good" hash function is therefore never "eliminate collisions" (impossible) but "make collisions as **rare** and as **evenly spread** as possible," so that no single slot's collision chain grows disproportionately long relative to the others. A hash function that distributes keys uniformly across all slots turns "some collisions will happen" into "collisions are spread out thin enough that the *average* chain length stays small (close to the load factor, not close to n)" — which is precisely why the average-case O(1) claim depends on load factor staying low, not on collisions never happening.
5. **Hidden assumption / boundary this reveals**: the O(1) average-case guarantee silently assumes the hash function's output is effectively *independent of structure in the input data* — i.e., that real keys don't cluster in ways the hash function is blind to. This assumption breaks in two distinct ways: (a) accidentally, when the key *domain* itself is naturally skewed in a way a simple hash function doesn't handle well (the book's own all-"A"-starting-produce example — a first-letter hash function is fine for arbitrary English words but catastrophic for a domain where the first letter is constant); and (b) adversarially, when an attacker who knows (or can guess) your hash function deliberately chooses inputs engineered to all collide, intentionally forcing every operation toward the O(n) worst case — a real, named attack class (hash-flooding / HashDoS) covered in "What the source doesn't tell you" below, which the book's own chapter doesn't mention because it's scoped to teaching the data structure's basic mechanics, not its security surface.

## Visual representation

The book's own original figures for this chapter, extracted directly from the PDF:

![A hash function feeding "apple" and outputting 3, then "milk" outputting 0, and "avocado" outputting 4, each stored at that array index.](../Grokking%20Algorithms/Images/Ch5-Fig-hash-function-mapping.png)
*Figure (book, p. 81) — the hash function's basic contract: feed in a string, get back a valid array index, every time, consistently.*

![A 26-slot alphabetical hash table showing apples assigned slot 0, bananas slot 1, then avocados colliding with apples on slot 0.](../Grokking%20Algorithms/Images/Ch5-Fig-collision-alphabetical.png)
*Figure (book, p. 92) — a first-letter hash function on a 26-slot array: "apples" and "avocados" both hash to slot 0, producing a collision.*

![A degenerate hash table where every item starting with "A" (apples, avocados, almonds, advil) chains off a single slot, wasting every other slot (B, C, D, E...).](../Grokking%20Algorithms/Images/Ch5-Fig-degenerate-linkedlist-chain.png)
*Figure (book, p. 93) — the worst-case consequence of a bad hash function: every element funnels into one slot's linked list, and the rest of the table sits empty.*

![A table comparing average-case and worst-case Big O for search, insert, and delete on a hash table.](../Grokking%20Algorithms/Images/Ch5-Fig-performance-table.png)
*Figure (book, p. 93) — "Performance of hash tables": O(1) average case across search/insert/delete, degrading to O(n) worst case for all three.*

```mermaid
flowchart LR
    K1["'apple'"] -->|hash fn| I1["index 3"]
    K2["'milk'"] -->|hash fn| I2["index 0"]
    K3["'avocado'"] -->|hash fn| I3["index 4"]
    I1 --> A3["0.67"]
    I2 --> A0["1.49"]
    I3 --> A4["1.49"]
```

```mermaid
flowchart TD
    subgraph Collision["Separate chaining when apples AND avocados both hash to slot 0"]
    direction LR
    Slot0["slot 0"] --> N1["apples: 0.67"] --> N2["avocados: 1.49"] --> N3["almonds: 3.99"] --> N4["advil: ..."]
    end
    subgraph NoCollision["Bananas has its own slot (slot 1) — fast, no chain"]
    direction LR
    Slot1["slot 1"] --> B1["bananas: 0.39"]
    end
    style Collision fill:#f3cda0
    style NoCollision fill:#cdeccd
```

```mermaid
flowchart TD
    Start(["Need to store/find a key"]) --> Hash["hash(key) -> index"]
    Hash --> Check{"Is slot[index] empty?"}
    Check -- Yes --> Store["Store (or: not found)"]
    Check -- No, same key --> Found["Found / overwrite value"]
    Check -- "No, different key" --> Collide["Collision: walk/append the linked list at this slot"]
    Collide --> LoadCheck{"load factor > 0.7?"}
    LoadCheck -- Yes --> Resize["Resize: new bigger array,\nrehash every existing item"]
    LoadCheck -- No --> Done(["Done"])
    Resize --> Done
```

## Worked example — built directly in your vault
Built a runnable Python demo at `Examples/hash_table.py` implementing a simple hash table from scratch with **separate chaining** (mirroring the book's own collision-resolution choice), plus a correctness self-check that specifically exercises a collision scenario (two different keys forced into the same slot) as its boundary case:

```python
# Examples/hash_table.py
# A minimal hash table using separate chaining, mirroring the book's own
# collision-resolution choice (a linked list, here a Python list, per slot).
# shortcut: fixed-size array, no resizing logic -> load factor grows unbounded
# as you insert; see Chapter 5 note's "load factor" section for the real fix
# (resize once load factor > 0.7). Fine for a teaching-scale demo, not production.

class HashTable:
    def __init__(self, size=8):
        self.size = size
        self.buckets = [[] for _ in range(size)]   # each bucket is a chain (list of [key, value])

    def _hash(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        bucket = self.buckets[self._hash(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value          # key already exists: overwrite
                return
        bucket.append([key, value])      # new key: append to this slot's chain

    def get(self, key):
        bucket = self.buckets[self._hash(key)]
        for k, v in bucket:
            if k == key:
                return v
        raise KeyError(key)

    def __contains__(self, key):
        bucket = self.buckets[self._hash(key)]
        return any(k == key for k, _ in bucket)

    def load_factor(self):
        occupied = sum(1 for b in self.buckets if b)
        return occupied / self.size


if __name__ == "__main__":
    # The book's own worked example: a price book
    book = HashTable(size=8)
    book.put("apple", 0.67)
    book.put("milk", 1.49)
    book.put("avocado", 1.49)
    assert book.get("apple") == 0.67
    assert book.get("avocado") == 1.49
    assert "milk" in book
    assert "banana" not in book

    # Boundary case: force a real collision into the same bucket on purpose,
    # by using a tiny table size, then confirm both keys still resolve correctly.
    tiny = HashTable(size=1)          # every key hashes to slot 0 - guaranteed collision
    tiny.put("apples", 0.67)
    tiny.put("avocados", 1.49)        # collides with "apples" in the same chain
    tiny.put("almonds", 3.99)         # collides again - chain now has 3 entries
    assert tiny.get("apples") == 0.67
    assert tiny.get("avocados") == 1.49
    assert tiny.get("almonds") == 3.99
    assert tiny.load_factor() == 1.0  # only 1 slot exists, and it's occupied

    # Overwrite check: re-putting an existing key updates value, doesn't duplicate it
    tiny.put("apples", 0.70)
    assert tiny.get("apples") == 0.70
    assert len(tiny.buckets[0]) == 3  # still 3 entries, not 4 - no duplicate created

    # Use-case demo: duplicate detection (the book's voting-booth example)
    voted = {}
    def check_voter(name):
        if name in voted:
            return "kick them out!"
        voted[name] = True
        return "let them vote!"

    assert check_voter("tom") == "let them vote!"
    assert check_voter("mike") == "let them vote!"
    assert check_voter("mike") == "kick them out!"   # boundary: same key, second time

    print("All hash_table checks passed (including the forced-collision boundary case).")
```

Running `python3 Examples/hash_table.py` prints `All hash_table checks passed (including the forced-collision boundary case).` — this reproduces the book's own price-book trace, plus a deliberately forced collision (three different keys crammed into a single-slot table, exactly reproducing the chapter's own "all produce starts with A" degenerate scenario at a smaller scale) to prove separate chaining still returns correct values even when every key shares a slot.

## Real-world implementation guide
The pattern underneath this chapter — "map a key to its data through a function, instead of searching for it" — is one of the most-used ideas in all of programming. Concrete steps to apply the *thinking*, not just the code:
1. **Never hand-roll a hash table in production Python** — the book says this directly, and it's correct. Use the built-in `dict` (or `set` for membership-only use cases); it's implemented in C, heavily optimized, and handles collisions and resizing for you.
2. **Reach for a `dict`/`set` specifically when your problem is "map key to value" or "have I seen this before"** — the book's own three use cases (lookup, duplicate detection, caching) map almost one-to-one onto `dict[key] = value`, `key in some_set`, and `functools.lru_cache`/manual cache dicts, respectively.
3. **Watch your load factor indirectly by watching your data's cardinality** — if you're about to insert millions of keys into a structure, make sure you're using the language's native hash table (which resizes automatically) rather than, say, a list you're scanning with `in` (which silently becomes O(n) per check — a very common beginner performance bug).
4. **If you're hashing untrusted/user-controlled input** (e.g., building a cache or rate-limiter keyed by request data an attacker could influence), know that modern language runtimes (Python 3.4+, Ruby, Rust, Perl) already defend against hash-flooding by using a keyed, randomized hash function (SipHash) for strings — see "community perspective" below. You don't need to do anything extra in ordinary application code, but it's worth knowing *why* `hash("somestring")` gives a different number every time you restart the Python interpreter.
5. **For caching specifically**, don't reinvent the book's pseudocode by hand for anything beyond a toy script — Python's standard library offers `functools.lru_cache` / `functools.cache` for exactly the "check cache, else compute and store" pattern the book walks through with `get_page(url)`.

Checklist for this week:
- [ ] Find one place in your own code that checks "is X already in this collection?" using a list or array scan (`x in my_list`, or a manual loop) and evaluate whether swapping it for a `set`/`dict` would turn an O(n) check into O(1).
- [ ] Run `Examples/hash_table.py` in this vault and, with a debugger or print statements, inspect `tiny.buckets[0]` after all three forced-collision inserts to see the chain the book's own "all slots are wasted" figure describes, built directly in Python.
- [ ] Run `print(hash("apple"))` twice in two separate Python processes and confirm you get two *different* numbers — then look up `PYTHONHASHSEED` to understand why (this is the hash-randomization defense covered below).

*See also: [[Chapter 3.4 - Hash Tables]] in the "Algorithms, 4th Edition" source — covers the same structure in Java with separate chaining AND linear-probing implementations, plus formal analysis of load-factor tradeoffs this chapter only covers informally.*

## What the source doesn't tell you — community perspective (2024–2026)
- **The book's own collision fix (separate chaining) is only one of two major families; real languages often pick the other one.** Python's own `dict` does **not** use chaining — it uses **open addressing** (probing other slots in the same array on a collision), while Java's `HashMap` uses chaining (and converts long per-bucket chains to balanced trees once they exceed a threshold, for a worst-case improvement over a plain linked list). Chaining tolerates a load factor above 1 gracefully; open addressing must keep the load factor below 1 and resizes more conservatively (commonly around two-thirds full) specifically because every slot must stay available for probing. ([Hash table — Collision resolution, Wikipedia](https://en.wikipedia.org/wiki/Hash_table))
- **Python's dict resize threshold is stricter than this chapter's "0.7" rule of thumb**: CPython resizes once the table is roughly **two-thirds (≈0.67) full**, and typically quadruples small tables' capacity (not just doubles) specifically to keep collisions rare while the table is still small, then grows by smaller multiples as it gets larger. This is a concrete example of the book's general principle ("resize once load factor crosses some threshold") implemented with a stricter, tuned threshold than the book's own simplified "0.7" rule of thumb.
- **The chapter never mentions that a bad (or merely predictable) hash function is a real, exploitable security vulnerability, not just a performance nuisance.** In 2011, researchers publicly demonstrated that many languages' default hash functions for strings were predictable enough that an attacker could craft input (e.g., form field names or JSON keys) engineered to **all collide in the same bucket**, turning an O(1) operation into O(n) for every single request and taking down servers with tiny amounts of traffic — a class of attack called **hash-flooding / HashDoS**. ([PEP 456 — Secure and interchangeable hash algorithm, Python.org](https://peps.python.org/pep-0456/))
- **Python's fix, since version 3.4, is exactly the kind of "good hash function" property this chapter gestures at (CityHash) but for a different goal: unpredictability, not just distribution.** CPython now hashes `str` and `bytes` using **SipHash**, a *keyed* pseudorandom function seeded with a random, per-process secret key (visible indirectly through the `PYTHONHASHSEED` environment variable) — so an attacker who doesn't know the key cannot predict which inputs will collide, closing off the hash-flooding attack class the book's chapter doesn't discuss at all. This is also why `hash("apple")` returns a *different* number every time you start a fresh Python process (unless `PYTHONHASHSEED` is fixed) — a detail that regularly confuses beginners who expect `hash()` to be a stable, reproducible function like the book's own worked hash functions are. ([SipHash, Wikipedia](https://en.wikipedia.org/wiki/SipHash))
- **The book's load-factor framing ("resize once > 0.7") is a simplified rule of thumb, not a universal constant** — different collision-resolution strategies and different languages pick different thresholds (Java's HashMap: 0.75 default; CPython dict: ≈0.67) based on their own tradeoffs between memory use and collision frequency, which is exactly why this note's "real-world implementation guide" tells you not to hand-roll your own load-factor logic in production.

## Deeper commentary — how this applies to your setup specifically
The single most transferable habit from this chapter is recognizing the shape of the problem "map a key to a value, or check membership, as fast as possible" and reflexively reaching for `dict`/`set` instead of a list scan — this is probably the single most common easy performance win available in everyday Python code, and it directly follows from internalizing *why* hash tables beat linear scanning (O(1) vs. O(n)), not just memorizing that they do. The second most transferable idea is the load-factor/collision relationship: any time you see a hash-based structure (a cache, a database index, a bloom filter) behaving unexpectedly slowly, "what's my load factor, and is my hash function distributing keys evenly?" is the first diagnostic question this chapter trains you to ask.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Reach for Python's `dict`/`set` by default whenever the problem is "map key to value" or "has this been seen before" — they give O(1) average-case performance a list scan can't match.
- [ ] Remember collisions are mathematically guaranteed (pigeonhole principle) once your key space outgrows your table — the goal of a good hash function is to make them rare and evenly spread, never to eliminate them entirely.
- [ ] Watch for the two levers that control hash table performance: load factor (keep it below the resize threshold) and hash function quality (even distribution, not clustering).
- [ ] Never hand-roll a hash table for production code — trust your language's built-in implementation, which already handles resizing, collision resolution, and (in Python's case) hash-flooding resistance via SipHash.
- [ ] If you're hashing user-controlled or untrusted input at scale, know that modern runtimes defend against hash-flooding by default — but don't assume every system you touch (custom caches, sharding schemes, non-default hash functions) does the same.

## Questions / things to decide for your own vault
- The book covers only separate chaining as its collision-resolution method — do you want a forward note/stub flagging that open addressing (used by Python's actual `dict`) will need its own deeper treatment once the "Algorithms, 4th Edition" cross-reference chapter is built, or is this note's "community perspective" section sufficient for now?
- Do you want a running "data structures comparison" cheat-sheet note (arrays, linked lists, hash tables, and whatever trees/graphs come later) started now, consolidating the Big O table from this chapter with chapter 2's array-vs-list comparison? (The accumulating [[Grokking Algorithms - Cheat Sheet]] will capture this once it's assembled.)

## Practice
- Exercises: [[Chapter 5 - Exercises]] · Answers: [[Chapter 5 - Exercises - Answers]]
- Quiz: [[Chapter 5 - Quiz]] · Answers: [[Chapter 5 - Quiz - Answers]]
- First-principles assignments: [[Chapter 5 - First-Principles Assignments]] · Answers: [[Chapter 5 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/grokking-algorithms/ch5` — see [[Grokking Algorithms - Flashcards]]

## Video
- No single official video exists specifically for this chapter's hash table walkthrough beyond the general animation reel already linked from Chapter 1 — omitted here rather than citing a loosely-related video.

## Sources (external, beyond the original material)
- [Hash table — Collision resolution (Wikipedia)](https://en.wikipedia.org/wiki/Hash_table) — formal comparison of separate chaining (this book's method) vs. open addressing (Python's actual `dict` implementation), including load-factor tradeoffs this chapter only covers informally.
- [PEP 456 — Secure and interchangeable hash algorithm (Python.org)](https://peps.python.org/pep-0456/) — the official proposal that made SipHash Python's default string/bytes hash algorithm specifically to defend against hash-flooding (HashDoS) attacks, a security angle this chapter never mentions.
- [SipHash (Wikipedia)](https://en.wikipedia.org/wiki/SipHash) — background on SipHash as a keyed pseudorandom function designed in direct response to the 2011 hash-flooding attacks, and its adoption across Python, Ruby, Rust, and Perl.

## Footnotes
The book's own appendix back matter (Appendix C, "Answers to exercises," PDF p. 302 onward) holds this chapter's exercise answers (5.1–5.7) rather than numbered endnotes — there is no separate "Notes" chapter of citations in this book. No numbered footnote markers appear in this chapter's own text.

## Claude's pick — what I'd flag as most important
- **The pigeonhole-principle framing of collisions (this note's first-principles breakdown) is the single idea most likely to reframe how you think about hash tables** — the book demonstrates that collisions happen with a vivid example, but never names *why* they're mathematically guaranteed, which is the difference between "hash tables sometimes have this problem" and "every hash table must have a strategy for this, full stop."
- **The load factor + hash function quality pairing (section 12–13) is the chapter's real payoff** — these are the two levers that separate a hash table's best-case O(1) behavior from its worst-case O(n) collapse, and recognizing which one is misbehaving is the fastest path to diagnosing a slow hash-based structure in real code.
- **The chapter's silence on hash-flooding is worth remembering specifically because it's a real, historically significant vulnerability class** (the 2011 HashDoS disclosures) that directly motivated the hash-function design most production languages now use by default — a good example of a "beginner book, advanced consequence" gap worth closing yourself.

## Related
- Previous: [[Chapter 4 - Quicksort]]
- Next: [[Chapter 6 - Breadth-First Search]]
- MOC: [[Grokking Algorithms - MOC]]
- Cheat Sheet: [[Grokking Algorithms - Cheat Sheet]]
- Cross-reference: *See also: [[Chapter 3.4 - Hash Tables]] in the "Algorithms, 4th Edition" source — covers the same structure in Java with separate chaining AND linear-probing implementations, plus formal analysis of load-factor tradeoffs this chapter only covers informally.*
