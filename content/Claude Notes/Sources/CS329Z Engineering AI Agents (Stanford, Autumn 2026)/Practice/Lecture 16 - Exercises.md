---
title: "Lecture 16 - Exercises"
tags: [practice, exercises, cs329z, lecture16]
---

# Lecture 16 — Exercises

No answers here — see [[Lecture 16 - Exercises - Answers]].

1. Explain, in your own words, why "the model is confident this suggestion would help" is not, by itself, a sufficient reason for a proactive agent to interrupt the user. Use the lecture's four-term utility framework (P(tau), benefit, cost of false positive, cost of missing) in your answer.
2. A friend is building a proactive email assistant and says, "the more of my friend's data I feed it — emails, calendar, Slack, browsing history — the better and safer it will be." Using the lecture's utility-vs-privacy trade-off, explain what's right and what's incomplete about this claim.
3. The lecture reports that "when to assist" scores around 60-70% while "how to assist" scores only up to about 38%. Propose a concrete proactive-agent feature (not from the lecture) and explain, specifically for that feature, why getting the timing right might be easier than getting the content right.
4. Trace through the Coco agent's dual-agent architecture (observer + execution agent) for a specific scenario: a user has been stuck on the same bug for 20 minutes. Describe what each agent does, in order, and why the split (rather than one single always-on powerful agent) makes sense here.
5. The lecture names the "bystander effect" as an unresolved open question. Design one concrete mitigation for a proactive agent that observes a user's video calls, and explain which of the lecture's listed privacy risks (contextual privacy, bystander data, sensitive inference, unprompted disclosure) it addresses and which it does not.
6. Using the mixed-initiative equation from the lecture, write out the formula for the expected utility of interrupting and the expected utility of staying silent, then explain in one sentence why a very high-benefit, very-high-cost-of-missing suggestion should fire even at only moderate confidence.
