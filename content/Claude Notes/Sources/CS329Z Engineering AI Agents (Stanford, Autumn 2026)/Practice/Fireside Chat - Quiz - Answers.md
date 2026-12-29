---
title: "Fireside Chat - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, fireside-chat]
---

# Fireside Chat — Quiz — Answers

## Medium

**M1. B.** Ng states this directly: "the one biggest difference between high-performing, less high-performing teams is... the team's ability to drive a very disciplined error analysis and evals-driven development process." Compute access (A), model choice (C), and team credentials (D) are not the differentiator he names.

**M2. B.** Ng explicitly ties process choice to project stage: early-stage projects need quick-and-dirty prototyping; late-stage projects need rigorous evals and CI regression testing — and mastering the transition between the two is, in his words, one of the hardest things to learn. Company size (A), tool use (C), and language (D) are not the axis he describes.

**M3. B.** A verifiable task has an objective right/wrong answer that can often be checked automatically — Ng's examples are writing code and proving math theorems. Prior human completion (A), time limits (C), and "only code" (D) are not the defining property.

**M4. C.** The UPenn study Ng cites found higher homework scores but 17% lower closed-book final exam scores among chatbot-using students — the core evidence behind his "cognitive offloading" claim. A and B invert or flatten the actual finding; D contradicts the cited result entirely.

**M5. A.** Ng restricted his coding-agent prototype's tools to operate only inside one specific working directory, creating a hard, deterministic sandbox that made certain damage structurally impossible regardless of the model's behavior — not a second-AI approval gate (B), a scheduling restriction (C), or disabling tools entirely (D), which would make the agent useless.

## Hard

**H1. B.** "Jagged" intelligence describes AI being remarkably capable at some tasks and surprisingly weak at others that seem comparably hard to a human observer — the core justification for why humans shouldn't assume broad competence just because AI excels at one category (verifiable tasks). It is not about within-conversation degradation (A), inter-lab variance (C), or cost (D).

**H2. B.** Ng's specific mechanism: benchmarks are far easier to construct for verifiable tasks (objective right/wrong), so the field disproportionately benchmarks those — meaning published benchmark trends systematically overrepresent AI's true overall progress, since judgment-task progress is both harder to achieve and harder to even measure. A, C, and D are not claims Ng makes; in fact some judgment-task benchmarking does exist, it's just harder and rarer.

**H3. B.** Ng concedes that despite his teams' best efforts and rigorous processes, they have still "sometimes ship[ped] buggy code" and caused production outages — using this to argue that the bar for AI-written code shouldn't be "provably perfect," since human-reviewed code was never perfect either; comparable guardrails (testing, CI/CD, sandboxing), not perfection, are the realistic standard on both sides. A, C, and D misstate or overstate his actual position.

**H4. B.** Ng's explicit formulation: "vibe coding" is almost always followed by "without understanding" on his team — the real driver of bad outcomes is the human prompter not understanding the trade-offs available (database choice, security vs. latency vs. maintainability), not something inherent to AI-generated code itself. A, C, and D overstate or misattribute the cause Ng actually names.

## Very Hard

**V1. B.** A benchmark pass rate is a measurement of performance on a verifiable sub-task (the code runs, the tests pass) — it says nothing about the team's or model's ability to make judgment calls (architecture trade-offs, priority decisions) where no single right answer or automatic grader exists, exactly the gap Ng spends most of the chat insisting is "bigger than most people appreciate." A arbitrarily anchors on a threshold number without engaging the actual distinction; C assumes a flaw with no basis; D is factually backwards — architecture decisions are squarely the kind of judgment task Ng repeatedly contrasts with verifiable ones.
