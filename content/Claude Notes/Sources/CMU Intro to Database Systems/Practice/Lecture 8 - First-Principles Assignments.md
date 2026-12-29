# Lecture 8 — First-Principles Assignments

Related note: [[Lecture 8 - B+Trees]] (see "First-principles breakdown") · Answers: [[Lecture 8 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — Values only in leaves
**Claim**: "Storing values only in leaf nodes (not in inner nodes, as a classic B-tree does) is what makes a B+Tree good at range scans and cheap at deletes."

### Assignment 2 — Sibling pointers and sequential access
**Claim**: "A range scan over a B+Tree is efficient specifically because it avoids ever needing to walk back up to a parent node."

### Assignment 3 — The half-full invariant
**Claim**: "Requiring every non-root node to stay at least half full is what keeps a B+Tree's height — and therefore its worst-case lookup cost — bounded at O(log n)."

### Assignment 4 — Duplicate keys via record-ID suffixes
**Claim**: "Appending a hidden record ID to every key is a strictly better way to handle duplicate keys than chaining overflow pages under one key value."

### Assignment 5 — Node size and storage speed
**Claim**: "The optimal B+Tree node size should shrink as the underlying storage gets faster."
