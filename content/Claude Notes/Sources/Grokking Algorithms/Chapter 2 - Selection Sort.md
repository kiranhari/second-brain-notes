---
title: "Chapter 2 — Selection Sort"
book: "[[Grokking Algorithms - MOC|Grokking Algorithms]]"
chapter: 2
tags: [book-notes, algorithms, python, sorting, arrays, linked-lists]
status: done
---

# Chapter 2 — Selection Sort

> [!cite] Source reference
> *Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava. Chapter 2, "Selection Sort" (pp. 21–39 of the chapter / PDF pages 47–65), covering "How memory works," "Arrays and linked lists," "Which is used more, arrays or linked lists?," "Selection sort," and "Example code listing." Source: user's uploaded PDF (`Grokking Algorithms, Second_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> Arrays give fast O(1) random-access reads but slow O(n) inserts/deletes, linked lists flip that trade-off, and selection sort — repeatedly scanning the whole remaining list to pick the next-smallest element — is a simple but slow O(n²) algorithm that exists mainly as a stepping stone to quicksort.

## Why this matters
Chapter 1 gave you the vocabulary (Big O) and one fast algorithm (binary search). This chapter gives you the two foundational ways to store a list in memory — arrays and linked lists — and then uses that foundation to build and analyze your first *sorting* algorithm. Every later chapter that touches "a list of things" (hash tables in ch. 5, graphs in ch. 6/9, trees in ch. 7–8) is implicitly built on the array-vs-linked-list trade-off introduced here, and quicksort (ch. 4) is explicitly framed as "selection sort, but smarter."

## Direct quotes from the source
> [!quote] On why this chapter exists
> "You learn your first sorting algorithm. A lot of algorithms only work if your data is sorted. Remember binary search? You can run binary search only on a sorted list of elements."

> [!quote] On the core array vs. linked-list trade-off
> "Arrays are great if you want to read random elements because you can look up any element in your array instantly... With a linked list, the elements aren't next to each other, so you can't instantly calculate the position of the fifth element in memory."

> [!quote] On why arrays win despite the trade-off
> "Arrays are often used because they have a lot of advantages over linked lists. First, they are better at reads. Arrays provide random access... Even beyond random access, though, arrays are faster because they can use caching."

> [!quote] On selection sort's running time
> "To find the artist with the highest play count, you have to check each item in the list. This takes O(n) time... So you have an operation that takes O(n) time, and you have to do that n times. This takes O(n × n) time or O(n²) time."

> [!quote] On why constants don't change the Big O class
> "You check n elements, then n – 1, n – 2, . . . 2, 1. On average, you check a list that has 1/2 × n elements. The runtime is O(n × 1/2 × n). But constants like 1/2 are ignored in big O notation... so you just write O(n × n) or O(n²)."

## The chapter in full (so you never need to go back to the source)

### 1. How memory works — the "chest of drawers" analogy
The book opens with a concrete physical analogy for RAM: imagine checking your things at a coat check, which is "basically how your computer's memory works" — a giant set of numbered drawers, each one with an address (the book shows a stylized hex-looking address, `fe0ffeeb`, as an example). Each time you ask your computer to store something, it hands you back an address for a free slot. Once you need to store *multiple* items, you face a fork in the road: **arrays** (items in contiguous, side-by-side drawers) or **linked lists** (items scattered anywhere, each one holding the address of the next).

### 2. Arrays — contiguous storage, and why that makes inserts painful
Arrays store every element right next to the others in memory. This is simple to reason about, but it creates a specific failure mode: if you want to add a new element and the *next* drawer is already taken by someone else's data, there's no room to grow in place — you must ask the computer for an entirely new, larger contiguous block and move every existing element there. The book's analogy: sitting down at a movie with friends, then a new friend arrives and there's no adjacent seat, so the whole group has to get up and move. If this keeps happening (more friends keep arriving), you keep having to move.

