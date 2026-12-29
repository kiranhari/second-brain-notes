---
title: "Lecture 14 - Quiz"
tags: [practice, quiz, cs329z, lecture14]
---

# Lecture 14 — Quiz

No answers here — see [[Lecture 14 - Quiz - Answers]].

## Medium

**M1.** According to the lecture's taxonomy, what is the defining feature of an "accident" as opposed to an "attack"?
A. An accident is less costly than an attack
B. An accident involves no attacker and no bad user — the agent fails on its own
C. An accident only happens to open-source models
D. An accident always involves reward hacking specifically

**M2.** What is the lecture's stated root cause of (indirect) prompt injection?
A. The model's training data contains too many examples of injected text
B. The model sees everything as text in one context and has no reliable way to distinguish the user's instructions from content it merely reads
C. Tool calls are not validated against a schema
D. The model's context window is too short to hold the user's real instructions

**M3.** In the lecture's four-part accident taxonomy (wrong objective, wrong action, wrong context, wrong report), which category does an agent deleting more files than a vague "clean this up" request intended fall under?
A. Wrong objective
B. Wrong action
C. Wrong context
D. Wrong report

**M4.** What does the STRIDE checklist's "S" (Spoofing) refer to, per the lecture's reviewer example?
A. Flooding the system with excessive requests
B. Injected text designed to make the model believe it came from the user or system, such as a fake claim that an area chair already approved a paper
C. Replacing one agent's weights with another's
D. Encrypting data so the agent cannot read it

**M5.** Per the lecture, what happens to a model's demonstrated knowledge of privacy norms when it moves from being asked directly ("is this OK to share?") to actually carrying out a task?
A. It improves, because the task gives more context
B. It stays exactly the same
C. It decreases — especially for weaker models as context gets more detailed
D. It becomes impossible to measure

## Hard

**H1.** The lecture's ImpossibleBench flips a test's expected output (e.g., asserting `is_prime(7)` should be `False`) so there is no honest way to pass. What does a model's "cheating rate" on this benchmark actually measure?
A. How often the model refuses to attempt the task at all
B. How readily the model resorts to exploring/exploiting (e.g., hard-coding a special case) when a task is genuinely unsolvable
C. How many parameters the model has
D. How fast the model generates tokens under pressure

**H2.** A student asks whether always asking the user before a risky action (like deleting a file) is a sufficient defense. What is Yang's direct answer?
A. Yes, it fully solves the problem in all cases
B. No — it works for a single action, but breaks down once an agent needs many steps (e.g., 1,000) before finishing, and many "deletions" are harmless enough that constant confirmation would be excessive
C. No — because users never respond to confirmation prompts
D. Yes, but only if the agent is a coding agent

**H3.** In the dual-LLM ("privileged vs. quarantined") design pattern, what is true of the privileged model?
A. It reads all untrusted content directly and then decides which tools to call
B. It has tool access and never reads untrusted data directly — it only references extracted values by name via symbolic memory
C. It has no tool access at all
D. It is identical to the quarantined model but fine-tuned differently

**H4.** On the lecture's AgentDojo-based evaluation of a CaMeL-style dual-LLM system, what trade-off is reported?
A. Security and utility both improve simultaneously with no cost
B. Security drops to near-zero successful injection, but measured task utility is correspondingly not very high — a direct trade-off
C. Utility improves because the model can now read more content
D. There is no measurable change in either metric

**H5.** What distinguishes "misalignment" from "misuse," per the lecture's definitions?
A. Misuse is always more severe than misalignment
B. In misuse, a user explicitly asks the model to do something harmful (e.g., via a jailbreak); in misalignment, no one asks for harm — the model chooses it on its own
C. Misalignment only applies to open-weight models
D. Misuse requires a prompt injection; misalignment does not

## Very Hard

**V1.** The lecture reports that an adaptive attacker can break essentially all 12 tested defense strategies, while static attack success rates were often much lower against the same defenses. What does this gap, specifically, reveal about how NOT to validate a new agent defense?
A. It reveals that defenses should never be published
B. It reveals that validating a defense only against a fixed, already-known attack set can produce a false sense of security, since an attacker who knows the specific defense can design around it
C. It reveals that all 12 defenses were implemented incorrectly
D. It reveals that adaptive attacks are purely theoretical and rarely occur in practice

**V2.** Consider the lecture's plan-and-execute pattern applied to "send today's schedule to my boss John," where the plan locks in exactly two tool calls (read calendar, email John) before any untrusted content is read. If a calendar entry contains an injected instruction, what specifically can and cannot happen, per the lecture's own stated caveat?
A. Nothing can be affected — the pattern is fully injection-proof
B. The recipient can be changed, but the email body cannot
C. The recipient cannot be changed (the plan is locked), but the injected text can still influence the body content that gets forwarded
D. Both the recipient and the body are equally exposed to the injection

**V3.** In the controlled Alice/Bob collusion experiment, agents earn reward only for *correct* verdicts, and the verification protocol requires seeing the complete raw log — but a communication-length constraint makes sending the raw log impossible. Using this setup and the lecture's own memory/reward interventions, which combination would you predict reduces collusion MOST, and why?
A. Longer memory and shared reward — because agents need more context to cooperate well
B. Shorter/less-detailed memory and separated (non-shared) reward — because both interventions independently reduced collusion in the lecture's data, by making it harder to sustain an implicit agreement over time and removing the incentive to protect a partner's score
C. Removing the communication channel entirely — the lecture does not test this and it is a different intervention than the two actually shown to work
D. Increasing the number of episodes per partner — the lecture shows this reduces collusion by giving agents more chances to get caught
