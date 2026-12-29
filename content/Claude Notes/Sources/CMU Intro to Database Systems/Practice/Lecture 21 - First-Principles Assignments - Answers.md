---
title: "Lecture 21 - First-Principles Assignments - Answers"
tags: [book-notes, practice, cmu-db, first-principles]
---

# Lecture 21 — First-Principles Assignments — Answers

Questions: [[Lecture 21 - First-Principles Assignments]]

---

### Assignment 1 — The write-ahead rule

1. **Plain restatement**: before you're allowed to change the "real" copy of the data on disk, you must first write down, somewhere safe, exactly what you're about to change and what it used to be.

2. **Assumption**: this claim assumes the log's own write is *itself* genuinely durable the instant the system treats it as such — i.e., that "flushed to disk" for the log actually means the bytes are physically safe, not merely cached somewhere that could still be lost. If that assumption is false, the entire rule is theater.

3. **Ground truths**: (a) a crash can happen at literally any instant, including between two operations that a programmer might assume are atomic; (b) hardware can only guarantee a single page-sized write is atomic, not an arbitrary sequence of writes across files; (c) recoverability requires that *some* durable artifact fully describe "what should be true," independent of whatever partial, possibly-inconsistent state the data files are in after a crash; (d) ordering two durable writes (log, then data) is the cheapest way to guarantee that artifact always exists before the riskier write, without needing to make the riskier write itself atomic or instantaneous.

4. **Rebuilt plainly**: you can't make every disk write instantly safe, and you can't predict exactly when the system will die. So instead of trying to protect every write directly, you protect one specific, cheap, append-only write (the log entry) unconditionally, and make every other write depend on that one having already succeeded. If the expensive write fails or never happens, you still have the cheap one, and that's enough to reconstruct the truth.

5. **Boundary**: if the storage hardware itself lies about completion — reports an fsync/write as successful when the data is actually sitting in a volatile disk cache that gets wiped on power loss (a documented real failure mode; PostgreSQL's own documentation explicitly warns administrators to verify their disks don't do this) — then the rule's logical guarantee is perfectly intact in software, but the physical assumption underneath it (a) is false, and durability silently fails despite every line of recovery code being correct. The rule protects against *software* and *process* crashes; it cannot protect against hardware that violates its own durability contract.

### Assignment 2 — Shadow paging's atomicity trick

1. **Plain restatement**: you can make an unlimited number of page changes "take effect" all at once, for recovery purposes, by changing only where one single pointer points, rather than trying to atomically write all those pages yourself.

2. **Assumption**: this depends on the pages being pointed *at* (the new shadow page table and everything it transitively references) already being fully and durably written to disk *before* the pointer swap happens — the pointer write being atomic only protects the *switch*, not the content being switched to. If the shadow pages themselves weren't safely on disk yet, swapping the pointer to them would just point at garbage or missing data.

