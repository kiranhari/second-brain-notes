---
title: "Part I Conclusion - Quiz"
tags: [book-notes, practice, quiz]
---

# Part I Conclusion — Quiz

No answers here — see [[Part I Conclusion - Quiz - Answers]].

## Medium

1. According to Figure I-1, which property do B+-Trees NOT have?
   - A) Mutable
   - B) Ordered
   - C) Buffered
   - D) Page-organized

2. What does it mean for immutability to cause "deferred" write amplification rather than eliminating it?
   - A) Immutable structures never have write amplification
   - B) The cost of rewriting data reappears later, as compaction/merge work moving data between immutable levels
   - C) Deferred write amplification only applies to B-Trees
   - D) Immutability eliminates the need for compaction entirely

## Hard

3. Why are WiscKey and Bw-Trees both marked with footnoted caveats in Figure I-1 rather than a plain yes/no for "ordered"?
   - A) Because the table contains errors
   - B) Because different parts of each structure (keys vs. values; consolidated vs. unconsolidated nodes) sit at different points on the ordering axis
   - C) Because both structures are deprecated
   - D) Because ordering does not apply to either structure

## Very Hard

4. Why does the book argue that buffering's benefit for write amplification manifests differently in mutable versus immutable structures?
   - A) Buffering has no effect in immutable structures
   - B) In mutable structures, buffering amortizes repeated writes to the same page; in immutable structures, buffering has a similar initial effect but defers the cost to a later compaction/merge pass
   - C) Immutable structures cannot use buffering at all
   - D) Mutable structures never benefit from buffering
