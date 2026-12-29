---
title: "Lecture 16 — Proactive AI Agents: When Should AI Act on Its Own?"
book: "[[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC|CS329Z Engineering AI Agents]]"
chapter: 16
tags: [book-notes, ai-agents, proactive-agents, agentic-systems, course-notes]
status: done
---

# Lecture 16 — Proactive AI Agents: When Should AI Act on Its Own?

> [!cite] Source reference
> *Stanford CS329Z: Engineering AI Agents (Autumn 2026)*, Lecture 16 (final lecture of the course): "Proactive AI Agents: When Should AI Act on Its Own?" Instructor: Diyi Yang. Video: [Stanford CS329Z Lecture 16 — YouTube](https://www.youtube.com/watch?v=qGPH0rxoBwE), recorded 2 Dec 2026, published 4 Dec 2026, runtime 1:02:10. Course site: https://cs329z.stanford.edu/. Reading assigned alongside this lecture: Shaikh et al., "Creating General User Models from Computer Use," UIST (2025). Fetched (transcript extracted) 2026-12-29. This note is built from the lecture's full transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A proactive agent is a reactive agent plus three new parts — a trigger, an interrupt gate, and a feedback loop — wrapped around a user model that turns raw screen/computer activity into confidence-scored propositions about you, and the entire hard engineering problem reduces to one 1990s expected-utility equation: is the benefit of a correct, timely suggestion worth the cost of an annoying, badly-timed, or wrong one?

## Why this matters
This is Lecture 16 of 18 (16 numbered lectures plus a guest lecture and a fireside chat) and the final lecture of the course. It is the natural capstone to [[Lecture 1 - What Are AI Agents|Lecture 1]]'s five-part skeleton (LLM core, planning/reasoning, memory, tools, environment): proactivity does not replace that skeleton, it bolts three new boxes onto it — trigger, interrupt gate, feedback — and asks the oldest open question in human-computer interaction (mixed-initiative systems, 1990s) using today's much stronger models. It is also where several of the course's recurring threads converge explicitly: agent memory ([[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]]) resurfaces as the mechanism that silently drops low-confidence-but-important propositions; evaluation design ([[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]], [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents|Lecture 13]]) resurfaces as the problem of scoring *timing* and *content* separately because neither alone captures whether a suggestion was actually good; and safety/privacy ([[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]]) resurfaces as contextual integrity, bystander data, and the always-on observation risk that a proactive agent, almost by definition, carries more of than a reactive one.

Because this is the last lecture students see in the course, it is worth sitting with the closing frame: proactivity is presented not as a solved feature but as a genuinely open design space — "we didn't go deep into the memory, the battery, a lot of the hardware topics today... is this really affordable, and how can we make it more affordable? Whose agent is it?" This closing uncertainty is itself a callback to [[Lecture 1 - What Are AI Agents|Lecture 1]]'s central caution — the gap between capability and reliability. A proactive agent that is *capable* of inferring what you need is not automatically *reliable* at knowing when to act on that inference without annoying you, violating your privacy, or acting on stale information — the same gap the course opened with, now applied to the single hardest judgment call an agent can make: deciding to act when nobody asked.

## Direct quotes from the source
> [!quote] On what makes an agent proactive
> "So this class, we are going to look at a proactive agents, agents that can start helping you before you even ask them."

> [!quote] On the core trade-off of giving an agent more context
> "By giving more context, you gain more utility. By gaining more utility, you also get more data exposed to some extent. So it's really around a utility and the privacy trade-off to some extent."

> [!quote] On user trust
> "If I didn't know and trust you, I would never install this thing."

> [!quote] On why "how to assist" is so much harder than "when to assist"
> "If you look at the when to assist, those numbers are relative higher 60, 70-ish. If you look at how to assist, this is actually relative lower. Like it's only— I think the best performance is only 38%."

> [!quote] On closing the course
> "I think that basically brings us to the end of today's lecture and also to the end of CS329Z. I want to say congrats on finishing, and then thank you for being part of the class."

## The chapter in full (so you never need to go back to the source)

### 1. Introduction to agents (0:00–1:42)
Yang opens by defining the lecture's subject: **proactive agents** — "agents that can start helping you before you even ask them." Her motivating example: you have a talk tomorrow and are still working on the slides; what would an agent need to perceive and know before it could actually offer help, unprompted? She previews real 2026 systems students have likely seen — **OpenClaw** (an early, open-source always-on personal agent) and more recent company products like **Muse** and **dots** that build proactive assistants into consumer products. Her suggested lens for evaluating any of these systems going forward: for each one, ask what it can notice/observe on its own, and what it can do on its own, before a task is even given to it — noting that systems vary in how far toward "proactive" versus "reactive" they actually sit.

### 2. Proactive agent benefits (1:42–5:26)
Why is this getting popular *now*? Four enabling trends, building directly on the course's earlier lectures: models are better at understanding user intent and sustaining long-horizon tasks; inference is much cheaper than a few years ago; tool use and MCP ([[Lecture 4 - How AI Agents Use Tools, Function Calling and MCP|Lecture 4]]) let an agent reach emails, calendars, and coding environments; and memory ([[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]]) now supports carrying context across sessions.

Yang draws the **reactive vs. proactive** distinction precisely: a **reactive** agent waits for an explicit instruction — the user must specify the command and appropriate context, and the system carries only a limited model of the user. A **proactive** agent anticipates what the user needs and acts before being asked — it can pre-fill the goal, context, and preferences the user never stated, and it maintains an evolving model of the user. The key difference is whether the system has a good model of the user and knows when to chime in.

**Worked contrast**: John receives a scheduling email. Reactively, the person has to take the email and ask AI to schedule the meeting. Proactively, the agent notices the email on its own and *offers* to help — the person still decides whether to actually put it on the calendar (note: the agent suggests, it does not unilaterally commit).

**Why people want this now**: it does useful work in the background while unwatched (productivity); it lowers the user's prompting burden — today's agents require users to already know what to ask and what context to supply, which is itself a real cognitive burden; and empirically, a cited study shows every proactive-assistant variant completing more tasks than a reactive baseline. A live example from OpenAI's app: it prepares material in advance and surfaces it when the user has time, and the user can give feedback shaping what it looks for next time.

### 3. Historical context of agents (5:26–9:23)
Proactive agent design did not begin with LLMs. Yang traces a lineage: an early cybernetics-adjacent insight that **to regulate a system, you need a model of it**; then software systems built explicitly to model what a person already knows, since prior knowledge should change how you explain something to them. In the **1980s**, **GOMS** (Goals, Operators, Methods, Selection rules) modeled how users accomplish goals (e.g., saving a document — via menu, shortcut, etc.), and the associated **Keystroke-Level Model** could predict how long an experienced user would take for a given action sequence.

By the **1990s**, **interface agents** asked: if an AI watches what you do on your computer repeatedly, can it learn the pattern — and how confident must it be before *suggesting* an action rather than just doing it? This is the direct ancestor of today's screen-recording proactive agents. It also produced **mixed-initiative systems** (Eric Horvitz): a formal 2×2 table crossing "does the agent take the action?" against "does the user actually have that goal?", with a defined **utility** for each of the four resulting cells (most concretely: the utility of acting when the goal is genuinely present). Distilled into design principles still applicable today: value of the automation if correct, certainty about the user's actual goal, user attention and timing, the cost of a poor guess, precision-vs-uncertainty trade-offs, and socially appropriate behavior — most of which, Yang notes, boil down to *reasoning about uncertainty*: does the system know the user, understand the scope, and know what action is appropriate; the remainder concerns learning and social norms.

### 4. Designing proactive agents (9:23–12:59)
Yang generalizes this history into recommendation systems (TV, music, friends) as an early, narrower form of proactive/personal agent, then proposes — explicitly as "a very clean one to think about," not a claimed-definitive framework — **four categories** for building a proactive agent:
1. **Perceive** — observe what the user is doing.
2. **Model** — infer latent structure from those observations: preferences, knowledge, goals, habits.
3. **Predict** *(explicitly optional)* — forecast what the user will do next.
4. **Act** — decide whether, when, and what help to offer.

Returning to the course's recurring five-part agent skeleton (LLM core, tools/agent actions, environment, memory, planning/reasoning), Yang adds **three new components** specific to proactive agents: a **trigger** (an event that wakes the agent — may be sufficient on its own, without the predict stage), a separate **interrupt gate** (the distinct decision of whether to actually speak up/chime in, versus just silently continuing to observe), and a **feedback** loop (what the user does with a suggestion, reused to improve future suggestions). She flags this diagram as "a very simple conceptual visualization" — a teaching aid, not a rigid spec, echoing [[Lecture 1 - What Are AI Agents|Lecture 1]]'s identical caveat about its own five-part skeleton.

### 5. Always-on agent architectures (12:59–18:02)
Two concrete system blueprints. **OpenClaw**: the user messages the agent from a phone chat app; an **OpenClaw Gateway** running on a Mac mini receives the message and does the work, but the Mac does not run the model itself — it triggers a paid-per-use cloud model, and the answer streams back. The Mac mini is chosen specifically because it can read local files and control local apps — which is also exactly where the risk lives (the course's earlier information-access-control discussion applies directly here). Inside the OpenClaw setup: **instructions** define the job and its stopping point, **skills** give it personalized, repeatable procedures, **plugins/MCPs** grant tool access, and **automation** lets it start jobs on a schedule — scheduling being especially important for proactivity. A **wake proxy** sits between the gateway and the GPU: on a mere status check it keeps the GPU asleep; on a genuine new message or event it wakes the agent — functioning as an efficient controller over when (and on what) compute is spent.

A second architecture (from Anthropic) is event-driven rather than gateway-mediated: the agent spends most of its time asleep/waiting; an event arrives, a short session starts, the agent records a "red spec" of what must carry over to the next session, then goes back to sleep until the next wake event. Two extra design surfaces sit on top of this loop: **permissions** (what the agent may do when nobody is watching) and how results get back to the user — Yang's explicit warning: build this without appropriate permission control and you get high-stakes, highly consequential risk. Tracing one event end to end: it arrives via inbox or timer (timer = scheduled task); the agent reads its memory and its permissions to determine available tools/resources; if it has something to report, it surfaces through the outer "report back" box; the user's reply can itself become the next triggering event.

### 6. General user modeling (18:02–30:14)
The **General User Model (GUM)** is introduced as a more ubiquitous perception layer: it continuously recaps what the user does on-screen and stores **propositions about the user, each with a confidence score**, acting through suggestions and executions rather than committed actions. Worked example: a short clip of someone watching ice cream recipes yields a proposition like "the user enjoys eating ice cream and viewing ice cream recipes," confidence 0.8 — illustrating that even thin screen evidence supports probabilistic inference.

Yang demonstrates with propositions GUM generated about *her own* computer use: "nervous about teaching CS224N next quarter" (confidence 0.4), "wakes up every day at 5:00 AM" (0.9), "excited about retreat in general" (high confidence). The payoff example: while she was stuck making slides, a colleague messaged asking where her slides were; the model — knowing she typically has a student (Omar) make her slides, not that she makes them herself — proactively drafted a message to Omar asking him to finish the talk, rather than naively offering to generate slides itself. This is proactivity grounded specifically in *how* she actually works, not a generic offer to help.

**Underlying method**: at each time step the model takes a screenshot, judges whether it's appropriate information to use, forms propositions, retrieves related prior context (echoing [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]]'s retrieval pattern) to decide whether to revise existing propositions, and continuously maintains a **local user model** — the substrate on top of which the lecture's **GUMBO** proactive-agent system is built.

**Connecting to mixed-initiative design (Clippy's real ancestor)**: Yang revisits the 1990s formalism to show how it maps onto modern proactive agents. Define, at each critical decision moment: **P(τ)** — the model's confidence a given suggestion/action will be useful; **Benefit (B)** — the payoff if the suggestion is useful and delivered; a **cost of false positive (C_FP)** — the cost of interrupting when the suggestion turns out not useful; and a **cost of missing** — the cost of staying silent when the suggestion *would* have been useful. This converts "should I interrupt?" into an explicit utility-maximization comparison. Historically, every term (P(τ), B, C_FP) required its own hand-engineered feature model, so combining them compounded errors across models (error cascade). Today, because a rich local user model already exists, you can simply *query* that same model for estimates of P(τ), B, and C_FP — a single meta-model backing the whole decision, where a better user model yields better parameter estimates, which in turn improves the user model (a virtuous loop Yang flags as the thing that makes this newly tractable).

**Evaluation results**: an initial GUM evaluation ran on 3,600 emails from 18 users — human raters judged the inferred propositions as generally accurate, with the model deliberately conservative about confidence (desirable — you don't want an uncalibrated, overconfident model). A follow-up study had 5 users try the full proactive system for over a week; evaluated qualitatively rather than purely by table. Standout case: a student planning a move to Seattle for an internship — the system inferred the budget, timeline, and worry level from ambient context (half the relevant conversation wasn't even in English) and proactively worked backward from the move-in date to build a schedule and identify movers — contrasted explicitly against the reactive alternative, which would have required the student to explicitly state budget, dates, and destination in English before the agent could help at all.

**Q&A — memory conflicts and staleness**: a student asks how GUM handles propositions that go stale or conflict. Yang: this is the same classic memory challenge the course covers elsewhere — the system currently windows to roughly the last two-to-three weeks, continually updates, and stores contextual descriptors alongside each proposition (e.g., distinguishing "didn't like ice cream as a kid" from a current preference) so conflicting information can be situated rather than simply overwritten. She is explicit that this remains "a big challenge" — memory must track an evolving person, and boundary cases (recent preference changes) are not handled especially well yet.

### 7. Predicting user actions (30:14–39:11)
Yang pivots to the **predict** stage with an explicit disclaimer: not every proactive agent needs an explicit prediction step — triggers and standing goals work without one — but a good **next-action prediction (NAP)** generalizes better than hand-written rules, because it doesn't require enumerating situations in advance.

**Worked framing**: someone is watching videos, gets a message asking for a research update, and the model predicts what they'll do in the next five minutes — this is the **LongNAP (long-context next-action prediction)** system. Formally: pick a **past context window** (e.g., last 2–5 minutes), a **future prediction horizon** (next second to next few minutes — beyond roughly an hour becomes very hard), and learn a **policy** mapping context to predicted future action. A design principle guiding this: new data should inform predictions *immediately* — weight-based/parametric learning is too slow for this, so LongNAP leans on **in-context learning**: retrieve relevant *past reasoning* for this specific user and use it as in-context examples, rather than retraining weights per observation.

**Data and self-supervision**: trained on the **Screenomics** dataset (a Stanford effort tracking 1,000+ people's screen use over a month); the lecture's models used a sample of 20 users, drawing on 1,800 hours of screen use — already 1.9 million screenshots. Next-action prediction is naturally **self-supervised**: predict several candidate futures, wait a few seconds to a minute, observe what the user actually did, and score the prediction as a reward — no separate label collection needed.

**Three-step inference loop**: (1) reason about what's relevant and retrieve it from memory, (2) use the retrieved context to reason about the current situation, (3) predict the next few actions from that reasoning; during training, the actual outcome (observed after waiting) becomes the reward signal scored against the prediction.

**Results**: LongNAP outperforms both supervised fine-tuning (SFT) and plain few-shot prompting across the two base models tested. A striking per-user finding: training one model per user reveals some users are highly predictable and others are genuinely hard to predict — a real, measured heterogeneity in how routine different people's computer use is. Visualized traces show the model sometimes retrieving context from several days earlier to inform a current-moment prediction. Sample reasoning traces: one inferred "habitual and possibly patterned behavior of completing surveys and managing their Yahoo mailbox," predicting a "click Next" action; another inferred browsing an interactive map and viewing house-listing photos — in both cases the model explicitly narrates *why* it expects a given next action, not just the action itself.

### 8. Evaluation of proactive agents — open Q&A (39:11–44:13)
A cluster of audience questions probes the study design and its implications. **On the Screenomics methodology**: the full dataset tracks 1,000+ people over a month; the lecture's work sampled roughly 20 of them, still an enormous volume of data for even that small a sample. **On emotional discomfort with being modeled**: a student raises that being described by a model can feel unpleasant regardless of accuracy. Yang acknowledges this directly (and flags she'll return to user-impact in ~20 minutes under privacy) — the core bottleneck today is that agents don't yet know users well enough to be maximally useful (e.g., a coding-session-only agent has no way to know your ice cream preferences), so more context yields more utility, but more context also means more exposure — "a utility and privacy trade-off." A secondary observation from user studies: people report learning things about themselves from what the model infers. **On the parallel to recommender systems**: Yang agrees the connection is real and close — recommenders are an earlier-generation, narrower-scope user model (one context → one model → one application: watch history → next movie; friend graph → next follow), whereas proactive agents generalize this across many contexts simultaneously (shopping history *and* coding sessions *and* calendar), which is precisely why the context-vs-exposure trade-off is sharper here. **On user simulators**: better user models could plausibly power better *user simulators* — "digital twins" that model not just facts about you but your actual workflow patterns (how you type, how you code), useful for downstream simulation/testing.

### 9. Scoring and metrics (44:13–50:55)
Yang names this explicitly as a genuinely hard problem with no clean threshold: contextual integrity (what's acceptable to suggest, for which audience) sits in tension with the fact that more context produces both better results *and* more disclosure. On the technical side, **timing** is critical — interrupting constantly feels annoying; never speaking up feels useless; getting the timing and the content both right matters, and the acceptable bar shifts with stakes (an urgent, high-value interruption during focused work is welcome; a low-value one — Yang's example, an ice cream discount pop-up — is not, in "probably the lecture with the most ice cream mentioned in history").

**Reward-based evaluation framing**: define environment state and user activity, predict candidate future tasks to offer, define a reward based on whether the user accepts or rejects the suggestion, and maximize over this. Since real interaction data for this is scarce, researchers build **synthetic environments**: real computer-use traces seed simulated coding/writing/everyday tasks; a **user-simulator agent** role-plays the person; an **environment gym** converts the simulator's actions into events and tracks state; the proactive agent observes events and offers help, and simulated acceptance/rejection generates further events — a closed loop that produced roughly **6,000 training events** in the cited study. A **reward model** trained against human-annotator judgments of "would a person accept this help?" reached **91.8** agreement — strong, but notably: training on this synthetic data measurably helped real evaluation metrics too (F1 improved from 60 to 67 on one tested model). The **false-alarm rate** is the sobering number: even after fine-tuning, one model (Qwen) still false-alarmed roughly half the time (56% → 50%) — meaning roughly half of all offered help was rejected even in the *improved* model, underscoring that "chime in at the right time with the right content" remains genuinely unsolved.

**Splitting the metric in two**: "when to assist" is framed as a per-timestep classification problem (accuracy/precision/recall on "is now a good moment?"), while "how to assist" evaluates the generated content itself (intent accuracy, semantic similarity to what would actually help). The gap between the two is stark: timing-only scores land around 60–70%, while content-quality scores top out around **38% at best** — timing is comparatively tractable; getting the actual content of the help right is much harder. One confound Yang flags directly: these studies often use "when the user opened an AI tool themselves" as ground truth for "the right moment" — but it's genuinely unclear whether a suggestion offered two minutes earlier, or one minute later, would have been equally or more welcome; the "right moment" boundary is inherently fuzzy to measure, not just fuzzy to model.

### 10. Case study: the Coco agent (50:55–54:06)
**Coco** is presented as a fuller integration of everything covered so far: it tracks cross-app, multi-day user activity and must itself decide when it has gathered enough context to offer help. Its defining architectural choice is a **dual-agent split**: an **observer agent** runs always-on, locally, learning to trigger proactive support, observe activity, and maintain the user model; a separate **execution agent** is triggered only on demand and can run on a server/external API — a clean separation between "watches constantly" (cheap, local, privacy-friendlier) and "does the heavy generative work" (expensive, powerful, only invoked when needed). User interaction with execution-agent output (and edits users make to its suggestions) feeds back to improve the on-device observer. Two concrete learning signals: **user reactions** (accept / reject / ignore, including the *difference* between a suggestion and a user's edit of it) and **workflow analysis** (detecting when a user is deeply focused — don't interrupt — versus visibly stuck — an opening for help). In a 10-person, one-week study, the proxy metric for "good timing" improved from an F1 of **0.2 to 0.5** over the week as the system adapted to each user's patterns — a concrete demonstration that the feedback loop itself, not just the base model, drives the improvement.

### 11. Privacy and ethics (54:06–58:50)
Yang opens with a user quote capturing the whole tension in one sentence: *"If I didn't know and trust you, I would never install this thing."* The core paradox restated: more information makes the agent more useful and simultaneously exposes more of the user. The organizing framework offered is **contextual integrity** — certain information is appropriate for certain audiences and contexts, never universally "fine" or "not fine" to use; this framing supports concrete interventions like auditing information flows, choosing not to observe certain signals, or withholding certain outputs. A real, contemporaneous (early-2026) example: **Muse**, a personal agent, generated a suggestion for a user that was clearly inappropriate and triggered public debate on X — cited as evidence this is a live, not hypothetical, failure class.

The lecture enumerates the open risk surface directly: **contextual privacy / information flow** (OK for a parent to know, not OK for a classmate, etc.); **always-on observation breadth** (screen, messages, calendar, location all potentially in scope); **bystander data** (your Slack conversation partners, video-call co-participants, and other third parties did not individually consent, even if you did); **sensitive inference** (health, finances — should the agent act on inferences here at all, and where's the line?); and, tying back to [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]], **malicious or unprompted disclosure**, **prompt injection**, and **wrong-audience/wrong-recipient delivery** (the Muse incident is explicitly framed as exactly this).

Yang's closing framing is deliberately non-defeatist: these issues don't mean the technology shouldn't be used, but that each issue needs a named mitigation and a deliberately chosen boundary. Concrete mitigations mapped one-to-one onto the risks above: **contextual-integrity checks** to filter information flow; **minimal information capture / on-device, local-only processing** so data never leaves the user's control; **third-party data removal** for bystander data; **user opt-in/opt-out control over sensitive-topic inference**; **requiring user confirmation before any unprompted disclosure**; and reusing [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]]'s prompt-injection mitigations directly.

As a capstone-level observation worth holding onto: this is the same reliability-vs-capability gap [[Lecture 1 - What Are AI Agents|Lecture 1]] opened the course with, now expressed as a privacy/trust problem rather than a pure-performance one. A proactive agent can be highly *capable* at inferring what you need and still be unreliable — and actively harmful — if it cannot reliably judge *when* disclosure, interruption, or action is appropriate. Capability (can it infer correctly?) and reliability (will it act on that inference safely, consistently, and at the right moment?) remain separable properties all the way to the end of the course.

### 12. System optimization and closure (58:50–1:02:03)
A brief systems note: Coco runs on a **DGX Spark**, with only the observer agent local and the execution agent free to use external APIs/models — the first token arrives sooner and the system can reuse earlier computation, and a memory manager can move training state to host memory and restore it when training resumes, letting the same hardware flexibly serve both the always-on observer and the occasionally-invoked execution agent.

Yang closes the lecture — and the course — with a deliberately open list of unresolved questions rather than a tidy summary: *What is the right time for proactively interrupting? How do we know whether the help is useful? What should the agent keep, forget, or never use? How does it take action safely? Is always-on really affordable, and for whom?* (noting the course didn't go deep into memory/battery/hardware costs). *Whose agent is it?* — flagging that a platform-provided agent may carry incentives (engagement, purchase) that diverge from the user's own interest, a design question every proactive-agent builder or deployer has to resolve explicitly. And finally the **bystander effect**, restated as the lecture's last open problem: other people appearing in your chats, calendars, and screen use are observed too, without having separately consented. Yang ends by thanking the class and marking this as the end of CS329Z.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it connects elsewhere in the course |
|---|---|---|
| Reactive vs. proactive agent | Waits for explicit instruction vs. anticipates needs and acts/suggests before being asked | [[Lecture 1 - What Are AI Agents|Lecture 1]]'s workflow-vs-agent axis, generalized |
| Perceive → Model → Predict → Act | The four-stage proactive-agent framework; Predict is optional | Builds on [[Lecture 1 - What Are AI Agents|Lecture 1]]'s five-part skeleton |
| Trigger / interrupt gate / feedback | The three new components proactivity adds to the classic agent diagram | — |
| General User Model (GUM) | Continuous, confidence-scored propositions about the user from screen observation | [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]] (memory design), [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]] (retrieval) |
| Mixed-initiative utility equation | Interrupt iff P(τ)·Benefit > (1−P(τ))·Cost_false_positive (plus cost of missing) | Traces to Horvitz, 1990s HCI |
| Next-action prediction (NAP) / LongNAP | Predict the user's next actions from retrieved past context, self-supervised by waiting and observing | — |
| Dual-agent architecture (Coco) | Always-on local observer + on-demand external execution agent | [[Lecture 8 - Multi-Agent Systems, When More Agents Help or Hurt|Lecture 8]] (division of labor across agents) |
| "When to assist" vs. "how to assist" | Timing is a classification problem (60–70% scores); content quality is much harder (≤38%) | [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]], [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents|Lecture 13]] |
| Contextual integrity | Information is appropriate for some audiences/contexts, never universally "fine" | [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]] |
| Bystander data | Third parties appearing in your data (chats, calls) who never separately consented | [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]] |

