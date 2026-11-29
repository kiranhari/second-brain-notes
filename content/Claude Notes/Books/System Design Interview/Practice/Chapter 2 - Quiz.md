---
title: "Chapter 2 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 2 quiz

Multiple choice, no answers here — see [[Chapter 2 - Quiz - Answers]].

## Medium

1. What is the primary purpose of back-of-the-envelope estimation, per the book?
   - A. To produce an exact, audited capacity number
   - B. To get a good feel for which designs will plausibly meet requirements
   - C. To replace the need for a high-level design discussion
   - D. To calculate a company's cloud hosting bill precisely

2. Roughly how many bytes does 1 megabyte represent, per the book's power-of-two table?
   - A. 1 thousand
   - B. 1 million
   - C. 1 billion
   - D. 1 trillion

3. What does the book say about precision during estimation?
   - A. Precision is the main thing being graded
   - B. Precision is not expected; rounding and approximation are encouraged
   - C. You should use a calculator for all arithmetic
   - D. Precision only matters for storage, not QPS

4. What does an SLA (service level agreement) define?
   - A. The programming language a service must be written in
   - B. The uptime level a provider promises to a customer
   - C. The exact server hardware a company uses
   - D. The number of engineers assigned to a project

5. Per the book's own rule of thumb, how is peak QPS typically estimated from average QPS?
   - A. Peak QPS equals average QPS
   - B. Peak QPS is roughly double the average QPS
   - C. Peak QPS is irrelevant to system design
   - D. Peak QPS is always 10 times the average

## Hard

6. Why does the book insist on writing down assumptions explicitly before estimating?
   - A. It is required by most companies' interview policies
   - B. A written assumption becomes something that can be challenged or revisited, rather than hidden
   - C. It replaces the need to do any arithmetic
   - D. It guarantees the final answer will be correct

7. Which of the following is NOT one of the four conclusions the book draws from the latency numbers table?
   - A. Memory is fast, disk is slow
   - B. Avoid disk seeks if possible
   - C. Cross-data-center round trips cost real, measurable time
   - D. Network latency is always negligible compared to memory access

8. A system needs to store 1 billion rows, each row averaging 500 bytes. Using the book's rounding habits, which of these is the most appropriate rough storage estimate?
   - A. Exactly 500,000,000,000 bytes, unrounded
   - B. About 500 GB
   - C. About 500 TB
   - D. About 5 PB

9. What is the book's stated reason for labeling units (writing "5 MB" instead of a bare "5")?
   - A. It is a formatting convention with no practical impact
   - B. It removes ambiguity that could otherwise confuse the person doing the estimate
   - C. It is required by SI unit standards
   - D. It makes the number sound more precise than it is

10. Which of the following estimation types does the book explicitly recommend practicing, since they recur across almost every system design interview?
    - A. QPS, peak QPS, storage, cache size, number of servers
    - B. Only QPS
    - C. Only storage
    - D. Exact dollar cost of cloud hosting

## Very Hard

11. A design decision (whether to use one server or ten) would not change whether a computed number is 10x larger or 10x smaller than estimated. Per this chapter note's first-principles reasoning, what does this imply about that calculation?
    - A. The calculation must be run again with more precision
    - B. The calculation is decoration, not analysis, since no design decision depends on its order of magnitude
    - C. The calculation should be presented to the interviewer as-is, with full confidence
    - D. The calculation proves the design is already optimal

12. The book's latency table is from 2010. Which of the following best describes how this chapter's note recommends treating it today?
    - A. Ignore the table entirely, since it is outdated
    - B. Treat the absolute nanosecond values as current and precise
    - C. Treat the relative ordering (memory beats network beats disk) as more durable than the specific absolute numbers
    - D. Replace it with the exact numbers from any current year without further reasoning

13. A candidate estimates a system needs 55 PB of storage over 5 years, matching the book's own Twitter media example. An interviewer asks "what if it's actually 550 PB instead?" What is the best response, per this chapter's reasoning about estimation's actual purpose?
    - A. Insist the original number was correct and should not be questioned
    - B. Explain whether that 10x difference would actually change the proposed design (for example, requiring sharding or a different storage tier), rather than just re-deriving the arithmetic
    - C. Refuse to answer since the original assumptions were already stated
    - D. Immediately abandon the original estimate as wrong

14. Why does the book frame "write down your assumptions" and "round aggressively" as related habits, rather than two unrelated tips?
    - A. They are not actually related; the book lists them independently
    - B. Both exist to keep the estimation exercise serving its real purpose: supporting a design decision quickly, rather than becoming a goal in itself
    - C. Both are required by a specific interview format at one company
    - D. Rounding aggressively is only useful if assumptions are also written down, with no other connection

15. Per community critique the chapter note cites, what is the most commonly reported failure mode of back-of-the-envelope estimation in real interviews?
    - A. Candidates round too aggressively and lose necessary precision
    - B. Candidates compute a correct, careful number that is never tied to an actual design decision, becoming "decoration"
    - C. Candidates refuse to attempt any estimation at all
    - D. Candidates use the wrong latency table entirely
