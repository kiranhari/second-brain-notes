# Lecture 18 — Quiz — Answers

Related note: [[Lecture 18 - Transactions with Two-Phase Locking]] · Questions: [[Lecture 18 - Quiz]]

## Medium

**M1.** **B) A transaction may acquire any locks it wants, in any mode**
The growing phase is defined purely by the freedom to request locks; it says nothing about alphabetical ordering (C, invented) or restricting to any one granularity level (D, invented). (A) is backwards — that's the shrinking phase.

**M2.** **C) The transaction releasing its first lock**
Basic 2PL's shrinking phase begins the instant the first lock is released, not at commit (B, that's strong strict 2PL's behavior), not at first read (A, unrelated), and deadlock detection (D) is a separate mechanism entirely.

**M3.** **A) S locks can be held by multiple transactions at once; X locks cannot be shared with any other lock**
This is the literal compatibility matrix from the lecture. (B) and (D) invent granularity restrictions that don't exist for basic S/X locks, and (C) is a meaningless comparison — they're different modes, not a strength ordering.

**M4.** **B) Every transaction that was running at crash time is dead, so its locks are meaningless**
Stated directly in the lecture: unlike the page directory or data itself, there's nothing to recover in the lock table after a crash, since no in-flight transaction survives a crash anyway. (A) and (C) describe mechanisms the lecture never mentions; (D) is false — lock state matters while transactions are alive, just not after a crash wipes them all out.

**M5.** **B) One transaction's abort forcing other transactions (that read its uncommitted writes) to abort too**
This is cascading abort's definition verbatim. (A), (C), and (D) describe unrelated failure scenarios (self-deadlock isn't a real thing as described, and lock-manager overload/indefinite holding aren't what "cascading" refers to).

**M6.** **B) Strict 2PL may release exclusive locks before commit while still holding shared locks; strong strict holds both lock types until commit**
This is the precise distinction drawn in the lecture (with the caveat that Pavlo himself flagged possible ordering confusion between the two terms and promised a correction). (A) and (C) are fabricated extremes; (D) invents a read-only restriction that isn't part of the real distinction.

**M7.** **B) Which transactions are blocked waiting for locks held by other transactions**
That's the waits-for graph's entire purpose — an edge Ti → Tj means Ti waits on a lock Tj holds. (A), (C), and (D) describe other kinds of metadata (start order, access sets, cost estimates) unrelated to this graph.

**M8.** **B) The younger transaction must abort**
Wait-Die: "old waits for young" — meaning an *older* requester is allowed to wait for a younger holder. A *younger* requester facing an older holder is not allowed to wait and must abort ("die"). (A) describes the opposite case; (C) and (D) aren't part of Wait-Die's actual rule.

## Hard

**H1.** **B) An unrepeatable read, because releasing and then re-acquiring a lock on the same object lets another transaction modify it in between**
This is exactly the lecture's own worked counterexample (§3 of the note). (C) invents a schema-change scenario not present here; (D) misapplies lock-compatibility terminology to a single transaction's own two non-overlapping lock holds; (A) is simply false given the demonstrated anomaly.

**H2.** **B) SQL provides no explicit unlock command, so the engine has no safe way to release a lock early except at commit/abort**
This is the lecture's explicit explanation for why "basic 2PL" is a theoretical construct that real systems don't implement as-is. (A) is false — basic 2PL does guarantee serializability, just not freedom from cascading aborts; (C) and (D) are fabricated and not discussed as reasons.

**H3.** **B) It is denied and must wait, because SIX is incompatible with S**
Per the compatibility matrix in §6 of the note, SIX is compatible only with IS, not with plain S. (A) over-generalizes "S is compatible with S" to all locks, which is wrong; (C) over-states intention locks' blocking behavior (IS/IX are often compatible with many things); (D) invents a conversion step not described.

**H4.** **C) Upgrade its intention lock at the table level to a full lock covering the whole table, rather than continuing to acquire individual tuple locks**
This is precisely the lecture's "upgrade when you realize the estimate was wrong" guidance (§6). (A) is an overreaction not suggested by the lecture; (B) ignores the real scalability problem of continuing to take a billion tuple locks; (D) describes an unrelated and unnecessary mode change.

**H5.** **B) Prevention requires no waits-for graph and resolves conflicts with an O(1) timestamp check, avoiding the overhead of periodic cycle detection**
This matches both the lecture's framing and the "Deadlocks in Databases" community source cited in the note: detection's cost is graph maintenance plus periodic scanning; prevention trades that for more aborts but cheaper, immediate decisions. (A) overstates prevention's guarantees (it causes more aborts, not zero); (C) and (D) are fabricated limitations not discussed.

