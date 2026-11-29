---
title: "Chapter 7 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 7 quiz — answers

Quiz: [[Chapter 7 - Quiz]].

## Medium

1. **B.** The book names two reasons directly: a single database server eventually runs out of room, and coordinating increments across multiple independent databases with minimal delay is hard. (A), (C), (D) are not the book's stated reasons.

2. **C.** A UUID is a 128-bit number. (A), (B), (D) are not the correct bit width.

3. **B.** A single ticket server is explicitly named as a single point of failure. (A) is false, ticket servers produce numeric IDs. (C) describes UUID, not the ticket server. (D) is not a limitation the book names.

4. **B.** The sign bit is always 0, reserved for potential future use. (A), (C), (D) describe functions the sign bit does not actually serve in this design.

5. **B.** The timestamp field is 41 bits, measuring milliseconds since a chosen (often custom) epoch. (A), (C), (D) describe incorrect bit widths or units.

## Hard

6. **C.** The 12-bit sequence number supports 4,096 distinct values (2^12) per millisecond per machine. (A), (B), (D) are incorrect figures.

7. **B.** Changing server count changes k, the increment step, which disrupts the time-ordering relationship IDs were relying on across different servers, and handles adding/removing servers badly as a direct consequence. (A), (C), (D) are not the book's stated reasoning.

8. **B.** The book explicitly declines to solve clock synchronization within its scope, while stressing the problem is real. (A), (C), (D) are all addressed within the chapter, not left unsolved.

9. **B.** The book's own arithmetic shows roughly 69 years before the 41-bit timestamp field overflows. (A), (C), (D) are incorrect based on the book's own stated calculation.

10. **B.** UUIDs do not reliably encode time in a monotonically increasing way, so they cannot be sorted by creation order the way snowflake IDs can. (A), (C), (D) are not the reason UUIDs lack time-ordering.

## Very Hard

11. **B.** UUID is 128 bits, exceeding the stated 64-bit requirement, and it is not reliably time-ordered, failing the sortability requirement too, even though it satisfies the zero-coordination requirement perfectly. (A), (C), (D) are not real limitations of UUID generation.

12. **B.** This chapter note's first-principles breakdown draws exactly this distinction: UUID relies on randomness and a space large enough to make collision improbable, while snowflake relies on disjoint, structured bit ranges that make collision impossible by construction, given its stated assumptions hold. (A) denies a real, meaningful distinction. (C) and (D) invert or fabricate the actual mechanisms.

13. **B.** Dynamically created pods still need a unique, stable machine ID assigned to them for their operational lifetime, and the community research names leasing this from a coordination service (ZooKeeper, etcd) or deriving it from a pod ordinal as the common real-world fix, reintroducing a coordination step at pod startup that the book's static, manually-assigned machine ID model does not have to deal with explicitly. (A) is false, this is precisely the gap the community research flags. (C) and (D) are fabricated.

14. **A.** The book frames the 41/5/5/12 split as tunable specifically because the total must stay at 64 bits, and different systems genuinely need different tradeoffs between timestamp range (lifespan) and sequence capacity (per-millisecond throughput), the book's own example being a long-running, low-concurrency application reallocating bits toward timestamp range. (B), (C), (D) misstate what is actually adjustable or why.

15. **B.** ULID's 80 bits of cryptographic randomness mean it never needs a fixed, assigned machine identity at all, sidestepping the machine-ID coordination problem entirely; the cost is abandoning snowflake's compact 64-bit footprint in favor of a much larger roughly 128-bit identifier. (A), (C), (D) misstate ULID's actual tradeoffs; it keeps a timestamp component and remains time-sortable, and it does not avoid clock-related concerns entirely (its own timestamp component still depends on reasonably accurate clocks for ordering, even though it has no per-machine uniqueness dependency).
