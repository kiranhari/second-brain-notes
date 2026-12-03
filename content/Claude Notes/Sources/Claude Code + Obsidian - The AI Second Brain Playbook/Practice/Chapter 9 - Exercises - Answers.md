Chapter note: [[Chapter 9 - Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)]]

# Chapter 9 — Exercises — Answers

**1. Research scientist persona mapping**
The chapter explicitly maps "research scientist → knowledge worker." That's the primary match: weekly lab meetings are meeting-heavy and decision-light per meeting, which is exactly the knowledge-worker shape (daily-note meeting capture, `people/` profiles, `/weekly-review-kw` with its "Their Open Asks" section catching follow-ups from lab meetings). But the scientist also makes occasional pivotal methodology decisions that compound over months — that's structurally closer to the founder's `projects/decisions/` pattern (low volume, high stakes, needs a dated record of context/decision/alternatives/expected outcome/invalidating signals). The correct answer borrows both: knowledge-worker as the base layer for weekly meeting capture, plus an optional `projects/decisions/` folder for methodology calls, without adopting the founder's investor-update framing (irrelevant here).

**2. Why append-only matters for scope/changes**
If a freelancer edits `scope.md` directly every time the client asks for something new, the file becomes a moving target with no record of what was originally promised versus what was added later. In a billing dispute, the freelancer has no dated, chronological evidence that a change was requested and agreed to — `scope.md` would simply show the current (edited) state, indistinguishable from what was agreed to on day one. The append-only discipline in `changes.md` is what lets the freelancer say "here is the dated entry showing the client agreed to this addition in week three," which is the entire failsafe the chapter describes. Editing `scope.md` in place destroys exactly that evidence trail.

**3. Five-section decision template**
Context (what was true at the time: market conditions, team state, constraints); Decision (the specific choice made, stated as a single clear sentence); Alternatives considered (what was on the table and explicitly rejected, with a one-line reason each); Expected outcome (what success looks like and by when); Signals to watch for that would invalidate the decision (specific, observable conditions, not vague "if it doesn't work out"). A good answer applies this to a real decision and keeps the whole thing to roughly two pages, matching the chapter's stated cap, and resists turning any one section into a multi-page essay.

**4. Personal vault layer vs. team tracker**
`projects/sprint-<n>/<ticket>.md` should hold the PM's *private* reasoning and context: why a ticket matters, side conversations that shaped it, risk notes, personal follow-up reminders, draft thinking before it's team-ready. Linear/Jira holds the *shared, authoritative* state: ticket status, assignee, due date, the single source of truth the whole team reads. Duplicating everything in both places is a mistake because it creates two systems of record that can drift out of sync — if status lives in both places, someone will eventually trust the stale one. The vault's value is specifically the context the team tracker has no field for, not a shadow copy of the tracker itself.

**5. Access-control, not aesthetics**
A correct answer identifies actual privacy boundaries in the reader's own situation — e.g., NDA'd client material, proprietary employer code, or personal-life content that shouldn't surface in a work-context Claude session — and only recommends a vault split where such a boundary genuinely exists. If no such boundary exists (e.g., a single job, no NDAs, no side projects), the correct answer is one vault, because the chapter is explicit that "for most readers of this book, one vault is correct" and splitting should never be driven by a desire for tidier folders.

**6. Adapting one of `kaizer1c`'s five pipeline parts**
Any of the five is defensible if the write-up specifies concrete inputs/outputs. Example for "weekly project review" adapted to a founder: the skill would scan `projects/<all>/` for last-modified timestamps, flag any project untouched for two weeks as an archive candidate, and append that candidate list as a new subsection in the founder's `_archive/weekly-reviews/<this-friday>-founder.md` output rather than a hard delete — mirroring `kaizer1c`'s own "list, not a hard delete, he reviews and acts" framing. The key grading point: the answer must preserve the original pattern's "suggest, don't auto-execute" discipline when adapting it.

---
Chapter note: [[Chapter 9 - Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)]]