The common workaround is to **over-allocate**: ask for more slots than you currently need (e.g., 10 slots for 3 items) so you can grow for a while without moving. This has two real downsides the book flags explicitly: (a) the extra slots you don't end up using are wasted — unusable by anyone else either; and (b) you might still exceed even the padded allocation and have to move anyway. This workaround is "good" but explicitly "not a perfect solution."

### 3. Linked lists — scattered storage that solves the insert problem
A linked list's items can live **anywhere** in memory; each item just stores the memory address of the next item (a chain of "linked memory addresses"). The book's analogy is a treasure hunt: go to the first address, it tells you where the next item is, and so on. Adding a new item is trivial — "you stick it anywhere in memory and store the address with the previous item" — because you never need contiguous free space, only *some* free address somewhere. This also solves the "theater with six friends but no six seats together" problem: a linked list is like saying "let's split up and watch the movie" — as long as there's space *somewhere*, you're fine, even if it's scattered.

### 4. The core asymmetry: reads vs. inserts
This sets up the chapter's central trade-off, worked out concretely:
- **Reading the *last* item**: with a linked list you can't just jump there — you don't know its address until you've followed the chain from item #1 → #2 → #3 → ... all the way to the end. (The book's analogy: a "Top 10 list" website that forces you to click "Next" nine times to reach #1, instead of showing the whole list on one page.) With an array, if you know it starts at address 00 and has 5 items, you can compute directly that item #5 is at address 04 — no walking required.
- **Terminology aside**: array positions are called the **index**, and indexing starts at **0**, not 1 — "20 is at index 1" (not "position 1"), because starting at 0 makes array arithmetic simpler, and nearly every mainstream language has standardized on it.
- **Inserting into the middle**: for a linked list, inserting is "as easy as changing what the previous element points to" — O(1) once you're at the right spot. For an array, every subsequent element has to be physically shifted down to make room, and if there's no contiguous free space at all, the whole array may need to be copied to a new, larger location.
- **Pointers**: the book formally introduces the term *pointer* here — "a little bit of memory to store the address of the next item" — flagging that this term shows up often in lower-level languages like C.
- **Deletions**: linked lists again win structurally — deleting just means changing what the previous element points to. Arrays require shifting every subsequent element up by one slot to close the gap. The book notes an asymmetry worth remembering: **insertions can fail** (no space left in memory), but **deletions always succeed** — you can always remove something.
- **The run-time table** (reproduced as a figure below): Reading — array O(1), list O(n). Insertion — array O(n), list O(1). The book adds an important caveat: insertions/deletions are only O(1) for a linked list *if you already have instant access to the relevant node* — which is why real implementations commonly track the list's first and last items explicitly, so operations at those two ends stay O(1).

### 5. Which is used more in practice — and why arrays usually win anyway
Despite linked lists winning on paper for inserts/deletes, the book is explicit that **arrays are used far more often**, for three concrete reasons:
1. **Random access vs. sequential access.** Linked lists can only be read sequentially — reaching the 10th element means reading the first nine and following each link. Arrays provide true **random access**: you can jump directly to any index. A large fraction of real-world use cases need exactly this.
2. **CPU caching.** This is the subtler, more important point: computers don't actually fetch memory one item at a time — they read a whole contiguous *section* at once, because that's dramatically faster for getting to the next item too. Arrays, being contiguous, benefit fully from this; a linked list cannot, because the next item's address isn't known until you've read the current item — so the computer can't look ahead and prefetch it the way it can for an array.
3. **Memory efficiency, in practice.** The book revisits its earlier "wasted over-allocated slots" concern and tempers it: in practice there usually isn't *that* much wasted space this way. Meanwhile, a linked list pays a *real*, guaranteed per-item memory overhead (storing the next-item address on every single node) — this overhead is proportionally large when each stored item itself is small, and proportionally small (noise) when each item is large.
**Conclusion the book draws explicitly**: "arrays are used more often than linked lists except in specific use cases" — i.e., arrays are the default, and linked lists are the deliberate exception when you specifically need fast inserts/deletes and don't need random access.

