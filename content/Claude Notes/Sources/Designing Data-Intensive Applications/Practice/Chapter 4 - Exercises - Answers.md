---
title: "Chapter 4 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 4
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 4 - Exercises - Answers

Detailed answers to [[Chapter 4 - Exercises]]. Try each question yourself first.

## 1. High-volume logging service: LSM-tree or B-tree?

An LSM-tree fits this workload much better. The chapter's reasoning is direct: LSM storage engines write in large, sequential chunks (flushing a full memtable, or merging segments during compaction), while B-trees scatter writes randomly across disk as individual pages get overwritten in place wherever their key happens to live. Since sequential writes sustain meaningfully higher throughput than random writes on real hardware, an LSM-tree can generally handle a higher sustained write rate on the same disks. The logging service's read pattern (rare, not latency-critical) also plays to an LSM-tree's actual weakness (potentially checking several segments per read) far less than it would hurt a read-heavy workload, so there is little downside being traded away here.

## 2. On-disk hash map vs. SSTable for range queries

A hash map has no inherent ordering between keys, it maps each key independently to a location via a hash function, so there is no way to know which keys fall "between" two others without checking every single key individually. Asking for "all keys from 10000 to 19999" means testing every key in the map one at a time. An SSTable, by contrast, stores keys in sorted order, so the chapter's own point follows directly: once you know the file is sorted, you know any given value either does or doesn't fall between two known neighboring keys, letting you seek directly to the right region and scan a small, contiguous range, rather than checking every key in the dataset.

## 3. A deleted key still lingering on disk in an LSM-tree

Deleting a key doesn't erase anything immediately, it appends a tombstone record marking that key as deleted. The tombstone only actually removes earlier values for that key from a segment once that segment goes through compaction and the tombstone's effect has propagated all the way to the oldest segment containing that key. Until every relevant segment has been compacted with the tombstone applied, the old value can still physically exist in an older, not-yet-compacted segment on disk, exactly the chapter's own caution that in most LSM storage engines, a deleted record may still exist in higher levels until the tombstone has fully propagated through all compaction levels, which can take a while.

## 4. Column-oriented storage for a 120-column table, 4-column queries

The savings are about disk I/O, not row counts: a row-oriented layout stores all 120 columns of a row physically next to each other, so loading even one row off disk means loading (and then discarding) all 120 columns' worth of bytes, including the 116 columns a given query never uses. A column-oriented layout instead stores each column's values contiguously, so a query touching only 4 columns loads only those 4 columns' bytes from disk, roughly a 30-fold reduction in bytes actually read, matching the chapter's own point that disk I/O is the thing being saved, not computation. This advantage specifically depends on queries needing *few* columns per row; if a query instead needed all 120 columns for every matching row, column orientation offers no I/O savings at all (you'd end up reading all 120 columns' worth of bytes regardless of layout), and you'd additionally pay the real cost of reconstructing each full row from 120 separately-stored columns, which is exactly why the chapter frames row-oriented storage as the right default for OLTP, where "give me this whole record" is the common pattern.

## 5. IVF vs. HNSW vector indexes, and why both are approximate

An IVF index clusters the vector space into partitions ("centroids") up front, and a query only compares against vectors in a chosen number of nearby partitions ("probes"), rather than against every stored vector. An HNSW index instead builds multiple stacked graph layers, connecting each vector to its nearby neighbors, and a query descends from a sparse top layer to progressively denser lower layers, following edges toward the closest match at each level. Both are approximate for the same underlying reason: both techniques deliberately avoid comparing the query against *every* stored vector (which would be the only way to guarantee the single truly-closest match, the "flat index" approach), trading a small, structural risk of missing the true nearest neighbor (a genuinely close vector might land in a different IVF partition, or down a different HNSW path never explored) in exchange for not having to scan the entire dataset on every query.

## 6. B-tree page split on inserting key 334

The page covering keys 333-345 is full, so it can't simply accept 334 in place. The storage engine splits it into two new, half-full pages: one covering 333-337 (which now holds the new key, 334) and one covering 337-345. The parent page, which previously had one reference pointing at the single 333-345 page, now needs to be updated to hold two references instead, one to each new child page, with the boundary value 337 inserted between them to mark where the split occurred. If the parent page itself doesn't have room for this new reference, the same splitting process cascades upward into the parent, and potentially all the way to the root; if even the root needs to split, a brand new root page is created above it, which is the only way a B-tree's overall depth ever increases.
