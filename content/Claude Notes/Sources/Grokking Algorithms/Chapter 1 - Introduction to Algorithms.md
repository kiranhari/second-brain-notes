---
title: "Chapter 1 — Introduction to Algorithms"
book: "[[Grokking Algorithms - MOC|Grokking Algorithms]]"
chapter: 1
tags: [book-notes, algorithms, python, big-o, binary-search, trial-unit]
status: done
---

# Chapter 1 — Introduction to Algorithms

> [!cite] Source reference
> *Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava. Chapter 1, "Introduction to Algorithms" (pp. 1–19 of the chapter / PDF pages 26–44), covering "Binary search" and "Big O notation." Source: user's uploaded PDF (`Grokking Algorithms, Second_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> Binary search finds an item in a sorted list by repeatedly halving the search space (O(log n)), and Big O notation is the vocabulary for comparing how an algorithm's *number of operations* grows as input size grows — not how many seconds it takes.

## Why this matters
This is the book's opening chapter — everything else (sorting, hash tables, graphs, dynamic programming) gets compared back to the two ideas introduced here: a concrete fast algorithm (binary search) and the formal language for talking about "fast" (Big O). Skipping this chapter means every later "this is O(n log n)" claim in the book has no anchor.

## Direct quotes from the source
> [!quote] On what an algorithm is
> "An algorithm is a set of instructions for accomplishing a task. Every piece of code could be called an algorithm, but this book covers the more interesting bits."

> [!quote] On binary search's contract
> "Binary search is an algorithm; its input is a sorted list of elements (I'll explain later why it needs to be sorted). If an element you're looking for is in that list, binary search returns the position where it's located. Otherwise, binary search returns null."

> [!quote] On why run times can't be compared by a simple ratio
> "Bob thought binary search was 15 times faster than simple search, but that's not correct. If the list has 1 billion items, it's more like 33 million times faster. That's why it's not enough to know how long an algorithm takes to run—you need to know how the running time increases as the list size increases."

> [!quote] On what Big O actually measures
> "Big O notation lets you compare the number of operations. It tells you how fast the algorithm grows... Algorithm speed isn't measured in seconds."

> [!quote] On worst-case vs. best-case
> "Simple search still takes O(n) time. In this case, you found what you were looking for instantly. That's the best-case scenario. But we are using big O notation for worst-case scenario analysis."

## The chapter in full (so you never need to go back to the source)

### 1. What this chapter sets up
The book opens by framing itself: an algorithm is simply a step-by-step recipe for a task, and this book deliberately covers the *interesting* ones — the ones that are fast, or that solve genuinely hard problems (graph algorithms for GPS routing in chapters 6 and 9, dynamic programming for game-playing AI in chapter 11). Every chapter follows the same pattern: describe an algorithm, give a worked example, then analyze its running time in Big O notation, and finally note what *other* problems the same algorithm could solve. Prerequisite knowledge is deliberately minimal: basic algebra (evaluate f(x) = x × 2) and familiarity with one programming language — all code in the book is Python, chosen because it's beginner-friendly.

### 2. Binary search, introduced through everyday search problems
The chapter motivates binary search with three parallel real scenarios that all reduce to the same underlying problem: finding a name starting with "K" in a phone book, finding a word starting with "O" in a dictionary, and Facebook verifying a username like `karlmageddon` exists in its database. In every case, the efficient approach isn't to start at the beginning and scan forward — it's to jump to the middle and use the fact that the collection is *ordered* to immediately discard half of it.

Formally: **binary search** takes a sorted list and a target value. If the value is present, it returns its position; otherwise it returns null (`None` in Python). The book's own worked illustration is a number-guessing game: "guess a number between 1 and 100," where each guess gets a response of "too low," "too high," or "correct." A naive approach — guessing 1, 2, 3, 4, ... in order (the book calls this **simple search**, "maybe stupid search would be a better term") — can take up to 99 guesses for a worst-case target like 99, because each wrong guess eliminates only one candidate.

The better approach: guess 50 first. If "too low," every number 1–50 is eliminated in one guess — half the space, gone. Next guess the middle of what remains, 75; if "too high," guess the middle of the new remaining range, 63; and so on. The book's own figure captures exactly this exchange — guessing 63 ("too high!") then homing in on 57 ("yes!") — shown below. Whatever the target is, this approach needs **at most seven guesses** for a 1–100 range, because you can eliminate half the remaining candidates every single time.

