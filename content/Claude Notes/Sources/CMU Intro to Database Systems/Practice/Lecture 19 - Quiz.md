# Lecture 19 — Quiz

Related note: [[Lecture 19 - Timestamp Ordering Concurrency Control]] · Answers: [[Lecture 19 - Quiz - Answers]]

## Medium

**M1.** What is the core bet that timestamp ordering (T/O) protocols make, relative to two-phase locking?
A) That hardware clocks are always perfectly synchronized
B) That most transactions are short and will not actually conflict, so locking up front wastes coordination cost
C) That every transaction should be assigned a timestamp from a satellite
D) That read-only transactions should always run last

**M2.** In basic T/O, what does R-TS(X) track?
A) The timestamp of the last transaction that read the object's row count
B) The timestamp of the latest (largest) transaction that successfully read X
C) The number of times X has been read since the database started
D) The timestamp at which object X was created

**M3.** Who invented OCC, and in what context?
A) Edgar Codd, as part of the original relational model
B) IBM's System R team, as an extension of two-phase locking
C) H.T. Kung, a networking researcher, at CMU in 1981
D) Google's Spanner team, to support globally distributed transactions

**M4.** In OCC, when is a transaction's commit timestamp actually assigned?
A) At the moment the transaction begins
B) At the validation phase, once the transaction is ready to commit
C) Only after the write phase has fully completed
D) Timestamps are not used in OCC at all

**M5.** What is a phantom read?
A) A transaction reading a value that was never actually written
B) A row appearing or disappearing across repeated range reads within one transaction, because new rows can't be locked before they exist
C) A deadlock that resolves itself without intervention
D) A read that returns stale data due to clock drift

**M6.** Which of the following best distinguishes a gap lock from a key-value lock?
A) A gap lock locks an existing row; a key-value lock locks a range of non-existent values
B) A gap lock locks the empty space between two existing keys, covering any value that could be inserted there; a key-value lock locks one existing key
C) Gap locks and key-value locks are interchangeable terms for the same mechanism
D) A gap lock is only usable on hash indexes, never B+Trees

## Hard

**H1.** Why does the Thomas Write Rule allow a database to ignore a stale write instead of aborting the transaction?
A) Because all writes in basic T/O are ignored by default
B) Because if no transaction has read the intervening version, the final database state is identical whether the stale write is applied or skipped, so there's no correctness reason to abort
C) Because ignoring writes is always faster than checking timestamps
D) Because the Thomas Write Rule only applies to read operations, not writes

**H2.** In the lecture's T1/T2 worked example, T1 starts running before T2 but ends up with a higher (later) commit timestamp. What does this demonstrate?
A) That OCC has a bug that needs to be fixed by MVCC
B) That physical arrival order and logical serialization order can legitimately differ, which assigning timestamps at validation (not at start) makes possible
C) That T1 made an error and should have aborted
D) That timestamps in OCC are assigned randomly, not based on any ordering

**H3.** Why do most real systems implement backward validation rather than forward validation?
A) Backward validation is proven to always produce higher throughput
B) Forward validation is not correct under any circumstances
C) Backward validation only needs to check already-committed transactions via a compact transaction table, avoiding interference with other live transactions' in-progress state
D) Backward validation doesn't require timestamps at all

**H4.** According to the lecture's own contention research, under which workload condition does OCC perform worse than 2PL?
A) When the workload is entirely read-only
B) When contention is low but transaction size is large
C) When contention is moderate to high, because OCC discovers conflicts late, after wasting work, while 2PL fails fast at lock-acquisition time
D) OCC never performs worse than 2PL under any condition

**H5.** What is precision locking, and which real systems implement it exactly?
A) An exact, NP-hard implementation of predicate locking; no real system implements it
B) An approximation of predicate locking that checks a query's predicate against other transactions' actual read/write sets; implemented exactly by HyPer, Umbra, and CedarDB
C) A form of two-phase locking that uses nanosecond-precision timestamps
D) A technique exclusive to distributed databases like Spanner

