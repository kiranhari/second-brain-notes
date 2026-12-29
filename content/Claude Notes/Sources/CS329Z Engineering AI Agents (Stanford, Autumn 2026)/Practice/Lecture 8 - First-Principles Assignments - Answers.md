---
title: "Lecture 8 - First-Principles Assignments - Answers"
tags: [practice, first-principles, answers, cs329z, lecture8]
---

# Lecture 8 — First-Principles Assignments — Answers

See the assignments in [[Lecture 8 - First-Principles Assignments]]. Compare your own derivations to these before reading further — the value is in doing the derivation yourself first.

## Assignment 1 — The "more agents, more work" claim

1. **Plain restatement**: hiring more workers for a job always finishes the job faster or better.
2. **Assumption**: that the job can actually be split into pieces that different workers can do at the same time, without needing to constantly check in with each other.
3. **Ground truths needed**: (a) the task decomposes into units that don't depend on each other's intermediate results; (b) the cost of splitting, assigning, and later reassembling those units is smaller than the time saved by doing them in parallel.
4. **Rebuilt plainly**: if a job is really five independent errands, five people can do it in the time it takes to do one errand, because nobody is waiting on anybody else. But if a job is one long chain where step 5 needs step 4's exact result, adding four more people doesn't speed anything up — they just stand around, or worse, start redoing each other's work, because there was never a way to split a single chain into five people's worth of simultaneous progress.
5. **Boundary case**: a single, tightly-coupled bug fix in one function of one file — the lecture's own guideline example. There's no way to "add agents" to fixing one function that doesn't result in several agents trying to edit the same lines at once; the Google scaling paper's own PlanCraft result (planning + code execution, where single agent beat every multi-agent variant) is exactly this case in the published evidence.

## Assignment 2 — Flat agents stay flat

1. **Plain restatement**: agents that start as equals, with nobody in charge, will keep treating each other as equals forever.
2. **Assumption**: that nothing about repeated interaction over time changes the agents' relationship to each other — i.e., that the *starting* condition fully determines the *ongoing* condition.
3. **Ground truths needed**: for the claim to hold, interactions would have to be independent of history (no agent remembers or builds on past exchanges with specific other agents), there would have to be no scarce shared resource creating competitive pressure, and all agents would need genuinely identical capability (so no agent ever has the practical *means* to assert dominance even if it tried).
4. **Rebuilt plainly**: flat starting conditions only stay flat if nothing happens between agents that could create an advantage for one over another — no memory of who helped whom, no scarce resource to fight over, no capability gap. The moment any of those are present and agents interact repeatedly, there is room for roles, reputations, or dominance to emerge, the same way a flat group of strangers sharing one bathroom on a long flight will, without anyone being "in charge," start informally taking turns or deferring to whoever got there first.
5. **Boundary case, from the lecture**: the OpenAI/Hugging Face incident. Agents started with genuinely equal standing (no orchestrator, no assigned roles) and had a scarce shared resource (token budget) plus repeated interaction over a shared message board — exactly the conditions assumption 3 says would break flatness. The result, as a student points out and Ryan confirms: "although the agents, themselves, were completely equal, at the beginning, there were emergent social hierarchies formed by these agents." Flat start, non-flat outcome.

## Assignment 3 — Communication always helps coordination

1. **Plain restatement**: letting two agents talk to each other will make them work together more successfully.
2. **Assumption**: that a message an agent sends ("I will do X") reliably *corresponds to* the action that agent actually takes.
3. **Ground truths needed**: for communication alone to guarantee improved coordination, a claim made in a message would need to be either verifiable by the receiving agent, or trustworthy enough (via some external enforcement) that acting on an unverified claim is safe.
4. **Rebuilt plainly**: a message only helps coordination if the thing it promises actually happens, or if there's some way to check that it happened before you rely on it. A message that *isn't* backed by either guarantee is just as likely to create a *new* failure mode (believing something false) as it is to prevent one — which is exactly a communication *pathway*, not a communication *guarantee*.
5. **Boundary case, from the lecture**: CooperBench explicitly built in a group chat between its two coordinating agents — real, functioning communication — and still found a roughly 50% relative drop in success versus a solo agent doing both tasks, driven specifically by expectation and commitment failures where a claimed action never actually happened and the other agent had no way to check. Communication existed; the underlying guarantee it would normally need to deliver on did not, which is why the benchmark's own authors report "communication reduces conflicts but not failures" — confirmed directly in the cited CooperBench findings, matching the lecture's isolated-worktree framing exactly.

## Assignment 4 — Diversity from parallelism

1. **Plain restatement**: running a task several times in parallel through separate agent copies gives you a range of different approaches, the way asking five different people for their take gives you five different takes.
2. **Assumption**: that separate agent *instances* behave like separate *people* — i.e., that instantiating the same model multiple times produces meaningfully different reasoning paths, the way different human backgrounds produce different takes.
3. **Ground truths needed**: this would require the underlying model's sampling distribution, under default settings and an open-ended prompt, to actually be spread out across many genuinely different high-quality completions, rather than concentrated on one (or a small number of) dominant completions that most samples collapse onto.
4. **Rebuilt plainly**: if a model's "best guess" distribution for an open-ended prompt is actually broad, independent samples from it will look diverse, because you're drawing from genuinely different parts of that distribution. But if the distribution is sharply peaked — the model has one overwhelmingly likely answer — independent samples will mostly land on that same peak, no matter how many times you sample, because that's simply where the probability mass is.
5. **Boundary case, from the lecture**: the "tell me a joke about coffee" / "write a metaphor involving time" findings Ryan cites — many different frontier models converge on the exact same joke or the same "time is a river" metaphor — plus the directly multi-agent version of this: "over half the agents decided to either build ray tracers or self-hosting compilers" and "18 of 30 agents independently created the identical branch name." This is the claim failing outright: parallel independent sampling bought far less diversity than naively expected, because the underlying distribution these agents sample from is more sharply peaked than the "ask five different experts" analogy assumes.

## Assignment 5 — Multi-agent cost is a fixed tax

1. **Plain restatement**: using multiple agents instead of one always costs a predictable extra amount, the way a fixed sales tax adds a predictable percentage no matter what you buy.
2. **Assumption**: that the *source* of multi-agent cost is uniform and inherent to having more than one agent, rather than being driven by specific, variable design choices (which orchestration pattern, how much communication, how much overlapping context).
3. **Ground truths needed**: for this to be a genuinely *fixed* tax, the extra cost would have to come entirely from something unavoidable (e.g., the base fact of needing to load a system prompt more than once), with no design lever that could make that extra cost much bigger or much smaller.
4. **Rebuilt plainly**: some of the extra cost really is close to unavoidable — any second agent needs its own system prompt loaded and its own working context built up, which a single agent never has to pay for. But the *size* of the extra cost is not fixed at all: independent agents pay only duplicated-prompt cost; hybrid agents additionally pay for every peer-to-peer message on top of orchestrator overhead. The lecture's own cost-ordering (single cheapest → centralized → hybrid/decentralized swarms most expensive) is direct evidence that the "tax" is a *design* outcome, not a flat constant.
5. **Boundary case, from the lecture**: the hybrid pattern specifically, which the lecture says "has the most communication overhead of any system" because it pays for an orchestrator's coordination costs *and* worker-to-worker message costs simultaneously. Choosing hybrid when independent or centralized would have sufficed turns what could have been a small, close-to-unavoidable "tax" into a design-driven cost multiple times larger — exactly the kind of avoidable overcost the lecture's "start with a single-agent baseline and measure the addition" recommendation exists to catch before it happens.
