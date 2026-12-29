---
title: "Chapter 5 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 5 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 5 - Hash Tables]]. No answers here — see [[Chapter 5 - Quiz - Answers]].

## Medium

**M1.** What are the two requirements the chapter states for a hash function?
A. It must be fast and must use prime numbers
B. It must be consistent, and it should map different inputs to different outputs
C. It must return only even numbers and must be reversible
D. It must be written in a low-level language and must use less memory than an array

**M2.** What two things combine to form a hash table?
A. A hash function and a linked list
B. Two arrays, one for keys and one for values
C. A hash function and an array
D. A binary search tree and a hash function

**M3.** What is a collision?
A. When a hash function returns an invalid index
B. When two different keys are assigned the same slot
C. When a hash table runs out of memory
D. When the same key is inserted twice with the same value

**M4.** What collision-resolution method does this chapter use?
A. Open addressing with linear probing
B. Rehashing with a second, different hash function
C. Separate chaining — starting a linked list at the colliding slot
D. Simply rejecting the second key that collides

**M5.** What is the load factor of a hash table?
A. The number of collisions divided by the number of lookups
B. The number of occupied slots divided by the total number of slots
C. The average length of all collision chains
D. The number of resizes a hash table has undergone

## Hard

**H1.** According to the chapter, what is the hash table's average-case running time for search, insert, and delete?
A. O(log n) for all three
B. O(1) for all three
C. O(n) for search, O(1) for insert and delete
D. O(n log n) for all three

**H2.** Why does the chapter say a hash function that always returns the same number for every input is "no good," even though it's perfectly consistent?
A. It's too slow to compute
B. It violates the requirement that different inputs should map to different outputs, so everything collides into one slot
C. Consistent hash functions are never allowed in a hash table
D. It would cause the array to run out of valid indexes

**H3.** The chapter's own grocery-store example has a hash function that maps every item to a slot based on its first letter, and the store only sells produce starting with "A." What specifically goes wrong?
A. The hash function crashes because it only recognizes the letter A
B. Every item collides into a single slot, producing one giant linked list while every other slot sits empty
C. The hash table runs out of memory because too many letters are unused
D. The load factor becomes negative, which is undefined behavior

**H4.** Per the chapter's stated rule of thumb, at what load factor should you resize a hash table, and what do you do with the existing items during a resize?
A. Resize at load factor > 0.7; leave existing items where they are and only add new slots at the end
B. Resize at load factor > 1.0; delete the oldest items to make room
C. Resize at load factor > 0.7; create a bigger array and reinsert every existing item using the hash function again
D. Resize only when the array is 100% full; copy items directly to the same relative index in the new array

**H5.** Why does the chapter say hash tables are "the best of both worlds" compared to arrays and linked lists in the average case?
A. They use less memory than both arrays and linked lists combined
B. They're as fast as arrays at search and as fast as linked lists at insert/delete
C. They're the only structure that supports both sorted and unsorted data
D. They never need to be resized, unlike arrays

## Very Hard

**V1.** A hash table's worst-case performance is O(n) for search, insert, and delete alike. What is the most precise mechanical reason all three operations degrade together, rather than just search?
A. Insert and delete secretly call search internally as a subroutine, which is the only operation that's actually slow
B. All three operations require first locating the correct slot via the hash function, then walking that slot's collision chain — a long chain makes every one of the three operations proportionally slow
C. Only search is actually O(n); insert and delete are always O(1) regardless of collisions
D. The chapter states this is a historical implementation quirk specific to Python, not a general property of hash tables

**V2.** Why is "no hash function can completely eliminate collisions" true in a way that's independent of how cleverly the hash function is designed?
A. It isn't true — a sufficiently well-designed hash function (like CityHash) eliminates all collisions
B. It follows from the pigeonhole principle: once the number of possible keys exceeds the number of array slots, at least one slot must receive more than one key, regardless of the mapping rule used
C. It's only true for hash functions that use modulo arithmetic; other designs can avoid it entirely
D. It's true only for hash tables storing strings, not for hash tables storing numbers

**V3.** A hash table's load factor is at 0.3, but lookups are still unexpectedly slow, scanning long chains on specific keys while most of the table sits empty. Based on this chapter's own reasoning, what is the most likely root cause?
A. A load factor of 0.3 always means O(n) performance regardless of anything else
B. The hash function itself is poor — it's funneling many keys into a few slots unevenly, rather than the problem being that the table is too full overall
C. The table needs to be resized smaller, since 0.3 is too low
D. This is impossible — a low load factor guarantees fast performance no matter what

**V4.** The chapter says resizing is "expensive" but that hash tables still average O(1) per operation "even with resizing." What concept does this rely on, and why does it apply here?
A. Worst-case analysis — resizing is simply ignored in Big O calculations
B. Amortized analysis — resizing costs O(n) but happens rarely enough (doubling the array each time) that its cost, spread across all the operations since the last resize, averages out to O(1) per operation
C. Best-case analysis — resizing only happens in the best case, so it doesn't affect the average
D. Recursion — resizing is implemented recursively, which the chapter claims is always O(1)

**V5.** The book presents the prime-number-based hash function (summing each letter's assigned prime, modulo table size) as spreading values more evenly than first-letter or length-based hashing. What property of this specific design most directly explains why?
A. It uses prime numbers, and prime numbers are inherently faster to compute with than other numbers
B. It incorporates information from every character in the string, rather than collapsing the string down to a single feature (just its length, or just its first letter) that many different strings can share
C. It guarantees a perfect hash function with zero collisions for any input
D. It only works for strings shorter than 10 characters, which is why it performs well in the book's example
