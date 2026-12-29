# Lecture 9 — First-Principles Assignments

Related note: [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] · Answers: [[Lecture 9 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim in one jargon-free sentence, (2) name one assumption it depends on and argue what breaks if that assumption is false, (3) identify the ground truths the claim actually rests on, (4) rebuild the argument in your own words without the source's terminology, (5) find one realistic boundary condition where the claim stops holding.

1. **Claim**: "Bloom filters trade the ability to ever delete a key for a smaller, faster membership structure than storing the actual keys."

2. **Claim**: "Skip lists achieve roughly the same search performance as a balanced B+Tree without doing any of the deterministic rebalancing work a B+Tree requires."

3. **Claim**: "Vector search is inherently approximate, not just approximate-for-now-until-engineering-improves-it."

4. **Claim**: "HNSW's layered graph structure is fundamentally the same idea as a skip list, just applied to a different underlying data shape (points in high-dimensional space instead of sorted keys)."

5. **Claim**: "An inverted index can answer 'does this term appear' far faster than a B+Tree on the whole column, but it can never answer a query based on meaning rather than exact (or near-exact) token matching, no matter how it's tuned."
