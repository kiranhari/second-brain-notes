---
title: "Ch9 Worked Example — Persona Variants"
source_chapter: "[[Chapter 9 - Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)]]"
tags: [book-notes, claude-code, obsidian, example]
---

# Ch9 Persona Variants — Adaptation Reference

This file summarizes, per persona, the concrete layered adaptations Chapter 9 describes on top of the generic five-folder vault (`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/`). It is a reference summary, not four separate vaults — the underlying system stays identical across all four.

## 1. Product Manager (PM)

**Extra folder structure:** `projects/sprint-<n>/`, one note per workstream (features in flight, blockers, scope changes, prior-sprint retro notes).

**`people/` usage:** `slack-archaeologist` subagent populates `people/<report>/` per direct report and `people/<stakeholder>/` per cross-functional partner.

**Weekly-review skill — `.claude/commands/weekly-review-pm.md`:**
```yaml
---
description: PM-specific weekly review. Reads sprint folder + people/ for 1:1 prep.
---
```
Reads (last 7 days): `projects/sprint-*/`, `daily/<date>.md`, `people/<everyone>/meetings/`.
Extracts: sprint deltas (scope changes, blockers, shipped items); 1:1 prep per direct report; stakeholder updates.
Outputs: H2 sections **Sprint / 1:1 Prep / Stakeholders** → `_archive/weekly-reviews/<this-friday>-pm.md`.

**A week in the life:** Monday morning, `/weekly-review-pm` from last Friday's run plus the weekend's daily notes feeds the standup. Before each direct-report 1:1, the PM re-reads that person's `people/<name>/meetings/` folder (surfaced automatically by the skill) instead of scrolling Slack history. Tickets stay in Linear/Jira; the PM's private read on each ticket lives in `projects/sprint-<n>/<ticket>.md`.

## 2. Founder

**Extra folder structure:** `projects/decisions/` at the **vault root** (not inside a project subfolder) — one file per significant cross-project decision, named `<date>-<slug>.md`, e.g. `2026-04-19-pricing-shift-to-usage-based.md`. Each file follows a fixed 5-section template: context, decision, alternatives considered, expected outcome, signals that would invalidate the decision. Two pages max.

**Weekly-review skill — `.claude/commands/weekly-review-founder.md`:**
```yaml
---
description: Founder weekly review. Aggregates decisions + shipped work into investor-update-ready bullets.
---
```
Reads (last 7 days): `projects/decisions/`, all `projects/<subfolders>/`, `daily/<date>.md`.
Extracts: decisions made (2-3 bullet summary each); shipped work (concrete deliverables only, no routine tasks); open questions/risks.
Outputs: H2 sections **Decisions / Shipped / Open Questions** → `_archive/weekly-reviews/<this-friday>-founder.md`. The "Shipped" section is written tight enough to paste into an investor update with light editing.

**A week in the life:** Friday afternoon the review runs; Sunday night, 30 minutes adds voice and context to turn the "Shipped" bullets into the investor email — no Sunday-night scramble from a blank page.

## 3. Freelancer

**Extra folder structure:** one subfolder per active client under `projects/` (e.g. `projects/acme/`, `projects/zenith/`), each containing:
- `scope.md` — original dated agreement, line items. **Append-only.**
- `changes.md` — every scope change, chronological, dated, with quoted-line-item delta. **Append-only.**
- `decisions.md` — client-specific architecture/workflow decisions.
- `meetings/` — dated meeting notes.

**Weekly-review skill — `.claude/commands/weekly-review-freelancer.md`** (fires Thursday afternoon, before Friday invoicing):
```yaml
---
description: Freelancer weekly review. Surfaces scope drift per client, produces billing summaries.
---
```
Lists active clients (`projects/` subfolders containing `scope.md`); for each, reads `scope.md`, `changes.md`, past-7-day `meetings/`, past-7-day `daily/` mentions.
Outputs per-client sections: hours/effort estimate, scope changes since last invoice, anything needing written confirmation before invoicing. Flags mismatched clients as "needs scope conversation before invoice." → `_archive/weekly-reviews/<this-friday>-freelancer.md`.

**A week in the life:** Thursday 3pm, the review flags that Client Acme's recent work includes a dashboard feature not in `scope.md` or `changes.md` — the freelancer confirms the verbal agreement in writing before Friday's invoice goes out, closing the week-three-to-week-eight gap the chapter opens with.

## 4. Knowledge Worker

**Extra folder structure:** none — the lightest of the four. The adaptation is a daily-note habit, not a folder.

**Discipline:** every meeting gets its own section inside that day's `daily/<date>.md`. `slack-archaeologist` populates `people/` profiles as conversations land.

**Weekly-review skill — `.claude/commands/weekly-review-kw.md`:**
```yaml
---
description: Knowledge worker weekly review. Aggregates meeting notes and surfaces forgotten asks.
---
```
Reads (last 7 days): `daily/<date>.md`, `people/<all>/meetings/`.
Extracts: meetings attended (one-liners); decisions made/witnessed; asks made of you (unacted); asks you made of others (unfollowed); "look at this later" items untouched.
Outputs: H2 sections **Meetings / Decisions / My Open Asks / Their Open Asks** → `_archive/weekly-reviews/<this-friday>-kw.md`. "Their Open Asks" is the load-bearing section.

**A week in the life:** Friday afternoon, the review surfaces a data-access request from Tuesday's 1:1 that never got followed up on — caught before it becomes an awkward Monday. Separately: WhatsApp voice notes route through Whisper transcription into `_inbox/`, then `/capture` into the right folder, since there's no native Claude Code path for WhatsApp audio.

## Common thread across all four
The generic vault (five folders, root `CLAUDE.md`, five hooks, five skills, three subagents) never changes. Each persona adds at most one or two folders and exactly one weekly-review skill file, tuned to what that role is actually accountable for in a given week.
