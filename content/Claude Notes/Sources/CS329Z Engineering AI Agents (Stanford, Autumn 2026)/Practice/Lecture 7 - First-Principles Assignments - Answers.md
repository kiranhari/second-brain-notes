---
title: "Lecture 7 - First-Principles Assignments - Answers"
tags: [practice, first-principles, answers, cs329z, lecture7]
---

# Lecture 7 — First-Principles Assignments — Answers

## 1. "Agents need external memory architectures because context windows, even very large ones, aren't enough."
- **Restate**: no matter how big the context window gets, you still need something outside it managing what the agent sees.
- **Assumption challenged**: that the only obstacle is raw token capacity — i.e., that a big-enough window would make memory architecture unnecessary.
- **Ground truths**: (1) real long-running agent tasks can generate data volumes (tens/hundreds of millions of tokens, per the lecture) that outpace practically deployable windows — a capacity constraint; (2) independently, current models are measurably poor at needle-in-a-haystack retrieval over very long contexts — a retrieval-quality constraint that exists even when capacity is sufficient; (3) the LoCoMo finding that more retrieved context can *lower* accuracy shows the retrieval-quality constraint is real and empirically measured, not hypothetical.
- **Rebuild**: memory architecture exists to solve a triage/relevance problem, not a storage problem — deciding, cheaply and reliably, what matters right now out of everything that could be surfaced. A bigger window helps with (1) but does nothing for (2) or (3).
- **Boundary**: this claim would stop being true only if models got dramatically better at long-context retrieval *and* relevance weighting simultaneously — Ryan's own hedge ("not certain... but I don't see memory going away in the next five years") shows the lecture treats this as an open empirical question, not a settled one, which is itself the honest boundary condition.

## 2. "Context memory generally overrides parametric memory when the two conflict."
- **Restate**: when what's stated in the prompt/context disagrees with what the model "believes" from training, the prompt usually wins.
- **Assumption challenged**: that this is a reliable architectural property rather than a current empirical tendency that varies by how deeply something is baked into the weights.
- **Ground truths**: Ryan states this as "I think typically" — explicitly hedged — with a named exception (very deep fine-tuning). A real commenter on the lecture's own video argues the opposite failure mode (parametric silently overriding context) is the more common practical problem, citing a paper on exactly this issue.
- **Rebuild**: the override behavior is probably a spectrum conditioned on how strongly a fact/behavior is encoded in the weights (lightly pretrained-in facts are more overridable; deeply fine-tuned behaviors less so), not a binary "context always wins" rule.
- **Boundary**: this breaks down specifically where the real disagreement lives — for behaviors deeply reinforced by fine-tuning/RLHF, a contradicting context instruction may simply fail to take hold, which has direct safety implications (e.g., a context-based correction to a biased or wrong belief might not actually "stick") that the lecture itself doesn't resolve, only flags via Q&A.

## 3. "Storing reflections on experience produces measurably better agent behavior than storing raw logs alone."
- **Restate**: writing a natural-language synthesis of why a trajectory succeeded or failed, and storing that, beats just storing the raw trajectory.
- **Assumption challenged**: that the improvement comes from the *reflection step itself*, rather than from some other correlated factor (e.g., simply having more total text in context, regardless of whether it's reflective or raw).
- **Ground truths**: the Generative Agents ablation specifically isolates this — full architecture vs. no-reflection vs. no-planning/observation vs. human baseline — and reflection measurably mattered for the "true skill" realism metric; this is a controlled ablation, not just an anecdote, which makes it one of the more empirically grounded claims in the lecture.
- **Rebuild**: raw logs require the model to re-derive "why did this matter" every time it's retrieved, which is compute- and reliability-costly; a stored reflection has already done that synthesis once, so retrieval returns a ready-to-use judgment rather than raw material the model must re-process under time/token pressure.
- **Boundary**: this would stop helping if the reflection itself is wrong or stale (e.g., a reflection drawn from an outdated situation) — the lecture's own procedural-memory staleness problem (Voyager/Agent Workflow Memory going stale in dynamic environments) applies here too: a reflection is only as good as its last update, and nothing in the Generative Agents ablation tests what happens when reflections go out of date.

## 4. "Giving the model simple tools (like a file system) to manage its own memory works better than building custom retrieval infrastructure."
- **Restate**: letting the agent use ordinary bash-style file operations on its own memory outperforms (or matches) purpose-built databases/knowledge graphs for many use cases.
- **Assumption challenged**: that "simpler" and "sufficient" are the same thing across all task scales — i.e., that this holds regardless of how large or latency-sensitive the memory need is.
- **Ground truths**: Ryan states this as his own opinion ("in my opinion, if you can get away with it...") rather than a benchmarked result — it's explicitly a judgment call, not an empirically settled finding like the MemGPT or LoCoMo results elsewhere in the lecture. He also names the real trade-off directly: latency, since the agent must run and reason over real bash commands rather than getting an instant lookup.
- **Rebuild**: the file-system approach wins specifically when the bottleneck is development/maintenance complexity and the task tolerates extra latency; it loses specifically when retrieval speed or relationship-aware queries (the knowledge-graph use case) are themselves the bottleneck.
- **Boundary**: for a high-throughput, low-latency production agent serving many users simultaneously, the "just use bash" approach's latency cost compounds badly — this is exactly the condition under which Ryan says you'd reach for databases or knowledge graphs instead, meaning the claim is scale- and latency-conditional, not universal.

## 5. "Sleep-time compute makes an agent's answers more accurate, not just faster."
- **Restate**: reasoning offline, ahead of time, during idle periods improves the eventual correctness of an agent's response to a later question.
- **Assumption challenged**: that pre-computing an answer is actually *better* than computing it fresh at the moment the real question is known, rather than merely *cheaper at the same accuracy level*.
- **Ground truths**: Ryan directly addresses this in Q&A and gives a reasoned answer, not just a results citation: theoretically, offline reasoning (which doesn't know the real question yet) can't beat spending the same total compute at test time (which does know the real question) — the AIME results are framed as "accuracy per token spent," i.e., efficiency, not raw ceiling-busting accuracy.
- **Rebuild**: sleep-time compute is better understood as pre-paying a cost under uncertainty to reduce the *test-time* cost needed to hit a given accuracy bar — a latency/cost optimization, not an accuracy ceiling increase. In Ryan's words, "the intention is really to make it snappier," with accuracy gains only showing up in fixed-budget practical settings (e.g., a 1,000-token budget where having pre-reasoned helps you hit that budget more accurately than reasoning live would).
- **Boundary**: this breaks down as a cost-saving strategy specifically when the real question turns out to be something the offline reasoning never anticipated — in that case the "sleep-time" compute spent was pure waste, and the model falls back to doing all the reasoning live anyway, with no benefit and real sunk cost. This is the same "we don't know what to brainstorm about" problem Ryan names explicitly as the open challenge in this method.