### 6. Embedded exercises on choosing a structure (worked into the narrative)
The book poses several thought-experiments to cement the trade-off, without giving answers in-chapter (answers are in the book's appendix; this note's own exercises file gives full worked answers): a personal-finance app with many inserts and few reads (2.1); a restaurant order queue where servers add orders at the back and chefs take them off the front (2.2); Facebook's username list, searched via binary search which needs random access (2.3); what happens to an array-backed, binary-searched username list when new users keep signing up (2.4); and — most interestingly — a **hybrid structure**: an array of 26 slots (one per starting letter), each slot pointing to its own linked list of names starting with that letter (2.5). This hybrid (conceptually, a simplified precursor to a hash table, which the book formally introduces in chapter 5) is explicitly flagged as closer to what Facebook *actually* uses than either a pure array or a pure linked list.

### 7. Selection sort — the algorithm, motivated with a concrete example
The chapter's second algorithm is motivated with a relatable task: you have a list of music artists, each with a play count, and you want to rank them from most- to least-played. The book's approach: scan the *entire* list to find the most-played artist, append that artist to a new (initially empty) output list, then scan the (now smaller) *remaining* list again to find the next-most-played artist, and keep repeating — "do it again," "keep doing this" — until the original list is empty and the new list is fully sorted.

### 8. Selection sort's Big O analysis, step by step
The book builds the O(n²) result up explicitly rather than just asserting it:
- Finding the single largest/smallest element in an unsorted list of n items requires checking every item once — that's O(n), exactly like simple search in chapter 1.
- You have to repeat that O(n) scan **n times** (once per output position) to fully sort the list — so the total is "O(n) operations, done n times," i.e., **O(n × n) = O(n²)**.
- **The constants-don't-matter nuance, explained concretely**: an attentive reader might object that each successive scan is actually over a *smaller* remaining list (n, then n−1, then n−2, ..., down to 1) — so surely the true cost is less than a flat n² ? The book agrees the *average* list length you scan is 1/2 × n, making the literal runtime O(n × 1/2 × n). But Big O notation **discards constant multipliers** like that 1/2 (a point the book explicitly defers to chapter 4 for full justification) — so the classification collapses to O(n × n), i.e., **O(n²)**, regardless of that factor of two.
- The book names three practical use cases sorting solves in general (names in a phone book, travel dates, emails newest-to-oldest) and is explicit that selection sort itself is "a neat algorithm, but it's not very fast" — contrasted directly with **quicksort** (chapter 4), which achieves **O(n log n)**.

### 9. The complete Python code listing
The book builds the implementation in two functions. First, a helper that finds the index of the smallest remaining element:
```python
def findSmallest(arr):
    smallest = arr[0]           # Stores the smallest value
    smallest_index = 0          # Stores the index of the smallest value
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i
    return smallest_index
```
Then selection sort itself, which repeatedly calls `findSmallest` on the shrinking remainder of a *copy* of the input array and appends the result to a new output array:
```python
def selectionSort(arr):               # Sorts an array
    newArr = []
    copiedArr = list(arr)             # copy array before mutating
    for i in range(len(copiedArr)):
        smallest = findSmallest(copiedArr)        # Finds the smallest element in the
        newArr.append(copiedArr.pop(smallest))    # array and adds it to the new array
    return newArr

print(selectionSort([5, 3, 6, 2, 10]))
```
Note the book deliberately sorts **ascending** here (smallest-to-largest) rather than the descending play-count example used to motivate the algorithm narratively — the underlying logic (repeatedly pull out one extreme element and move it to the output) is identical either way; only the comparison direction in `findSmallest` would need to flip.

