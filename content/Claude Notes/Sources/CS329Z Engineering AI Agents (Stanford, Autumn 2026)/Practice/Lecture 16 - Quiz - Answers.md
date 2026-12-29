---
title: "Lecture 16 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture16]
---

# Lecture 16 — Quiz — Answers

## Medium

**M1. B.** A reactive agent waits for an explicit instruction and carries only a limited model of the user; a proactive agent anticipates needs and acts or suggests before being asked, maintaining an evolving model of the user. Model size (A), tool access (C), and a blanket no-confirmation rule (D) are not the distinction the lecture draws — the lecture's own scheduling example shows a proactive agent still lets the user decide whether to commit.

**M2. B.** Perceive, model, predict, act — explicitly offered as "a very clean" framework, with predict flagged as optional. A, C, and D describe other (ML pipeline, OODA loop, generic RL) frameworks not used in this lecture.

**M3. B.** Trigger, interrupt gate, feedback — the three components the lecture adds on top of the classic LLM-core/memory/tools/environment/planning skeleton. A and D describe unrelated technical components; C restates the existing skeleton rather than what's added to it.

**M4. B.** Each GUM proposition carries a confidence score (e.g., "wakes up every day at 5:00 AM, 0.9 confidence"). A, C, and D are not mentioned as part of the proposition format in the lecture.

**M5. B.** Screenomics — a Stanford effort tracking 1,000+ people's screen use over a month, from which the lecture's LongNAP work sampled 20 users. A, C, and D are datasets/benchmarks discussed elsewhere in the course (vision pretraining, coding agents, multi-hop QA), not this lecture's prediction work.

## Hard

**H1. B.** EU(interrupt) = 0.9*1 - 0.1*5 = 0.9 - 0.5 = 0.4, which is low and could easily be beaten by EU(silent) if C_miss is small — more importantly, this illustrates the lecture's own point: a high P(tau) with a small benefit relative to the false-positive cost does not automatically justify interrupting. A assumes confidence alone decides it (the lecture explicitly argues against this); C is false, B being positive doesn't mean it's large enough; D is incorrect — EU(interrupt) can be evaluated without C_miss, though comparing it to EU(silent) does need C_miss.

**H2. B.** "When to assist" (timing, framed as per-timestep classification) scored 60-70%, while "how to assist" (content quality — intent accuracy, semantic similarity) scored only up to about 38% at best — a sizable, lecture-stated gap. A, C, and D misstate or deny this explicit finding.

**H3. B.** The observer agent is always-on and local (cheap, privacy-friendlier), watching activity and deciding when to trigger; the execution agent is invoked only on demand and can be more powerful, possibly server-side. A and C invert the roles; D denies the lecture's explicit architectural split.

**H4. B.** Contextual integrity holds that information flow is appropriate for specific audiences/contexts and never universally acceptable or unacceptable — the lecture's own framing ("some information are OK to use for some audience... certain kind of information is just never OK to use"). A and C are not the lecture's framework; D confuses "integrity" (information-flow appropriateness) with factual correctness, a different concept.

## Very Hard

**V1. B.** The reward model's 91.8 score reflects agreement with human annotators judging synthetic or curated scenarios approximating "would this be accepted" — not the full, harder-to-capture moment-to-moment context of real deployment. The lecture's own reported false-alarm rates (e.g., Qwen still false-alarming roughly half the time even after fine-tuning) directly illustrate this exact gap between an encouraging offline/reward-model score and real-world acceptance. A wrongly assumes the two metrics must agree; C dismisses a documented, explained result as "impossible" without basis; D denies a connection the lecture's own numbers demonstrate.

**V2. B.** The lecture frames utility and privacy exposure as coupled by the same mechanism — broader observation/context simultaneously improves usefulness for the primary user and increases what's captured about people (bystanders) who never separately consented; this is explicitly named as unresolved ("there needs to be some way for us to think about this"). A denies the trade-off the lecture states directly; C is false — contextual integrity is precisely the framework meant to address flows like this, even though it doesn't fully solve the bystander-consent problem; D overstates what a single mitigation (sensitive-topic opt-in, aimed at a different risk) actually covers.

**V3. B.** Inference capability (correctly modeling what the user needs) and action reliability (safely judging when, whether, and to whom it's appropriate to act or disclose) are separable properties — exactly the capability-vs-reliability gap Lecture 1 opens the course with, now visible in this lecture's own evidence: real false-alarm rates, an unresolved bystander-consent problem, and contextual-integrity failures (the Muse incident) all co-occur with systems that demonstrably model user needs well. A collapses two properties the course repeatedly treats as distinct; C dismisses safety as irrelevant, contradicting the entire second half of this lecture; D is false — this is precisely the synthesis the lecture's closing section and Lecture 1's opening section support.
