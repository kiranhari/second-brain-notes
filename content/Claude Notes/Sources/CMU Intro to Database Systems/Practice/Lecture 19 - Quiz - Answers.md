# Lecture 19 — Quiz — Answers

Related note: [[Lecture 19 - Timestamp Ordering Concurrency Control]] · Questions: [[Lecture 19 - Quiz]]

## Medium

**M1. B** — T/O protocols bet that most transactions are short and rarely conflict, so paying locking overhead on every access is wasteful; it's cheaper to let transactions run freely and check for violations only at commit time (§1).
*A* is wrong — hardware clocks (satellites) are one possible timestamp *source*, not the underlying bet. *C* is wrong — satellites are only one of several options, not a requirement. *D* is not discussed as a rule anywhere in the lecture.

**M2. B** — R-TS(X) is the timestamp of the latest (largest-timestamp) transaction that successfully read X (§2).
*A* confuses "read" with "read the row count," which isn't what R-TS tracks. *C* describes a counter, not a timestamp. *D* describes object creation time, unrelated to R-TS.

**M3. C** — OCC was invented by H.T. Kung, a networking researcher, at CMU in 1981 (§5).
*A* is wrong — Codd defined the relational model, not OCC. *B* is wrong — System R (IBM, 1976) is associated with 2PL, not OCC. *D* is wrong — Spanner uses MVCC/TrueTime, a later and different system, and didn't invent OCC.

**M4. B** — OCC assigns the commit timestamp during the validation phase, not at transaction start (§6-§7).
*A* is the basic T/O behavior, explicitly contrasted with OCC. *C* is incorrect — the timestamp is needed *during* validation to run the conflict checks, so it can't be assigned only after writing completes. *D* is false — OCC is explicitly a timestamp-based protocol.

**M5. B** — A phantom read is a row appearing or disappearing across repeated range reads within one transaction, because rows that don't yet exist can't be locked (§13).
*A* describes something closer to a dirty read of nonexistent data, not a phantom. *C* describes deadlock resolution, unrelated. *D* describes a clock-skew artifact, not a phantom.

**M6. B** — A gap lock locks the empty space between two existing keys (covering any insertable value); a key-value lock locks one existing key (§16).
*A* reverses the definitions. *C* is wrong — they are explicitly different, complementary mechanisms. *D* is false — gap locks are discussed in the context of B+Tree indexes specifically.

## Hard

**H1. B** — if no transaction has read the intervening (stale-relative) version, the final database state is identical whether the write is applied or ignored, so aborting would be unnecessary correctness-preserving overhead (§4).
*A* is false — not all writes are ignored, only ones meeting the specific Thomas Write Rule condition. *C* is not the stated justification — the rule exists for correctness-preserving efficiency, not raw speed per se. *D* is false — the Thomas Write Rule specifically concerns writes.

**H2. B** — physical arrival order and logical serialization order can legitimately differ because OCC assigns timestamps at validation, which is exactly what makes a valid, flexible serial order achievable (§7).
*A* is false — this isn't a bug; it's the protocol working as designed. *C* is false — T1 did nothing wrong; the ordering is legitimate. *D* is false — timestamps are assigned in increasing order of validation, not randomly.

**H3. C** — backward validation only consults a compact, in-memory transaction table of already-committed transactions, avoiding interference with other transactions' still-mutable live state (§11).
*A* is not the lecture's claim — Pavlo states performance is roughly equivalent, not that backward is always faster. *B* is false — forward validation is correct, just harder to implement efficiently. *D* is false — both styles rely on timestamps.

**H4. C** — under moderate-to-high contention, OCC wastes work by discovering conflicts only at validation (late), whereas 2PL fails fast at lock-acquisition time (§8, §12).
*A* is the opposite — read-only workloads are OCC's best case. *B* is not the stated condition — contention level, not transaction size alone, is the driver. *D* is false — the lecture's own research explicitly shows OCC losing to 2PL under contention.

**H5. B** — precision locking approximates predicate locking by checking against other transactions' actual read/write sets, and is implemented exactly by the German-lineage systems HyPer, Umbra, and CedarDB (§15).
*A* is half-right but wrong about adoption — precision locking (the approximation) IS implemented by real systems, even though exact predicate locking is impractical. *C* confuses this with timestamp precision, unrelated. *D* is false — it's not Spanner-specific; it's tied to one specific lineage of German database systems.

**H6. C** — Oracle accepts a request for serializable isolation without erroring but actually delivers a weaker guarantee (snapshot-isolation-like), silently misrepresenting what it provides (§17).
*A* is false — Oracle supports multiple isolation levels. *B* is not mentioned in the lecture as the issue. *D* is false — the issue isn't row-count scope, it's the isolation guarantee itself.

## Very Hard

**VH1. B** — Ti's write first checks `TS(Ti) >= R-TS(X)`: 7 >= 5, so this passes (no reader would be retroactively invalidated). Then it checks `TS(Ti) >= W-TS(X)`: 7 < 10, which fails the normal write rule — but because nobody with a timestamp between 7 and 10 has read the version at W-TS=10, the Thomas Write Rule applies and the write is silently ignored rather than causing an abort (§4).
*A* skips evaluating the Thomas Write Rule escape hatch entirely. *C* would violate monotonicity of W-TS, which the protocol never allows. *D* overcomplicates — the rule as stated only depends on whether an intervening read occurred, which is given in the problem.

**VH2. B** — a pure write-write conflict with no intervening read by anyone can still violate serializability: if neither transaction reads the other's write, but both unconditionally overwrite the same object, the final state depends on validation order rather than a derivable serial schedule consistent with read evidence, so write-set/write-set intersections must also be checked (§10, case 3 generalization).
*A* is false — this is exactly the omission that would break correctness. *C* is false — write sets are the whole point of case 3. *D* is false — write-write conflicts are a general correctness concern, not validation-direction-specific.

**VH3. B** — W-TS/R-TS metadata lives on existing objects; a phantom is fundamentally about an object that doesn't exist yet, so there's nothing to attach metadata to until after the row is inserted — this gap required inventing an entirely new primitive (locking a range/gap rather than an object) rather than extending the existing read/write-rule framework (§13, first-principles breakdown point 5).
*A* is directly contradicted by the lecture's entire §13-16 discussion. *C* is false — phantoms occur in single-node systems too, as shown in the lecture's own single-machine example. *D* is not a real mechanism discussed anywhere in the lecture.

**VH4. B** — YugabyteDB's per-isolation-level choice between fail-on-conflict and wait-on-conflict directly confirms that the optimal strategy depends on contention/fairness characteristics that can differ even within a single system, exactly matching the lecture's claim that neither family wins universally (§19, community research section).
*A* contradicts the actual documented design of a real production system. *C* overstates the finding — both strategies remain in active use for different isolation levels, not one obsoleting the other. *D* is factually false — YugabyteDB explicitly documents implementing both.

**VH5. B** — releasing shared locks immediately after each read breaks strict 2PL's "hold to commit" rule specifically for read locks, which means a later re-read of the same object might see a newer, different committed value (unrepeatable reads become possible) — but exclusive write locks are still held to commit, so lost updates remain prevented (§17).
*A* is false — something real is traded away (repeatable reads). *C* overstates the loss — lost-update prevention specifically survives because write locks are unaffected. *D* is false — this describes a specific locking-discipline relaxation, not the absence of locking.