Scaling this up: for a 240,000-word dictionary, simple search could take 240,000 steps in the worst case (word is last), while binary search needs only **18 steps**, because each step halves the remaining words until one is left. For a list of size *n*, binary search takes **log₂ n** steps worst case, versus **n** steps for simple search.

### 3. A short detour into logarithms
The book defines logs via their inverse relationship to exponentials: log₁₀ 100 asks "how many 10s multiplied together give 100?" — the answer is 2 (10 × 10 = 100), so log₁₀ 100 = 2. Throughout the book, "log" always means log base 2 (log₂) unless stated otherwise, because doubling/halving is the natural unit for divide-in-half algorithms. Worked checks: log₂ 8 = 3 (since 2³ = 8 — a list of 8 elements needs at most 3 binary-search checks), and log₂ 1,024 = 10 (since 2¹⁰ = 1,024 — a list of 1,024 elements needs at most 10 checks).

### 4. The constraint: binary search needs a sorted list
The book flags explicitly (in a "Note" callout) that binary search only works on a sorted list — the same way you can alphabetically narrow a sorted phone book but couldn't if the names were in random order. It also notes that in Python, the built-in sequence type used for this is called a *list*, but the book uses "array" and "list" interchangeably since the underlying "row of numbered buckets, indexed from 0" concept is the same either way.

### 5. The actual Python implementation
The book builds `binary_search(arr, item)` incrementally: maintain `low = 0` and `high = len(arr) - 1` to track the current search boundaries; loop `while low <= high`; each iteration compute `mid = (low + high) // 2` and `guess = arr[mid]`; if `guess == item`, return `mid` (found); if `guess > item`, the guess was too high, so `high = mid - 1`; otherwise (`guess < item`), the guess was too low, so `low = mid + 1`. If the loop exits because `low > high`, the item isn't present, and the function returns `None`. Worked trace given in the book: `binary_search([1, 3, 5, 7, 9], 3)` returns `1` (the correct zero-based index), and `binary_search([1, 3, 5, 7, 9], -1)` returns `None`.

Two embedded exercises at this point ask the reader to compute binary search's worst-case step count for a 128-name sorted list (answer: 7, since 2⁷ = 128) and for a 256-name list after doubling (answer: 8) — reinforcing that doubling the input only ever costs **one more step**.

### 6. Running time, concretely: the Bob/NASA story
To make "running time" tangible before formalizing Big O, the book tells the story of Bob, writing a landing-guidance search algorithm for NASA with only a 10-second budget. Bob benchmarks both algorithms on a 100-element list, assuming 1 ms per element check: simple search takes 100 ms (checks up to 100 elements); binary search takes about 7 ms (log₂ 100 ≈ 7). Bob's critical reasoning error: he assumes this "15× faster" ratio (100 ms ÷ 7 ms) scales linearly, and estimates that with 1 billion elements simple search would only take roughly 450 ms (30 ms binary-search time × 15) — safely under 10 seconds — so he picks simple search for being "easier to write, less bug-prone."

Bob is "dead wrong": with 1 billion elements, simple search actually takes **1 billion ms = ~11 days**, while binary search takes only ~30 ms (log₂ 1,000,000,000 ≈ 30). The real multiplier at that scale is roughly **33 million times faster**, not 15×. The book's own table captures the comparison across scales (100 elements: 100 ms vs. 7 ms; 10,000 elements: 10 seconds vs. 14 ms; 1 billion elements: 11 days vs. 30 ms) — reproduced below as the book's original figure. The lesson: the two algorithms' running times don't grow at the same *rate*, so a ratio measured at one input size tells you nothing reliable about a different input size. That gap — "how does run time grow as input grows" — is precisely what Big O notation exists to describe.

### 7. Big O notation, defined
Big O notation describes the **number of operations** an algorithm performs as a function of input size *n*, not a number of seconds. Simple search needs to check up to *n* elements, so its Big O running time is **O(n)** ("linear time"). Binary search needs up to log₂ n checks, so its running time is **O(log n)** ("logarithmic time" / "log time"). The notation's form is always "O(<some expression in n>)" — described (with the book's own tongue-in-cheek aside) as literally writing a "big O" in front of the operation-count expression.

