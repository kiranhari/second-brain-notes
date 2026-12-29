---
title: "Lecture 4 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture4]
---

# Lecture 4 — Quiz — Answers

Questions in [[Lecture 4 - Quiz]].

## Medium

**M1. B — A U-shape — high accuracy at the top and bottom, low accuracy in the middle.**
- A is wrong: accuracy doesn't decline monotonically; it recovers at the end of the sequence.
- C is wrong: the lecture presents strong empirical evidence that position *does* matter — that's the entire point of the "lost in the middle" finding.
- D is wrong: this inverts the actual finding — accuracy is *worst* in the middle, not best.

**M2. B — "External" and "function interface."**
- A is wrong: speed/cost are not the two words the lecture highlights in its tool definition.
- C is wrong: "trained" and "validated" are relevant to later sections but not the two words used to define what a tool *is*.
- D is wrong: "physical" vs. "digital" is explicitly the distinction the lecture says it's *not* making (it contrasts LLM tool use with everyday objects like a car, then moves past that distinction).

**M3. A — 5.**
- B, C, D are wrong: 16 is not mentioned; 1,600 is Gorilla's API count; 16,000 is ToolLLM's API count — Toolformer itself only had five tools (QA, calculator, search engine, translator, calendar).

**M4. A — It treats each tool as a learned embedding ("toolken") triggered during generation like any other token.**
- B is wrong: ToolkenGPT is a learned/automatic mechanism, not manual annotation.
- C is wrong: nothing restricts it to numeric-only tools.
- D is wrong: it's built on top of the LLM's own generation process, not a replacement rule-based system.

**M5. C — REST API.**
- A is wrong: function calling uses JSON schemas, not raw human-facing URLs.
- B is wrong: MCP is explicitly the ecosystem-facing, protocol-based generation — the opposite of "written for humans."
- D is wrong: ToolkenGPT is a tool-learning method, not an interface generation in this three-part framework at all.

## Hard

**H1. B — Relevance detection — testing whether the model recognizes no available tool actually applies and responds accordingly.**
- A is wrong: multiplication testing refers to a different BFCL category (arithmetic correctness within calls), unrelated to this scenario.
- C is wrong: parallel function calling tests simultaneous multi-tool calls, not the absence of a relevant tool.
- D is wrong: state-based evaluation concerns multi-turn memory of prior calls/state, not relevance of available tools to a single query.

**H2. B — The model calls a real, existing tool but supplies an argument that does not belong to that tool's schema.**
- A is wrong: inventing a nonexistent tool name is precisely the definition of a *hallucination*, not an error — this is the distinction the question is testing.
- C is wrong: refusing to call any tool is a separate behavior (possibly correct, as in relevance detection) and isn't classified as either hallucination or error in this framework.
- D is wrong: a server outage is an execution-time failure external to the model's call formation, not what Gorilla's AST-based hallucination/error distinction is evaluating.

**H3. B — 2.1 − 0.8 = 1.3, representing the loss improvement specifically attributable to the tool's returned answer, isolated from merely attempting a call.**
- A is wrong: 2.5 − 0.8 conflates the "attempting a call" effect with the "getting the answer" effect — the lecture's usefulness score specifically isolates the latter by comparing against the call-without-answer baseline, not the no-call baseline.
- C is wrong: the arithmetic is reversed and would produce a nonsensical negative result inconsistent with the lecture's worked numbers.
- D is wrong: 2.5 − 2.1 measures something different — a small, mostly uninteresting gap between no-call and call-without-answer, not the usefulness of actually getting the tool's answer.

**H4. B — Each new or changed tool requires its own JSON schema to be written, maintained, and fed into every application's context individually, rather than being discoverable through one shared protocol.**
- A is wrong: JSON schemas handle numeric types fine; this isn't a real limitation the lecture raises.
- C is wrong: JSON schemas are in fact fairly human-readable; readability isn't the scaling problem identified.
- D is wrong: function calling doesn't require retraining the base model at all — that's precisely why it was an improvement over Toolformer-style learned tool use; the scaling problem is schema-maintenance overhead, not retraining.

**H5. B — The combinatorial space of possible tool-call sequences grows quickly, and multi-hop ground-truth training examples are comparatively sparse.**
- A is wrong: the lecture attributes the gap to search-space size and data sparsity, not GPU memory constraints.
- C is wrong: the lecture doesn't claim multi-hop tool use was technically unsupported by APIs — the limitation is in the model's learning setup, not the tools themselves.
- D is wrong: nothing in the lecture suggests multi-hop tasks inherently require human intervention; the issue is a learning/search-space problem.

## Very Hard

**V1. B — It would classify this as valid, because AST-based matching only checks structural correctness (function name and argument names/shape) against the schema, not the semantic correctness of argument values — so a structurally perfect but practically wrong call can pass.**
- A is wrong: hallucination in Gorilla's framework specifically means the *function itself* doesn't exist in the database — "Atlantis" is a bad argument *value*, not a nonexistent function, so this wouldn't trigger the hallucination classification.
- C is wrong: an "error" in this framework means a real function called with a wrong/unsupported *argument name*, not a syntactically valid but semantically nonsensical *value* for a correct argument name — "city" is a legitimate argument name here, so no schema-shape error occurs.
- D is wrong: "Atlantis" is a perfectly valid string literal; nothing about this call would cause a parsing failure.

**V2. B — MCP only standardizes how tools describe and expose themselves (the interface problem); it does not solve the separate problem of a model judging which tool is relevant to a given task or recognizing when no tool applies — a problem Toolformer-lineage training specifically targets and that persists even with perfectly MCP-described tools.**
- A is wrong: the lecture never claims MCP has a latency disadvantage serious enough to justify fine-tuning on these grounds, and this isn't the first-principles argument the note develops.
- C is wrong: there's no such model-size restriction on MCP; it's a protocol-level standard independent of model architecture or size.
- D is wrong: this is the overreaching claim the question is asking you to refute — treating the two as solving "the exact same problem" is exactly the conflation the first-principles breakdown warns against.
- E is wrong: MCP's entire value proposition (per the lecture) is that tools are described/exposed *without* retraining; claiming it requires retraining before each use inverts the lecture's own point.

**V3. B — The gap indicates the agent is highly inconsistent — it can succeed, but not reliably on repeated identical attempts — so a real user who tries the task once (not five times) has a much lower realistic chance of success than the 90% figure suggests, meaning pass@5 alone would make the system look far more production-ready than it is.**
- A is wrong: a large pass@k vs. pass-hat@k gap is completely normal and expected for an inconsistent (even if sometimes correct) system; it doesn't indicate a harness bug, and the two metrics measuring different things is precisely why both exist.
- C is wrong: this inverts the actual implication — a high pass@5 alongside a low pass-hat@5 indicates *low* reliability/consistency, not high reliability, because it means the agent only sometimes gets it right across repeated tries.
- D is wrong: pass@k and pass-hat@k are standardly computed over the *same* set of k sampled attempts on the *same* test cases; differing test cases isn't the explanation for this gap and isn't implied anywhere in the lecture's framing.
