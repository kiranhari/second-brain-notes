---
title: "Chapter 5 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 5 — Exercises — Answers

Full worked answers for [[Chapter 5 - Exercises]].

### 1. Consistency of four candidate hash functions
a. `f(x) = 1` — **Consistent.** It always returns `1` for any input, so the same input always gets the same output. (It's still a terrible hash function because it fails the *different inputs → different outputs* requirement — everything collides — but consistency and "goodness" are separate properties.)
b. `f(x) = random.random()` — **Not consistent.** A fresh random number is generated on every call, so the same input produces a different output each time; you could never find something you'd already stored.
c. `f(x) = next_empty_slot()` — **Not consistent.** The result depends on the table's current state (which slots are already full), not just on the input — the same key could map to a different slot depending on what else has been inserted before it.
d. `f(x) = len(x)` — **Consistent.** A given string always has the same length, so the same input always maps to the same output. It's a weak hash function in practice (many different strings share a length), but it is consistent.

### 2. Length-as-hash-function distribution for three scenarios (10-slot table)
a. **Esther, Ben, Bob, Dan** — **Bad distribution.** Esther has length 6 → slot 6. Ben, Bob, and Dan all have length 3 → all three collide on slot 3. Three of four names pile into one slot.
b. **A, AA, AAA, AAAA** — **Good distribution for this specific key set.** Lengths are 1, 2, 3, 4 respectively — four distinct lengths map to four distinct slots, with zero collisions. (This only works because battery-size names happen to differ in length for every value; it would break immediately if two different battery sizes existed with the same letter count.)
c. **Maus, Fun Home, Watchmen** — **Bad distribution.** Maus has length 4 → slot 4. "Fun Home" has length 8 (including the space) → slot 8. "Watchmen" also has length 8 → slot 8, colliding with "Fun Home."

### 3. Prime-number hash of "cab" (10-slot table)
Using the book's mapping (a=2, b=3, c=5): `"cab"` = c + a + b = 5 + 2 + 3 = 10. Then `10 % 10 = 0`. So `"cab"` hashes to **index 0** — note this is a different index than `"bag"` (which the book computes as index 2), even though "cab" and "bag" contain the exact same three letters — this particular hash function is sensitive to *which* letters are present, not their order (since addition is commutative, any permutation of the same letters, like "abc" or "bca", would also hash to 0).

### 4. Tracing `check_voter`
Starting from the book's own code with an empty `voted = {}`:
- `check_voter("ana")` → "ana" not in `voted` → prints **"let them vote!"** → `voted = {"ana": True}`
- `check_voter("ben")` → "ben" not in `voted` → prints **"let them vote!"** → `voted = {"ana": True, "ben": True}`
- `check_voter("ana")` → "ana" **is** in `voted` → prints **"kick them out!"** → `voted` unchanged
- `check_voter("cat")` → "cat" not in `voted` → prints **"let them vote!"** → `voted = {"ana": True, "ben": True, "cat": True}`
- `check_voter("ben")` → "ben" **is** in `voted` → prints **"kick them out!"** → `voted` unchanged

Final state: `voted = {"ana": True, "ben": True, "cat": True}` (3 distinct voters recorded, despite 5 total calls).

### 5. Load factor of a 7/20 table
Load factor = occupied slots ÷ total slots = 7 / 20 = **0.35**. This is well below the book's own 0.7 resize threshold, so **no resize is needed** — the table is comfortably under the point where the book recommends growing it.

### 6. Resize trigger at 7/8 occupancy
Before the two new inserts: load factor = 5/8 = 0.625 (below 0.7). After inserting 2 more non-colliding items: 7 occupied slots out of 8 total → load factor = 7/8 = **0.875**, which is above the book's 0.7 threshold. Following the book's own rule of thumb (double the array size when resizing), the table should resize from 8 slots to **16 slots**. Immediately after the resize, the same 7 items are rehashed into the new 16-slot array, giving a new load factor of 7/16 = **0.4375** — well under the threshold again.

### 7. Designing a deliberately bad hash function
A deliberately bad hash function for English words: **use only the word's last letter** as the index (mapped onto, say, 26 slots a–z). This fails badly because English words are extremely skewed toward certain ending letters — a huge fraction of common English words end in "e," "s," "d," "t," or "y" (plurals end in "s," past tense in "ed," adverbs in "ly"), while letters like "q," "x," "z," "v," and "j" are essentially never word-final. Using the chapter's own reasoning: the slots for rare final letters ("q," "x," "z," ...) would sit permanently empty — "all of these slots are wasted," exactly as the book's figure labels the unused B–E slots in its all-"A" example — while the slots for "e," "s," and "d" would each accumulate enormous linked-list chains containing a huge fraction of the entire word list, degrading lookups for those common endings toward O(n) even though most of the array sits idle.

### 8. Classifying real systems into the book's three use cases
a. **Browser autocomplete of visited URLs** — **Lookup/relationship modeling.** It's mapping a partial string you've typed to the full URLs you've previously visited — the same "map one thing to another thing" idea as the book's phone-book and DNS examples, just keyed by a text prefix instead of an exact name.
b. **Preventing duplicate frequent-flyer enrollment** — **Duplicate detection.** This is a direct match for the book's voting-booth example: check whether a given ID (the frequent-flyer number) is already present in a set/hash before allowing a new enrollment, exactly mirroring `if name in voted`.
c. **Build tool skipping recompilation of unchanged files** — **Caching/memoization.** The build tool is avoiding redoing expensive work (recompiling) by remembering a result (e.g., a hash of the file's last-known contents or a cached compiled artifact) keyed by the file — the same "remember instead of recalculating" idea as the book's Facebook page-cache example.

### 9. Why search, insert, AND delete all degrade together
All three operations share the *same first step*: compute `hash(key)` to find the correct slot, then **walk that slot's collision chain** to locate the specific key you care about (whether you're reading its value, replacing it, or removing it). If a bad hash function or a high load factor has funneled many keys into one slot's chain, that walk becomes proportional to the chain's length for *every* operation that touches that slot — a search has to walk the chain to find the value, an insert has to walk the chain first to check whether the key already exists (to avoid creating a duplicate — exactly what this note's `HashTable.put()` does), and a delete has to walk the chain to find the node to remove. None of the three operations has a shortcut that skips this walk, which is exactly why the book's performance table marks search, insert, *and* delete all O(n) in the worst case, not just search alone.