## Explain it simply (the Feynman test)
Imagine a very attentive personal assistant who has worked for you for years. A **reactive** assistant only moves when you give a specific instruction — "book me a 2pm flight to Seattle." A **proactive** assistant notices you've been anxiously re-reading an email about moving to Seattle, remembers your usual budget, and already has a shortlist of flights and movers ready *before you ask* — because they've built up a working model of how you operate. That working model is exactly what the **General User Model** is: a running list of sticky notes about you ("wakes at 5am," "has a student do their slides," "nervous about the CS224N class"), each one tagged with how confident the assistant is about it.

Now, the hardest part of being a *good* proactive assistant isn't knowing things about you — it's knowing when to actually say something. Think of a brilliant but socially clumsy coworker: if they interrupt you every thirty seconds with a minor observation, you'll want to mute them; if they never say anything even when something urgent comes up, you'll wonder why you keep them around. The lecture's 1990s-era mixed-initiative equation is just the math version of "is this worth interrupting you for?" — weigh how confident the assistant is that this is actually useful, against how valuable it would be if right, against how annoying (or worse) it would be if wrong.

Finally, the privacy half of the lecture is the cost of that same trick. The more the assistant watches (your calendar, your screen, your messages), the better it gets at anticipating you — but it's also now watching the other people who show up in your calendar, screen, and messages, who never agreed to be watched at all. That's the **bystander problem**, and the lecture is honest that nobody has fully solved it yet.