### 8. A hands-on Big O comparison: drawing a 16-box grid
To make growth rates visceral, the book poses a paper-and-pencil exercise: drawing a 4×4 grid of 16 boxes.
- **Algorithm 1** — draw each of the 16 boxes one at a time: 16 operations for 16 boxes. Running time: **O(n)**.
- **Algorithm 2** — fold a sheet of paper in half repeatedly, then unfold: each fold operation doubles the number of boxes that "exist" once unfolded, so after 4 folds you have 16 boxes from just 4 operations. Running time: **O(log n)**.

### 9. Big O is a worst-case guarantee
The book poses a trick question: if you use simple search to find "Adit" and he happens to be the very first phone-book entry, did that search run in O(1) time (found instantly) or O(n) time? The answer is **O(n)** — Big O describes the algorithm's *worst-case* guarantee, not what happened to occur on one lucky run. Finding the target on the first try was the *best case*; simple search's Big O classification is unaffected by it. (The book flags, in a sidebar, that *average-case* running time is also important and gets its own treatment in chapter 4 with quicksort.)

### 10. The five common Big O run times (fastest → slowest)
1. **O(log n)** — log time. Example: binary search.
2. **O(n)** — linear time. Example: simple search.
3. **O(n log n)**. Example: a fast sorting algorithm like quicksort (chapter 4).
4. **O(n²)**. Example: a slow sorting algorithm like selection sort (chapter 2).
5. **O(n!)**. Example: the traveling salesperson problem (below) — "really slow."

The book walks the 16-box-grid example across all five algorithms (at an assumed 10 operations/second) to show just how fast O(n!) and O(n²) blow up relative to O(log n) and O(n), even on an input as small as 16, and even more dramatically at 1,024.

### 11. The traveling salesperson problem — a real O(n!) example
The book introduces a salesperson ("Opus") who must visit 5 cities while minimizing total travel distance. The brute-force approach — try every possible ordering (permutation) of the cities, compute each one's total distance, and keep the cheapest — requires **5! = 120** operations for 5 cities, **720** for 6, **5,040** for 7. In general, *n* cities require *n!* operations: **O(n!)**, "factorial time." The book is explicit that this isn't a contrived worst case: this is a genuinely unsolved problem in computer science (no known fast exact algorithm exists, and this is widely believed to be fundamental rather than merely undiscovered) — the practical workaround, covered later in chapter 10, is an *approximate* solution rather than an exact optimal one. Past roughly 100 cities, exact brute force is described as being so slow it's effectively uncomputable in any practical sense.

### 12. Recap
The book closes the chapter with five bullet takeaways: binary search gets dramatically faster than simple search as the list grows; O(log n) is faster than O(n), and the gap widens as input size grows; algorithm speed is measured in growth of operation count, not in seconds; algorithm "speed" specifically means how that operation count scales as input grows; and that scaling behavior is what Big O notation communicates.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Algorithm | A step-by-step procedure for solving a task |
| Binary search | Repeatedly halves a *sorted* list's search range; returns position or null/None |
| Binary search precondition | The list **must already be sorted** — this is non-negotiable |
| Simple (linear) search | Checks elements one at a time from the start; no sorting required |
| Binary search running time | O(log n) — worst case ~log₂ n checks |
| Simple search running time | O(n) — worst case n checks |
| log₂ n meaning | "How many times do I halve n to reach 1?" (inverse of 2ˣ) |
| Big O notation | Measures growth of *operation count* vs. input size n — not elapsed seconds |
| Big O is worst-case | A lucky early match doesn't change an algorithm's Big O classification |
| 5 common run times (fastest→slowest) | O(log n), O(n), O(n log n), O(n²), O(n!) |
| Traveling salesperson | O(n!) — brute-force tries every permutation of n cities; unsolved exactly at scale |
| Doubling input, binary search | Costs only **one more step** (log grows extremely slowly) |
| Doubling input, simple search | Costs up to **twice as many steps** (linear growth) |

