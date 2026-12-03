---
title: "Chapter 11 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 11
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 11 - Exercises

Work through these before checking [[Chapter 11 - Exercises - Answers]]. Chapter note: [[Chapter 11 - Batch Processing]].

1. Explain why a batch job's immutable input and lack of side effects make bugs much cheaper to fix than in an online, transactional system. Use the chapter's own term for this property.

2. A junior engineer wants to count distinct URLs in a 500 GB log file on a machine with 16 GB of RAM. Explain, using the chapter's own working-set concept, why the in-memory hash table approach from the Python example would fail here, and why the Unix `sort | uniq -c` pipeline would not.

3. Explain why object stores generally do not support atomic directory renames, tracing the reason back to how object keys actually work.

4. A team wants to write a batch job's output directly into their production PostgreSQL database, one row at a time, from inside the job. Explain the three distinct reasons the chapter gives for why this is a bad idea.

5. Explain why MapReduce's shuffle step forces a join into a specific execution order (user profile record arriving before activity events), and why this is called a secondary sort.

6. Explain why a dataflow engine like Spark or Flink can execute the same workflow significantly faster than an equivalent chain of MapReduce jobs, listing at least three distinct optimizations the chapter names.