## First-principles breakdown

**Claim examined**: "A proactive agent should act whenever it is confident the action would help the user."

1. **Plain restatement**: if the model's confidence that a suggestion is useful (P(τ)) is high, the agent should act or suggest.
2. **Decomposition into ground truths**: the lecture's own mixed-initiative formalism shows confidence alone is insufficient — the decision requires *at least* two more quantities: the benefit if correct (B) and the cost of being wrong (C_FP), plus the cost of staying silent when help was actually wanted. A high-confidence but low-benefit, high-cost-of-interruption suggestion (the ice cream discount pop-up during focused writing) should still *not* fire, while a lower-confidence but very-high-benefit, low-cost-of-interruption suggestion (an urgent, high-value alert) *should* fire even with more uncertainty. Confidence is one input to a genuine four-term trade-off, not a standalone trigger condition.
3. **Empirical check**: the lecture's own evaluation numbers support this directly — even a fine-tuned model still had a false-alarm rate near 50%, meaning "the model was confident enough to suggest it" and "the suggestion was actually welcome" diverge substantially in practice; confidence calibration and the surrounding utility weights are evidently both imperfect and both necessary.
4. **Rebuilt plainly**: the right question is never "am I confident?" alone — it's "given my confidence, the stakes if I'm right, and the cost if I'm wrong (including the cost of interrupting someone who is focused), does acting now beat staying silent?"
5. **Boundary this reveals**: this decomposition breaks down anywhere the four terms (P(τ), B, C_FP, cost-of-missing) cannot be reliably estimated at all — e.g., truly novel situations with no retrievable precedent in the user model, where even a well-calibrated P(τ) is really just a guess about a guess. This is exactly the condition the lecture flags as unresolved in its closing open questions ("how do we know whether the help is useful?").

