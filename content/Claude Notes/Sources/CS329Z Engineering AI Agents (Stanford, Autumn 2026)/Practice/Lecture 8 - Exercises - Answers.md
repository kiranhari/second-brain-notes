---
title: "Lecture 8 - Exercises - Answers"
tags: [practice, exercises, answers, cs329z, lecture8]
---

# Lecture 8 — Exercises — Answers

See the questions in [[Lecture 8 - Exercises]].

## 1. Small PR review: single agent or multi-agent?

This should be a **single agent**, not a multi-agent system. Justification, directly from the lecture's guidelines: the steps (read the diff, check style, run tests, scan for security issues) are **highly dependent on shared context** — a security issue often only makes sense in light of the same code the style checker just looked at, and a 50-line PR is small enough that there's no real parallelizable decomposition to exploit. The lecture's rule is explicit: "you should prefer a single agent system when the steps are highly dependent on one another... if the work is tightly coupled... it's probably helpful just to keep the context and just keep working on it with a single agent." Splitting this into a style agent, a test agent, and a security agent would mean reloading the same 50-line diff into three separate contexts (extra cost, per the lecture's cost slide) for a task that one agent could hold in its head at once — exactly the "if one agent already meets your standards... you're really just adding complexity" case.

## 2. Handoff vs. agent-as-tool for customer support

**Handoff version**: the triage agent reads the user's message, decides it's a billing question, and **hands off** — the full conversation history (including anything the user already said to the triage agent) transfers to the billing-specialist agent, which now owns the conversation. From the user's perspective, nothing visibly changes except perhaps a changed tone/vocabulary — their next message goes straight to the billing agent, which already has full context and can act immediately without asking the user to repeat themselves.

**Agent-as-tool version**: the triage agent stays in charge of the entire conversation. When it decides billing expertise is needed, it calls the billing agent **as a tool** with a bounded input (e.g., just "user's account ID + a one-line description of the billing question"), gets a report back, and then relays an answer to the user itself, in its own voice. From the user's perspective, they are always talking to the same (triage) agent — it may feel slower (the triage agent has to synthesize the billing agent's answer into its own reply) but more consistent, and the billing agent never sees the raw conversation history, only the bounded input it was given.

The concrete difference the user would notice: in handoff, you might perceive a "transfer" (similar to a human support transfer); in agent-as-tool, you never notice a transfer at all — one agent appears to answer everything, even though a specialist did some of the work behind the scenes.

## 3. An expectation-failure scenario

Two agents, Agent A and Agent B, are each assigned a different feature on the same shared file `config.py`: A is adding a new `TIMEOUT_SECONDS` constant near the top of the file; B is adding a new `parse_config()` function later in the same file. They coordinate only through a group chat with isolated worktrees (exactly CooperBench's setup). A announces: "I'll add the constant at the top of `config.py`, right after the imports." B, trusting this claim, writes `parse_config()` to reference `TIMEOUT_SECONDS` directly, assuming it will already exist in the merged file. However, A's own edit silently fails (e.g., its tool call to the file errored, or it edited a stale cached copy of the file from before B's own edits landed) — but A never re-checks or reports the failure, since nothing in its harness forces it to verify its own claim after the fact. When B's branch is merged, `parse_config()` references a constant that was never actually added, and the failure is only caught at integration time, not during either agent's own execution — exactly the lecture's point that with isolated worktrees, "there is no way for the agent to validate that the other agent did the work that it claimed it did."

## 4. A message-board protocol for a 3-agent research swarm

Minimal fields per message: `sent_from`, `sent_to` (an agent name, a role, or "all"), `message_type` (one of `finding`, `claim_to_verify`, `verified_result`, `draft_section`, `status`), and `content`.

- **web-search agent** subscribes to: messages of type `status` addressed to it (new research questions to go find sources for) — it doesn't need to see fact-checker or writer internal chatter.
- **fact-checker agent** subscribes to: messages of type `finding` from the web-search agent (anything it finds becomes something to verify) — this is the agent most dependent on message-board traffic, since its whole job is reacting to others' output.
- **writer agent** subscribes to: messages of type `verified_result` only — specifically *not* raw `finding`s, so that the writer never incorporates an unverified claim into the draft. This subscription boundary is itself the coordination mechanism that would prevent a documented MAST-style "task verification" failure (an unverified claim slipping straight into the final output) without needing any extra enforcement code — the writer architecturally cannot see anything it hasn't been told is verified.

## 5. Two harness-level interventions against conformity

**Intervention 1 — assign explicit, distinct lenses/constraints per agent instead of an open-ended prompt.** Mechanism: the lecture's observed conformity ("over half the agents decided to either build ray tracers or self-hosting compilers") happened under a fully open-ended instruction ("each individually create something impressive"), which collapses every agent onto the same high-probability completion given identical model priors. Forcing agent 1 to build something using only a specific constrained toolset, agent 2 to target a specific unusual domain, and agent 3 to work under a specific stylistic constraint removes the shared "default best answer" all agents would otherwise converge on — it doesn't rely on the model choosing to diversify, it removes the condition (identical unconstrained prompt) that produces convergence in the first place.

**Intervention 2 — sample at a higher temperature or with verbalized-sampling-style prompting, and reject/re-roll near-duplicate outputs across agents before they commit to a plan.** Mechanism: the lecture notes that "there's a lack of diversity of thought in models" even on strictly open creative-writing tasks (the "time is a river" metaphor example), which is a property of how these models sample, not just of agent coordination — so a coordination-layer fix (comparing agents' chosen branch names or initial plans against each other, and forcing a re-roll on exact or near-duplicates, as literally happened with the "18 of 30 agents picked the identical branch name" finding) treats the symptom the harness can actually observe (duplicate names/plans) directly, rather than hoping sampling alone fixes it.

## 6. Best orchestration pattern for a distributed-fuzzing swarm

**Independent** is the best fit here. Justification: the task description itself states "no shared state needed until a final report" — by the lecture's own definition, independent orchestration is exactly "you just have a task, you give it to a bunch of different agents... they aren't able to communicate with one another, but then, at the end, you do some sort of aggregation." Since each agent fuzzes a *different* part of the codebase, there's no overlapping work to duplicate and no real-time coordination need, which is precisely the condition under which independent's biggest weakness (no cross-pollination between agents) doesn't cost you anything.

The one predictable drawback: the lecture is explicit that independent agents "aren't able to communicate with one another on what they're doing," so you lose any benefit from one agent's partial finding (e.g., "function X calls into a shared library with a known-risky pattern") informing another agent fuzzing a different-but-related part of the codebase — a decentralized swarm with a lightweight shared message board would catch cross-cutting vulnerability patterns that purely independent fuzzing agents, by design, cannot see until the very end.
