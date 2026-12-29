---
title: "Lecture 16 - Quiz"
tags: [practice, quiz, cs329z, lecture16]
---

# Lecture 16 — Quiz

No answers here — see [[Lecture 16 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the key difference between a reactive and a proactive agent?
A. Proactive agents use larger models than reactive agents
B. A reactive agent waits for an explicit instruction; a proactive agent anticipates needs and acts/suggests before being asked
C. Reactive agents cannot use tools; proactive agents can
D. Proactive agents never require user confirmation before acting

**M2.** Which four stages make up the lecture's proposed framework for proactive agents?
A. Train, test, validate, deploy
B. Perceive, model, predict, act
C. Sense, plan, act, reflect
D. Observe, orient, decide, act

**M3.** What are the three new components the lecture adds to the classic agent skeleton to support proactivity?
A. Tokenizer, retriever, reranker
B. Trigger, interrupt gate, feedback
C. Planner, memory, tool use
D. Sensor, actuator, reward model

**M4.** In the lecture's General User Model (GUM), what does each stored proposition about the user carry alongside it?
A. A timestamp only
B. A confidence score
C. A cryptographic signature
D. A user-assigned priority label

**M5.** What dataset did the lecture's next-action-prediction (LongNAP) work draw on?
A. ImageNet
B. Screenomics
C. SWE-bench
D. HotpotQA

## Hard

**H1.** The lecture's mixed-initiative framework defines EU(interrupt) = P(tau)*B - (1-P(tau))*C_fp. If P(tau)=0.9, B=1, C_fp=5, what should the agent most likely do, and why?
A. Interrupt, because confidence is high
B. Stay silent, because even at high confidence the benefit is too small relative to the false-positive cost
C. Interrupt, because B is always positive
D. The formula cannot be evaluated without C_miss

**H2.** Per the lecture's evaluation results, how did "when to assist" scores compare to "how to assist" scores?
A. They were roughly equal, both around 50%
B. "When to assist" scored much higher (60-70%) than "how to assist" (up to about 38%)
C. "How to assist" scored much higher than "when to assist"
D. Neither could be meaningfully measured

**H3.** In the Coco agent's dual-agent architecture, what is the division of labor between the observer agent and the execution agent?
A. Both run remotely on powerful servers at all times
B. The observer agent is always-on and local, watching activity and deciding when to trigger; the execution agent is invoked on demand and can be more powerful/remote
C. The execution agent watches the user continuously; the observer agent only runs once triggered
D. There is no meaningful division — they are the same model

**H4.** What does the lecture mean by "contextual integrity" as a privacy framework?
A. All personal information should always be shared with any agent that asks
B. Information is appropriate for some audiences/contexts and not others — it is never universally "fine" or "not fine" to use
C. Only encrypted data should ever be processed by an agent
D. Integrity means the agent's outputs must always be factually correct

## Very Hard

**V1.** A team builds a proactive agent with a fine-tuned reward model that scores 91.8 on predicting human acceptance of suggestions, yet in deployment, roughly half of the model's own suggestions are still rejected by real users. Using ideas from this lecture, what is the most likely explanation, and why doesn't the high reward-model score rule it out?
A. The reward model score and the real-world false-alarm rate measure the same thing, so this is a contradiction that invalidates the study
B. The reward model was evaluated on synthetic/annotated data approximating human judgment, while real deployment involves the full, harder-to-capture context of genuine moment-to-moment user state — a gap the lecture's own false-alarm numbers (e.g., ~50% even after fine-tuning) illustrate directly
C. The reward model must have been trained incorrectly, since 91.8 is an impossible score
D. False-alarm rate and reward-model accuracy are unrelated metrics with no bearing on each other

**V2.** Combine the lecture's "utility vs. privacy trade-off" with its bystander-data concern. An agent that gains access to a user's full Slack history becomes dramatically more useful at predicting the user's needs, but several of the user's coworkers appear throughout that history and never separately consented. Using the lecture's own framing, what is the most accurate way to characterize this situation?
A. There is no real tension — more data is strictly better as long as the primary user consents
B. The utility gain for the primary user and the privacy exposure of bystanders are coupled by the same underlying mechanism (broader observation), so increasing one by default increases the other — exactly the trade-off and bystander-consent gap the lecture names as unresolved
C. Bystander data is not covered by the contextual-integrity framework at all
D. This situation is fully solved by the lecture's opt-in/opt-out sensitive-topic-inference mitigation alone

**V3.** Synthesize the lecture's closing capstone framing with Lecture 1's reliability-vs-capability gap. A proactive agent demonstrates very high capability at inferring user needs (e.g., correctly inferring budget, timeline, and worry level for a move, from ambient context). Why does this capability not, by itself, establish that the agent is safe to deploy as fully autonomous (no confirmation gate)?
A. Capability and safety are the same property in this lecture's framework, so high capability does establish safety
B. Inference capability (can it correctly model what I need?) and action reliability (does it know when, whether, and to whom it's safe to act or disclose?) are separable properties — the lecture's own false-alarm rates, contextual-integrity gaps, and bystander-consent problems show a highly capable inferential model can still act unsafely or inappropriately
C. Safety is irrelevant once a model's inference accuracy is measured
D. This question cannot be answered using material from this lecture
