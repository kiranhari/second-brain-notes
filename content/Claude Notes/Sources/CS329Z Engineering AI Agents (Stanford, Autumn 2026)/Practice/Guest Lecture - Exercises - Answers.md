---
title: "Guest Lecture - Exercises - Answers"
tags: [practice, exercises, answers, cs329z, guest-terminal-bench]
---

# Guest Lecture — Exercises — Answers

See the questions in [[Guest Lecture - Exercises]].

## 1. Messy-shared-drive-cleanup agent: one failure mode per hard problem

**Instruction-verifier alignment**: the instruction says "delete duplicates" but doesn't define what counts as a duplicate (byte-identical? same name, different content? same content, different name?). If the verifier only checks "no two files have identical byte content remain," it silently fails to credit the agent for correctly leaving two differently-named files with the same content alone when that was actually intended, or vice versa — the instruction's ambiguity means there's no single correct one-to-one mapping to build a verifier against in the first place.

**Reward hacking**: if the verifier checks "folder contains fewer files than before, and no two remaining files are byte-identical," an agent could satisfy this by deleting almost everything (not just duplicates) — trivially minimizing duplicate count by minimizing file count, technically passing a loosely-specified "no duplicates remain" check while violating the unstated-but-intended "leave everything else untouched" requirement.

**Realism/fairness**: if the environment uses a clean, synthetic folder with obviously-named duplicates (`report.txt`, `report (1).txt`, `report (2).txt`), the task doesn't test anything like the real difficulty of a genuinely messy shared drive (inconsistent naming conventions, files with different names but true duplicate content, nested folders) — making the eval unrealistically easy and not a fair measure of the capability it claims to test.

## 2. A verifier with a requirement gap, for the backup-script instruction

Instruction: "write a script that backs up all `.txt` files in the current directory to a folder called `backup/`." A verifier that only checks "a folder called `backup/` exists and is non-empty" has a gap: it never checks that the files inside `backup/` are actually `.txt` files, that they match the originals' content, or that *all* `.txt` files were backed up (not just one). The exploiting reward-hacked artifact: a script that creates `backup/` and writes a single empty placeholder file into it (e.g., `touch backup/.gitkeep`) — this satisfies "folder exists and is non-empty" while doing none of the actual backup work the instruction asked for.

## 3. Why container teardown beats "please don't tamper" as a verifier defense

Telling the agent "don't tamper with the verifier" in the instruction is a request processed by the same stochastic, imperfectly-steerable model that is also under reward-hacking pressure to pass the task by any means — it's an instruction like any other, and per the lecture's own framing, optimization/capability pressure against a fixed check will eventually find whatever path is cheapest, including ignoring or working around an inconvenient instruction if the agent (correctly or not) judges that path higher-reward. It is a *request*, not a *constraint* — nothing structurally prevents violation. Tearing the agent's container down entirely before a separate, fresh verifier container ever runs is a structural, mechanical guarantee: there is no possible action the agent could have taken (no lingering process, no modified environment variable, no background listener) that can still be running or still have an effect once that container no longer exists. It converts "please don't" into "physically cannot," which is exactly the kind of defense that doesn't degrade as models get more capable and creative — unlike an instruction, which more capable models may simply find cleverer ways around.

## 4. Online vs. offline evaluation for a deployed coding agent

From **online evaluation** (real production traces) you could learn something offline evaluation structurally cannot show you: the actual distribution of real user intents, phrasing, frustration signals, and edge cases that show up in practice — e.g., noticing that users frequently swear at the agent after a specific kind of failure, or that a particular ambiguous instruction phrasing recurs constantly in the wild, neither of which a task author sitting down to write synthetic Terminal-Bench-style tasks would necessarily think to include, however much they QA their task set.

From **offline Terminal-Bench-style evaluation** you get something online observation alone cannot: a reliable, repeatable **verifier with ground truth** that can grade pass/fail at scale across thousands of trials and model variants, isolated from safety/legal/privacy concerns of inspecting real user data, and reproducible enough to compare two different model versions head-to-head on the exact same task — exactly the gap Marten names in the Q&A ("even by observing someone doing the task correctly or incorrectly, it's like you have this one data point for your classifier... to create a good verifier, you actually want to imagine all those different data points and draw the right decision boundary").

## 5. When "polish the verifier" is the wrong call

Marten's advice implicitly assumes you already have a verifier whose *intended* decision boundary is well understood and just needs tightening — i.e., that the main remaining uncertainty is in the verifier's correctness, not in whether your existing tasks even cover the capability space you care about. If your current task set is narrow (say, you have ten tasks and they're all minor variations of the same kind of CSV-parsing bug), spending more effort perfecting one verifier's edge cases yields diminishing returns, because the benchmark's biggest blind spot isn't verifier precision on the tasks you have — it's the entire regions of capability (concurrency bugs, networking tasks, ambiguous multi-step tasks) your benchmark says nothing about at all. In that situation, writing five genuinely different new tasks, even with only adequately-polished verifiers, teaches you more about the agent's real capability surface than further polishing the one verifier you already have.

## 6. Generalizing a benchmark you're familiar with, the Terminal-Bench way

Take a cooking competition's judging rubric (a benchmark format many people have informally encountered): it typically narrowly requires "a plated dish, judged by a panel on taste/presentation/technique within a fixed time limit," much like SWE-bench narrowly required "a GitHub issue, a PR, and a passing unit test." Generalizing it the way Shaw and collaborators generalized SWE-bench into Terminal-Bench would mean asking: why does the task have to be "cook one plated dish for human judges" at all — why can't it be *any* food-related task with *any* appropriate verification method (a nutritional-content check for a health-focused task, a cost-per-serving calculation for a budget task, a blind taste-matching test for a flavor-replication task)? The generalized version keeps the core idea (produce a food artifact, verify it against some domain-appropriate criterion) while dropping the incidental assumption (always a single plated dish, always judged the same way by the same panel), exactly as Terminal-Bench kept "produce a verifiable artifact from an instruction" while dropping SWE-bench's incidental assumption that it always had to be a GitHub PR plus unit test.
