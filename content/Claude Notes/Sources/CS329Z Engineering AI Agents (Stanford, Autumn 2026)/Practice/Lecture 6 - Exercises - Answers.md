---
title: "Lecture 6 - Exercises - Answers"
tags: [practice, exercises, answers, cs329z, lecture6]
---

# Lecture 6 — Exercises — Answers

See the questions in [[Lecture 6 - Exercises]].

## 1. Refund-request system and the five workflow patterns

- **Routing** fits the classification step: "classify the request type" is exactly the lecture's switch-statement framing (~9:19) — route a "wrong item received" request down a different path than a "changed my mind" request, potentially to different prompts or model sizes depending on complexity.
- **Prompt chaining** fits "look up the order → decide whether it qualifies under policy": this is a sequential decomposition where each call's output feeds the next (classify → retrieve → decide), matching the lecture's email extract-then-emoji-pick example (~8:05) — decomposing because the task benefits from being split into individually verifiable steps.
- **Evaluator-optimizer** fits the escalation decision: the "approve or escalate" judgment is exactly the lecture's precondition for this pattern (~13:43) — there is clear, articulable feedback (does this request meet documented policy criteria?) and the LLM is plausibly capable of judging it. If a request is borderline, you could loop an evaluator step that provides feedback on why it doesn't yet qualify, refining the approval reasoning before escalating.
- **Parallelization** could fit if you want to run a fraud-risk classifier concurrently with the main approval pipeline (the lecture's chatbot safety-classifier analogy at ~11:09) — start generating the approval decision while checking for fraud signals in parallel, and suppress the approval if fraud is flagged.
- **Orchestrator-workers** is a weaker fit here since the number of sub-tasks is fixed and known in advance (classify, lookup, decide, escalate) — the lecture's distinguishing feature for this pattern is the LLM *dynamically* deciding how many workers to dispatch, which this fixed-shape task doesn't need.

## 2. ReAct, scaling, and fine-tuning

This finding does not indict ReAct as a pattern because the result is specific to *in-context* (prompted, not fine-tuned) ReAct at a particular scale (540B) on a particular benchmark — and the same paper showed that *fine-tuning* a model on reasoning-and-acting trajectories made it substantially better than prompting alone (~36:32–36:51). Ryan's synthesis is that post-training models specifically to be agentic is now standard practice (~36:51–37:00) — meaning today's models have effectively already had the "fine-tune on ReAct-style trajectories" step baked into their training, so the 2022-era finding (in-context ReAct losing to pure scale) describes a transitional period before this post-training became universal, not a durable flaw in the ReAct pattern itself. The pattern (reason before acting) remains valid and "pretty persistent" (~3:07); what changed is *how* models learn to execute it well.

## 3. Self-reflection on a strong reasoning model

Based on the lecture's cited research ("Large Language Models Cannot Self-Correct Reasoning Yet," ~40:56–41:37), the prediction is that adding a plain self-reflection step with no external feedback would most likely have **no effect or a negative effect**, not a positive one, specifically because:
- The paper found that on GSM8K and CommonsenseQA, with capable models and correctly-set baselines, this kind of self-correction prompting made models *worse*.
- Separately, the lecture notes that this finding predates today's more intensive reasoning models, which "do actually successfully complete self-reflection in the reasoning trace itself" (~41:45–41:53) — meaning a strong reasoning model likely already performs equivalent self-correction internally as part of its own chain-of-thought, before you ever add an explicit extra reflection step.
- Mechanism: an explicit self-reflection step has the model judge its own answer using the same underlying capability that produced the (possibly already-correct) answer, with no new external grounding — it can introduce doubt or "overthinking" that degrades an already-correct answer, rather than adding real new information. The lecture's own advice (~42:03–42:11) is that "you may not need to impose an additional self-reflection step" on reasoning models — exactly this case.

## 4. CodeAct rewrite of a multi-city flight-booking agent

**ReAct version** (JSON/text tool calls): for a 4-city itinerary (city-pairs: A→B, B→C, C→D — 3 pairs, or up to 6 if booking all pairwise legs), the agent reasons "I need to search flight A→B," calls `search_flights`, observes the result, reasons about the next pair, calls `search_flights` again, and so on — one reasoning+tool-call turn per city-pair, exactly the lecture's phone-price-lookup pattern (~46:21–46:46) repeated once per country.

**CodeAct version**: the agent writes one program such as:
```python
legs = [("A","B","2026-01-10"), ("B","C","2026-01-12"), ("C","D","2026-01-14")]
results = [search_flights(o, d, date) for o, d, date in legs]
cheapest_or_best = select_itinerary(results)  # e.g. min total cost, or fewest stops
```
executed as a single turn, mirroring the lecture's cheapest-country example using `min()` over all countries in one program (~47:23–47:29).

**Turn savings**: for 3 city-pairs, the ReAct version needs roughly 3 reasoning+tool-call turns (one per leg) plus a final turn to select/report, loosely matching the lecture's own worked example where ReAct needed many turns and CodeAct needed essentially one (~48:01–48:21, and demonstrated numerically in `Examples/Lecture6-codeact-vs-react-tools.py`, where a 4-country version shows CodeAct using 20 fewer turns than ReAct). The exact ratio scales with the number of legs: CodeAct stays at 1 turn regardless of itinerary length, while ReAct's turn count grows linearly with the number of legs.

## 5. Combining context-management patterns for growing tool-output context

A single pattern is not sufficient here because the growth has two distinct sources that the lecture's own patterns are each specialized for: (1) the sheer *volume* of tool observations accumulating (search results, file reads, command output), and (2) the agent eventually running for long enough that even a well-managed context exceeds any window.

Proposed combination, in order:
1. **Observation masking first** (~1:04:39–1:07:24): since the lecture's own diagnosis is that observations specifically (not reasoning/action text) are usually the dominant driver of bloat for tasks like this, truncate or delete old tool-call outputs once the agent has already acted on the information it needed from them — this is cheap, purely programmatic, and addresses the described root cause directly.
2. **Compaction as a fallback** (~1:03:25–1:04:32): if masking alone still leaves the trajectory too long overall (e.g., the reasoning/action text itself has grown large across a very long session), apply compaction on top — summarize older turns via an LLM call, accepting the added latency only when masking alone isn't enough.
3. Both should sit on top of a **persistent event log** (~59:11–1:01:39) so that, regardless of which rendering changes are applied for a given LLM call, the full raw history is never actually lost — only how it's *rendered* into context changes, which is exactly the lecture's stated benefit of the event-log pattern and is also explicitly named as compatible with every other pattern (~1:09:22–1:09:35: "you can use an event log and then truncate the observations").

Masking alone could eventually still hit the context limit if the non-observation parts of the trajectory (reasoning, actions) themselves grow large over a very long session — hence the fallback to compaction, and the lecture's own explicit note that real systems combine multiple patterns rather than picking one (~1:09:22–1:11:58).

## 6. Choosing Pi's minimal approach vs. a scaffolded harness

**Scenario favoring Pi's minimal approach**: a trusted, single-user local development tool running a frontier-capability model (e.g., a personal coding assistant you run yourself, with full awareness of what it can do) — per the lecture's heuristic, "the best models need a very simple harness" (~1:16:15–1:16:23), and Pi's lack of sub-agents/permission checks/plan mode is an acceptable trade-off when the user is present, trusts the model's underlying capability, and is the only person affected by anything it does. The lecture's own framing — Pi's design philosophy is "you adapt Pi to your workflows, not your workflows to Pi" (~1:12:10–1:12:21) — fits a power-user context where customization matters more than built-in guardrails.

**Scenario favoring a heavily-scaffolded harness instead**: a multi-tenant, customer-facing deployment (e.g., an agent acting on behalf of many different end users against shared production systems) using a weaker or cheaper underlying model to control cost — per the same heuristic inverted, "bad models need better harnesses" (~1:16:15–1:16:23), and the lecture's explicit caution that Pi's total lack of safeguards is "actively bad" depending on the application (~1:15:43–1:15:50) makes a harness with permission checks, sub-agent isolation, and plan-mode review the safer choice when the model is weaker and the blast radius of a mistake is shared across many users rather than contained to one trusted operator.