**Claim examined #2**: "Giving a proactive agent more context about a user is a straightforwardly good design choice, because it makes the agent more useful."

- **Ground truth**: the lecture states directly that "by giving more context, you gain more utility... by gaining more utility, you also get more data exposed," and frames this explicitly as a *trade-off*, not a one-directional improvement.
- **Chain**: utility and exposure are not independently adjustable — in the architectures discussed (GUM, LongNAP, Coco), the same mechanism (broader, more persistent observation) that improves predictions also increases what's observed and retained, including about bystanders who never consented.
- **Boundary**: this is why Coco's dual-agent split (local observer vs. remote execution agent) and the lecture's mitigation list (minimal capture, on-device processing, opt-in sensitive-topic inference) exist — not as alternatives to "more context," but as ways to try to decouple utility gains from exposure costs partially, never fully. The lecture is explicit that no single threshold cleanly separates "enough context to be useful" from "too much context to be safe" — it is an ongoing design negotiation, not a solved constraint.

## Visual representation

### The proactive-agent loop: Perceive → Model → Predict → Act, plus the three new boxes
```mermaid
flowchart TD
    EVT[Trigger\nevent / timer / message] --> PER[Perceive\nscreenshots, keystrokes, app activity]
    PER --> MOD[(Model\nGUM: confidence-scored\npropositions about the user)]
    MOD --> PRED{Predict\n(optional)\nnext-action forecast}
    PRED --> GATE{Interrupt gate\nP(tau) * Benefit vs\nCost of false positive}
    MOD --> GATE
    GATE -->|fire| ACT[Act\nsuggest / execute]
    GATE -->|stay quiet| PER
    ACT --> FB[Feedback\naccept / reject / edit / ignore]
    FB --> MOD
```

