---
title: "Chapter 3 - One-Hot Encoding (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 3
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 3 - One-Hot Encoding

A small, runnable demo of the technique described in the "DataFrames, Matrices, and Arrays" section: turning a small-fixed-category column (like a movie's genre) into numeric matrix columns an ML algorithm can use. Built for you specifically, the book describes this in prose (and Figure 3-9) but includes no runnable code for it.

```python
genres = ["comedy", "drama", "horror", "drama", "comedy"]
categories = sorted(set(genres))

def one_hot(value, categories):
    return [1 if c == value else 0 for c in categories]

rows = [one_hot(g, categories) for g in genres]

print("categories:", categories)
for g, r in zip(genres, rows):
    print(g, "->", r)

assert rows[0] == rows[4], "two 'comedy' rows should produce identical one-hot vectors"
assert sum(rows[0]) == 1, "exactly one column should be 1 per row"
```

Verified output (ran this exact script):

```
categories: ['comedy', 'drama', 'horror']
comedy -> [1, 0, 0]
drama -> [0, 1, 0]
horror -> [0, 0, 1]
drama -> [0, 1, 0]
comedy -> [1, 0, 0]
```

This is the mechanism the chapter describes for turning "columns that can take only one of a small, fixed set of values" into numbers: one column per possible genre, a 1 in the column matching that row's genre, 0 everywhere else. Each row sums to exactly 1 (a movie with exactly one genre), and two movies with the same genre get identical vectors, which is exactly what a relational "genre" string column could never directly hand to a linear-algebra-based ML algorithm.

Try it yourself: add a movie that's both "comedy" and "drama" (the chapter notes this generalizes to multi-category rows) by changing `one_hot` to accept a list of values and setting a 1 in every matching column instead of exactly one.
