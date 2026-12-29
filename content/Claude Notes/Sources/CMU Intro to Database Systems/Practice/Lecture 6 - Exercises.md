---
title: "Lecture 6 - Exercises"
tags: [exercises, cmu-db, lecture6]
---

# Lecture 6 — Exercises

1. Define OLTP, OLAP, and HTAP workloads in your own words. For each, state whether it is typically write-heavy or read-heavy, and whether its queries are typically simple or complex.

2. Using the Wikipedia schema example, give one OLTP-style query and one OLAP-style query. For each, state exactly which columns of which table(s) it touches.

3. Explain why a row store (NSM) performs poorly on the `.gov`-hostname OLAP query described in the lecture, even though it performs well on single-row OLTP lookups.

4. Define the decomposition storage model (DSM). What specific problem does it solve relative to NSM, and what specific new problem does it introduce?

5. Why does the lecture explicitly recommend against embedding tuple IDs directly inside column values to reconstruct rows? What approach does it recommend instead, and why does that approach require all column values to be fixed-length?

6. What is PAX, and why does the lecture claim that "almost 99%" of systems that call themselves column stores are actually using PAX rather than pure DSM?

7. List the four required properties of any DBMS-grade compression scheme discussed in the lecture, and explain why variable-length compressed output is a problem for columnar storage specifically.

8. Explain run-length encoding (RLE) and describe a scenario (in terms of the data's sort order) where RLE makes the compressed data *larger* than the uncompressed original.

9. Explain bit-packing and the "patching" (mostly encoding) technique used to handle outliers. Why can't you simply widen every value to fit the outlier instead?

10. Explain dictionary encoding, including why keeping the dictionary sorted/order-preserving is specifically useful for range and prefix query predicates (e.g., `LIKE` or `BETWEEN`).
