---
title: "Chapter 9 — Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)"
book: "[[Claude Code + Obsidian - The AI Second Brain Playbook - MOC|Claude Code + Obsidian]]"
chapter: 9
tags: [book-notes, claude-code, obsidian, ai-memory]
status: done
---

# Chapter 9 — Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)

> [!cite] Source reference
> *Claude Code + Obsidian: The AI Second Brain Playbook* — J. Cook. Chapter 9: "Your Role, Your Vault (PMs, Founders, Freelancers, Knowledge Workers)." Source: user's uploaded PDF file.

> [!summary] One-line takeaway
> The vault, the five hooks, the five skills, and the three subagents from earlier chapters stay identical for everyone; what changes per role (PM, founder, freelancer, knowledge worker) is one role-specific weekly-review skill, a small layer of extra folder structure, and how the `people/` folder gets used — pick the closest role match and author that one skill.

## Why this matters
Every chapter before this one built a generic system: five folders, a root `CLAUDE.md`, five lifecycle hooks, five daily skills, three subagents. That system is role-blind by design, because it has to work for any reader on day one. But a generic system left generic is a system nobody keeps using past week three. This chapter is where the book admits that the payoff of a vault is not the folders, it is the ritual built on top of them, and the ritual has to match the shape of the reader's actual work: a PM's week is shaped by sprints and stakeholders, a founder's week is shaped by a handful of high-stakes decisions, a freelancer's week is shaped by scope and invoices, and a knowledge worker's week is shaped by meetings and follow-ups. Without this chapter, a reader builds the five-folder vault, runs the generic `/weekly-review`, and eventually drifts away because the review doesn't surface what actually matters to their role. With it, the reader builds one additional skill file, confirms a small amount of extra structure, and gets a review that reads like it was written for their specific job.

## Direct quotes from the source

> [!quote] On the thesis of the chapter
> "The vault you've shipped does the same thing for every reader. The way you use it does not."

> [!quote] On what stays constant
> "The constants across all four roles in this chapter are the foundations from earlier chapters. Five folders. CLAUDE.md at the root. Five hooks firing on lifecycle events. Five skills for daily work. Three subagents for vault-scale operations. None of that changes per role."

> [!quote] On role framing over tool stack
> "The phrase \"business brain\" is the role-specific framing. A business owner's brain is structured around clients, deals, decisions, and recurring obligations. A developer's brain is structured around projects, decisions, and code. A PM's brain is structured around sprints, stakeholders, and roadmap decisions. The vault is generic. The brain it becomes is role-specific."

> [!quote] On the founder layer's discipline
> "The discipline is in the template; the writing is what you'd do anyway."

> [!quote] On the multi-vault answer
> "The principle in his setup is access-control, not file-count. Vaults split when the contents need different permissions. [...] The split should mirror your real privacy posture, not your aesthetic preferences."

## The chapter in full (so you never need to go back to the source)

### Framing: why role matters more than tool stack
The chapter opens by arguing that the same underlying system produces four very different payoffs depending on who is running it. A freelancer who never loses scope memory bills more next quarter, not because they work harder, but because the week-five change request is still sitting in `projects/<client>/decisions.md` on invoice day. A PM who walks into 1:1s with the last two weeks of context already surfaced wins promotion cycles because prep that used to take forty minutes now takes five. A founder who keeps a decision log ships faster because last quarter's reasoning is one query away. A knowledge worker who runs a weekly review every Friday closes the week with the meaningful work already named. The author cites a real Reddit post ("Product Managers using Claude + Obsidian? What does your workflow look like?") to make the point that askers already have the tools; what they're missing is the *structure of the daily ritual*, not another tool recommendation. A YouTube video titled "Claude Code + Obsidian = Your Business Brain" is cited for the same idea: the phrase "business brain" names the fact that the vault is generic but the brain it becomes is shaped by the reader's role.

The chapter is explicit about what doesn't change: five folders, root `CLAUDE.md`, five hooks, five skills, three subagents. What changes is (1) the weekly review skill, (2) role-specific skills layered on top, and (3) how the `people/` folder is used. If a reader's role isn't one of the four covered, they're told to pick the closest match: solo lawyer → freelancer, research scientist → knowledge worker, solo SaaS founder → founder plus freelancer-style scope memory. The structure is portable; the specifics are not.

