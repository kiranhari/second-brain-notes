---
title: "Guest Lecture - Quiz"
tags: [practice, quiz, cs329z, guest-terminal-bench]
---

# Guest Lecture — Quiz

No answers here — see [[Guest Lecture - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the core reason the terminal (bash) is a uniquely good interface for language-model agents?
A. Terminals are faster to render than graphical interfaces
B. Language models take text as input and output, and the terminal is text-based while letting you invoke arbitrary programs
C. Terminals have built-in safety sandboxing that GUIs lack
D. Terminal commands are shorter than natural-language instructions, which reduces token cost

**M2.** In Harbor's standard vocabulary, what is a "trial"?
A. A set of tasks that all measure specific capabilities
B. A single attempt at a task (e.g., one agent/model combination run once on one task)
C. The logic that grades performance on a task
D. The complete record of every tool call and message in an attempt

**M3.** Per the lecture, what are the lecture's three main hard problems in writing agent tasks?
A. Writing the instruction, writing the environment, and writing the tests
B. Aligning the instruction and verifier, preventing reward hacking, and making the task realistic/fair/interesting
C. Choosing the right model, the right agent harness, and the right sandbox provider
D. Picking a benchmark name, a license, and a contribution policy

**M4.** What does the lecture recommend regarding internet access in a task's environment?
A. Always give agents full internet access, since realism matters most
B. Never give agents internet access, since it is always unsafe
C. Treat it as a genuine trade-off — the open internet is non-static, risks contamination, and raises safety questions
D. Internet access is irrelevant because Terminal-Bench tasks never involve networking

**M5.** What is the purpose of an Oracle solution in a Harbor task, per the lecture?
A. It is the only way an agent is allowed to pass the task
B. It is a scripted, non-model agent that executes the actual correct solution, used to validate that the task and verifier are correctly configured
C. It replaces the need for a verifier entirely
D. It is a hint given to the agent before the agent begins

## Hard

**H1.** A task's instruction says "clean up the log files in /var/log," and its verifier only checks "the total size of files in /var/log is smaller than before." Based on the lecture's instruction-verifier-alignment principle, what is the most likely consequence?
A. Nothing — smaller total size is always equivalent to "cleaned up"
B. An agent could pass by deleting unrelated, non-log files or truncating logs destructively, satisfying "smaller size" without doing what "clean up the log files" actually intended
C. The verifier would simply fail to run, since it has no access to a before/after comparison
D. This is actually a good example of perfect instruction-verifier alignment

**H2.** According to the lecture, why does Harbor's "separate environment / separate verifier" execution mode tear down the agent's container before the verifier ever runs?
A. To save on cloud infrastructure costs by freeing resources early
B. To prevent the agent from leaving a running process that could tamper with or interfere with the verification step
C. Because agents are not allowed to use more than one container under any licensing agreement
D. To make trajectories shorter and therefore cheaper to store

**H3.** A task-maintenance team notices that a new, more capable model is failing an older benchmark's verifier even though manual inspection shows its solution is actually correct. Per the lecture's versioning discussion, what is the appropriate fix, and what does it NOT require?
A. Delete the task entirely; this does not require any further action
B. Patch the verifier to correctly credit the new, valid solution path; this does not require re-running the already-collected agent trials from scratch, since you can re-grade existing trajectories against the patched verifier
C. Re-run every agent that has ever attempted the benchmark from scratch, since any verifier change invalidates all prior results
D. Nothing can be done; the benchmark must be retired once this happens

**H4.** Based on the K-Prize-to-Terminal-Bench origin story, what was the key generalizing insight that led from SWE-bench-style competition tasks to Terminal-Bench?
A. SWE-bench tasks were too easy and needed harder unit tests
B. Questioning why a task had to be a GitHub repo/issue/PR/unit test at all, rather than any verifiable task on a computer
C. SWE-bench was replaced because it ran too slowly on cloud infrastructure
D. Terminal-Bench was built specifically to avoid using Docker, unlike SWE-bench

## Very Hard

**V1.** The lecture states that "preventing reward hacking is a game that is probably never-ending," and separately that models may eventually find "arbitrary zero-day exploits in infrastructure." Combining these two claims with the lecture's semantic-versioning system, what is the most accurate description of how Terminal-Bench is designed to handle this reality?
A. It assumes reward hacking can eventually be eliminated completely through a sufficiently clever one-time verifier redesign
B. It is designed around the assumption that verifiers will need ongoing patching as new reward hacks are discovered, with infrastructure (semantic versioning, re-grading without re-running agents) built specifically to make that ongoing patching cheap rather than to prevent the need for it
C. It relies entirely on the agent's own self-reported honesty to avoid reward hacking
D. It avoids the problem by never publishing which tasks exist, so agents cannot target them

**V2.** A student in the Q&A asks about generating evals purely from observing a human doing office work (e.g., a dental-office front desk). Based on Marten's answer, what is the specific limitation of using a single observed example (of a person doing a task correctly or incorrectly) to build a verifier, and why does this matter more for verifiers than for instructions?
A. There is no limitation — a single observed example is sufficient to build a perfect verifier
B. A single observed example gives you only one data point, but a good verifier needs to correctly classify the whole space of possible outcomes (many ways to succeed or fail), not just the one observed case — this matters especially for verifiers because a flawed decision boundary mis-grades every one of potentially thousands of future trials run against it
C. The limitation only applies to instructions, not verifiers, which can always be derived perfectly from one example
D. Observed examples are only useful for writing environments, never for instructions or verifiers
