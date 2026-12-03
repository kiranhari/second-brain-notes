---
title: "Chapter 4 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 4 — Quiz

No answers here — see [[Chapter 4 - Quiz - Answers]].

## Medium

1. What is a magic number used for in a page or file header?
   - A) Encrypting the page contents
   - B) A sanity/alignment check — an unlikely-to-match constant confirming a read landed at the right offset
   - C) Counting the number of live cells on a page
   - D) Storing the page's compression ratio

2. Why do many implementations store the rightmost child pointer separately rather than pairing it with a key?
   - A) A B-Tree node always has one more pointer than separator keys, so the last pointer has no natural key partner
   - B) The rightmost pointer is never actually used
   - C) It saves space by avoiding the need for a header
   - D) Rightmost pointers are not permitted by the B-Tree algorithm

3. What triggers the creation of an overflow page?
   - A) A node has fewer keys than its minimum occupancy threshold
   - B) A node's payload exceeds max_payload_size and no existing overflow page has room
   - C) The page's checksum fails validation
   - D) The tree height exceeds a configured maximum

4. What does a negative return value from the binary search algorithm encode?
   - A) An error in the search algorithm
   - B) The insertion point — where the key would need to go to preserve order
   - C) The number of comparisons performed
   - D) That the page is corrupted

5. What is the main purpose of breadcrumbs collected during a root-to-leaf traversal?
   - A) To cache the search result for future queries
   - B) To allow backtracking up the tree to propagate a split or merge, without re-traversing from the root
   - C) To compute the page's checksum
   - D) To determine which compression algorithm to use

## Hard

6. Why might an implementation like WiredTiger prefer parent pointers over sibling pointers for leaf-level traversal?
   - A) Parent pointers take up less disk space
   - B) Sibling-pointer-based traversal can introduce a deadlock risk under concurrency that parent-pointer-based traversal avoids
   - C) Sibling pointers are deprecated in modern B-Tree implementations
   - D) Parent pointers eliminate the need for breadcrumbs entirely

7. What specifically does a Blink-Tree's high key add compared to the "implicit +∞" convention?
   - A) A cryptographic signature for the node
   - B) An explicit upper-bound key paired with the node's last pointer, removing the special-cased "last pointer has no key" edge case
   - C) A compressed version of all keys in the node
   - D) A secondary index over the node's contents

8. Why does B*-Tree rebalancing (splitting two full siblings into three ~2/3-full nodes) improve performance compared to a standard split into two half-empty nodes?
   - A) It reduces the number of disk seeks per write
   - B) Higher resulting occupancy means fewer tree levels and fewer pages touched per search, at the cost of more complex balancing logic
   - C) It eliminates the need for separator keys
   - D) It allows nodes to be variable-sized

9. What does PostgreSQL's "fastpath" optimization specifically skip when inserting a new, larger-than-existing-max key into a rightmost page with room?
   - A) The write-ahead log entry
   - B) The checksum computation
   - C) The full read path / tree traversal, inserting directly into the cached rightmost leaf
   - D) The page header update

10. Why can bulk-loaded B-Tree pages be filled to 100% occupancy, unlike incrementally built ones?
    - A) Bulk-loaded trees use a different page format
    - B) There is no need to reserve space for future unknown inserts, since the presorted input and final structure are already fully known
    - C) 100% occupancy is only possible with compression enabled
    - D) Bulk loading does not use pages at all

## Very Hard

11. A page has 7 live cells and 3 dead (unreferenced) cells scattered among them after several deletes. An insert arrives for a record that would fit in the page's total free bytes but not in any single contiguous free segment. What must happen for the insert to succeed, assuming no overflow page is created?
    - A) The insert silently fails permanently
    - B) The page must be defragmented (dead cells discarded, live cells rewritten contiguously) to consolidate the scattered free bytes
    - C) The tree height must be increased
    - D) The page's checksum must be recomputed first

12. A storage engine uses page-wise compression. A page compresses down to 1.5 KB but the underlying disk block size is 4 KB. What is the direct consequence described in the chapter for reading this page?
    - A) The read fails because the page is too small
    - B) Reading the page may page in additional, unrelated bytes belonging to neighboring data within the same disk block
    - C) The page must be decompressed twice
    - D) The checksum becomes invalid

13. Why does the chapter say parent pointers "need not even be persisted on disk," while treating sibling pointers as requiring persistence?
    - A) Parent pointers are smaller in size
    - B) A child page is only ever reached by first paging in its parent, so the parent is already available in memory at the moment it would be needed, unlike a same-level sibling reached specifically to avoid revisiting any ancestor
    - C) Sibling pointers are optional in all B-Tree implementations
    - D) Parent pointers are recomputed from the page checksum

14. Some engines keep removed or updated cells in place (rather than cleaning them up immediately) specifically to support multiversion concurrency control. What is the precise condition under which such a "ghost record" can finally be garbage collected?
    - A) As soon as the delete or update operation commits
    - B) Once every transaction that could have observed the old version has completed
    - C) After a fixed time interval regardless of transaction state
    - D) As soon as the page's free space drops below a threshold

15. A system relies entirely on monotonically increasing keys and a right-only-append fastpath for insert performance. A migration introduces a secondary key space using random UUIDv4 values as primary keys for a new table. What is the most likely direct performance consequence, based on this chapter's reasoning?
    - A) None — the fastpath optimization applies equally regardless of key distribution
    - B) Inserts for the new table will mostly miss the rightmost-page fastpath, causing more ordinary splits and more fragmented internal nodes, unlike the monotonic-key table
    - C) The new table cannot use a B-Tree index at all
    - D) The checksum algorithm must be changed to support random keys