## Explain it simply (the Feynman test)
Imagine a dictionary with no index, and you need to find the word "octopus." You wouldn't start at "aardvark" and read every word — you'd flip to roughly the middle, see you're too far or not far enough, and flip again toward the half that must contain "octopus." Each flip throws away *half* of what's left. That's binary search: guess the middle, get told "too high/too low," cut your remaining search space in half, repeat. It only works because the dictionary is already in order — if the words were scrambled, "too high/too low" would mean nothing, and you'd be stuck checking one word at a time (that's simple search).

**Logarithms**, in plain terms, answer "how many times can I cut this number in half before I get down to one?" A pile of 1,024 pancakes can be cut in half only 10 times before you're down to a single pancake — that "10" is log₂(1,024). That's exactly why binary search on a list of 1,024 items takes at most 10 steps.

**Big O notation** is not a stopwatch — it's a growth-rate label, like describing a plant as "grows an inch a week" versus "doubles in size every week." Two plants can be the same height today, but one of those growth rates will utterly dwarf the other eventually. Big O tells you *which kind of grower* an algorithm is, so you can predict what happens when your data gets 10x or 1,000x bigger, long before you'd ever benchmark it at that size.

**Worst-case thinking**: imagine a fire alarm rated for "triggers within 10 seconds, worst case." If it happens to trigger in 1 second once, that doesn't change its rating — the rating is a *guarantee* about the worst it will ever do, not a description of what happened on one lucky occasion. That's exactly why finding your name on the very first guess during simple search doesn't make simple search "O(1)" — its rating is about what could happen, not what did happen this one time.

## First-principles breakdown

**Claim: binary search's O(log n) running time is not a programming trick — it's a direct, mechanical consequence of discarding a constant *fraction* of the remaining data on every step.**

1. **Plain statement**: if every step throws away exactly half of what's left, the number of steps needed to get from n items down to 1 grows only as fast as log₂ n.
2. **Decomposition into fundamentals**: for this to work at all, three things must be true simultaneously — (a) the data must be **ordered**, so that "is my target bigger or smaller than the middle element?" is a meaningful yes/no question that reliably tells you which half to discard; (b) you need **O(1) random access** to the middle element of any sub-range (true for Python lists/arrays, backed by contiguous memory with direct index arithmetic; not true, for example, for a singly linked list, where reaching the "middle" itself requires walking through n/2 nodes); and (c) each comparison itself must cost a small, bounded amount of work, independent of n. If any of these three breaks, the O(log n) guarantee breaks with it.
3. **Empirically grounded vs. merely asserted**: this is not a story or an anecdote the book tells once and expects you to trust — it is a provable mathematical consequence of "halving" as an operation: after k halvings, n items become n/2^k items; solving n/2^k = 1 for k gives k = log₂ n. The Bob/NASA scenario is a *illustration* of this mathematical fact (a concrete, relatable number), not the proof itself — the proof is the halving recurrence, independent of any particular story.
4. **Rebuild in plain language, independent of the book's framing**: any process that can reliably cut its remaining problem size by a fixed fraction (not just exactly half — any fraction strictly less than 1) will scale logarithmically, because repeated multiplication by a constant factor < 1 shrinks toward zero exponentially fast in the number of steps — which is exactly the inverse relationship a logarithm describes.
5. **Hidden assumption / boundary this reveals**: binary search's advantage fully depends on the data staying sorted *and* on random-access indexing being genuinely O(1) in the underlying data structure. The moment either assumption fails — an unsorted list (requiring an O(n log n) sort first, which can erase the benefit for a single one-off lookup), or a structure without O(1) random access (a linked list, or a structure stored on slow/sequential media) — binary search either costs more than it looks like on paper, or simply isn't expressible in O(log n) time at all. This is exactly the boundary condition the chapter's Note callouts gesture at ("binary search only works when your list is sorted") without fully deriving *why* that constraint exists mechanically.

## Visual representation

The book's own original figures for this chapter, extracted directly from the PDF:

![The number-guessing game: a guess of 63 gets "too high!", narrowing to a guess of 57 which is correct.](../Grokking%20Algorithms/Images/Ch1-Fig-number-guessing-comic.png)
*Figure (book, p. 6) — the number-guessing exchange that demonstrates halving the remaining range on every guess.*

![A table comparing simple search vs. binary search run times at 100, 10,000, and 1,000,000,000 elements.](../Grokking%20Algorithms/Images/Ch1-Fig-simple-vs-binary-search-table.png)
*Figure (book, p. 12) — simple search vs. binary search run times, showing the gap widening from "15×" to "~33 million×" as the list grows to 1 billion elements.*

```mermaid
flowchart TD
    Start(["binary_search(arr, item)<br/>low=0, high=len(arr)-1"]) --> Check{"low <= high?"}
    Check -- No --> NotFound(["return None"])
    Check -- Yes --> Mid["mid = (low + high) // 2<br/>guess = arr[mid]"]
    Mid --> Cmp{"guess vs item"}
    Cmp -- "guess == item" --> Found(["return mid"])
    Cmp -- "guess > item" --> Left["high = mid - 1"]
    Cmp -- "guess < item" --> Right["low = mid + 1"]
    Left --> Check
    Right --> Check
```

```mermaid
flowchart LR
    subgraph Growth["How operation count grows with input size n"]
    direction LR
    A["O(log n)<br/>binary search"] --- B["O(n)<br/>simple search"] --- C["O(n log n)<br/>quicksort"] --- D["O(n²)<br/>selection sort"] --- E["O(n!)<br/>traveling salesperson"]
    end
    style A fill:#cdeccd
    style B fill:#eaf2cd
    style C fill:#f5e6b8
    style D fill:#f3cda0
    style E fill:#f0a8a8
```

## Worked example — built directly in your vault
Built a small, runnable Python demo at `Examples/binary_search.py` reproducing the book's exact `binary_search()` function plus a modified `simple_search()` for direct comparison, a correctness self-check (`assert`), and a boundary-case test (searching for a value not in the list, and searching an empty list):

```python
# Examples/binary_search.py
# shortcut: demo only, not production-hardened (no type validation on arr/item).

def binary_search(arr, item):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]
        if guess == item:
            return mid
        elif guess > item:
            high = mid - 1
        else:
            low = mid + 1
    return None


def simple_search(arr, item):
    for i, guess in enumerate(arr):
        if guess == item:
            return i
    return None


if __name__ == "__main__":
    my_list = [1, 3, 5, 7, 9]
    assert binary_search(my_list, 3) == 1
    assert binary_search(my_list, -1) is None
    assert binary_search([], 5) is None          # boundary: empty list
    assert binary_search(my_list, 9) == 4        # boundary: last element
    assert simple_search(my_list, 3) == 1
    print("All binary_search / simple_search checks passed.")
```

Running `python3 Examples/binary_search.py` prints `All binary_search / simple_search checks passed.` — this verifies the book's own worked trace (`binary_search([1,3,5,7,9], 3) == 1`, `binary_search([1,3,5,7,9], -1) is None`) plus two boundary cases the book's own two code snippets don't explicitly test (an empty list, and the last element of the list).

## Real-world implementation guide
The pattern underneath this chapter — "look up a value against a sorted or indexable reference collection quickly" — shows up constantly in day-to-day programming, even though real code rarely calls a hand-written `binary_search()` directly. Concrete steps to apply the *thinking*, not just the code:
1. Before optimizing a lookup, ask: is this lookup happening **once** or **many times** against the same reference data? Binary search (or any sorted-structure trick) only pays for itself with repeated lookups, because sorting itself costs O(n log n) up front.
2. If it's membership-only ("is X present?"), reach for a hash-based structure (Python `set`/`dict`) for O(1) average-case lookups — faster and simpler than hand-rolled binary search for pure membership checks. Binary search's real edge is when you need **order-based** queries: rank, nearest-neighbor, or range queries (e.g., "all values between X and Y") that a hash set can't answer.
3. In real Python code, prefer the standard library over hand-rolling: `bisect.bisect_left`/`bisect.bisect_right` (module `bisect`) implement exactly this book's algorithm, tested and optimized, and additionally support insertion-point queries for maintaining a sorted list.
4. Before reaching for any O(log n)/O(n) distinction in a real decision, sanity-check the actual n you're dealing with — Big O comparisons matter most once n is large enough that the *growth rate*, not a one-off constant-factor difference, dominates.
5. When estimating whether an approach will scale, use the chapter's own mental model: ask "if my data were 1,000× bigger, would this approach still finish in reasonable time?" rather than extrapolating today's measured speed by a simple ratio (Bob's NASA mistake).

Checklist for this week:
- [ ] Find one place in your own code doing a repeated "is X in this collection?" check against data that doesn't change often, and verify whether it's already backed by a `set`/`dict`/index rather than a list scan.
- [ ] Run `Examples/binary_search.py` in this vault and step through it with a debugger (or print `low`, `mid`, `high` each iteration) to match the book's own number-guessing trace.
- [ ] Pick one algorithm you use regularly (a sort, a search, a cache lookup) and name its Big O class from memory — if you can't, look it up once and write it down.

*See also: [[Chapter 1.1 - Basic Programming Model]] in the "Algorithms, 4th Edition" source — that note covers the same `binary_search`/`rank()` algorithm and the `mid = lo + (hi - lo) / 2` overflow-safety nuance (relevant in languages with fixed-width integers; Python's arbitrary-precision ints make this specific bug impossible here, which is itself a nice first-principles boundary case).*

## What the source doesn't tell you — community perspective (2024–2026)
- **The book is explicitly introductory and says so itself, but reviewers consistently flag it as a complement to, not a replacement for, a comprehensive algorithms text.** A widely-read dev.to review notes the first edition was "kinda light on data structures... would have been better if Aditya provided some more content on an essential data structure like a binary tree, binary search tree, trie" — worth noting that the **2nd edition** (this PDF) directly addresses that gap by adding brand-new chapters 7–8 on trees, binary search trees, AVL trees, and B-trees. ([dev.to/javinpaul](https://dev.to/javinpaul/grokking-algorithms-best-data-structure-and-algorithms-book-for-beginners-with-python-54cp))
- **A book-summary site's review flags "uneven difficulty levels [and] occasional errors"** as a recurring criticism across its chapters, alongside otherwise strong praise for accessibility — worth keeping a skeptical eye on exercise answers and worked numbers rather than assuming every stated figure is airtight. ([sobrief.com](https://sobrief.com/books/grokking-algorithms-an-illustrated-guide-for-programmers-and-other-curious-people))
- **On Hacker News**, discussion of a (likely unofficial) PDF of this book notes the original edition's code was in Python 2 — a dated/breaking concern that doesn't apply to this 2nd-edition PDF, which this chapter's own code (using `//` for integer division, consistent with Python 3) confirms has been updated. ([news.ycombinator.com/item?id=41967900](https://news.ycombinator.com/item?id=41967900))
- **The chapter's "15× vs. 33 million×" framing is correct but easy to over-generalize**: it's specifically illustrating that *ratios* measured at one input size don't transfer to another when the two algorithms have different *asymptotic* classes (O(n) vs. O(log n)). It does **not** mean every pair of algorithms behaves this way — two O(n) algorithms with different constant factors *would* roughly preserve their ratio as n grows, which the book doesn't explicitly clarify in this chapter (this nuance is closer to what chapter 4's "Big O notation revisited" partially addresses with average-case vs. worst-case).
- **On real-world binary search implementations**, the classic community-documented pitfall is **integer overflow in `mid = (low + high) // 2`** for languages with fixed-width integers (famously shipped as a bug in Java's own standard library for years, per Joshua Bloch's widely-cited 2006 write-up). Python's arbitrary-precision integers make this specific failure mode impossible — a good first-principles illustration of how a book's example can be subtly language-dependent without saying so. ([research.google blog, Bloch 2006](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/))

## Deeper commentary — how this applies to your setup specifically
This chapter is foundational rather than advanced, so its most durable value is vocabulary and mental models rather than code you'll copy-paste: being able to say "that's O(n log n), not O(n²)" precisely, and knowing *why* ratios measured at small scale (Bob's mistake) can be dangerously misleading when extrapolated, are habits that pay off any time you're choosing between two approaches to a repeated-lookup or sorting problem in your own projects, independent of language. The binary-search-vs-hash-set tradeoff (order-based queries vs. pure membership) is the single most immediately actionable idea here if you're writing real Python code day to day.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Recognize binary search's precondition (sorted data) as a hard requirement, not a nice-to-have — check it before reaching for the algorithm.
- [ ] Classify any algorithm you use regularly into one of the five common Big O buckets (log n, n, n log n, n², n!) as a quick mental sanity check.
- [ ] Remember that Big O is a **worst-case** guarantee — a fast result on one run never changes an algorithm's classification.
- [ ] Never extrapolate a speed ratio measured at one input size to a much larger input size (Bob's NASA mistake) — reason from the asymptotic class instead.
- [ ] Prefer `bisect` (Python standard library) or a `set`/`dict` over a hand-rolled binary search in real production code, reserving the hand-written version for order-based queries a hash structure can't answer.

## Questions / things to decide for your own vault
- Do you want a running "Big O cheat sheet" note across this whole book (the five common run times, with one canonical example algorithm each) built now, or deferred until more chapters (quicksort, selection sort) actually implement each class concretely? (This skill's Step 5b Cheat Sheet will accumulate this automatically as later chapters are built — flagging here in case you want it started earlier.)
- The book explicitly defers average-case vs. worst-case analysis to chapter 4 — do you want a forward note/stub here reminding you to revisit this chapter's "worst-case only" framing once that's covered, or is linking forward once chapter 4 exists sufficient?

## Practice
- Exercises: [[Chapter 1 - Exercises]] · Answers: [[Chapter 1 - Exercises - Answers]]
- Quiz: [[Chapter 1 - Quiz]] · Answers: [[Chapter 1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1 - First-Principles Assignments]] · Answers: [[Chapter 1 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/grokking-algorithms/ch1` — see [[Grokking Algorithms - Flashcards]]

## Video
- [Animations from Grokking Algorithms (Manning Publications, feat. author Aditya Bhargava)](https://www.youtube.com/watch?v=oo_sb4luiPo) — a short official preview reel of the book's own illustrated animations, including the binary search / search-algorithm visuals this chapter is built around.

## Sources (external, beyond the original material)
- [Grokking Algorithms — best data structure and algorithms book for beginners (dev.to, javinpaul)](https://dev.to/javinpaul/grokking-algorithms-best-data-structure-and-algorithms-book-for-beginners-with-python-54cp) — community review noting the book (pre-2nd-edition) was light on trees/tries, a gap the 2nd edition's new chapters 7–8 address.
- [Grokking Algorithms book summary (sobrief.com)](https://sobrief.com/books/grokking-algorithms-an-illustrated-guide-for-programmers-and-other-curious-people) — notes "uneven difficulty levels" and "occasional errors" as recurring critique alongside praise for accessibility.
- [Grokking Algorithms PDF discussion (Hacker News)](https://news.ycombinator.com/item?id=41967900) — community note that the original edition's code was Python 2 (resolved in this 2nd-edition PDF, confirmed by this chapter's Python 3 syntax).
- [Extra, Extra – Read All About It: Nearly All Binary Searches and Mergesorts are Broken (Joshua Bloch, Google Research blog, 2006)](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/) — the classic fixed-width-integer overflow bug in naive binary search midpoint calculation; doesn't apply to Python's arbitrary-precision ints, but a useful boundary case to know.

## Footnotes
The book's own appendix back matter (Appendix C, "Answers to exercises," PDF p. 302) holds this chapter's exercise answers rather than numbered endnotes — there is no separate "Notes" chapter of citations in this book the way some more academic texts have. No numbered footnote markers appear in this chapter's own text.

## Claude's pick — what I'd flag as most important
- The **Bob/NASA story is the single best teaching device in the chapter** — it concretely demonstrates why "X times faster, measured once" is a dangerous way to reason about algorithms, which is a far more broadly useful habit than memorizing that binary search is O(log n).
- **Big O as a worst-case guarantee, not a stopwatch reading**, is the idea most likely to be subtly misunderstood later (e.g., confusing average-case hash table performance with its O(1) label) if it isn't internalized precisely here.
- The **traveling salesperson problem** is worth remembering specifically as the chapter's anchor example for "some problems genuinely don't have a known fast exact solution" — a concept that resurfaces directly in chapter 10 (greedy/approximation algorithms) and Appendix B (NP-hard problems).

## Related
- Previous: — (first chapter of the book)
- Next: [[Chapter 2 - Selection Sort]]
- MOC: [[Grokking Algorithms - MOC]]
- Cheat Sheet: [[Grokking Algorithms - Cheat Sheet]]
- Cross-reference: [[Chapter 1.1 - Basic Programming Model]] (Algorithms, 4th Edition) — covers the same binary search / `rank()` algorithm in Java, including the fixed-width-integer `mid` overflow nuance that doesn't apply to this book's Python version.