### Dual-agent architecture (Coco): local observer vs. on-demand execution agent
```mermaid
flowchart LR
    subgraph LOCAL["Local device (cheap, always-on, private)"]
        OBS[Observer agent\nwatches activity\nmaintains user model\ndecides when to trigger]
    end
    subgraph REMOTE["Server / external API (powerful, on-demand)"]
        EXE[Execution agent\ngenerates the actual\nsuggestion or action]
    end
    OBS -->|context + trigger| EXE
    EXE -->|suggestion| USER[User]
    USER -->|accept / reject / edit| OBS
    OBS -->|workflow signal:\nfocused vs. stuck| OBS
```

### Scoring proactivity: timing and content are separate, unequal problems
```mermaid
flowchart TD
    SUG[A proactive suggestion] --> T{When to assist?\nclassification per timestep}
    SUG --> C{How to assist?\nintent accuracy, semantic similarity}
    T --> TSCORE[Timing scores: ~60-70%]
    C --> CSCORE[Content scores: up to ~38%]
    TSCORE --> GAP[Large gap: knowing WHEN\nis easier than knowing WHAT]
    CSCORE --> GAP
```

## Worked example — built directly in your vault
Built `Examples/Lecture16-interrupt-utility-decision.py`: a runnable implementation of the lecture's mixed-initiative interrupt decision (Section 6) — the expected-utility comparison that decides whether a proactive agent should fire a suggestion. Given a confidence `P(tau)`, a benefit `B` if the suggestion is useful and accepted, a cost `C_fp` for interrupting when it wasn't wanted, and a cost `C_miss` for staying silent when it would have helped, the script computes `EU(interrupt) = P(tau)*B - (1-P(tau))*C_fp` against `EU(silent) = -(P(tau)*C_miss)` and decides. It runs five scenarios lifted directly from the lecture's own examples (the urgent high-value alert during focused writing that *should* interrupt despite the user being busy; the ice-cream-discount pop-up that should *not*; a borderline case) and asserts the decisions match the lecture's stated reasoning, then prints a small sensitivity sweep showing how the decision boundary shifts as confidence changes — making concrete exactly why "the model was confident" is not, by itself, sufficient justification to interrupt.

