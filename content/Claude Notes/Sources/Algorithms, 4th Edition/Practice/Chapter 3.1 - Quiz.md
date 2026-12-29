---
title: "Chapter 3.1 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 3.1 — Quiz
Unit note: [[Chapter 3.1 - Symbol Tables]] · Answers: [[Chapter 3.1 - Quiz - Answers]]

## Medium
**M1.** What does `rank(key)` return in `BinarySearchST`?
A. The index where `key` is stored, or -1 if absent
B. The number of keys strictly less than `key`
C. The total number of keys in the table
D. The number of keys greater than or equal to `key`

**M2.** What is the convention for implementing `delete(key)` by default across symbol-table implementations?
A. Physically remove the node or array slot immediately
B. `put(key, null)`
C. Throw an exception
D. Set the key to a sentinel value

**M3.** In the associative-array convention this book adopts, what happens if you `put()` the same key twice with different values?
A. Both values are stored, retrievable in insertion order
B. The second `put()` replaces the value from the first
C. A `DuplicateKeyException` is thrown
D. The table silently ignores the second `put()`

## Hard
**H1.** Why can't a singly linked list support true binary search, even if its elements happen to be sorted?
A. Linked lists cannot store `Comparable` keys
B. Reaching the "middle" of a linked list requires walking `O(N)` links, defeating binary search's `O(log N)` guarantee
C. Linked lists do not support the `equals()` method
D. Binary search requires the array to be circular

**H2.** For `BinarySearchST`, which operations are guaranteed `O(log N)` per Proposition B?
A. Only `get()`
B. `get()`, `contains()`, `floor()`, `ceiling()`, and the two-argument `size()`
C. `put()` and `delete()` as well as `get()`
D. All operations in the API, without exception

**H3.** Why does the book disallow null keys rather than just handling them as a special case?
A. Null keys would require a different hash function
B. A null key would cause a `NullPointerException` the moment `equals()`/`compareTo()` is invoked on it, so disallowing it up front simplifies every implementation
C. Java forbids null as a generic type parameter
D. Null keys would break the associative-array abstraction's size() count

## Very Hard
**V1.** A client intermixes `10⁶` `put()`s with `10⁶` `get()`s uniformly at random throughout the sequence (not batched). Which statement about `BinarySearchST` is most accurate?
A. It performs well, since `get()` is guaranteed `O(log N)`
B. It performs very poorly overall, because each of the `10⁶` `put()`s costs up to `O(N)` array accesses for shifting, dominating total cost regardless of how fast `get()` is
C. It performs well because `put()` only costs `O(log N)` thanks to `rank()`
D. Performance is identical to `SequentialSearchST` in this scenario

**V2.** Combining the null-value convention with lazy deletion: after `st.put(key, null)` lazily deletes `key`, what does `st.contains(key)` return, and why?
A. `true`, because the key still technically exists in some internal structure
B. `false`, because `get(key)` now returns `null`, and `contains()` is defined as `get(key) != null`
C. It throws a `NullPointerException`
D. It depends on whether eager or lazy deletion was used, with no defined behavior otherwise
