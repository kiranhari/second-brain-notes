---
title: "Chapter 2 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 2 — Exercises — Answers

Full worked answers for [[Chapter 2 - Exercises]].

### 1. Personal-finance app: array or linked list?
This workload is **insert-heavy, read-light** — exactly the profile the chapter says favors a **linked list**. Appending a new expense entry is O(1) for a linked list (if you track the tail) versus array appends, which are usually fine too (amortized O(1)) *unless* the array has to reallocate and copy. The deciding factor the chapter actually emphasizes is less about append-at-the-end (both structures are reasonable there) and more about whether you ever need random access or sorted order — for a simple append-only log reviewed once a month sequentially, either works, but if you picture the chapter's own "arrays are used more often except in specific cases" conclusion, a plain Python `list` (dynamic array) is the practical real-world answer; a linked list's theoretical insert edge rarely matters once you factor in cache locality (see the chapter's "Which is used more" section and this note's community-perspective section).

### 2. Restaurant order queue: array or linked list?
This is a **queue**: inserts happen at the back, removals happen at the front — never in the middle, never requiring random access by position. This is precisely the case the chapter's hint points to: "linked lists are good for inserts/deletes, arrays are good for random access," and this workload needs zero random access. A linked list (tracking both head and tail, so both ends are O(1)) is the textbook-correct choice. In real Python code, you'd reach for `collections.deque` rather than hand-rolling a linked list, since it gives O(1) operations at both ends without manual pointer management.

### 3. Facebook's username list for binary-search login: array or linked list?
**Array.** Binary search's entire O(log n) guarantee depends on O(1) random access to the middle of the remaining range at every step (this note's first-principles breakdown, and Chapter 1's, both flag this explicitly). A linked list cannot provide O(1) access to an arbitrary middle element — reaching it requires walking roughly half the list, which is itself O(n) and would make "binary search on a linked list" no faster than a linear scan overall. So despite linked lists winning on raw insert cost, the random-access requirement here is non-negotiable, and only an array satisfies it.

### 4. Downside of using an array for Facebook's (sorted, binary-searched) username list
Every time a new user signs up, the new username has to be inserted at the correct position to **keep the array sorted** (a hard requirement for binary search to keep working at all). That means: find the correct sorted position (itself an O(log n) binary search, or O(n) linear scan), then shift every element after that position down by one slot to make room — an O(n) operation in the worst case (e.g., inserting near the front of a huge list). At Facebook's actual scale, this O(n) shift-on-every-signup cost is exactly why a pure sorted array is impractical for this use case in reality — motivating exactly the kind of hybrid/hash-based structure question 5 and chapter 5 (hash tables) get at.

### 5. The hybrid "array of 26 linked lists" vs. pure array vs. pure linked list
- **Searching**: faster than a pure linked list (you only ever walk the one relevant 26th-sized sub-list, not the whole dataset) but slower than a pure *sorted* array with binary search in the worst case, since within each letter-bucket's linked list you're stuck doing a linear scan rather than binary search (the sub-list itself isn't random-accessible). Still, in practice this is a huge win over a single giant linked list.
- **Inserting**: faster than a pure sorted array (no global shifting — you just append/insert into the one relevant 26th-sized linked list, which is cheap) and roughly as fast as a pure linked list's insert, since you're never touching the other 25 buckets.
- **Overall**: this hybrid trades a little bit of the pure array's search speed for a large win on insert speed, by shrinking the "linked list you'd have to scan" down to roughly 1/26th of the data. This is conceptually a primitive hash table (bucketing by a simple function of the key — first letter) — exactly what chapter 5 formalizes.

### 6. Trace of `selection_sort([9, 4, 7, 1])`
Starting: `copied_arr = [9, 4, 7, 1]`, `new_arr = []`.
- **Pass 1**: scan `[9, 4, 7, 1]` → smallest is `1` at index 3. Pop it → `copied_arr = [9, 4, 7]`, `new_arr = [1]`.
- **Pass 2**: scan `[9, 4, 7]` → smallest is `4` at index 1. Pop it → `copied_arr = [9, 7]`, `new_arr = [1, 4]`.
- **Pass 3**: scan `[9, 7]` → smallest is `7` at index 1. Pop it → `copied_arr = [9]`, `new_arr = [1, 4, 7]`.
- **Pass 4**: scan `[9]` → smallest is `9` at index 0. Pop it → `copied_arr = []`, `new_arr = [1, 4, 7, 9]`.

Result: `[1, 4, 7, 9]`, reached in 4 passes, scanning 4 + 3 + 2 + 1 = 10 total comparisons-worth of work — consistent with n(n+1)/2 for n=4 (and the O(n²) classification, ignoring the constant factor).

### 7. "Selection sort and insertion sort are both O(n²), so they'll take about the same time" — accurate?
**Not accurate as a general claim**, even though the Big O *class* is correctly identified for both. The property that breaks the equivalence: **selection sort always performs the same n(n−1)/2 comparisons regardless of input order** — it has no way to "notice" the list is already sorted or nearly sorted, because `find_smallest` always scans the entire remaining sublist every single pass. **Insertion sort**, by contrast, is adaptive: on nearly-sorted input, each new element often only needs to move a short distance (or not at all) before landing in its correct spot, so its best case degrades to O(n) rather than O(n²). So on a nearly-sorted list, insertion sort can be dramatically faster than selection sort, despite both carrying the same worst-case O(n²) label — this is exactly the kind of "same Big O class, different constant-factor/adaptive behavior" nuance this note's community-perspective section and Chapter 1's "ignoring constant factors" discussion both warn about.

### 8. Why is reading a linked list's last element O(n), using "O(n) work, done [some number of] times" reasoning?
Reading the *last* element of a linked list requires first reading item #1 to learn the address of item #2, then reading item #2 to learn the address of item #3, and so on — you cannot skip ahead because you only ever learn the next address by actually visiting the current node. For a list of n items, reaching the last one means visiting all n nodes in sequence: that's "O(1) work (read one node, follow its pointer), done n times" — i.e., O(n) total, even though you're not inserting, deleting, or modifying anything. This is the direct structural reason linked lists only support **sequential** access, never random access, regardless of which specific operation (read, search, or just "get me the last item") you're performing.
