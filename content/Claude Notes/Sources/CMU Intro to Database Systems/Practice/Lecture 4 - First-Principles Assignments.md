# Lecture 4 - First-Principles Assignments

These assignments ask you to rebuild the lecture's claims from ground truths, not just recall them. Write out your reasoning, not just a final answer.

## Assignment 1: Rebuild "never trust the OS for memory management" from ground truths
Starting only from the two ground truths below, derive why a database should manage its own buffer pool rather than rely on OS virtual memory (mmap):
- Ground truth A: the OS has no knowledge of SQL queries, transaction boundaries, or write-ordering dependencies between specific pages.
- Ground truth B: any decision-making process performs at least as well with more relevant information as with less (holding algorithm quality constant).

Walk through: (a) what specific decisions does buffer/page management actually require making? (b) for each decision, what information does the database have that the OS lacks? (c) under what conditions (if any) would this advantage *not* translate into better real-world outcomes? Use Postgres's multi-decade reliance on the OS page cache as a test case for part (c).

## Assignment 2: Derive a replacement policy from its failure mode, not its description
Without looking at the lecture's description of LRU-K, do this:
1. Write down precisely why plain LRU fails under a sequential scan (be specific about *what information is lost* and *when*).
2. Write down precisely why plain LFU fails under a one-time access burst (be specific about *what information is retained incorrectly* and *for how long*).
3. From those two failure descriptions alone, derive — before checking the lecture — what minimal additional piece of information a policy would need to track to avoid both failures simultaneously.
4. Compare your derived design to LRU-K's actual design (K most recent access timestamps). Where do they match? Where do they diverge, and is your version better, worse, or just different?

## Assignment 3: Boundary conditions of the pin-counter guarantee
The lecture states the buffer pool manager's guarantee: a handed-out pointer stays valid until the caller releases it.
1. State the ground truth this guarantee rests on (what must be true about pinned pages for the guarantee to hold).
2. Construct a scenario where a buggy caller could violate this guarantee's assumptions (e.g., never releasing a pin, or releasing it twice).
3. For each scenario, derive what concrete failure the database would experience as a result (not just "it would be bad" — be specific: a stuck eviction? silent data corruption? an infinite wait?).
4. Propose one concrete safeguard (not necessarily mentioned in the lecture) that would detect or prevent each failure.

## Assignment 4: Rebuild the fsync-gate bug from first principles, then generalize it
1. From the single ground truth "a kernel error flag can only be meaningfully consumed once by whichever caller reads it first," derive why retrying a failed `fsync()` is unsafe — without looking at the lecture's explanation.
2. Generalize this to a different domain outside databases (e.g., a distributed message queue's acknowledgment semantics, or a payment gateway's "charge succeeded" callback). Identify one real system design where a similarly reused, single-consumption signal could create a parallel trap.
3. Propose a design principle, stated in your own words, that would prevent your generalized example from ever experiencing fsync-gate's class of bug.