### 10. Chapter recap (the book's own closing bullets)
Your computer's memory is like a giant set of drawers; when storing multiple elements you choose an array or a linked list; arrays store elements contiguously; linked lists scatter elements and each one stores the address of the next; arrays allow fast reads; linked lists allow fast inserts and deletes.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Array | Elements stored contiguously in memory; indexed from 0 |
| Linked list | Elements scattered in memory; each stores the address ("pointer") of the next |
| Array reads | O(1) — random access, jump to any index directly |
| Linked list reads | O(n) — must walk sequentially from the head |
| Array inserts/deletes | O(n) — may require shifting all subsequent elements (or reallocating) |
| Linked list inserts/deletes | O(1) — *if* you already hold a reference to the relevant node |
| Why arrays dominate in practice | Random access + CPU cache-line prefetching + modest real-world memory overhead |
| Selection sort | Repeatedly scans the remaining unsorted list for the extreme element, appends it to a new sorted list |
| Selection sort running time | O(n²) — an O(n) scan, repeated n times |
| Big O drops constants | O(n × 1/2 × n) collapses to O(n²); the 1/2 is ignored (full justification deferred to ch. 4) |
| Selection sort vs. quicksort | Selection sort O(n²) is a conceptual stepping stone to quicksort's O(n log n) (ch. 4) |
| Hybrid structure (preview of ch. 5) | Array of linked lists (e.g., 26 buckets by first letter) — closer to how Facebook really stores usernames |

## Explain it simply (the Feynman test)
Picture your computer's memory as a huge wall of identical mail cubbyholes, each with its own numbered slot. An **array** is you claiming a run of *adjacent* cubbyholes for your stuff — great, because if someone tells you "the 5th item," you can walk straight to slot 5 without checking slots 1–4 first. The catch: if your pile grows and the cubbyhole right next to yours is already somebody else's, you're stuck — you have to grab a whole new, bigger run of adjacent slots and move everything over.

A **linked list** is the opposite strategy: you stuff your items into *any* free cubbyholes, wherever they happen to be open, and each item carries a sticky note saying "the next one is in cubbyhole #847." Adding a new item is easy — stuff it anywhere free, update one sticky note. But finding "the 5th item" means you have to physically walk cubbyhole to cubbyhole, reading sticky notes one at a time, because there's no way to calculate where #5 is in advance.

**Selection sort**, in the same spirit: imagine a messy desk full of papers you need to rank by date. The dumbest-but-simplest approach is: scan the *entire* pile to find the single oldest paper, set it aside as #1. Then scan what's *left* of the pile (everyone one paper shorter, but still look through nearly the whole thing) to find the next-oldest, set it aside as #2. Keep going. You're doing a full "scan everything remaining" step, over and over, once per paper — that repeated full-scan cost is exactly what makes it O(n²): n papers, and roughly n work per paper to find the next one.

## First-principles breakdown

**Claim: arrays beat linked lists in practice for most real workloads, even though linked lists look better "on paper" for insert/delete — because Big O notation doesn't capture CPU cache behavior.**

