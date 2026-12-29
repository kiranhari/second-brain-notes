---
title: "Chapter 5 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 5 — Exercises

Applied practice questions for [[Chapter 5 - Hash Tables]]. No answers here — see [[Chapter 5 - Exercises - Answers]].

1. The book's own exercise 5.1–5.4: for each of these candidate hash functions, state whether it is **consistent** (same input always produces the same output), and explain your reasoning.
   a. `f(x) = 1`
   b. `f(x) = random.random()`
   c. `f(x) = next_empty_slot()`
   d. `f(x) = len(x)`

2. The book's own exercise 5.5–5.7: for each scenario below, assume a hash table with **10 slots**, and decide whether using the string's **length** as the hash function would give a good distribution. Justify your answer using the actual keys listed.
   a. A phone book with keys: Esther, Ben, Bob, Dan.
   b. A mapping from battery size to power, with keys: A, AA, AAA, AAAA.
   c. A mapping from book title to author, with keys: Maus, Fun Home, Watchmen.

3. Using the book's prime-number hash function (a=2, b=3, c=5, d=7, e=11, f=13, g=17, ...), compute the hash of the string `"cab"` for a hash table of size 10. Show your work the same way the book shows `"bag"` → 2.

4. Trace the book's own `check_voter(name)` function by hand for the sequence of calls `check_voter("ana")`, `check_voter("ben")`, `check_voter("ana")`, `check_voter("cat")`, `check_voter("ben")` — state what each call prints and what `voted` looks like after all five calls.

5. A hash table has 7 occupied slots out of 20 total slots. What is its load factor? Is this table due for a resize under the book's own rule of thumb? Justify your answer.

6. You have a hash table with 8 slots, currently storing 5 items (load factor 0.625). You insert 2 more items (none colliding with existing keys), bringing the count to 7. Using the book's own 0.7 resize threshold and "double the size" rule of thumb, what should happen, and what is the new load factor immediately after resizing (assuming no items are lost or gained during the resize)?

7. Design (in words, not code) a deliberately **bad** hash function for a hash table that will store English words, where the badness specifically causes long collision chains. Then explain, using the chapter's own "all slots are wasted" reasoning, exactly which slot(s) would end up overloaded and why.

8. Using the book's own three use cases (lookups, duplicate detection, caching), classify each of the following real-world systems into exactly one use case, and justify your choice:
   a. A web browser's "autocomplete" of previously visited URLs.
   b. An airline's system that prevents the same frequent-flyer number from being enrolled twice.
   c. A build tool that skips recompiling a file if its source hasn't changed since the last build.

9. The book says a hash table's worst-case performance for search, insert, and delete is all O(n). Explain, in your own words, the *mechanical* reason all three operations — not just search — degrade together when collisions pile up into one long chain.
