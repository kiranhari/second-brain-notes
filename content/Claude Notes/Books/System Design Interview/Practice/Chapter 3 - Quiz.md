---
title: "Chapter 3 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 3 quiz

Multiple choice, no answers here — see [[Chapter 3 - Quiz - Answers]].

## Medium

1. What does the book say a system design interview actually simulates?
   - A. A solo coding exam under a strict timer
   - B. Two coworkers collaborating on an ambiguous problem toward a shared goal
   - C. A memorization test of architecture terminology
   - D. A one-way presentation with no interviewer input

2. What is the chapter's central criticism of "Jimmy," the student who always answers fast?
   - A. Jimmy's answers were always factually wrong
   - B. Jimmy answered without first understanding the actual requirements
   - C. Jimmy spoke too quietly during exams
   - D. Jimmy refused to participate in class

3. What should a candidate do when an interviewer asks them to make their own assumption, rather than answering directly?
   - A. Refuse to continue until the interviewer answers directly
   - B. Write the assumption down visibly and keep moving
   - C. Assume the interviewer does not know the answer
   - D. Ignore the question and move to a different topic

4. Roughly how much time does the book allocate to Step 2 (propose high-level design) in a 45-minute interview?
   - A. 1-2 minutes
   - B. 10-15 minutes
   - C. 30-35 minutes
   - D. The entire 45 minutes

5. What does the book name as a major red flag interviewers watch for?
   - A. Asking too many clarifying questions
   - B. Over-engineering, favoring design purity while ignoring tradeoffs
   - C. Drawing box diagrams on the whiteboard
   - D. Proposing more than one possible approach

## Hard

6. In the book's own news feed example, what sorting order does the interviewer ask the candidate to assume, to keep things simple?
   - A. A complex, weighted ranking based on closeness of friendship
   - B. Reverse chronological order
   - C. Random order
   - D. Alphabetical order by poster's name

7. Why does the book caution against explaining Facebook's EdgeRank algorithm in detail during a news feed deep dive?
   - A. EdgeRank is proprietary and illegal to discuss
   - B. That level of detail does not demonstrate the ability to design a scalable system, and it burns time needed elsewhere
   - C. EdgeRank has nothing to do with news feeds
   - D. The interviewer would not understand the explanation

8. What should a candidate do if they get stuck during the interview, per the book's Don'ts list?
   - A. Sit in silence until the answer comes to them
   - B. Ask for hints rather than staying stuck silently
   - C. End the interview early
   - D. Change the subject to a topic they know better

9. Per the book, what determines whether API endpoints and a database schema are appropriate to discuss in the high-level design step?
   - A. They should always be included, regardless of scope
   - B. They should never be included under any circumstances
   - C. It depends on the problem's scope; appropriate for a narrow problem, too low-level for something as broad as a search engine
   - D. Only the interviewer is allowed to bring them up

10. What is the book's guidance on suggesting multiple approaches during the interview?
    - A. Never suggest more than one approach; it signals indecision
    - B. Suggest multiple approaches where it makes sense to, and discuss their tradeoffs
    - C. Multiple approaches are only appropriate in the wrap-up step
    - D. Multiple approaches should be mentioned only if asked

## Very Hard

11. Per this chapter note's first-principles reasoning, why does the interview reward process over a correct final artifact specifically?
    - A. Because interviewers are not qualified to judge a correct final design
    - B. Because the problem is deliberately under-specified and time-boxed, so there is no single correct answer to converge on, making the reasoning process itself the only thing that can be reliably measured
    - C. Because correctness is impossible to define in system design
    - D. Because the final design is always graded by a separate team

12. A candidate spends the first 15 minutes carefully clarifying scope, then discovers the interviewer wanted a much more senior-level conversation about bottlenecks and resource estimation instead of a component deep dive. What does this chapter's community-research section suggest about this situation?
    - A. The candidate made an unrecoverable, disqualifying mistake
    - B. This mismatch is a documented, real phenomenon; interview depth expectations vary by seniority and company, and the fixed 4-step framework is a strong default, not a guarantee of the actual format
    - C. Senior-level interviews never discuss bottlenecks
    - D. This situation is impossible under the book's framework

13. Why does the chapter note describe "depth calibration" as a signal-to-noise problem rather than a knowledge problem?
    - A. Because interviewers cannot evaluate knowledge accurately
    - B. Because the issue with going too deep on EdgeRank is not a lack of knowledge, it is that the detail does not discriminate between a strong and weak system designer, while a different, well-chosen detail (like hash function design) does
    - C. Because knowledge is never actually tested in these interviews
    - D. Because signal-to-noise is a term borrowed from a different, unrelated field with no real application here

14. The book gives both a "Dos" and "Don'ts" list. Which pairing correctly reflects a genuine tension the lists manage, rather than simple opposites?
    - A. "Suggest multiple approaches" (Do) versus "Don't go deep on a single component at the very beginning" (Don't) — both protect against committing too early to one single path before buy-in
    - B. "Never give up" (Do) versus "Don't think in silence" (Don't) — these are unrelated and share no common thread
    - C. The Dos and Don'ts lists are purely redundant restatements of each other
    - D. There is no connection between any Do and any Don't

15. Why does this chapter note's first-principles section call "never say the design is perfect" a factual claim about systems, not just interview etiquette?
    - A. Because interviewers personally dislike confident-sounding answers
    - B. Because any real system genuinely has a next scale curve, a next failure mode, or a next operational concern, so claiming completeness is actually incorrect as a statement about how systems work, independent of how it sounds
    - C. Because the book provides no technical justification for this rule at all
    - D. Because this rule only applies to very large, internet-scale systems and not smaller ones