3. **Ground truths**: (a) hardware atomicity for a single small write (one pointer-sized record) is achievable even when atomicity for many scattered writes is not; (b) indirection (a pointer to a structure, rather than the structure's location being fixed) lets you change "which version is current" without touching the thing itself; (c) as long as nothing reads through the pointer while it's mid-update (hardware already guarantees this for a single-page write), every reader sees either the fully-old or fully-new version, never a mix.

4. **Rebuilt plainly**: instead of trying to make a big operation atomic directly, you make it *indirect* — build the entire new result somewhere safe and inert first (where nobody's looking yet), and only then flip a single, genuinely-atomic switch that makes the already-finished new result "become real" to every observer simultaneously. The hard part (building the new version) doesn't need to be atomic at all, because nobody can see it until the easy part (the pointer flip) makes it visible.

5. **Boundary**: the trick stops being sufficient on its own the moment there is more than one thing that needs to change atomically *together* with the pointer swap — for example, if committing a transaction also needs to atomically update some *other* piece of state (a secondary index root, a separate metadata record) that isn't reachable through the same master pointer. At that point you're back to needing multiple coordinated atomic writes, and the single-pointer trick alone can't cover it — this is part of why multiple secondary indexes, as seen with MVCC in Lecture 20, are a genuinely hard problem rather than a solved one.

### Assignment 3 — Why logical logging's replay-time bound is structural

1. **Plain restatement**: if you log *what command was run* instead of *what specifically changed*, then undoing/redoing that command during recovery means actually running the command again — and running something again cannot be faster than running it the first time, no matter how you optimize the logging format.

2. **Assumption**: this depends on "replay" under logical logging necessarily meaning "re-execute the same logical work the original execution did" — there's no shortcut available because the log never captured the *result* of that work, only the *instruction* to produce it.

3. **Ground truth**: a physical or physiological log record already contains the *outcome* of the work (the after-value, or the page/slot-level change) — applying it during recovery is a cheap, direct write, not a recomputation. A logical log record contains only the *cause* (the query/statement) — applying it requires the database's full query-processing machinery to run again from scratch, computing the outcome anew.

4. **Rebuilt plainly**: the fundamental difference is between storing an *answer* versus storing a *question*. Replaying a stored answer is just writing it down again — fast, regardless of how long the original computation took. Replaying a stored question means re-asking it and waiting for a new answer — which takes as long as answering the question ever takes, because that's literally what's happening. No clever file format changes which of these two things logical logging is fundamentally doing.

5. **Boundary**: a logically-logged operation *could* legitimately replay faster than its original execution only if the conditions that made the original execution slow no longer apply at replay time and the operation's result doesn't depend on those conditions — e.g., a query that was originally slow purely due to a *cold cache* or a temporarily overloaded, contended system, where replaying it later under a warm cache and low load could genuinely finish faster. This is a narrow exception tied to *why* the original execution was slow, not a general escape from the structural bound — a query that's inherently slow because of its logical complexity (e.g., a genuinely expensive join or aggregation over the same amount of data) gets no such benefit.

### Assignment 4 — Checkpoints and the "how far back must I look" guarantee

1. **Plain restatement**: once a checkpoint has been fully written, anything that happened before it is already safely reflected on disk, so recovery can start its real work from the checkpoint forward instead of from the very beginning of the log.

2. **Assumption**: this depends on the checkpoint protocol having actually completed *all* of its required steps — specifically, flushing every dirty buffer-pool page to disk — before the checkpoint record itself is considered valid. If the checkpoint record were written first and the page-flushing happened afterward (or was interrupted), the guarantee would be false from the moment it's claimed.

3. **Ground truth**: "dirty page flushed to disk" and "this change is now permanently safe regardless of future crashes" are the same fact stated two ways — a page that's been durably written no longer depends on the log, or on memory, or on anything else to survive a crash. A checkpoint record is just an explicit, loggable assertion that this fact was true for *every* currently-dirty page at one specific moment.

4. **Rebuilt plainly**: a checkpoint is a receipt. Before writing the receipt, you make sure every outstanding item has actually been paid for (flushed). Once the receipt exists, anyone who finds it later knows, with certainty, that everything before that point in time is settled — they don't need to re-check the earlier records themselves, only whatever happened *after* the receipt was issued.

5. **Boundary**: the naive blocking checkpoint protocol doesn't record *which transactions were active* at the moment the checkpoint was taken — only that the dirty pages were flushed. If a transaction T was already running when the checkpoint happened and is still running (or crashes without committing) afterward, recovery has no shortcut to find T's full change history: it must scan backward *past* the checkpoint into the earlier log to locate T's begin record and every update it made, because the checkpoint itself never recorded "T was in-flight as of this point." This is exactly the gap the lecture flags explicitly in Q&A and defers to Lecture 22's fuzzy checkpointing, which fixes it by recording the active-transaction list as part of the checkpoint itself.