1. **Plain statement**: Big O counts abstract "operations," treating every operation as equally expensive — but on real hardware, operations are not all equally expensive, because *where in memory* you're reading from matters enormously.
2. **Decomposition into fundamentals**: three physical facts explain the gap. (a) RAM access is slow relative to CPU speed, so computers fetch memory in chunks ("cache lines") rather than one value at a time, speculatively pulling in *nearby* addresses because programs tend to access nearby data next (spatial locality). (b) An array's elements *are* physically nearby each other, so one memory fetch effectively "pre-loads" several of the next elements you're about to read. (c) A linked list's nodes are scattered by construction, so each "next" pointer very likely leads to an address far from the last one, defeating the cache-line prefetch and forcing a slow trip to main memory for nearly every single node.
3. **Empirically grounded vs. merely asserted**: this isn't the book's assertion alone — it's a direct, measurable, hardware-level consequence of how CPU caches work (verified independently via 2026 benchmarks finding arrays 10–50× faster than same-size linked lists for traversal, despite both being "O(n)" — see Sources below). Two data structures can share an identical Big O class and still differ by an order of magnitude in real wall-clock time, because Big O deliberately ignores the constant-factor effects of cache locality.
4. **Rebuild in plain language, independent of the book's framing**: any time you compare two approaches using Big O *alone*, you are implicitly assuming that every operation — a comparison, an array read, a pointer dereference — costs the same fixed unit of "work." That assumption is false on real hardware specifically for memory access patterns: contiguous access is cheap, scattered pointer-chasing is expensive, even when the *operation count* is identical.
5. **Hidden assumption / boundary this reveals**: the array-vs-linked-list table in this chapter (O(1) vs. O(n) for reads; O(n) vs. O(1) for inserts) is correct as an *operation-count* comparison, but it silently assumes all operations are equal-cost. The boundary case is exactly where real engineering practice departs from the textbook table: a linked list's "O(1) insert" advantage is real only when insert/delete frequency dominates your workload *and* you already hold a reference to the relevant node — the moment you need to *find* that node first (an O(n) walk) or need to read elements frequently, the cache-locality penalty usually erases the linked list's theoretical advantage, which is exactly why modern languages overwhelmingly default collection types to dynamic arrays, not linked lists.

## Visual representation

The book's own original figures for this chapter, extracted directly from the PDF:

![A chest-of-drawers memory diagram: three drawers labeled BRUNCH, BOCCE, TEA are "your to-do list," one drawer is "memory in use by someone else," and the row below is "free memory."](../Grokking%20Algorithms/Images/Ch2-Fig-memory-drawers-array.png)
*Figure (book, p. 23–24) — the "chest of drawers" analogy for RAM, illustrating why an array can get boxed in by memory already claimed by something else.*

![A hand-drawn table: rows "Reading" and "Insertion," columns "Arrays" and "Lists" — Arrays: O(1) reading, O(n) insertion; Lists: O(n) reading, O(1) insertion. A note below defines O(n) as linear time and O(1) as constant time.](../Grokking%20Algorithms/Images/Ch2-Fig-arrays-vs-lists-runtimes.png)
*Figure (book, p. 28) — the chapter's core run-time comparison table for arrays vs. linked lists.*

![A music-play-count list (Radiohead 156, Kishore Kumar 141, The Black Keys 35, ...) with an arrow to a new "sorted" list; step 1 identifies Radiohead as the most-played artist to be added first.](../Grokking%20Algorithms/Images/Ch2-Fig-selection-sort-step1.png)
*Figure (book, p. 35) — the first step of the selection-sort walkthrough: scanning the full unsorted list to find the most-played artist before moving it into the new sorted list.*

```mermaid
flowchart TD
    Start(["selectionSort(arr)<br/>copiedArr = list(arr), newArr = []"]) --> Loop{"copiedArr<br/>non-empty?"}
    Loop -- Yes --> Scan["findSmallest(copiedArr):<br/>scan ALL remaining elements, O(n)"]
    Scan --> Pop["pop that element from copiedArr,<br/>append it to newArr"]
    Pop --> Loop
    Loop -- No --> Done(["return newArr<br/>(fully sorted)"])
```

```mermaid
flowchart LR
    subgraph Array["Array — contiguous memory"]
    direction LR
    A0["idx 0"] --- A1["idx 1"] --- A2["idx 2"] --- A3["idx 3"]
    end
    subgraph Linked["Linked list — scattered memory"]
    direction LR
    N0["node@0x01"] -->|next| N1["node@0x8F"]
    N1 -->|next| N2["node@0x23"]
    N2 -->|next| N3["node@0xD4"]
    end
    style Array fill:#cdeccd
    style Linked fill:#f5e6b8
```

