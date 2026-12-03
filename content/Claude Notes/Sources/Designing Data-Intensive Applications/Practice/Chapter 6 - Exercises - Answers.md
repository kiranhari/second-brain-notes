---
title: "Chapter 6 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 6
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 6 - Exercises - Answers

Detailed answers to [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - Exercises]]. Try each question yourself first.

## 1. User doesn't see their own comment after posting

This is a read-your-writes (read-after-write) consistency violation: the write went to the leader, but the refresh read landed on a follower that hadn't yet caught up to that write, making the user's own submission appear to have vanished. One concrete fix from the chapter: have the client remember the log position (or timestamp) of its own last write, and require any replica serving that user's reads to be at least that current, either routing to another replica that is caught up, or waiting until the chosen replica catches up, rather than blindly reading from whichever follower happens to be nearest or least loaded.

## 2. Why full synchronous replication to all followers doesn't scale

If every follower must acknowledge before a write is confirmed, then any single follower becoming slow or unavailable blocks every write across the entire system, the leader has to wait for a response from that one follower before reporting success to any client. The more followers you add, the more likely it is that at least one of them is slow, crashed, or network-partitioned at any given moment, so a fully synchronous configuration becomes progressively less reliable as you scale out reads, exactly the opposite of what you wanted when you added followers in the first place. This is precisely why real systems use at most a small number of synchronous followers (often just one, semisynchronous) rather than requiring every follower to synchronously confirm.

## 3. Conflicting username changes across US and EU leaders

This is a conflict because the two writes are concurrent in the chapter's precise sense: neither the US process nor the EU process was aware of the other's write at the time it was made, it doesn't matter that they happened at nearly the same wall-clock instant, what matters is that neither write occurred in a state where the other had already taken effect. "Last write wins" resolves this by comparing timestamps and keeping only the write with the higher (later) timestamp, silently discarding the other, even though both writes were independently accepted and considered successful by their respective leaders at the time. The real meaning here, as the chapter is explicit about, is that one of the two users' username changes is effectively chosen at random (since for genuinely concurrent writes "which is more recent" is essentially arbitrary) and the other is lost without any error ever being surfaced to that user.

## 4. n=5, w=3, r=2: does this guarantee the latest write is always read?

No. The chapter's quorum condition requires `w + r > n` to guarantee that every read overlaps with at least one node from every write's confirming set. Here, `w + r = 3 + 2 = 5`, which equals `n`, not greater than it, so the condition is not satisfied. Concretely, it's possible for the 3 nodes that confirmed a write and the 2 nodes a subsequent read queries to not share any node in common (5 total nodes split 3-and-2 with zero overlap is entirely possible), meaning that read could return a stale value with no node in its queried set having seen the latest write at all. To guarantee overlap with `n=5`, you'd need, for example, `w=3, r=3` (summing to 6, greater than 5), exactly the chapter's own stated example for `n=5`.

## 5. Read repair vs. hinted handoff vs. anti-entropy

**Read repair** happens opportunistically during an ordinary read: when a client queries multiple replicas in parallel and notices one returned a stale value, it writes the newer value back to that stale replica right then, this only helps for data that actually gets read again, since it's triggered by reads. **Hinted handoff** happens around a write: if the replica that should have received a write is unavailable, another replica temporarily stores that write as a "hint" on its behalf, and delivers it once the original replica recovers, this covers writes to rarely-read data that read repair would otherwise never reach. **Anti-entropy** is a separate, ongoing background process that periodically compares data across replicas directly and copies over whatever is missing, with no dependency on reads or writes happening to trigger it, and with no particular ordering guarantee, acting as a catch-all for whatever the other two mechanisms miss, at the cost of being slower and less immediately responsive.

## 6. Avoiding the Amazon shopping cart bug with CRDT-style deletion tracking

If conflicting to-do list siblings are merged by naively taking the union of every item that appears in any sibling, a deleted item that still happens to be present in another, unaware sibling will simply reappear in the merged result, exactly the Amazon cart bug the chapter describes, because a plain set union has no way to distinguish "this item was never added to this sibling" from "this item was deliberately removed from this sibling." CRDT-style merge algorithms fix this by explicitly tracking insertions and deletions as their own distinct operations (not just tracking the current item set), so when one device's deletion of "buy milk" is merged with the other device's sibling that still lists it, the merge algorithm can see that "buy milk" was explicitly deleted in one timeline and correctly keeps it removed in the merged result, rather than treating its mere presence in the other sibling as evidence it should still exist.
