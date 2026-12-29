---
tags: [algorithms, searching, exercises]
source: "Algorithms, 4th Edition — Sedgewick & Wayne"
chapter: "3.5"
---

# Chapter 3.5 — Exercises

Related: [[Chapter 3.5 - Applications]] | Answers: [[Chapter 3.5 - Exercises - Answers]]

1. Explain why `SET` and `HashSET` can both be implemented as thin wrappers around an existing symbol table, rather than as entirely new data structures.
2. `WhiteFilter` and `BlackFilter` differ by exactly one boolean negation. Write out both `if` conditions and point to the single character/operator that changes.
3. Trace `DeDup` on the input `a b a c b a`. What is printed, and in what order?
4. In `LookupIndex`, why must the code check `if (!st.contains(key)) st.put(key, new Queue<String>())` before calling `st.get(key).enqueue(val)`, instead of just always calling `st.put(key, new Queue<String>())` first?
5. `FileIndex` builds a `SET<File>` per word. If the same word appears five times in the same file, how many times does that file appear in the word's set? Why?
6. What is the time complexity of `SparseVector.dot()` in terms of the number of nonzero entries `k` in the vector, assuming the underlying hash table has O(1) expected get/put?
7. Why does `SparseVector` use a hash table (`HashST`) rather than a red-black BST (`ST`) as its underlying structure? What would be lost, and what would be gained, by switching?
8. The book says "for typical applications, your decision comes down to a choice between hash tables and binary search trees." Name two symbol-table operations that only a red-black BST supports well, that would force that choice even if hashing were otherwise faster.
9. In `LookupCSV`, what happens if the same key appears in two different rows of the `.csv` file with different values? Which value does a later query return?
10. Why is `tokenScanner` in this vault's `In.java` built from the *entire file's text* rather than streamed line-by-line, given that `readString()` must work independently of `readLine()`?