## Worked example — built directly in your vault
Built a small, runnable Python demo at `Examples/selection_sort.py`, reproducing the book's exact `findSmallest()`/`selectionSort()` logic (renamed to idiomatic `snake_case`: `find_smallest()`/`selection_sort()`), plus a correctness self-check and boundary cases the book's own single worked example doesn't cover:

```python
# Examples/selection_sort.py
def find_smallest(arr):
    smallest = arr[0]
    smallest_index = 0
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i
    return smallest_index


def selection_sort(arr):
    new_arr = []
    copied_arr = list(arr)  # copy array before mutating
    for i in range(len(copied_arr)):
        smallest = find_smallest(copied_arr)
        new_arr.append(copied_arr.pop(smallest))
    return new_arr


if __name__ == "__main__":
    assert selection_sort([5, 3, 6, 2, 10]) == [2, 3, 5, 6, 10]   # the book's own trace
    assert selection_sort([]) == []                                # boundary: empty list
    assert selection_sort([42]) == [42]                             # boundary: single element
    assert selection_sort([1, 2, 3, 4]) == [1, 2, 3, 4]            # boundary: already sorted
    assert selection_sort([5, 5, 1, 5]) == [1, 5, 5, 5]            # boundary: duplicates
    print("All selection_sort / find_smallest checks passed.")
```

Running `python3 Examples/selection_sort.py` prints `All selection_sort / find_smallest checks passed.` — this reproduces the book's own worked trace (`selectionSort([5, 3, 6, 2, 10])` sorted ascending) plus four boundary cases (empty list, single element, already-sorted input, and duplicate values) the book's single example doesn't exercise.

## Real-world implementation guide
The pattern underneath this chapter — "pick a storage structure based on your actual read/write mix, and don't hand-roll a slow sort" — shows up constantly:
1. Before choosing a data structure, name your dominant operation. Mostly random-access reads (lookups by position/key)? Reach for an array/dynamic array (Python `list`). Mostly inserts/deletes at a position you already hold a reference to (e.g., the front of a queue)? A linked-list-backed structure can genuinely win — but in Python, reach for `collections.deque` rather than hand-rolling a linked list; it gives O(1) append/pop from *both* ends.
2. Never hand-roll selection sort (or any O(n²) sort) for real production code. Python's built-in `sorted()`/`list.sort()` use Timsort, which is O(n log n) worst case and adapts to detect already-sorted runs for near-linear performance on partially-sorted real-world data.
3. If you must implement a simple O(n²) sort for a genuinely tiny or nearly-sorted dataset (e.g., sorting a handful of UI items), prefer **insertion sort** over selection sort — both are O(n²) worst case, but insertion sort's early-exit behavior makes it close to O(n) on nearly-sorted input, while selection sort always does the full n²/2 comparisons regardless of input order (see Sources below).
4. Remember the chapter's own caveat about linked-list O(1) insert/delete: it's only O(1) if you already have a direct reference to the node. If "insert/delete" really means "find the right spot, then insert," the find step is O(n) and the whole operation is no better than an array's.
5. When evaluating "array vs. linked list" for performance-sensitive real code (not just toy exercises), weigh **cache locality**, not just the textbook Big O table — a same-Big-O-class linked list can be many times slower in wall-clock terms than an array purely due to pointer-chasing cache misses.

Checklist for this week:
- [ ] Find one place in your own code using a hand-rolled list/queue structure, and check whether a standard-library structure (`list`, `deque`, `array`) already does the job better.
- [ ] Run `Examples/selection_sort.py` in this vault and step through `find_smallest()` with a debugger (or print statements) to see exactly how many comparisons it makes on a 5-element list.
- [ ] Time `selection_sort()` against Python's built-in `sorted()` on a list of 2,000 random integers, and note the gap — this is the O(n²) vs. O(n log n) difference made concrete.