## Real-world implementation guide
If you are building or evaluating any proactive agent — a scheduling assistant, an inbox triager, a coding-agent that offers unsolicited help — this lecture's framework gives you a concrete design checklist:
1. **Decide, per feature, whether you actually need the Predict stage.** The lecture is explicit that Perceive → Model → Act works without an explicit next-action predictor; add prediction only when you need it to generalize across many unenumerated situations, since it's the most expensive and hardest-to-evaluate piece (content-quality scores topped out near 38% in the cited work).
2. **Never let "the model is confident" be the sole trigger condition.** Implement the four-term utility comparison (confidence, benefit, cost of a false positive, cost of missing) explicitly, even if every term starts as a rough heuristic — this is the single most load-bearing idea in the lecture and the direct fix for "my agent is too chatty" or "my agent never says anything useful."
3. **Split your own evaluation into timing and content, scored separately**, exactly as the lecture does — a system that's great at knowing *when* to speak but bad at *what* to say (or vice versa) will look deceptively okay on a single blended metric.
4. **Default to the cheapest, most private architecture that can still do the job**: a local/on-device observer for anything that only needs pattern-watching, escalating to a more powerful remote execution agent only once a trigger fires — the Coco pattern — rather than running an always-on, maximally-capable model against raw user data by default.
5. **Write down, explicitly, what the agent is never allowed to act on without confirmation**, and treat it the same way [[Lecture 1 - What Are AI Agents|Lecture 1]]'s OpenCloud email-deletion failure treats standing instructions — as something that must survive memory compression and context pruning, not as a prompt line you hope persists.

