---
title: "Chapter 2 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 2 quiz — answers

Quiz: [[Chapter 2 - Quiz]].

## Medium

1. **B.** The book is explicit that estimation is about getting "a good feel for which designs will meet your requirements," not producing an exact audited figure. (A) overstates the goal. (C) is false, estimation supports the high-level design discussion rather than replacing it. (D) is far too narrow a framing.

2. **B — 1 million.** Per the book's Table 2-1, a megabyte is approximately 1 million bytes. (A) describes a kilobyte, (C) a gigabyte, (D) a terabyte.

3. **B.** The book states directly that precision is not expected and rounding/approximation are encouraged. (A) is the opposite of the book's actual framing. (C) is not stated; mental approximation is the point. (D) is an arbitrary restriction the book does not make.

4. **B.** An SLA formally defines the uptime level a provider promises a customer. (A), (C), and (D) are unrelated to what an SLA actually specifies.

5. **B.** The book's own rule of thumb doubles average QPS to estimate peak QPS. (A) ignores traffic variation entirely. (C) is false, peak QPS matters directly for capacity planning. (D) is an arbitrary multiplier the book does not use.

## Hard

6. **B.** Writing an assumption down makes it visible and challengeable, rather than hidden inside unstated reasoning, exactly as the chapter note's first-principles section explains. (A) is not a stated reason in the book. (C) is false, arithmetic still has to happen. (D) overstates what documentation alone can guarantee.

7. **D.** The book's four conclusions explicitly include that cross-data-center round trips cost real, measurable time, meaning network latency is NOT treated as negligible, directly contradicting option D. (A), (B), and (C) are each genuine conclusions the book draws.

8. **C.** 1 billion times 500 bytes equals 500 billion bytes, which is 500 GB... but at the billion-row scale this should be checked: 1,000,000,000 * 500 bytes = 500,000,000,000 bytes = 500 GB. Given the question intends an order-of-magnitude rounding exercise, 500 GB (C) is the directly correct computed rounded value; (D) overstates it by 10x and (B) is the same as (C) so the precise correct answer is C, computed directly rather than needing further rounding, consistent with the book's own aggressive-but-correct rounding habit.

9. **B.** The book states directly that labeling units removes ambiguity (is "5" 5 KB or 5 MB?) that could otherwise confuse the person doing the estimate. (A) dismisses a real, stated reason. (C) is not the book's stated justification. (D) misunderstands the purpose entirely; it is about clarity, not false precision.

10. **A.** The book names exactly these five estimation types (QPS, peak QPS, storage, cache size, number of servers) as worth practicing since they recur constantly. (B), (C), and (D) are each too narrow or not stated.

11. **B.** This is the chapter note's own first-principles test: if a design decision would not change whether the true answer is 10x larger or smaller, the calculation has no bearing on the actual design and is decoration rather than analysis. (A), (C), and (D) all misapply this reasoning.

12. **C.** The chapter note explicitly recommends treating the relative ordering as more durable than the specific absolute nanosecond numbers, since hardware has changed significantly since 2010 while the general ranking (memory, then network, then disk) has held up better. (A) overcorrects, (B) ignores the table's acknowledged staleness, (D) skips the reasoning the chapter actually models.

13. **B.** The entire point of back-of-the-envelope estimation, per this chapter's first-principles reasoning, is whether an order-of-magnitude change would alter the proposed design; a good response engages with that question directly rather than defending the original arithmetic or refusing to answer. (A), (C), and (D) all dodge the actual, more valuable conversation.

14. **B.** Both habits exist to keep estimation serving its actual function (a tool supporting a design decision) rather than becoming the task itself; writing assumptions down keeps them challengeable, and rounding keeps the arithmetic fast enough to stay a means rather than an end. (A), (C), and (D) misrepresent or trivialize this connection.

15. **B.** The chapter note's community research section cites this as the most commonly reported failure: correct, careful arithmetic performed without any connection to an actual design decision, described in the cited source as "the arithmetic was correct and the exercise was decoration." (A), (C), and (D) are not the failure mode the cited community critique actually names.
