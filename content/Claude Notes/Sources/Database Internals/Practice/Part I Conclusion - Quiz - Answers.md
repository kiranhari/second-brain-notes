---
title: "Part I Conclusion - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Part I Conclusion — Quiz — Answers

Questions in [[Part I Conclusion - Quiz]].

1. **C — Buffered.** Figure I-1 marks plain B+-Trees as not buffered (updates go straight to the page), while mutable and ordered are both "Yes."
2. **B.** Immutable structures still eventually pay a rewriting cost — it just happens later, during compaction/merge between levels, rather than immediately on each update.
3. **B.** WiscKey buffers/orders only its key tree (not its unordered vLog value files); Bw-Trees only have key order within consolidated nodes, since unconsolidated delta chains can be scattered — a single yes/no per structure would misrepresent these mixed cases.
4. **B.** Mutable structures (WiredTiger, LA-Trees) use buffering to amortize multiple writes to the *same* page into one; immutable structures (LSM Trees, FD-Trees) get a similar short-term benefit, but the data still has to be rewritten later as it migrates between immutable levels during compaction — the cost is deferred, not removed.