*See also: [[Chapter 2.1 - Elementary Sorts]] in the "Algorithms, 4th Edition" source — covers selection sort plus other elementary sorts (insertion, shell sort) for comparison, in Java.*

## What the source doesn't tell you — community perspective (2024–2026)
- **The "arrays beat linked lists" story is more extreme on modern hardware than the book's own framing suggests.** The book attributes the gap to caching in general terms; independent 2026 benchmarking goes further, measuring iteration/traversal over a 100,000-element linked list at roughly **29–30× slower** than the equivalent array, and explicitly ties this to CPU cache-line size (commonly 64 bytes) and hardware prefetching defeating pointer-chasing. This is a quantitative, hardware-level confirmation of exactly the caching point the chapter raises only qualitatively. ([thelinuxcode.com](https://thelinuxcode.com/why-arrays-beat-linked-lists-on-cache-locality/), [sudonull.com](https://sudonull.com/linked-lists-cache-misses-and-benchmarks))
- **Selection sort is almost always strictly worse than insertion sort in practice, despite sharing the same O(n²) worst-case class.** Wikipedia's own comparison notes insertion sort typically performs "about half as many comparisons" as selection sort, and — critically — insertion sort's running time *varies* with how sorted the input already is (much faster on nearly-sorted data), while selection sort performs identically regardless of input order. The chapter doesn't mention insertion sort at all in this chapter (it appears nowhere in the ch. 2 text), which is worth flagging since it's the natural point of comparison. ([en.wikipedia.org/wiki/Selection_sort](https://en.wikipedia.org/wiki/Selection_sort))
- **Selection sort does have one genuine, still-relevant advantage the book doesn't mention**: it minimizes the number of *writes/swaps* (exactly n−1 swaps, versus up to n(n−1)/2 for some other O(n²) sorts). Wikipedia notes this matters specifically for storage media where writes are far more expensive or wear-limiting than reads, such as flash memory/EEPROM — a genuine niche where selection sort's specific trade-off (many comparisons, few writes) is a feature rather than a weakness. ([en.wikipedia.org/wiki/Selection_sort](https://en.wikipedia.org/wiki/Selection_sort))
- **The book's per-item memory-overhead point for linked lists is now well-quantified.** A 2026 technical breakdown gives concrete per-node pointer overhead by language/structure (e.g., 8 bytes/node in C for a singly linked list, scaling up further for JVM languages and doubly linked lists) — useful for turning the book's qualitative "linked lists use more memory" claim into an estimate you could actually apply to a sizing decision. ([happycoders.eu/algorithms/array-vs-linked-list](https://www.happycoders.eu/algorithms/array-vs-linked-list/))

## Deeper commentary — how this applies to your setup specifically
The single most transferable idea in this chapter, for day-to-day Python work, is the explicit reminder that **Big O ignores constant factors and hardware realities** — which means "O(n²) is always worse than O(n log n)" is true asymptotically but not automatically true for your actual, finite-sized data. If you're ever tempted to hand-roll a sort or a custom list-like structure "for performance," this chapter's own lesson argues against it twice over: selection sort itself is a cautionary tale (simple to write, but O(n²) and always doing maximal work regardless of input), and the array-vs-linked-list section's caching nuance argues that even a "better Big O" custom structure can lose to the battle-tested standard-library array-backed structures once real memory-access patterns are accounted for.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Default to arrays/dynamic arrays (Python `list`) unless you have a specific, measured reason (frequent inserts/deletes at a held reference point) to reach for something else.
- [ ] Never hand-roll a sort for production code — use `sorted()`/`list.sort()` (Timsort) and reserve selection sort/insertion sort knowledge for understanding *why* they're slower, or for genuinely tiny/write-expensive niche cases.
- [ ] Remember selection sort's defining trait: it always does the *same* amount of work (n(n−1)/2 comparisons) regardless of input order — unlike insertion sort, which adapts to nearly-sorted input.
- [ ] When comparing two approaches by Big O alone, explicitly ask whether constant factors or memory-access patterns (cache locality) could flip the practical winner even when the asymptotic class doesn't.
- [ ] Reach for `collections.deque` instead of a hand-rolled linked list in Python when you genuinely need O(1) operations at both ends of a sequence.

## Questions / things to decide for your own vault
- Do you want a dedicated "sorting algorithms comparison" note once chapter 4 (quicksort) is built, consolidating selection sort, insertion sort, and quicksort side by side with the community-sourced benchmark numbers surfaced here?
- The book explicitly previews a hybrid "array of linked lists" structure (section 7, exercise 2.5) as a stepping stone to hash tables in chapter 5 — do you want a forward-linking stub note now, or is linking forward once chapter 5 exists sufficient?

## Practice
- Exercises: [[Chapter 2 - Exercises]] · Answers: [[Chapter 2 - Exercises - Answers]]
- Quiz: [[Chapter 2 - Quiz]] · Answers: [[Chapter 2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 2 - First-Principles Assignments]] · Answers: [[Chapter 2 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/grokking-algorithms/ch2` — see [[Grokking Algorithms - Flashcards]]

## Sources (external, beyond the original material)
- [Selection sort — Comparison to other sorting algorithms (Wikipedia)](https://en.wikipedia.org/wiki/Selection_sort) — notes insertion sort typically beats selection sort on comparisons and adapts to nearly-sorted data, while selection sort's advantage is minimizing writes (relevant for flash/EEPROM storage).
- [Why Arrays Beat Linked Lists on Cache Locality (TheLinuxCode)](https://thelinuxcode.com/why-arrays-beat-linked-lists-on-cache-locality/) — quantifies the chapter's caching claim: contiguous arrays exploit 64-byte CPU cache lines and hardware prefetching in a way scattered linked-list nodes cannot.
- [Linked Lists: Cache Misses and Benchmarks (sudonull.com)](https://sudonull.com/linked-lists-cache-misses-and-benchmarks) — independent 100,000-element benchmark showing roughly 29× slower linked-list traversal vs. array, plus concrete per-node memory overhead figures.
- [Array vs. Linked List — Differences and Time Complexity (HappyCoders)](https://www.happycoders.eu/algorithms/array-vs-linked-list/) — gives per-language, per-structure pointer overhead numbers (e.g., bytes/node in C vs. JVM languages) that quantify this chapter's "linked lists use more memory per item" claim.

## Footnotes
The book's own appendix back matter (Appendix C, "Answers to exercises," PDF p. 302) holds this chapter's exercise answers (2.1–2.5) rather than numbered endnotes — there is no separate "Notes" chapter of citations in this book. No numbered footnote markers appear in this chapter's own text.

## Claude's pick — what I'd flag as most important
- The **caching point in section 5 is the single most underrated idea in this chapter** — it's the one place the book admits Big O notation alone doesn't fully predict real-world speed, which is a more durable lesson than the array/linked-list run-time table itself.
- **Selection sort's "always does the same amount of work" property** (identical operation count regardless of input order) is the cleanest possible setup for appreciating insertion sort and quicksort later — both of which specifically exploit input structure that selection sort ignores.
- The **array-of-linked-lists hybrid (exercise 2.5)** is worth remembering specifically as foreshadowing — it's conceptually a hash table with a trivial hash function (first letter), and chapter 5 will name and formalize exactly this idea.

## Related
- Previous: [[Chapter 1 - Introduction to Algorithms]]
- Next: [[Chapter 3 - Recursion]]
- MOC: [[Grokking Algorithms - MOC]]
- Cheat Sheet: [[Grokking Algorithms - Cheat Sheet]]
- Cross-reference: *See also: [[Chapter 2.1 - Elementary Sorts]] in the "Algorithms, 4th Edition" source — covers selection sort plus other elementary sorts (insertion, shell sort) for comparison, in Java.*
