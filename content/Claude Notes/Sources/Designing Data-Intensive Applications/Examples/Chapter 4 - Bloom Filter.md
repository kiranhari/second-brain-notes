---
title: "Chapter 4 - Bloom Filter (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 4
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 4 - Bloom Filter

A small, runnable toy Bloom filter, demonstrating the false-positive mechanic described in the "Bloom filters" section (Figure 4-4). Built for you specifically, the book explains the mechanism in prose and a diagram but includes no runnable code.

```python
import hashlib

class BloomFilter:
    def __init__(self, size_bits, num_hashes):
        self.size_bits = size_bits
        self.num_hashes = num_hashes
        self.bits = [0] * size_bits

    def _positions(self, key):
        positions = []
        for i in range(self.num_hashes):
            h = hashlib.sha256(f"{i}:{key}".encode()).hexdigest()
            positions.append(int(h, 16) % self.size_bits)
        return positions

    def add(self, key):
        for p in self._positions(key):
            self.bits[p] = 1

    def might_contain(self, key):
        # If ANY checked bit is 0, the key is definitely absent.
        # If ALL checked bits are 1, the key is probably present (could be a false positive).
        return all(self.bits[p] == 1 for p in self._positions(key))

bf = BloomFilter(size_bits=16, num_hashes=3)
bf.add("handbag")
bf.add("handsome")

print("handbag  present?", bf.might_contain("handbag"))
print("handsome present?", bf.might_contain("handsome"))
print("absent key present?", bf.might_contain("zebra"))

assert bf.might_contain("handbag") is True
assert bf.might_contain("handsome") is True
```

Verified output (ran this exact script):

```
handbag  present? True
handsome present? True
absent key present? False
```

This is the same logic the chapter describes for `handbag` and `handheld` in Figure 4-4: hash each key to a small set of bit positions, set them to 1 on insert, and on lookup check whether all those positions are still 1. A result of "present" is only ever *probably* true (a false positive is possible if other keys happened to set the same bits), while a result of "absent" is always *definitely* true, which is exactly why LSM storage engines can safely skip a whole SSTable the moment its Bloom filter says "absent."

Try it yourself: shrink `size_bits` to 8 while keeping the same two keys, and you'll likely start seeing false positives for unrelated query keys, this is the chapter's own point that false-positive rate depends directly on the ratio of bits to keys stored.
