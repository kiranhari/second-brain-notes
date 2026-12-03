---
title: "Chapter 12 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 12 — First-Principles Assignments — Answers

Model answers for [[Chapter 12 - First-Principles Assignments]].

### Assignment 1 — When Merkle trees actually save work
1. **Restate:** a hierarchical hash comparison always beats comparing raw data record by record.
2. **Assumption:** that only a small fraction of the dataset has actually changed between the two replicas being compared — i.e., divergence is the exception, not the norm.
3. **Ground truths:** every data change forces recomputing the hash of its leaf range and every ancestor hash up to the root, so the recomputation cost scales with how much data has changed, not with how much is being compared; under heavy, widespread write load, a large fraction of leaf ranges may need rehashing before any comparison even happens, partially or fully erasing the "skip unchanged ranges" benefit.
4. **Rebuild:** a Merkle tree comparison is genuinely cheaper than full comparison specifically when (a) the two datasets are mostly identical, so most subtrees can be skipped during comparison, and (b) the tree's own hash-maintenance cost (recomputing on writes) is amortized across many reads/comparisons rather than paid once per single comparison. If a dataset changes so extensively between comparisons that most of the tree needs rehashing anyway, and comparisons happen about as often as writes, the overhead of maintaining the tree can approach (or exceed) just comparing the changed data directly.
5. **Boundary:** a workload with very high write throughput relative to how often anti-entropy comparisons actually run (e.g., comparisons triggered only once a day, but the dataset is substantially rewritten multiple times per hour) would see little benefit from Merkle trees specifically because, by the time a comparison runs, most of the tree's leaf hashes have likely changed anyway — the "skip identical subtrees" advantage shrinks toward zero as the fraction of actually-identical data between comparison points shrinks.

### Assignment 2 — Gossip's redundancy as a necessary cost
1. **Restate:** gossip protocols deliberately accept repeated message delivery because reliability under failure requires it, not because the protocol is poorly optimized.
2. **Assumption:** that the network and participating nodes are not perfectly reliable — some links or nodes may be down or slow at any given moment, which redundancy is specifically there to route around.
3. **Ground truths:** because each node picks peers at random rather than through a fixed, pre-verified topology, there's no way to guarantee in advance that any single relay path will succeed — multiple independent, overlapping relay attempts are what make it likely that *some* path gets through even if others fail, which is precisely why the same message ends up traveling multiple redundant routes.
4. **Rebuild:** if you reduced redundancy by, for example, only ever relaying to one peer instead of several, a single failed or slow link along that one path would stall propagation entirely for whatever portion of the network depended on it — there would be no alternate path compensating for that failure. Reliability under randomized, uncertain network conditions specifically comes from having multiple independent chances for the message to get through, which mathematically requires some redundant delivery; cutting redundancy below the level needed for that overlap directly reduces the probability of full, reliable propagation, not just the message count.
5. **Boundary:** in a small, fully connected, highly reliable cluster (e.g., a handful of nodes on the same rack with redundant, monitored network links and virtually no expected link failures), gossip's randomized redundancy provides little additional reliability benefit over a simple, deterministic broadcast to all known peers — in that specific low-failure-probability environment, the extra messages gossip generates are closer to genuine waste than to a meaningfully useful reliability hedge, since the failure scenarios redundancy protects against are rare enough that a simpler, lower-overhead mechanism would perform nearly as reliably at lower cost.
