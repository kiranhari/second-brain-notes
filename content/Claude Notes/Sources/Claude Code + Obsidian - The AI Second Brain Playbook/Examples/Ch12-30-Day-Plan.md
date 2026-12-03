# Vault 30-Day Plan

> Standalone, checkable copy of the Chapter 12 rollout calendar. Copy this file (or its contents) into `projects/vault-30day/README.md` in your own vault, per the chapter's BUILD STEP, and check items off as you go.
>
> Source: [[Chapter 12 - Ship the Next 30 Days]]

## Week 4 extension path (decide this now, before Week 1 starts)

- [ ] Chosen path: ______________________ (Plugin / MCP / More Skills)
- Decision rule: "I keep typing the same shape of prompt" → Skills. "I want the AI to do something the editor doesn't expose" → Plugin. "I want Claude to query the vault as a tool mid-session" → MCP.

## Week 1 — Vault + CLAUDE.md + hooks (minimum viable system)

- [ ] Day 1 (Saturday): Read Chapters 2 and 4 (2 hrs). Build the five-folder vault on disk. Confirm Claude Code reads from it.
- [ ] Day 2 (Sunday): Read Chapter 5 (2 hrs). Write CLAUDE.md. Confirm a fresh session answers "what folder do I drop a meeting note into?" without preamble.
- [ ] Days 3–7 (weekdays): Use the vault. Add nothing new. Manually create today's daily note each morning (even without `/daily` as a skill yet).
- [ ] Reminder: do NOT configure hooks this week, even if tempted. Feel the friction first.
- [ ] If you only do one thing this week: open Claude Code from inside the vault every morning.

**Week 1 deliverable:** [ ] Working vault + CLAUDE.md, used for one week, at least 7 daily notes captured.

## Week 2 — Hooks

- [ ] Day 8 (Saturday): Read Chapter 6 (3 hrs incl. testing). Configure all five hooks. Confirm SessionStart loads the active project before you type.
- [ ] Day 9 (Sunday): Test hooks against Saturday's actual work. Fix anything that doesn't fire. Check in order: `chmod +x` on hook scripts, `jq` installed, relative paths in `settings.json`.
- [ ] Days 10–14 (weekdays): Use the vault with hooks running. Notice whether you stop typing context paragraphs at session start.
- [ ] If you only do one thing this week: get SessionStart configured correctly.

**Week 2 deliverable:** [ ] Five working hooks + a daily note auto-populated with vault-activity entries by PostToolUse.

## Week 3 — Skills + subagents + semantic search

- [ ] Day 15 AM (Saturday): Read Chapter 7 (2 hrs). Author the five skills. Test each one.
- [ ] Day 15 PM (Saturday): Read Chapter 8 (2 hrs). Configure the three subagents. Run brag-spotter over the past three weeks of daily notes (should be 15–21 by now).
- [ ] Day 16 (Sunday): Read Chapter 9 (1 hr). Pick your role and author the role-specific weekly-review skill. Run it.
- [ ] Days 17–21 (weekdays): Use the full system. `/daily` mornings, `/capture` throughout the day.
- [ ] Friday at 4pm: run the role-specific weekly review.
- [ ] Friday afternoon: run cross-linker once. Apply at least three suggested wikilinks.
- [ ] Branch check: is your vault already over 1,500 notes? If yes, do Chapter 10's semantic search THIS week instead of Week 4, and move "More Skills"/Plugin/MCP decisions accordingly.
- [ ] If you only do one thing this week: run cross-linker once on Friday and apply at least three links.

**Week 3 deliverable:** [ ] Five skills + three subagents + role-specific weekly review, all running. First weekly review surfaces three forgotten insights.

## Week 4 — Ship your chosen extension

- [ ] Confirm the extension path chosen at the top of this file.
- [ ] Build it: Plugin (2–4 days), MCP server (1–2 days), or 5 more role-specific skills (1 evening each).
- [ ] If you only do one thing this week: pick the extension that matches your real work and ship it — don't try all three.

**Week 4 deliverable:** [ ] One of: a working Claudian plugin, a configured MCP server for vault retrieval, or five new role-specific skill files.

## After Week 4 (ongoing, not a one-time task)

- [ ] Run the Chapter 11 diagnostic on the first weekend of every month.
- [ ] Add a skill or subagent the third time you type the same shape of prompt by hand.
- [ ] Stop tweaking the CLAUDE.md schema. Let it stabilize.
- [ ] Read brag-spotter wins, weekly-review open asks, and cross-linker suggestions every week — don't let them pile up unread.

## Checkpoint (from the chapter's BUILD STEP)

- [ ] This file (or its vault copy at `projects/vault-30day/README.md`) has all four week deliverables named, with one specific Week 4 extension path picked.
- [ ] A new Claude Code session opened in the vault, asked "What's the next action on my Week 1 plan?", correctly summarizes this plan back on the first prompt.

**Deliverable:** A 30-day plan tied to your real work, captured as a project in the vault you're building — the plan itself is the first artifact the vault holds about itself.
