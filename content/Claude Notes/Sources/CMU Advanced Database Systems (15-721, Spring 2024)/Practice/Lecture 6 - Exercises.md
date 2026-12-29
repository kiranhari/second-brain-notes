---
title: "Lecture 6 — Exercises"
tags: [book-notes, course-notes, exercises]
---

# Lecture 6 — Exercises
No answers here — see [[Lecture 6 - Exercises - Answers]]. Back to the unit note: [[Lecture 6 - Vectorized Query Execution Using SIMD]].

1. You're given a C function `void add(int *x, int *y, int *z, int n)` that adds `x[i] + y[i]` into `z[i]` for all `i`. Explain exactly why a compiler cannot safely auto-vectorize this function as written, and give two different ways (one a keyword, one a pragma) a programmer could unblock auto-vectorization — and explain what guarantee each one asks the programmer to make.

2. A colleague says: "Our new server has AVX-512, so I switched our hot filtering loop from AVX2 intrinsics to AVX-512 intrinsics and now the whole pipeline is slower." Walk through the most likely explanation for this, and describe one concrete way you'd investigate whether your explanation is correct.

3. Trace through the lecture's branchless vectorized scan (`SELECT key FROM t WHERE key >= low AND key <= high`) for the 8-element batch `keys = [2, 9, 5, 1, 8, 4, 6, 3]` with `low = 3` and `high = 6`. Write out the two comparison bitmasks, the ANDed final mask, and the resulting selection vector (list of surviving offsets) that a compress operation would produce.

4. Explain why a database engineer might choose the "horizontal" approach to vectorizing a hash table at all, given that the lecture states vertical vectorization is "clearly better" most of the time. What would have to be true about a workload for horizontal to actually win, or is there none?

5. Design, in your own words, a scenario (a specific query or workload shape) where Relaxed Operator Fusion's staging/buffering approach would provide close to zero benefit over plain, fully-fused operator execution with no staging. Justify why lane underutilization wouldn't be a problem in your scenario.

6. The lecture's full-query benchmark showed only a modest speedup from vectorizing hashing/gather/join-probing once embedded in a complete TPC-H query, versus up to 2.3x in isolation. If you were handed a profiler trace of a real OLAP query and asked to decide whether investing engineering time in more aggressive SIMD vectorization was worthwhile, what specific number(s) from the trace would you want to see first, and why?
