---
title: "Guest Lecture - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, guest-terminal-bench]
---

# Guest Lecture — Quiz — Answers

See the questions in [[Guest Lecture - Quiz]].

## Medium

**M1. Answer: B**
Marten states the insight directly: "bash is the one tool to rule them all... language models take text as input and output, and the terminal is just text-based. And you can call arbitrary programs from the terminal and execute arbitrary code." (A) is not a claim the lecture makes and is not generally true. (C) is false — the lecture discusses sandboxing as something Harbor's infrastructure must add on top, not something terminals inherently provide. (D) inverts the point — natural language is the input *to* the model, which then outputs terminal commands; the lecture never claims token-cost savings as the motivating reason.

**M2. Answer: B**
"A trial is a single attempt on a task... doing Cloud Code with Opus 5.5 on that task would be considered a single trial." (A) describes a benchmark. (C) describes a verifier. (D) describes a trajectory.

**M3. Answer: B**
Marten states this explicitly: "the three main hard things to do in writing agent tasks are aligning the instruction and the verifier and preventing reward hacking... and then making the task realistic, fair, and interesting." (A) lists task *components*, not the hard *problems* in designing them. (C) and (D) are not named anywhere in this framing.

**M4. Answer: C**
The lecture explicitly frames internet access as a trade-off with three named costs: the internet is non-static (different every run), creates contamination risk, and raises safety concerns (the "German message board" example). (A) and (B) are both too absolute for what the lecture actually argues; (D) is false — several Terminal-Bench tasks discussed involve networking/infrastructure.

**M5. Answer: B**
"The Oracle agent actually just is the solution here. So the agent, it's an agent, but it's not a model-based agent. It's just executing the solution." It exists to validate ("verify that your verifier works correctly, and your environment is configured correctly"), not to be the only valid path (A is false — real agents can solve the task differently), not to replace verifiers (C is false — the Oracle is graded *by* the verifier like any other agent), and it is distinct from a hint, which the lecture separately mentions as a different QA technique (D is a different concept mentioned nearby but not what an Oracle is).

## Hard

**H1. Answer: B**
This is a direct instance of the instruction-verifier misalignment problem: "smaller total size" is a loose proxy for "cleaned up" that has no requirement that only log-related cleanup actually occurred, so an agent can satisfy the letter of the check (smaller size) via a destructive or irrelevant action (deleting non-log files, or truncating logs in a way that loses needed data) that violates the evident intent of "clean up the log files." (A) wrongly asserts equivalence; (C) is a fabricated technical claim with no basis in the lecture; (D) is the opposite of correct — this is a textbook example of *misalignment*, not alignment.

**H2. Answer: B**
"The agent cannot leave any processes running in the container that would mess with the verifier... because agent code can be an artifact, you also have to protect against arbitrary code execution in the verifier itself." The mechanism's explicit purpose is preventing tampering/interference, not cost savings (A), licensing (C, never mentioned), or storage size (D, never mentioned).

**H3. Answer: B**
This matches the lecture's semantic-versioning discussion directly: a verifier-only patch ("you could go in and you could just update the verifier and patch a reward hack... take existing agent trials, and then just regrade those without having to run the expensive part, which is actually running the agents in the environment") is exactly designed for this situation — a false negative on the verifier side, fixable by re-grading, not re-running. (A), (C), and (D) all contradict this explicit design goal of avoiding unnecessary re-runs.

**H4. Answer: B**
Shaw states this directly: "we started to ask questions like, why does this have to be a GitHub repo? Why does this have to be a GitHub issue and a pull request and unit test?... what's the most general version of an agent's task on a computer?" (A), (C), and (D) are all fabricated details not present in the origin story as told in the lecture.

## Very Hard

**V1. Answer: B**
The lecture explicitly frames reward hacking as permanent ("never ending... models can find arbitrary 0-day exploits... there's only so much you can do") rather than solvable once, and separately builds semantic versioning specifically so that a verifier patch can re-grade *existing* trial data without re-running agents from scratch — i.e., the infrastructure is designed to make the *ongoing* cost of patching low, not to claim the underlying problem can ever be fully eliminated. (A) contradicts the lecture's explicit "never-ending" framing; (C) and (D) are not proposed anywhere in the lecture and would not address the stated problem (capability-driven exploit discovery) at all.

**V2. Answer: B**
Marten's answer is precise on this point: "even by observing someone doing the task correctly or incorrectly, it's like you have this one data point for your classifier. And to create a good verifier, you actually want to imagine all those different data points and draw the right decision boundary." He contrasts this with instructions, which are comparatively easier to derive from a single observation ("from observation, you can usually get the instruction... you can maybe get a partial snapshot of what the environment is"), explaining why the limitation he flags applies with particular force to verifiers specifically — a flawed verifier's decision boundary silently mis-grades every one of potentially thousands of trials later run against it, unlike a loosely-specified instruction, which at least remains visible and inspectable. (A), (C), and (D) all contradict this reasoning.
