---
tags: [practice, exercises, answers]
---
# Chapter 8 — Exercises — Answers

See questions: [[Chapter 8 - Exercises]]

**1.** Smart Connections builds embeddings — numerical representations of what a note *means*, not just the words it contains. Notes about "being reliable in meetings," "consistent follow-through," or "not overpromising to clients" would sit near "trust" in that meaning-space even without the literal word, because they describe the same underlying concept. The search compares the question's embedding to every note's embedding and returns the closest matches by meaning, not by shared vocabulary — this is the mechanical difference from keyword search.

**2.** Trigger: CI pipeline reports a failed Playwright run against fossil.com/en-be. n8n reads: which assertion failed, timestamp, relevant page/response state, and whether the failure matches a known pattern (e.g. the geo-redirect issue). n8n writes: either appends a dated Task to the Fossil BE Health Check project note ("Investigate failed run from <date>"), or — if the failure matches the known geo-redirect pattern — flags a candidate Decisions Made entry for the user to confirm rather than silently logging it as fact (since automated pattern-matching can be wrong, and the Decisions Made log should stay a human-verified record).

**3.** Taking "conclude" as the example: crossing the line looks like reading an AI-generated "Key Themes This Week" summary and copying its stated conclusion directly into your own reflection without actually re-examining the underlying notes yourself — e.g. accepting "unclear ownership is why projects get delayed" as settled fact because the AI said so, rather than treating it as a hypothesis to verify against your own memory of what actually happened. The visible symptom: your own written reflections start sounding like paraphrases of AI output rather than independent conclusions.

**4.** In Smart Connections' settings, replace the OpenAI API key field with Ollama's local endpoint (`http://127.0.0.1:11434`) and select a locally-pulled embedding model (e.g. `nomic-embed-text`) instead of an OpenAI embedding model. In Copilot's settings, do the same for its chat backend — select "custom/local" provider, point the base URL at the same local endpoint, and pick a locally-pulled chat model Ollama already has available. No API key is needed for either once pointed locally, since the request never leaves the machine.

**5.** Smart Connections' core value is *retrieval* — finding notes you didn't think to search for, based on meaning rather than keywords. Copilot's core value is *synthesis* — once you already have the right notes in hand (via `[[note name]]` references), it can summarize, compare, or draft from them in a real conversation. One finds; the other helps you think with what's found. Using only one covers half the workflow: Smart Connections alone leaves you to manually synthesize what it surfaces; Copilot alone requires you to already know which notes to reference, defeating the point of "I don't know the exact term I'm looking for."
