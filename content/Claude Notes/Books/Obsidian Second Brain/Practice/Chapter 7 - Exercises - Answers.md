---
tags: [practice, exercises, answers]
---
# Chapter 7 — Exercises — Answers

See questions: [[Chapter 7 - Exercises]]

**1.** The dashboard reads the `Status` frontmatter field, not your actual mental model of the project. Open the project note directly and check the literal value of `Status:` in its frontmatter — it's almost certainly still set to `On Hold` from an earlier state and was never updated when work resumed. Fix: change the field to `Active`. This is the exact failure the book warns about: "the dashboard is only as truthful as the notes it reads." The dashboard itself has no bug to fix; the project note does.

**2.** A good entry follows the book's format (date: decision, one sentence of reasoning):
```
## Decisions Made
- 2026-XX-XX: Discovered fossil.com/en-be redirects based on request geo-IP rather than URL path alone — Playwright suite now pins a BE-specific proxy/header on every run to avoid false failures from being redirected to the wrong locale.
```
The key qualities: it's dated, it states what was discovered/decided, and it states *why* — so a future reader doesn't have to re-derive the reasoning from scratch.

**3.** Starting point: the project note itself (`01-Projects/Fossil BE Health Check/Project Overview.md`) for Status/Due/Goal. Then the Backlinks panel on that note surfaces every meeting note, research note, and decision reference pointing at it — no separate index needed. The Decisions Made section specifically answers "why is it built this way" without the teammate needing to ask. The Tasks section shows what's pending. This is the chapter's core claim made concrete: the full story is reconstructable purely by following links outward from one note, with zero verbal handoff required.

**4.** The dashboard is a pure reflection of frontmatter — it has no independent knowledge of reality. Scenario: you finish a project in your head, mentally move on, but never flip `Status: Active` to `Completed`. The dashboard will keep showing it as active indefinitely, and anyone trusting the dashboard (including future-you) will believe work is still pending when it isn't. The dashboard can't tell the difference between "genuinely active" and "forgotten to update" — it just renders whatever the frontmatter says, accurately but possibly dishonestly, depending entirely on your discipline.

**5.** A plausible fourth use case: Trigger — a scheduled Playwright run against fossil.com/en-be fails. n8n reads the test run's failure output (which assertion failed, what page state looked like, timestamp) via a webhook from the CI pipeline. It then either (a) appends a new entry to the Fossil BE Health Check project note's Tasks section ("- [ ] Investigate failed run from <date> (due:: <date+1>)") via the Local REST API, or (b) if the failure matches a known pattern (e.g. the geo-redirect issue resurfacing), auto-logs it as a candidate Decisions Made entry for you to confirm rather than silently fixing it. This mirrors the book's "daily standup digest" pattern but triggered by a test failure event instead of a clock.

**6.** Backlinks mean every note that references the project (a meeting note, a research note, a person mention) automatically shows up on the project note's own page, without you manually maintaining a list of "things related to this project." Asana's tasks don't have this — a task knows its project ID, but nothing *surfaces back* to the project view automatically from every document that happens to mention it, because Asana's tasks and your actual notes/writing live in two separate systems. In Obsidian, the project note becomes a live, self-assembling index of everything that touches it, built as a side effect of normal linking, not as a maintained artifact.