### PM workflow: sprint tracking + 1:1 prep
The PM section opens with a real, heavily upvoted (75 upvotes, the highest single-comment count in the chapter's dataset) Reddit comment from a user `u/ch-12` (lowercase, hyphenated), a working software product manager, describing a vault framework of inbox, tasks, projects, roadmap, strategy, ideas, and people folders, plus a set of skills: `/capture`, `/process-inbox`, `/daily`, `/plan`, `/strategize`. The book flags explicitly that `/strategize` is `ch-12`'s own extension, not one of the five canonical skills from Chapter 7 — the five canonical skills are what every reader ships; PMs can add `/strategize` later if it fits.

The PM-specific layer on top of the generic vault is a `projects/sprint-<n>/` folder for the active sprint, with one note per major workstream covering features in flight, blockers, scope changes since the sprint started, and retro notes from the prior sprint. The `slack-archaeologist` subagent from Chapter 8 populates `people/<report>/` for each direct report and `people/<stakeholder>/` for each cross-functional partner. Before a 1:1, the PM runs `/weekly-review-pm`, which reads the past two weeks of meeting notes from `people/<them>/meetings/` and surfaces open asks, recent decisions, and commitments made.

The `weekly-review-pm.md` skill (saved to `.claude/commands/`) reads everything modified in the last 7 days from `projects/sprint-*/`, `daily/<date>.md` (last 7 dates), and `people/<everyone>/meetings/` (last 7 dates). It extracts three categories: sprint deltas (scope changes, new blockers, items shipped), 1:1 prep per direct report (their open asks, your open asks of them, recent commitments either way), and stakeholder updates worth knowing for cross-functional meetings. Output is a markdown document with three H2 sections — Sprint, 1:1 Prep, Stakeholders — each a bulleted list with one item per load-bearing entry, written to `_archive/weekly-reviews/<this-friday>-pm.md`, with a one-line reply plus the file path.

A second real question, from `u/Spare-Ad-1429`, asks about building an "agent first" issue tracker and wants insight into whether it would be useful to PMs. The book's answer: the vault is the issue tracker for the work a PM does alone, not a replacement for team-shared tracking. For team-shared issue tracking, integrate with Linear, Jira, or whatever the team already uses — don't try to replace it. The pattern: tickets live in the team's tracker; the PM's personal context about each ticket lives in `projects/sprint-<n>/<ticket>.md`. The vault is the PM's private layer; the tracker is the team's shared layer.

### Founder workflow: decision log + investor updates
The founder layer is described as the simplest of the four because volume is low and stakes per entry are high — a founder isn't drowning in capture, a founder is making four to five decisions a week that matter and forgetting the reasoning three months later when consequences land. The founder-specific addition is a `projects/decisions/` folder at the vault root. This sits on top of (not instead of) the per-project `decisions.md` files from Chapter 5: significant cross-project decisions live at vault root, project-specific decisions stay inside the project subfolder.

Each decision file is named by date and slug, e.g. `2026-04-19-pricing-shift-to-usage-based.md`, and follows a five-section structured template: context (what was true at the time), decision (what was chosen), alternatives considered (what was rejected), expected outcome, and signals to watch for that would invalidate the decision — two pages max. The book stresses the discipline is in the template; the writing itself is what a founder would do anyway.

The founder weekly review (`weekly-review-founder.md`) aggregates the week's decisions plus shipped work into a structure that doubles as the seed of an investor update. It reads `projects/decisions/`, all `projects/<subfolders>/`, and `daily/<date>.md` (last 7 dates). It extracts: decisions made (each new file in `projects/decisions/` from the past week, summarized in 2-3 bullets), shipped work (concrete deliverables from daily "Done" sections, excluding routine tasks), and open questions/risks worth flagging. Output has three H2 sections — Decisions, Shipped, Open Questions — with the "Shipped" section written tight enough to copy-paste into an investor update with light editing. Written to `_archive/weekly-reviews/<this-friday>-founder.md`. The book's framing: the Friday review produces the bones, thirty minutes on Sunday adds voice and context, and the email "sends itself." The chapter is explicit that this founder setup is the book's own recommendation rather than a quoted user testimonial — there was no verbatim founder quote in the question-bank the author drew from.

### Freelancer workflow: client portfolio + scope memory
The freelancer section opens with a real r/ClaudeAI post about a user who spent two months and six hundred dollars building a cognitive system from scratch because the product didn't exist yet — illustrating the freelancer pain point indirectly. The canonical freelancer failure mode: a client verbally agrees to added scope in week three, and by week eight the invoice matches neither the original quote nor the verbal change. The fix is having the vault remember what the human forgot.

The freelancer layer adds one subfolder under `projects/` per active client (e.g. `projects/acme/`, `projects/zenith/`). Inside each: `scope.md` (the original dated agreement with line items), `changes.md` (every scope change in chronological order, dated, with the quoted-line-item delta), `decisions.md` (architecture or workflow decisions specific to that client), and a `meetings/` folder with dated notes. Critically, `scope.md` and `changes.md` are **append-only** — never edited, only added to. That append-only discipline is the failsafe against "did we agree to that" disputes.

The freelancer weekly review (`weekly-review-freelancer.md`) fires Thursday afternoon, before Friday invoices go out. It lists active clients (any `projects/` subfolder containing `scope.md`), then for each client reads `scope.md`, `changes.md`, the past 7 days of `meetings/` files, and the past 7 days of `daily/` files for any client mention. Output: one section per client with hours/effort spent this week (estimated from daily work items), any scope changes since the last invoice, and anything in meeting notes that should be confirmed in writing before invoicing. Any client whose recent work doesn't clearly match current scope gets flagged "needs scope conversation before invoice." Written to `_archive/weekly-reviews/<this-friday>-freelancer.md`. Like the founder setup, this is the book's own recommendation, not a verbatim freelancer testimonial from the question-bank.

### Knowledge worker workflow: meeting capture + weekly review
The knowledge worker is framed as the generalist case: not a PM, not a founder, not a freelancer — maybe a senior IC at a tech company, a research scientist, a strategist, or an analyst. The work is meeting-heavy, decision-light per meeting, and the value compounds across the pattern of a week rather than any single decision. This is called the lightest layer of the four because the generic vault already does most of the work: the discipline is simply giving every meeting a section in that day's `daily/<date>.md`, letting the `slack-archaeologist` subagent populate `people/` profiles as conversations land, and running a weekly review that aggregates patterns.

A real question from a 150-upvote ObsidianMD thread, by `u/Illustrious_Mud_8165`, asks how to get WhatsApp voice notes transcribed into Obsidian. The book's honest answer: WhatsApp doesn't natively export audio in a Claude-Code-readable format, so transcription needs a separate tool. The working chain: export the audio from WhatsApp (long-press the message, share to a file destination), run it through Whisper (locally via open-source Whisper, or via OpenAI's Whisper API), drop the resulting transcript into `_inbox/`, and `/capture` it into the right folder during the next inbox pass. Chain: WhatsApp → file → Whisper → transcript → vault. The book is blunt that there is no Claude Code feature that handles WhatsApp audio directly, so don't go looking for one.

The knowledge worker weekly review (`weekly-review-kw.md`) reads `daily/<date>.md` for the past 7 days and `people/<all>/meetings/` for the past 7 days. It extracts: meetings attended this week (one-line summaries), decisions made or witnessed, asks made of you not yet acted on, asks you made of others not yet followed up on, and anything flagged "look at this later" still untouched. Output has four H2 sections — Meetings, Decisions, My Open Asks, Their Open Asks — written to `_archive/weekly-reviews/<this-friday>-kw.md`. The book calls "Their Open Asks" the load-bearing section: it's what catches the request from Tuesday's 1:1 forgotten by Friday. After three months of running this skill, most knowledge workers reportedly catch one or two real "I forgot to do that" moments per week — the kind that otherwise become awkward Mondays.

### The multi-vault question, answered for real
Chapter 2 had punted on whether to use one vault or several (work/personal/projects). This chapter answers it in the role-specific context where it actually matters. A real question from `u/Imaginary_Hedgehog38` on the SeNorMat thread asks exactly this. A user named `u/docNNST` (camelCase: lowercase "doc," capital "NNST") shared a concrete setup: one vault per job (he juggles multiple jobs simultaneously, each its own context boundary), plus a separate personal vault, plus a separate dev vault for code work — a minimum of three vaults, more depending on how many jobs he's running at once. He uses claude.ai (the web product, not Claude Code) as a "Technical Architect" that can plan across all of them.

The book extracts the underlying principle: vaults should split along **access-control boundaries**, not file-count preferences. Client work with NDA'd material gets its own vault so it can't surface in a personal Claude session; proprietary dev work lives separately for the same reason; personal life is separate because its privacy posture differs. For most readers, one vault is correct. Multiple distinct work contexts (multiple clients, a job plus a side hustle, NDA'd work plus personal projects) justify a split — and the split should mirror the reader's real privacy posture, not aesthetic preference.

### `u/kaizer1c`'s full five-part pipeline
The chapter closes with the most concrete production-grade pipeline in its dataset, from a user `u/kaizer1c` (lowercase, no separators), four months in production across five distinct workflows:

1. **Email triage.** A Gmail integration reads incoming mail; Claude scans for action items and meeting requests. Action items become `_inbox/` notes; meeting requests become calendar events. Runs once daily, ideally first thing in the morning. After three months, it reduced his "inbox-zero-from-scratch" tax to roughly twenty minutes.
2. **Weekly project review.** A skill scans tagged markdown files across the vault and flags any project untouched for two weeks as an archive candidate — producing a list, not a hard delete, that he reviews and acts on.
3. **Semantic search.** Local vector search over the vault using embeddings (the subject of Chapter 10). Once his vault crossed two thousand notes, grep stopped finding things by concept; the semantic layer returns notes by topical similarity instead of keyword match.
4. **Travel planning.** Booking travel triggers a skill that produces a research summary, an itinerary, and a calendar entry shared with his partner. The itinerary lives in `projects/travel-<destination>/itinerary.md` and updates as plans firm up.
5. **Voice time tracking** — the role-specific glue. Finishing a work block, he dictates a one-sentence summary into a voice memo; a transcription pipeline writes it to `_inbox/` with a timestamp; a follow-up skill logs the work block to Toggl with a category and writes a one-line summary into that day's daily file.

The book corrects a compressed, inaccurate shorthand for this pipeline ("email/calendar/Toggl pipeline"), noting it misses three of the five workflows and crosses wires on the other two: email goes to vault notes and calendar (not Toggl); Toggl is specifically the voice-time-tracking endpoint. The full pipeline is more capable than any shorthand suggests, and has been load-bearing in his daily work long enough to prove durability.

### Build step, checkpoint, deliverable
The chapter's build step: pick a role from the four (PM, founder, freelancer, knowledge worker — closest match if between two), author the matching weekly-review skill file at `.claude/commands/weekly-review-<role>.md` using the chapter's template, and run it against the previous week's notes even if `daily/` doesn't have a full week yet (the output will be sparse but the structure visible). If the role has additional layered structure (sprint folder, decisions folder, client folders), confirm that structure exists and has at least one populated file before running the skill. Then run `/weekly-review-<role>`.

**Checkpoint:** the weekly review surfaces three actionable insights from notes the reader had already forgotten writing — specifically at least one "oh right, I needed to follow up on that" item, and at least one surprising pattern in the week.

**Deliverable:** a role-tailored weekly-review skill plus the first artifact it produces, written to `_archive/weekly-reviews/<this-friday>-<role>.md`.

The chapter ends by noting the first run is sparse, the third run (three weeks in) starts catching real things, and by month three the weekly review becomes the most-read file the reader produces — the vault stops being a thing you maintain and starts being a thing that maintains your awareness. It then bridges to Chapter 10: once a vault crosses two thousand notes, grep stops finding what you mean, and embeddings replace keywords as the retrieval mechanism.

## Core concepts (quick-scan version)

| Persona | Key adaptation | Primary use case |
|---|---|---|
| PM | `projects/sprint-<n>/` folder; `people/<report\|stakeholder>/` populated by `slack-archaeologist`; `/weekly-review-pm` | Sprint tracking + 1:1 prep; personal context layer on top of a team tracker (Linear/Jira) |
| Founder | `projects/decisions/` at vault root (5-section template: context, decision, alternatives, expected outcome, invalidating signals); `/weekly-review-founder` | Decision log that doubles as the seed of weekly investor updates |
| Freelancer | Per-client folder under `projects/` with append-only `scope.md` + `changes.md`, plus `decisions.md` and `meetings/`; `/weekly-review-freelancer` (Thursday) | Scope memory and billing-summary generation to prevent invoice/scope mismatches |
| Knowledge worker | No new folders — daily-note discipline (one section per meeting) + `people/` profiles from `slack-archaeologist`; `/weekly-review-kw` | Meeting capture and a weekly "Their Open Asks" surfacing pass |
| (role not covered) | Map to closest match: solo lawyer → freelancer; research scientist → knowledge worker; solo SaaS founder → founder + freelancer scope memory | Structure is portable; specifics aren't |

## Explain it simply (the Feynman test)
Imagine four people share the exact same filing cabinet, with the exact same labeled drawers. The cabinet itself (the vault) doesn't change. But a nurse, a lawyer, a chef, and a teacher would each use that cabinet differently: the nurse checks it before every patient visit, the lawyer checks it before every court date, the chef checks it before ordering supplies, the teacher checks it before every parent meeting. The drawers are identical; the *habit of opening them* is what's different, and that habit is shaped by what each person's job actually demands on a Friday afternoon.

This chapter says the same thing about the vault: it's one filing cabinet (five folders, one `CLAUDE.md`, some automated helpers) for everybody. What makes it useful isn't buying a fancier cabinet. It's writing down, once, the specific five-minute routine that matches your job — a PM's routine is "check what changed with my team and what my boss will ask me," a founder's routine is "remember why I made that call," a freelancer's routine is "make sure the invoice matches what we actually agreed to," and a knowledge worker's routine is "remember what I promised people, and what they promised me." Each routine is just one extra sheet of instructions (a "skill") sitting on top of the same cabinet.

## First-principles breakdown
**Central claim:** a one-size-fits-all vault setup under-serves different roles because the *value* of persistent memory is role-specific — the same captured information (meetings, decisions, tasks) produces different payoffs depending on what the reader is held accountable for each week.

**Basic truths underneath this claim:**
1. Different roles are evaluated on different outputs. A PM is evaluated on sprint delivery and stakeholder trust; a founder on decisions that compound; a freelancer on invoice accuracy and client retention; a knowledge worker on not dropping commitments across many loosely-connected meetings.
2. Information that isn't surfaced at the moment it's needed has near-zero value even if it was captured perfectly. A sprint blocker noted in week 3 is only valuable if it resurfaces before the week-6 retro; a scope change noted in week 3 is only valuable if it resurfaces before the week-8 invoice.
3. The cost of building role-specific structure is small (one skill file, a folder or two) relative to the cost of a generic review that gets ignored because it doesn't match the reader's actual job.

**Empirically grounded vs. anecdotal:** The claim that generic reviews get abandoned is presented anecdotally (observed patterns, not a controlled study) via the `ch-12` Reddit testimonial and "founders I've watched" and "freelancers I've watched" language — the book is explicit that the founder and freelancer setups are its own recommendations, not sourced user quotes, which is an honest admission of weaker evidence there than for the PM section (which has a real, heavily-upvoted testimonial) and the knowledge-worker section (which cites a specific three-month outcome claim: "one or two real 'I forgot to do that' moments per week," though this too is not independently verified, just reported).

**Rebuilt in plain language:** People don't abandon systems because the system is bad; they abandon systems that don't answer their specific Friday-afternoon question. Build the system once, then teach it to ask your specific question.

**Boundary conditions — when persona-specific customization stops being worth it:** If a reader's role genuinely doesn't map to meetings, decisions, sprints, or client scope (the chapter's own four anchors), forcing a persona onto the vault adds structure with no corresponding payoff — the "pick the closest match" fallback itself has a limit, since a sufficiently unusual role (e.g., a role with no recurring weekly cadence at all) may get more value from a bespoke weekly-review skill written from scratch than from stretching the PM/founder/freelancer/knowledge-worker template to fit. Also, splitting into persona-specific folders before any content exists is premature: the book implicitly assumes a reader already has enough daily/meeting/decision volume for a review to find anything — a brand-new vault with zero history will produce a review so sparse it risks looking broken rather than merely quiet.

## Visual representation

![[Ch9-Figure-1-four-roles-four-rituals.png]]

*Figure from the source (p. 116): "Same vault. Four daily rituals." — a four-quadrant infographic showing a PM, founder, freelancer, and knowledge worker each at a desk with the same five-folder vault structure (`_archive/`, `_inbox/`, `daily/`, `people/`, `projects/`) visible on screen, with each quadrant calling out that role's specific weekly-review skill and layered structure (sprint folder / decisions folder / per-client scope folders / open-asks surfacing). The footer reads: "Same foundation for everyone: _archive/ _inbox/ daily/ people/ projects/ — Different rituals on top."*

```mermaid
flowchart TD
    A[Start: I have the generic 5-folder vault] --> B{What am I accountable for<br/>each week?}
    B -->|Sprint delivery, stakeholder 1:1s| PM[PM]
    B -->|A handful of high-stakes decisions| F[Founder]
    B -->|Client scope + invoices| FL[Freelancer]
    B -->|Many meetings, few single decisions| KW[Knowledge Worker]
    B -->|None of these fit well| Closest[Pick closest match:<br/>lawyer→freelancer,<br/>researcher→KW,<br/>solo founder→founder+freelancer]

    PM --> PM1[Add projects/sprint-&lt;n&gt;/]
    PM --> PM2[people/&lt;report|stakeholder&gt;/ via slack-archaeologist]
    PM --> PM3[/weekly-review-pm/]

    F --> F1[Add projects/decisions/ at vault root]
    F --> F2[5-section decision template]
    F --> F3[/weekly-review-founder/]

    FL --> FL1[Add projects/&lt;client&gt;/ per client]
    FL --> FL2[Append-only scope.md + changes.md]
    FL --> FL3[/weekly-review-freelancer/ Thursday]

    KW --> KW1[Daily-note discipline: one section per meeting]
    KW --> KW2[people/ profiles via slack-archaeologist]
    KW --> KW3[/weekly-review-kw/]

    Closest --> B

    PM3 --> Done[Run skill weekly,<br/>sparse at first,<br/>catches real things by week 3]
    F3 --> Done
    FL3 --> Done
    KW3 --> Done
```

## Worked example — built directly in your vault
`../Examples/Ch9-Persona-Variants.md` is a reference file summarizing, per persona, the concrete adaptation snippets this chapter describes: the extra folder(s) each role adds on top of the generic five, the shape of the role-specific weekly-review skill (steps, inputs read, output sections, output path), and a short illustrative "a week in the life" sketch for each of the four roles. It is explicitly a *summary-of-adaptations* reference, not four separate standalone vaults — in line with the chapter's own framing that the underlying vault stays identical and only a thin role-specific layer changes. See that file for the condensed, side-by-side version of what's described in full above.

## Real-world implementation guide
1. **Identify your role.** Ask which of the four weekly accountabilities matches your actual job: sprint delivery + stakeholders (PM), a small number of high-stakes decisions (founder), client scope + invoicing (freelancer), or meeting-heavy/decision-light-per-meeting work (knowledge worker). If none fit cleanly, use the chapter's mapping examples (solo lawyer → freelancer; research scientist → knowledge worker; solo SaaS founder → founder + freelancer scope memory) or pick whichever is closest.
2. **Add the layered folder structure for your role**, if any: PMs create `projects/sprint-<n>/`; founders create `projects/decisions/` at vault root; freelancers create one `projects/<client>/` folder per active client with `scope.md`, `changes.md`, `decisions.md`, and `meetings/`; knowledge workers add no new folders.
3. **Populate at least one real file** in that structure before running any review — an empty sprint folder, an empty decisions folder, or a client folder with no `scope.md` will produce a review with nothing to find.
4. **Create the skill file** at `.claude/commands/weekly-review-<role>.md`, copying the exact template for your role from the chapter (frontmatter description, numbered steps, output sections, output path).
5. **Run the skill** (`/weekly-review-pm`, `/weekly-review-founder`, `/weekly-review-freelancer`, or `/weekly-review-kw`) against whatever history already exists in `daily/`, even if it's less than a week.
6. **Read the output critically.** Confirm the checkpoint: at least one "I forgot about that" item and at least one surprising weekly pattern. If neither shows up, the input data is probably too sparse yet, not the skill being broken — re-run after another week of normal use.
7. **Re-run weekly on a fixed day** (Friday for PM/founder/KW reviews in the chapter's examples, Thursday afternoon for freelancer review, ahead of Friday invoicing) and treat the third and later runs as the real test, since the chapter states the first run is sparse and the third run starts catching real things.

**Checklist**
- [ ] Picked the closest-matching role (or explicit fallback mapping)
- [ ] Created any role-specific folder structure (`sprint-<n>/`, `decisions/`, or per-client `projects/<client>/`)
- [ ] Populated at least one real file in that structure
- [ ] Created `.claude/commands/weekly-review-<role>.md` from the chapter's template
- [ ] Ran the skill and got output written to `_archive/weekly-reviews/<this-friday>-<role>.md`
- [ ] Confirmed the checkpoint (one forgotten-item catch, one surprising pattern) — or scheduled a re-run after more history accumulates

## What the source doesn't tell you — community perspective (web research, 2026)
Three real searches surfaced active 2026 discussion of exactly this role-specific angle, beyond what the chapter itself cites:

- A viral post by Obsidian's CEO (`@kepano`, per search results) in January 2026 asking about Obsidian + Claude Code workflows reportedly drew 347 replies, 4.1K likes, and 738K views, with users sharing tactics like mobile capture via Termux, dedicated research agents, and automated vault organization — suggesting the PM/founder/freelancer pattern in this chapter is one slice of a much larger, still-active community conversation. ([Lenny's Newsletter / Teresa Torres piece](https://www.lennysnewsletter.com/p/claude-code-for-product-managers))
- Teresa Torres (author of *Continuous Discovery Habits*) has written about building a personalized Claude-Code-driven productivity system for PM-style research collection and writing, independent of this book — a useful complementary read for the PM persona specifically. ([Claude Code for product managers — Lenny's Newsletter](https://www.lennysnewsletter.com/p/claude-code-for-product-managers))
- For founders, a recurring 2026 theme across multiple guides is that a decision log's real value is recording *why you changed your mind*, not just what was decided — framed as a three-layer system of instructions (`CLAUDE.md`), evidence (notes/sources), and history (`decisions.md`), which matches this chapter's five-section decision template closely. ([Towards AI — Claude Second Brain piece](https://pub.towardsai.net/claude-second-brain-build-a-memory-that-can-prove-what-it-knows-2a3f9d2d203a))
- For freelancers, dev.to posts from 2026 describe a dedicated `/scopecheck` skill that compares a new client ask against the original scope and produces a verdict plus a ready-to-send reply, and a related skill pack that flags contract risks like uncapped revision clauses — a sharper, more automated version of the append-only `scope.md`/`changes.md` pattern this chapter recommends. ([DEV Community — scope creep skills](https://dev.to/agentedeia/three-scripts-that-kill-freelance-scope-creep-without-losing-the-client-bpe))
- A "Second Brain 2.0" product targeting founders specifically claims founders were its top buyer group as of August 2026 data, which is consistent with (but external to and unverifiable against) this chapter's claim that founders are an underserved, high-leverage audience for decision logging. ([AI Chief of Staff for Founders](https://www.iwoszapar.com/second-brain-for/founders))

No claim above should be treated as independently verified beyond what the linked pages state; none of it was checked against primary sources (e.g., the actual `@kepano` thread) beyond what the search results reported.

## Deeper commentary — how this applies to your setup specifically
No specific user project or role was given for this note, so this section stays general — treating the reader as a generic "knowledge worker / builder using Claude Code day to day," which the chapter itself names as the lightest-touch persona. For that persona specifically, the highest-leverage single change from this chapter is not a new folder at all (the chapter says knowledge workers need none), it is the discipline of giving every meeting its own section inside the existing `daily/<date>.md` file, consistently enough that a week's worth of files actually contains extractable meeting content. The payoff described in the chapter — "Their Open Asks" catching one or two forgotten commitments a week — only exists if that raw capture discipline is already in place; the weekly-review skill is a read-and-summarize pass over data that has to already exist. For a reader who is currently vague about which persona they are (e.g., doing PM-adjacent and knowledge-worker-adjacent work simultaneously), the pragmatic move suggested by the chapter's own "pick the closest match" guidance is to start with the lightest layer (knowledge worker) for a few weeks, and only add the heavier PM-style sprint folder once a recognizable sprint cadence actually exists in the daily notes.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Pick the one role (PM, founder, freelancer, knowledge worker) closest to your actual weekly accountability, or use the fallback mapping if none fit.
- [ ] Add only the folder structure your role needs: sprint folder (PM), decisions folder (founder), per-client scope/changes folders (freelancer), or nothing new (knowledge worker).
- [ ] Write the role-specific weekly-review skill from the chapter's exact template rather than improvising a new structure.
- [ ] Keep append-only discipline for freelancer `scope.md` and `changes.md` — never edit past entries, only add new ones.
- [ ] Use the five-section founder decision template (context, decision, alternatives, expected outcome, invalidating signals) and cap each entry at two pages.
- [ ] Decide whether you need more than one vault based on access-control boundaries (NDA'd client work, proprietary code, personal life), not aesthetic preference.
- [ ] Expect the first weekly-review run to be sparse; judge the system by the third run, three weeks in.

## Questions / things to decide for your own vault
- Which of the four personas actually matches your week — and did you pick based on real weekly accountability or just the label that sounded closest?
- If you're between two personas (e.g., a founder who also does freelance-style client work), do you run two weekly-review skills, or merge the templates into one custom skill?
- Do you have a genuine access-control reason to split into multiple vaults (NDA'd material, proprietary code, personal/work boundary), or would one vault with careful folder discipline serve just as well?
- For the knowledge-worker persona specifically: is your daily-note meeting-capture discipline already solid enough that a weekly review would have real material to summarize, or does that habit need to be built first?
- If your role doesn't map to any of the four at all, what would a from-scratch weekly-review skill look like for the actual shape of your week?

## Practice
- Exercises: [[Chapter 9 - Exercises]] · Answers: [[Chapter 9 - Exercises - Answers]]
- Quiz: [[Chapter 9 - Quiz]] · Answers: [[Chapter 9 - Quiz - Answers]]
- First-principles assignments: [[Chapter 9 - First-Principles Assignments]] · Answers: [[Chapter 9 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/claude-code-obsidian/ch9` — see [[Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards]]

## Video
The chapter itself cites a real YouTube video titled "Claude Code + Obsidian = Your Business Brain," which matches an existing published video: [Claude Code + Obsidian = Your Business Brain](https://www.youtube.com/watch?v=ez8HzdjGZTQ) — a tutorial-style video covering the same "business brain" framing the chapter quotes.

## Sources (external, beyond the original material)
- [Claude Code for product managers — Lenny's Newsletter / Teresa Torres](https://www.lennysnewsletter.com/p/claude-code-for-product-managers) — PM-specific Claude Code workflow discussion, cited for community perspective.
- [Claude Second Brain: Build a Memory That Can Prove What It Knows — Towards AI](https://pub.towardsai.net/claude-second-brain-build-a-memory-that-can-prove-what-it-knows-2a3f9d2d203a) — decision-log framing (why-you-changed-your-mind), cited for founder community perspective.
- [Three scripts that kill freelance scope creep without losing the client — DEV Community](https://dev.to/agentedeia/three-scripts-that-kill-freelance-scope-creep-without-losing-the-client-bpe) — freelancer scope-creep tooling, cited for community perspective.
- [AI Chief of Staff for Founders — Second Brain 2.0](https://www.iwoszapar.com/second-brain-for/founders) — founder-targeted second-brain product claims, cited for community perspective.
- [Claude Code + Obsidian = Your Business Brain (YouTube)](https://www.youtube.com/watch?v=ez8HzdjGZTQ) — video cited in the Video section.

## Footnotes
None — the chapter cites Reddit threads and a YouTube video by description rather than footnoted references, and those are already quoted/cited inline above.

## Claude's pick — what I'd flag as most important
- The core mechanism of this whole chapter is tiny: one extra skill file per role, applied to the exact same five-folder vault — the leverage comes from matching the review's *questions* to the role's actual weekly accountability, not from adding complexity.
- The append-only discipline for freelancer `scope.md`/`changes.md` is the single most concretely actionable, highest-stakes detail in the chapter — it is a direct, mechanical fix for a real and costly recurring problem (invoice/scope mismatch).
- The multi-vault answer (split on access-control, not aesthetics) is the most broadly reusable idea in the chapter even for readers who never touch the PM/founder/freelancer/KW specifics — it resolves a question most vault-builders eventually ask themselves.

## Related
- Previous: [[Chapter 8 - Three Subagents That Pay Rent]]
- Next: [[Chapter 10 - Memory at 2,000 Notes]]
- MOC: [[Claude Code + Obsidian - The AI Second Brain Playbook - MOC]]
- Cheat Sheet: [[Claude Code + Obsidian - The AI Second Brain Playbook - Cheat Sheet]]