**H6.** Why is Oracle's handling of `SERIALIZABLE` isolation described as a "dirty secret" in the lecture?
A) Oracle does not support any isolation levels at all
B) Oracle requires a separate paid license to enable serializable isolation
C) Oracle accepts a request for serializable isolation without error but actually provides a weaker guarantee
D) Oracle only supports serializable isolation for single-row transactions

## Very Hard

**VH1.** A transaction Ti has TS(Ti)=7. Object X currently has W-TS(X)=10 and R-TS(X)=5, and no transaction with timestamp between 7 and 10 has read X since the write that set W-TS(X)=10. Under basic T/O with the Thomas Write Rule, what happens if Ti tries to write X?
A) The write aborts immediately because 7 < 10 (W-TS check fails) with no further consideration
B) The write is silently ignored rather than aborted, since 7 >= R-TS(X)=5 (satisfying the read-invalidation check) but 7 < W-TS(X)=10 with no intervening read of the stale-relative-to-Ti version, which is exactly the Thomas Write Rule's escape hatch
C) The write succeeds and overwrites W-TS(X) to 7, moving the object's write timestamp backward
D) The write is impossible to evaluate without knowing R-TS(X) at the time W-TS(X) was last set

**VH2.** Forward validation case 3 requires checking the intersection of Ti's write set with both the read set AND write set of every other active transaction Tj. Why is checking only the read-set intersection (ignoring write-set overlap) insufficient to guarantee serializability?
A) It isn't insufficient — read-set-only checking is always enough
B) Two transactions that both write the same object without either reading it could silently violate serializability via a lost update, since a write-write conflict with no intervening read can still produce a final state inconsistent with any serial order once both commit
C) Write sets are always empty in forward validation by definition
D) Write-write conflicts can only occur in backward validation, never forward validation

**VH3.** Comparing the §13 phantom-read problem to the §4 basic read/write-rule framework: why does extending W-TS/R-TS style metadata to "objects" not naturally solve phantom reads, requiring an entirely separate mechanism (predicate/index locking)?
A) It does naturally solve phantoms; no separate mechanism is actually needed
B) W-TS/R-TS metadata is attached to objects that already exist in the database; a phantom is fundamentally about an object that does not yet exist at read time, so there is no object to attach timestamp metadata to until after the fact, requiring a genuinely new primitive (locking a gap/range rather than an object)
C) Phantom reads only occur in distributed databases, which don't use W-TS/R-TS at all
D) The issue is that W-TS/R-TS metadata expires after a fixed time window

**VH4.** YugabyteDB ships both fail-on-conflict (closer to optimistic-style abort) and wait-on-conflict (closer to 2PL-style blocking) strategies, chosen per isolation level rather than globally. How does this real-system design relate to the lecture's closing claim that "neither protocol family is universally better"?
A) It contradicts the lecture — a real system should always pick one strategy and use it everywhere
B) It is a direct confirmation: the optimal strategy depends on contention/fairness characteristics that can differ even within one system across isolation levels, so YugabyteDB makes the 2PL-vs-OCC choice a per-level parameter rather than a single global answer
C) It shows that fail-on-conflict is strictly obsolete and wait-on-conflict should always be used instead
D) It is unrelated, since YugabyteDB doesn't implement either 2PL or OCC-style concurrency control

**VH5.** A system defaults to Read Committed isolation and releases shared (read) locks immediately after each read rather than holding them to commit. Using the lecture's definition of strict 2PL, explain precisely what correctness property is being traded away, and what is preserved.
A) Nothing is traded away; this is fully equivalent to strict 2PL
B) This violates strict 2PL's "hold all locks to commit" rule for *read* locks specifically, trading away guaranteed repeatable reads (a later read of the same object may see a different, newer committed value) in exchange for higher parallelism; exclusive write locks are still held to commit, so lost updates are still prevented
C) This trades away all correctness guarantees, including preventing lost updates
D) This is only possible in systems that don't implement locking at all
