---
title: "Lecture 5 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture5]
---

# Lecture 5 — Quiz — Answers

See the questions in [[Lecture 5 - Quiz]].

## Medium

**M1. B** — Whether the control flow lives in your program's code or inside the model's own decisions.
- A is wrong: model size is unrelated to the workflow/agent distinction; both can use any size model.
- C is wrong: agents are defined by the model deciding to call tools, not by the absence of tools in workflows — workflows can and do call tools (and models), just on a fixed schedule.
- D is wrong: both workflows and agents can be optimized (e.g., with DSPy's optimizers) — optimizability is not what distinguishes them.

**M2. B** — The strict input/output contract — what the language model sees and must produce.
- A is wrong: signatures have nothing to do with cryptographic hashing or verification.
- C is wrong: signatures are a software abstraction, unrelated to hardware.
- D is wrong: that describes something closer to an optimization pipeline's configuration, not what a signature itself defines.

**M3. A** — It converts a signature into a prompt and parses the model's response back into a structured prediction, deterministically.
- B is wrong: the lecture explicitly states this conversion is deterministic, not done via another LLM call.
- C is wrong: storing optimized weights is unrelated to the adapter's role; adapters handle prompt formatting and response parsing.
- D is wrong: graph visualization is a LangGraph feature, unrelated to DSPy adapters.

**M4. C** — A shared object that nodes read from and write to throughout the graph's execution.
- A is wrong: state is actively read/written throughout execution, not just logged at the end.
- B is wrong: that describes execution tracking, not what state itself is.
- D is wrong: state is explicitly shared across the whole graph, not siloed to one node.

**M5. B** — It automatically retries the failed activity a set number of times before continuing.
- A is wrong: the demo showed only the specific failing activity (picking an emoji) being retried, not the entire workflow restarting from scratch.
- C is wrong: the demo showed automatic retries, not a manual-approval gate.
- D is wrong: the demo explicitly showed the activity eventually succeeding after retries, not being silently skipped.

## Hard

**H1. B** — Only the instruction/prompt text was rewritten; no weights were changed and no in-context examples were added in this run.
- A is wrong: Ryan explicitly contrasts this with weight optimization, which DSPy can also do but did not do here — this run only rewrote the prompt.
- C is wrong: the lecture is explicit that the 100% figure is measured on the same held-out test set, with train/dev/test discipline maintained.
- D is wrong: the metric (exact match on date, start time, duration) stayed fixed throughout; only the instruction changed.

**H2. B** — The model is only shown the field's name and type; it has no mechanism to surface information that doesn't correspond to a declared field.
- A is wrong: no such field-count cap is mentioned in the lecture.
- C is wrong: the limitation applies to signatures generally, regardless of which module (Predict or ChainOfThought) processes them — modules don't change what fields exist.
- D is wrong: DSPy does not auto-detect or auto-create new fields; the lecture is explicit that you are "limited to the signature" as written.

**H3. C** — Mini-SWE-agent starts a fresh terminal for every call (via subprocess.run), while OpenHands maintains a persistent terminal across calls.
- A is wrong: this reverses the actual lecture description — mini-SWE-agent is the stateless one, OpenHands the persistent one.
- B is wrong: the lecture explicitly contrasts these as different design choices, not identical ones.
- D is wrong: OpenHands does execute shell/tool commands; its distinguishing feature is the event-log context model and persistent terminal, not an absence of execution.

**H4. A** — Observability tools surface problems to a human to fix; reliability tools additionally self-heal the system automatically.
- B is wrong: the distinction Ryan draws is conceptual/behavioral, not tied to specific frameworks like LangGraph or DSPy.
- C is wrong: no cost comparison is made in the lecture; the distinction is about what the tooling does, not what it costs.
- D is wrong: Ryan's framing is "it's automatically handling it... and then you look at it later" — human review still happens eventually, it's just not required in the moment.

**H5. B** — A routing function checks whether the state contains a complete event (name, date, start time); if so it routes to pick_emoji, otherwise straight to end.
- A is wrong: the routing is a deterministic Python function checking state, not randomness.
- C is wrong: the lecture explicitly shows the email with no real event (the OpenRouter-credits email) routing straight to end, skipping pick_emoji entirely.
- D is wrong: the whole point of a conditional edge is that the graph decides automatically, without manual per-run user intervention.

## Very Hard

**V1. B** — The optimizer may learn to make the model echo input substrings verbatim to satisfy the metric, without actually producing correct structured output — a Goodhart-style exploit of the metric rather than a genuine improvement.
- A is wrong: a loosely-specified metric like this is not syntactically invalid; it would run, just poorly aligned with the real goal.
- C is wrong: substring-matching leniency is exactly what makes it *more* exploitable, not safer — it's easier to satisfy without genuinely extracting correct structured data.
- D is wrong: the lecture gives no reason to believe GEPA specifically is immune to metric exploitation; Ryan's own "Starfleet captain" anecdote shows optimizers in general can exploit or land on strange solutions when chasing a score.

**V2. B** — It shows that a fixed workflow, with no model-driven decision-making about next steps, can achieve very high performance — undercutting the assumption that more "agentic" control automatically means better results.
- A is wrong: the point is not that agents are obsolete, but that workflows are not inferior by default — the lecture never argues agents should never be used.
- C is wrong: AlphaCode2 is cited as evidence for a general design principle (workflows aren't inherently worse), not as a claim limited to programming competitions.
- D is wrong: AlphaCode2 is not a DSPy or LangGraph system at all; it's cited as an independent example of workflow-style design succeeding.

**V3. B** — Meta-Harness was optimized specifically for TerminalBench tasks, while Claude Code is designed for general-purpose use across many different tasks, not tuned to one benchmark.
- A is wrong: no claim about relative model size is made; the caveat is about benchmark-specific tuning, not model scale.
- C is wrong: peer review status of the benchmark is not the reason given in the lecture.
- D is wrong: Claude Code clearly supports tool use (it's a coding agent); this is not the stated reason for the comparison being unfair.

**V4. C** — The non-deterministic, thread-pool-based execution can violate the replay/determinism guarantees the system relies on, risking silent hangs or inconsistent replay behavior rather than a clean error.
- A is wrong: durable-execution systems like Temporal generally require the developer to write deterministic workflow code; they do not magically auto-detect and fix arbitrary non-determinism with zero risk.
- B is wrong: determinism requirements in these systems apply to workflow-level execution generally, not just network calls specifically.
- D is wrong: the risk comes from the non-deterministic local execution pattern itself (threading), independent of whether an external API is also involved.

**V5. C** — It is done deterministically — meaning the prompt text for a given signature is fully reproducible and auditable without needing to re-run any model, which is precisely what lets you "show me the prompt" and debug exactly what was sent.
- A is wrong: the lecture states plainly that this conversion does not involve any model call at all, cached or otherwise — it's pure formatting logic.
- B is wrong: no such complexity-based switching is described; the conversion mechanism is uniform.
- D is wrong: nondeterminism in signature-to-prompt conversion would undermine, not support, the lecture's own "show me the prompt" debugging philosophy — reproducibility is the point, not diversity.