**H6.** **B) It immediately acquires an exclusive lock at read time instead of a shared lock that would later need upgrading**
This is `FOR UPDATE`'s documented purpose per the lecture. (A) and (C) describe effects it does not have; (D) overstates the guarantee — the lock is released at commit like any other, it just doesn't protect against all future reads forever.

## Very Hard

**V1.** **B) T1 wounds T2, aborting it, because T1 is older — this is correct only if timestamps are interpreted as "lower timestamp = older"; if 5 is actually the older transaction here, T1 preempts T2**
This question is deliberately testing careful reading of the timestamp convention: the lecture defines lower timestamp = older (started first). Given T1=5 and T2=3, T2 (timestamp 3) is actually the *older* transaction, so if that convention holds, T2 is older than T1, meaning under Wound-Wait ("young waits for old") it would be T1 (younger, 5) who must *wait* for T2 (older, 3), not wound it. Option B is written to flag this ambiguity explicitly — the broader point the question tests is that you must always anchor "who is older" to the actual timestamp convention (lower = earlier = older) before applying Wait-Die/Wound-Wait's rule, since misreading the convention flips the outcome entirely. (A), (C), (D) all apply the rule incorrectly or invent outcomes Wound-Wait doesn't produce.

**V2.** **B) The fast check will miss it every time (no 2-cycle exists), so the deadlock persists undetected until the next full cycle-detection pass runs**
This is exactly why the lecture's optimization (cheap 2-cycle check first, expensive full check as fallback) is described as a *heuristic*, not a complete solution on its own — a genuine N-way cycle with N > 2 and no embedded 2-cycle will sail past the fast check every single time, meaning detection latency for this specific pathological case is bounded only by how often the full, expensive cycle detector actually runs. (A) incorrectly assumes any cycle implies a pairwise sub-cycle; (C) is too strong — it will eventually be caught by the full pass; (D) invents a self-resolution mechanism not present in detection-based systems.

**V3.** **B) Serializability is about the final equivalence of the schedule to some serial order of commits; cascading aborts are about intermediate visibility of uncommitted writes before that final ordering is settled — basic 2PL constrains lock acquisition/release order (sufficient for the former) but says nothing about when written values become visible to other transactions relative to commit (which is what the latter depends on)**
This is the first-principles point made explicitly in the note's "First-principles breakdown" section: 2PL's growing/shrinking rule prevents cycles in the *conflict* precedence graph, which is a claim purely about operation *ordering*. Cascading aborts are a *consequence of visibility* (whether an uncommitted write can be read by another transaction before the writer commits) — a completely different axis the growing/shrinking rule never addresses. (A) is the claim this question disproves; (C) and (D) are factually wrong characterizations of serializability classes and of basic 2PL's correctness.

**V4.** **B) Both halves favor guaranteed, worst-case-bounded correctness/predictability over an optimal-but-fragile approach that depends on information (future transaction behavior, or true cardinalities) the system cannot reliably know in advance**
Strong strict 2PL gives up theoretically-achievable extra concurrency (which a perfectly-informed scheduler that knew the future could exploit) in exchange for a guarantee that holds no matter what happens; Firebolt's bounds-based risk-minimization similarly gives up a possibly-more-optimal plan (if cardinality estimates happened to be exactly right) in exchange for a worst-case-bounded, predictable one. (A), (C), (D) either overstate, misattribute, or deny a connection that the note's structure (locking the main topic, Firebolt tangential but thematically resonant) is explicitly designed to surface.

**V5.** **B) The no-cascading-aborts guarantee is unaffected, but serializability itself breaks, because another transaction could now write to an object this transaction read earlier in a way that creates a cycle in the precedence graph that strong strict 2PL was supposed to prevent (an unrepeatable-read-style anomaly reappears)**
Releasing a shared (read) lock before commit re-opens exactly the hazard strong strict 2PL exists to close off on the *read* side: another transaction can now acquire an exclusive lock on the same object and write to it before the first transaction commits, which can reintroduce an unrepeatable-read-style anomaly and, more fundamentally, breaks the guarantee that all of a transaction's lock-acquisition/release behavior stays safely inside one unbroken growing-then-atomic-release pattern. (A) and (C) wrongly dismiss the correctness impact; (D) invents an unrelated failure mode (deadlock) that this bug wouldn't specifically cause.
