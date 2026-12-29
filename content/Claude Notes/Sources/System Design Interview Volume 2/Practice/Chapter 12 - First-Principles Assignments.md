---
title: "Chapter 12 - First-Principles Assignments"
chapter: 12
tags: [practice, first-principles, sources/system-design-interview-vol2, chapter/12]
---

See [[Chapter 12 - Digital Wallet]]. Answers: [[Chapter 12 - First-Principles Assignments - Answers]].

1. **Derive the "only the Event list needs strong reliability" conclusion as a general test.** State, as a reusable rule applicable to any layered system (not just this wallet), the two-part test the chapter implicitly applies to decide what needs strong replication: "is it regenerable from something else already protected?" and "is it sufficient, on its own, to regenerate everything downstream?" Apply this test to a completely different system (e.g., a build system's source files vs. its compiled artifacts vs. its build logs) and identify which artifact passes both parts.
2. **Re-derive why 2PC's coordinator is a single point of failure, and why TC/C and Saga don't have the exact same failure mode.** Starting from "the coordinator holds the only knowledge of which phase every participant is in," derive why a 2PC coordinator crash mid-protocol leaves participants stuck, and explain specifically what TC/C's phase status table and Saga's linear compensating-rollback design each do differently to avoid that exact stuck state.
3. **Challenge the claim that Saga must execute strictly linearly.** The chapter states TC/C allows parallel execution of Try-phase operations but Saga doesn't. Derive from first principles why Saga's compensating-rollback design specifically requires knowing a strict order (to roll back "in reverse"), and construct the scenario where two Saga steps executed in parallel would make compensation ambiguous.
4. **Derive the CQRS eventual-consistency guarantee from the architecture alone.** Without citing the chapter, derive why any system that writes to one path (the write-side State Machine) and reads from a separately-maintained, asynchronously-updated path (a read-only State Machine) can only ever be eventually consistent, never strongly consistent — and identify the one architectural change that would make it strongly consistent again (and what that change would cost).
5. **Derive why snapshots don't threaten reproducibility.** Explain, from first principles, why resuming replay from a snapshot (rather than from the very beginning of history) still guarantees the exact same resulting State as a full from-genesis replay — i.e., what property of the snapshot and the apply-step together makes "skip ahead" safe.
