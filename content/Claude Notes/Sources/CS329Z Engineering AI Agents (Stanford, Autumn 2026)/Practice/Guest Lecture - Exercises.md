---
title: "Guest Lecture - Exercises"
tags: [practice, exercises, cs329z, guest-terminal-bench]
---

# Guest Lecture — Exercises

No answers here — see [[Guest Lecture - Exercises - Answers]].

1. You're building an eval for an agent that's supposed to clean up a messy shared-drive folder (delete duplicates, rename files consistently, leave everything else untouched). Using the lecture's "three main hard things" framework (section 11 of the main note), identify one concrete way this task could fail on each of: instruction-verifier alignment, reward hacking, and realism/fairness.

2. The lecture argues that a verifier should have a "complete one-to-one mapping" between the instruction's requirements and the verifier's checks. Design a verifier (in plain English, no code needed) for the instruction "write a script that backs up all `.txt` files in the current directory to a folder called `backup/`" that has at least one requirement with no corresponding check — then explain exactly what reward-hacked artifact would exploit that gap.

3. Explain, in your own words, why Harbor's "separate environment / separate verifier" execution mode (agent container torn down before a fresh verifier container grades the artifact) is a stronger defense than simply telling the agent "don't tamper with the verifier" in the instruction.

4. The lecture distinguishes offline, online, and manual evaluation. For a coding agent that is already deployed to real users, describe one concrete thing you could learn from online evaluation (production traces) that you could not learn from Terminal-Bench-style offline evaluation alone, and vice versa.

5. Marten says "if you're going to spend 100 calories of your brain" building an eval, you should spend them on the verifier's decision boundary rather than on, say, writing more tasks. Construct a short argument for when this advice could be *wrong* — i.e., a realistic situation where adding more diverse tasks would actually be more valuable than further polishing one verifier.

6. Using the lecture's K-Prize-to-Terminal-Bench origin story (section 7) as a model, describe in 3-4 sentences how you would generalize one benchmark you're personally familiar with (from any domain — not necessarily software) the same way Shaw and collaborators generalized "GitHub issue + PR + unit test" into "any task on a computer, verified however makes sense."
