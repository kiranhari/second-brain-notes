---
title: "Lecture 2 - Exercises"
tags: [practice, exercises, cmu-adb, lecture2]
---

# Lecture 2 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 2 - Exercises - Answers]].

1. **Explain how you would** decide, for a new column in a real warehouse table, whether to rely on Parquet's default dictionary encoding or to force plain encoding instead. Walk through the specific column statistics (cardinality, value size, access pattern) you'd check, referencing the 1MB dictionary-size cutoff and the lecture's finding that dictionary coding helps floats too.

2. **Trace through** what happens, step by step, when a query engine executes `SELECT * FROM orders WHERE order_date BETWEEN '2024-01-01' AND '2024-01-31'` against a Parquet file whose row groups are laid out in roughly chronological insertion order, with per-row-group zone maps on `order_date`. Be specific about which row groups get skipped, which get fully scanned, and what information the engine needs before it can make that decision (§7, §13 of the note).

3. **Design/trace through** what would happen to both compression ratio and query latency if you took a table with 1,000 columns and a row-group size of 10 million tuples, and a query only needs 3 of those columns. Reference the lecture's own "why is that bad" Q&A (§9) and the self-describing-format schema-deserialization problem (§9, §16) in your answer.

4. **What would happen if** you removed block compression (Snappy) entirely from a Parquet writer's pipeline, keeping dictionary encoding, RLE, and bit-packing in place, for a workload on modern NVMe-backed cloud storage? Argue both for and against this change using the lecture's own 2013-vs-now hardware argument (§12), then say which side you find more convincing and why.

5. **Design/trace through** a toy run-length-encoding scenario where ORC's 3-repeat threshold and Parquet's 8-repeat threshold produce meaningfully different compressed sizes on the same column. Use (or extend) `Examples/Lecture2-dictionary-rle-encoding.py` in this vault to actually compute both outputs for a column of your own design, then explain in your own words why the real-data study in §15 found this threshold difference matters more for query speed than for file size.

6. **Explain how you would** redesign the lecture's "Andy" dictionary example (§11) to additionally expose the dictionary to the query engine (as Google's Artus format does), so that a point query like `WHERE name = 'Andy'` could be answered, in part, by inspecting the dictionary alone before touching any encoded row data. Be concrete about what extra information the query engine would need and when it could safely skip decoding the row data entirely versus when it still couldn't.
