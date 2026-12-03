---
title: "Chapter 11 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 11
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 11 - Exercises - Answers

Detailed answers to [[Chapter 11 - Exercises]]. Try each question yourself first.

## 1. Why batch bugs are cheaper to fix

The chapter calls this property human fault tolerance. Because a batch job never mutates its input and produces output freshly computed from scratch on every run, a bug in the job's code only ever affects the output of that one run, the original input data remains untouched and available. If the output turns out wrong, there is no need to repair corrupted data by hand, you simply fix the code and rerun the whole job, or roll back to an older, known-good output directory entirely. A transactional online system has no equivalent escape hatch, if buggy code already wrote bad values into the database, rolling the code back does nothing to the data it already corrupted, since those writes are mutations to a single, shared, stateful copy rather than a disposable, regenerable output.

## 2. Working set and the 500 GB log file

The in-memory hash table approach's actual memory cost depends only on the number of distinct URLs (the working set), not on the 500 GB of total log data, so in principle it could still work on 16 GB of RAM if the number of distinct URLs is small. The real risk is that with enough distinct URLs (user-generated content, deeply parameterized query strings, and so on), the working set itself could exceed 16 GB, at which point the hash table approach fails outright, since it assumes random access to every counter it is tracking. The Unix pipeline never needs the full set of distinct values to fit in memory at all, GNU `sort` automatically spills partially-sorted chunks to disk and merges them later, so it scales gracefully regardless of how many distinct URLs exist, the trade-off is purely in disk I/O and time, not a hard memory ceiling.

## 3. Why object stores can't atomically rename a directory

An object store has no real concept of a directory at all, what looks like a directory structure is only a naming convention, the forward slashes are simply characters inside a single, flat object key. Renaming a directory would therefore require renaming every single object whose key happens to start with that prefix, one at a time, and since object stores only support rename as copy-then-delete for an individual object (never a true atomic move), there is no way to make all of those individual renames happen together as one atomic operation. The apparent directory structure is a presentation convenience layered on top of a fundamentally flat key-value space, not a real hierarchical structure the store can manipulate as a single unit.

## 4. Why writing directly to a production database from a batch job is risky

First, making one network round trip per record is dramatically slower than the throughput a batch job is designed to produce, even with client-side batching, this remains a severe bottleneck compared to the job's own internal processing speed. Second, a batch job typically runs many tasks in parallel, if all of them hammer the same production database at once at batch-job speed, the database can be overwhelmed, degrading its performance for every other system that depends on it for normal serving traffic. Third, and most subtly, a batch job's defining guarantee is that its output is all-or-nothing, either the whole job succeeds and its output is exactly right, or it fails and produces nothing visible. Writing directly to an external database breaks this guarantee entirely, since those writes become visible to other systems immediately as they happen, and if a task fails partway through and is retried, its earlier partial writes cannot be cleanly undone, risking visible, duplicated, or inconsistent data in the production database itself.

## 5. Why the shuffle enforces an execution order, and what secondary sort means

The shuffle step is already responsible for sorting every mapper's output by key before it reaches the right reducer, since it needs to group every key-value pair sharing a key together, regardless of which mapper produced it. Because this sorting step already exists for grouping purposes, the job can simply extend the same sort to also control the order of records *within* one key's group, specifically, by sorting so that the user-profile record for a given user ID always sorts ahead of that same user's activity events. This extension is called a secondary sort precisely because it adds a second sorting criterion on top of the primary key-based sort, letting the reducer rely on seeing the profile record first and caching it locally, then simply streaming through the rest of that user's records without ever needing to look ahead or buffer the whole group in memory.

## 6. Why dataflow engines outperform chained MapReduce jobs

Three of the optimizations the chapter names: first, dataflow engines only perform an expensive sort where the computation genuinely requires one, rather than MapReduce's default of always sorting between every map and reduce stage regardless of whether the next stage actually needs sorted input. Second, when several operators in a row don't change how the data is sharded (such as consecutive map or filter steps), a dataflow engine can fuse them into a single task, avoiding the overhead of copying data between stages that MapReduce would otherwise treat as entirely separate jobs. Third, because a dataflow engine sees the whole workflow's data dependencies up front rather than one job at a time, its scheduler can make locality optimizations, placing a task that consumes some data on the very same machine that produced it, exchanging that data through a local shared-memory buffer instead of sending it across the network at all.
