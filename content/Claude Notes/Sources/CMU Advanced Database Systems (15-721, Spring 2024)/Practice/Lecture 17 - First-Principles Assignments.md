## Lecture 17 — First-Principles Assignments
See [[Lecture 17 - Google BigQuery and Dremel]] for the lecture's own first-principles breakdown. Answers: [[Lecture 17 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim in one sentence with no vendor jargon; (2) name one assumption the claim depends on, and argue what would happen if it were false; (3) identify the ground truths — the more basic facts that would have to hold for the claim to be true; (4) rebuild the argument in your own words, without the source's own terminology; (5) find one realistic situation where this would stop working or backfire.

1. **Claim**: "The in-memory shuffle service is what makes BigQuery's architecture distinctive and enables its adaptive optimization."

2. **Claim**: "Determinism and idempotence of every task are what make it safe to kill and restart a straggler or crashed task without any query-correctness risk."

3. **Claim**: "Because BigQuery usually has no statistics about the files it queries, it should rely on adaptive, mid-query re-optimization rather than up-front cost-based planning."

4. **Claim**: "Unconditional shuffling between every stage (BigQuery's choice) is a reasonable default even though it adds overhead to queries that never need adaptive correction."

5. **Claim**: "A company as influential as Google could not successfully standardize a single SQL dialect (Zeta SQL) across the industry, even though IBM successfully did something similar for SQL itself in the early 1980s."