Checklist for this week:
- [ ] For one proactive feature you've used (an email "smart compose," a calendar auto-scheduler, an IDE's inline suggestion), identify which of Perceive/Model/Predict/Act it skips, and whether that's a deliberate simplification or a real gap.
- [ ] Run `Examples/Lecture16-interrupt-utility-decision.py` and change the cost-of-false-positive value for the ice-cream-pop-up scenario until the decision flips, to feel the actual sensitivity of the trade-off rather than just reading about it.
- [ ] Write one sentence naming a piece of your own data (screen activity, messages, calendar) you would not want a proactive agent to use even if it would improve its suggestions — this is the contextual-integrity line the lecture argues every deployer must draw explicitly.

## What the source doesn't tell you — community perspective (2024–2026)
- **The Screenomics-based studies in this lecture use small samples (18–20 users) by necessity**, because this kind of dense, continuous screen-recording data is extraordinarily expensive and privacy-sensitive to collect at scale — this is a real and widely acknowledged limitation across HCI/personalization research generally, not specific to this lecture's work: findings about "which users are predictable" or "how often suggestions are accepted" from a 20-person sample should be read as suggestive, not as population-level statistics, until replicated on larger and more demographically varied cohorts.
- **The "false alarm ~50% even after fine-tuning" result is consistent with a broader pattern in recommendation and proactive-assistance research**: acceptance/rejection rates for machine-generated suggestions (ranging from UI autocomplete to notification systems) have long clustered well below what naive accuracy metrics suggest, precisely because offline evaluation (reward models, held-out F1) systematically overestimates how suggestions land with real users in their actual moment-to-moment context — a long-standing, cross-industry gap between offline and online (A/B-tested) performance that this lecture's numbers fit squarely into.
- **The Muse incident the lecture cites as a real, contemporaneous (early-2026) controversy is, as presented, a secondhand account of a social-media discussion rather than a citation to a published post-mortem** — treat the specific framing ("a bad suggestion that caused debate on X") as illustrative of a real and recurring class of risk (a personal agent surfacing something it shouldn't to the wrong audience), but verify the specific incident against Muse's own public statement, if one exists, before citing exact details elsewhere.

## Deeper commentary — how this applies to your setup specifically
Every time Claude Code in this vault reads a file, notices a pattern across your notes, or infers what you're likely to want next (e.g., inferring that you want the established Lecture-1-style template rather than asking you to specify it from scratch), it is doing a lightweight version of the Perceive → Model → Act loop this lecture formalizes — minus, deliberately, the always-on observation and the Predict/trigger machinery, since this agent only runs when you invoke it. The mixed-initiative utility framing is worth internalizing as a habit for any tool you configure to act with increasing autonomy on your behalf (auto-accepted edits, scheduled automations, standing instructions in a CLAUDE.md-style file): the right question is never just "is the model probably right?" but "what does being right save me, and what does being wrong here actually cost?" — exactly the four-term trade-off this lecture spends its middle section formalizing.

As this is the final lecture of the course, it's worth explicitly closing the loop back to [[Lecture 1 - What Are AI Agents|Lecture 1]]'s opening frame. Lecture 1 argued that an agent's raw capability (can it solve the task?) does not predict its reliability (will it behave consistently, robustly, and safely when it matters?) — a gap evidenced there by cases like OpenCloud silently dropping a standing "confirm before deleting" instruction during memory compression. This lecture's entire second half — the ~50% false-alarm rate even after fine-tuning, the 38%-ceiling on "how to assist" content quality, the still-unresolved bystander and contextual-integrity problems — is that exact same gap, now visible at the frontier of agent design: a system capable enough to infer, with real sophistication, that you're moving to Seattle and need a budget-aware schedule is not automatically reliable enough to know it shouldn't surface an ice-cream coupon during focused work, or that a suggestion drafted from your calendar shouldn't be shown to the wrong person. Proactivity is where that gap is hardest to paper over, because the agent is, by definition, acting without being asked — which is exactly why this lecture, and this course, end here rather than with a declared solution.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before adding any "proactive" behavior to a tool you build or configure, write down explicit estimates (even rough ones) for confidence, benefit, cost-of-false-positive, and cost-of-missing — don't let "the model seems confident" be the whole justification.
- [ ] If you evaluate a proactive feature (yours or a vendor's), ask for timing accuracy and content quality as two separate numbers, not one blended score — per the lecture's own 60-70%-vs-38% gap, a single number will hide which half is actually broken.
- [ ] Run `Examples/Lecture16-interrupt-utility-decision.py` and verify, in your own words, why the ice-cream-pop-up scenario and the urgent-alert scenario reach opposite decisions despite the agent potentially having similar confidence in both.

## Questions / things to decide for your own vault
- Whether to treat "proactive" automations in your own tooling (scheduled tasks, auto-triggered agents) as requiring the same explicit utility write-up this lecture formalizes, or whether that's overkill for low-stakes personal automations — your call based on how consequential a wrong guess would actually be.
- Whether, now that the course is complete, you want a standing cross-lecture synthesis note (the MOC) that explicitly traces the reliability-vs-capability thread from [[Lecture 1 - What Are AI Agents|Lecture 1]] through to this lecture's closing bystander-effect question — this note draws the connection narratively, but a dedicated synthesis page is a separate, optional project.

## Practice
- Exercises: [[Lecture 16 - Exercises]] · Answers: [[Lecture 16 - Exercises - Answers]]
- Quiz: [[Lecture 16 - Quiz]] · Answers: [[Lecture 16 - Quiz - Answers]]
- First-principles assignments: [[Lecture 16 - First-Principles Assignments]] · Answers: [[Lecture 16 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cs329z/lecture16` — see [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]

## Sources (external, beyond the original material)
- [Shaikh, Omar, et al. "Creating General User Models from Computer Use." UIST 2025](https://arxiv.org/abs/2505.10831) — the GUM paper this lecture's "general user model" and GUMBO sections are built on
- [Horvitz, Eric. "Principles of Mixed-Initiative User Interfaces." CHI 1999](https://dl.acm.org/doi/10.1145/302979.303030) — the formal utility/interruption framework the lecture's mixed-initiative equation is adapted from
- [Card, Moran & Newell. "The Keystroke-Level Model for User Performance Time with Interactive Systems." CACM 1980](https://dl.acm.org/doi/10.1145/358886.358895) — the GOMS/Keystroke-Level Model cited for 1980s user-behavior modeling
- [Maes, Pattie. "Agents that Reduce Work and Information Overload." CACM 1994](https://dl.acm.org/doi/10.1145/176789.176792) — the interface-agents paper cited for 1990s "learn by watching" systems
- [OpenClaw (GitHub)](https://github.com/sst/opencode) — the open-source always-on personal-agent architecture discussed in sections 1 and 5 (note: verify the specific project referenced, as "OpenClaw"-style open personal-agent projects proliferated in 2025-2026)
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework

## Footnotes
[^1]: Shaikh, Omar, et al. "Creating General User Models from Computer Use." UIST 2025 — the central reading for this lecture, source of the General User Model (GUM) and proposition/confidence framework discussed from ~18:02 onward.
[^2]: Horvitz, Eric. "Principles of Mixed-Initiative User Interfaces." Proceedings of CHI 1999 — source of the mixed-initiative 2x2 utility table and design principles discussed at ~7:26.
[^3]: Card, Stuart K.; Moran, Thomas P.; Newell, Allen. "The Keystroke-Level Model for User Performance Time with Interactive Systems." Communications of the ACM, 1980 — source of the GOMS/Keystroke-Level Model cited at ~6:18.
[^4]: Maes, Pattie. "Agents that Reduce Work and Information Overload." Communications of the ACM, 1994 — source of the 1990s "interface agents" (learn-by-watching) concept cited at ~6:51.

## Claude's pick — what I'd flag as most important
- The four-term interrupt-utility decision (confidence, benefit, cost of false positive, cost of missing) is the single most reusable idea in this lecture — it is directly applicable to any system you build that might act without being explicitly asked, far beyond personal agents.
- The "when to assist vs. how to assist" scoring split, and the stark gap between them (60-70% vs. ≤38%), is the most important evaluation-design lesson: a blended proactivity metric will systematically hide which half of the problem is actually unsolved.
- As the course's closing lecture, its real payload is the explicit admission that proactivity does not resolve [[Lecture 1 - What Are AI Agents|Lecture 1]]'s capability-reliability gap — it relocates that gap to the single highest-stakes moment an agent faces: deciding, alone, whether to act.

## Related
- Previous: [[Lecture 15 - How Coding Agents Work, SWE-agent and Claude Code]]
- Next: none — final lecture of the course
- MOC: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC]] *(not yet built — pending remaining lectures)*
