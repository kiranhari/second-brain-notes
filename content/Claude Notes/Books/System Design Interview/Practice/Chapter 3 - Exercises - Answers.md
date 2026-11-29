---
title: "Chapter 3 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 3 exercises — answers

Questions: [[Chapter 3 - Exercises]].

## 1. Clarifying questions for "design a ride-sharing app"

Modeled on the book's own news feed example style: "Is this for riders only, drivers only, or both?" (establishes feature scope, same as "is this a mobile app or web app"); "What is the core feature, just matching riders to drivers, or also payments, ratings, and route navigation?" (same as the book's "what are the most important features" question); "What is the expected scale, how many active riders and drivers?" (same as "what is the traffic volume"); "Do we need real-time location tracking, or is a periodic location update acceptable?" (establishes a real-time requirement, similar in spirit to the book's reverse-chronological-versus-ranked-feed question); "Should the system support ride scheduling in advance, or only on-demand requests?" (narrows scope the same way the book's media-type question does for the news feed).

## 2. Still clarifying at 20 minutes

This is a serious pacing failure against the book's own 45-minute budget, which allots only 3-10 minutes to Step 1. At 20 minutes with nothing drawn, the candidate has used up the entire remaining budget for steps 2 through 4 (which together should take 23-45 minutes) and has nothing to show for it. The fix in the next 2 minutes: state the remaining open questions as explicit assumptions out loud ("I'll assume X and Y since we're short on time, and flag that these are assumptions I'm making"), then immediately move to sketching the high-level design, since the book is explicit that an assumption stated out loud is an acceptable substitute for a fully resolved answer, and getting something on the board matters more at this point than perfectly resolving every open question.

## 3. A DNS-protocol tangent during a URL shortener deep dive

Per this chapter's own depth-calibration guidance, this tangent should generally be redirected rather than followed in full, unless the interviewer is explicitly and specifically asking for it as the deep dive focus. The book's own example of the "right depth" for a URL shortener is the hash function design, not low-level network protocol mechanics; explaining DNS internals in depth does not discriminate between a strong and weak system designer any more than the book's own cautionary EdgeRank example does. The better move is a brief, correct one-sentence answer about DNS's role (resolving a domain to an IP) and then asking directly whether the interviewer wants you to go deeper there or return to the URL shortener's own design, putting the altitude decision back in the interviewer's hands exactly as the book recommends doing whenever scope is ambiguous.

## 4. "I think this design is complete"

This directly violates the book's own quoted line: "Never say your design is perfect and nothing can be improved. There is always something to improve upon." Declaring completeness is treated as a factual error about how real systems work, not just an interview faux pas, since every real system has a next scale curve, a next failure mode, or a next operational concern. What the candidate should have said instead: name one specific, concrete limitation of the proposed design (for example, "this design handles the stated scale, but if traffic grew 10x, the single database would likely become a bottleneck, and I'd look at sharding it next"), demonstrating the "next scale curve" awareness the book's wrap-up step explicitly rewards.

## 5. A 3-question clarifying exchange for "design a parking garage reservation system"

Candidate: "Is this for a single garage, or a network of garages across a city?" Interviewer: "A single garage, for now." Candidate: "Can a user reserve a specific numbered spot in advance, or just a general 'a spot will be available' guarantee?" Interviewer: "Just a general guarantee; no specific spot numbers." Candidate: "What's the expected scale, how many spots and how many reservation requests per day?" Interviewer: "200 spots, a few hundred reservation requests per day." This exchange mirrors the book's own pattern exactly: platform/app-type question first, core-feature-defining question second, scale question third, each one narrowing the otherwise unbounded prompt into something concrete enough to start designing against.
