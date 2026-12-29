---
title: "Lecture 4 - Exercises"
tags: [practice, exercises, cs329z, lecture4]
---

# Lecture 4 — Exercises

No answers here — see [[Lecture 4 - Exercises - Answers]].

1. You're designing a customer-support agent that needs to (a) look up a customer's order status from an internal database, (b) issue refunds, and (c) answer general product questions. For each of these three capabilities, decide whether it should be exposed as a REST API, a function-calling schema, or an MCP server, and justify your choice using the lecture's three-generation framework.

2. Explain, in your own words, why Toolformer's "usefulness score" (the loss-comparison mechanism at ~38:17–41:03) can't simply use whichever candidate API call gives the lowest absolute loss — walk through what could go wrong if the filtering step didn't compare against the no-API-call baseline at all.

3. A team wants to scale their internal tool-use system from 5 hand-picked tools (Toolformer-style) to 500 tools pulled from their company's internal API gateway. Using the lecture's account of ToolLLM/Gorilla's approach, sketch the pipeline you'd build to generate training data for this, and name one place in that pipeline where errors from an earlier stage would compound into the final trained model.

4. Design a BFCL-style "relevance detection" test case: write a user query for which the *correct* agent behavior is recognizing that none of a given set of three tools (specify them) actually applies, and explain what response would count as correct versus what a model might incorrectly do instead.

5. The lecture draws a hallucination/error distinction for tool calls using AST-based matching, but notes (and this note's first-principles breakdown elaborates) that this method only checks structure, not argument *values*. Design one evaluation check you could add on top of AST matching to catch a structurally-valid call with a semantically wrong argument value (e.g. `get_weather(city="Atlantis")`), and explain the real-world data source or technique you'd need to make that check work.

6. Suppose your organization wants to adopt MCP for an internal tool but is worried about the "confused deputy" risk this note's community-perspective section raises (a malicious or buggy MCP server misusing the trust an agent places in it). Propose two concrete design safeguards — one at the protocol/access-control layer, one at the monitoring/audit layer — that would reduce this risk without abandoning MCP's reuse benefits.
