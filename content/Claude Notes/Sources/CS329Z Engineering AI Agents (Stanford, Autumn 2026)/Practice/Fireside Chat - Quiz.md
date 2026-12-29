---
title: "Fireside Chat - Quiz"
tags: [practice, quiz, cs329z, fireside-chat]
---

# Fireside Chat — Quiz

No answers here — see [[Fireside Chat - Quiz - Answers]].

## Medium

**M1.** According to Ng, what is the single biggest difference between high-performing and low-performing agent-building teams?
A. Access to more GPUs
B. A disciplined error-analysis-and-evals-driven development process
C. Using a proprietary model instead of an open-weight one
D. Having more PhDs on the team

**M2.** Ng describes two different "best practice" modes for building agents. What determines which mode a team should be in?
A. The size of the company
B. The stage of the project — early-stage calls for quick-and-dirty prototyping, late-stage calls for rigorous evals/CI testing
C. Whether the agent uses tools or not
D. The programming language used

**M3.** What does Ng mean by a "verifiable task"?
A. Any task a human has previously completed
B. A task with an objective right/wrong answer that can often be automatically checked
C. A task that takes less than one hour
D. A task that only involves writing code

**M4.** Per the UPenn study Ng cites, what specific effect did AI chatbot use have on students?
A. Higher homework scores and higher closed-book exam scores
B. Lower homework scores and lower closed-book exam scores
C. Higher homework scores but lower closed-book exam scores (17% lower)
D. No measurable effect on either score

**M5.** What sandboxing strategy did Ng use for his own weekend coding-agent prototype to avoid needing to review its code by eye?
A. He restricted its tools to operate only inside one specific working directory
B. He required a second AI to approve every action before execution
C. He ran it only on weekends when no one else used the system
D. He disabled all of its tools entirely

## Hard

**H1.** Ng says intelligence is "jagged." In the context of this chat, what does that term specifically describe?
A. AI performance degrading unpredictably over the course of a single conversation
B. AI being remarkably good at some tasks and surprisingly bad at others that seem similarly difficult to humans
C. The uneven quality of different frontier labs' models
D. The variance in token cost across different providers

**H2.** Ng argues that benchmarking itself contributes to public over-optimism about AI's judgment-task abilities. What is the specific mechanism he describes?
A. Benchmarks are rigged by AI companies to look favorable
B. Benchmarks are much easier to build for verifiable tasks (clear right/wrong), so the field disproportionately benchmarks those, skewing perceived overall progress
C. Judgment tasks are never benchmarked because no one has tried
D. Benchmarks for judgment tasks always show AI underperforming humans

**H3.** When Yang raises the risk that agent-written code could cause an entire codebase to "collapse" over time even if individual functions work, what is the strongest counter-consideration Ng offers regarding human code review's own track record?
A. He says human-reviewed code is always more secure than AI-written code
B. He admits that despite rigorous review processes, his human engineering teams have still shipped buggy code and caused production outages
C. He says code review should always be mandatory regardless of stakes
D. He dismisses her concern as not applicable to real companies

**H4.** According to Ng, what is the real reason "vibe coding" tends to produce loopholes, security issues, and uncontrollable architectures?
A. AI-generated code is inherently less secure than human-written code
B. It happens specifically when the person prompting doesn't understand the underlying trade-offs being made, not because AI code itself is inherently flawed
C. Vibe coding always skips testing entirely
D. LLMs are incapable of writing secure code under any circumstances

## Very Hard

**V1.** A team claims their coding agent achieves 95% pass rate on an internal benchmark and concludes it is nearly ready to make autonomous architecture decisions without human input. Using Ng's verifiable-vs-judgment distinction, what is the strongest objection to this specific conclusion?
A. 95% is not high enough to be meaningful
B. A benchmark pass rate measures performance on a verifiable sub-task (does code run/pass tests); architecture decisions are a judgment task with no single right answer and no automatic grader, so strong verifiable-task performance doesn't establish judgment-task competence
C. The benchmark must be flawed if it reports 95%
D. Architecture decisions are actually verifiable tasks, so the conclusion is valid
