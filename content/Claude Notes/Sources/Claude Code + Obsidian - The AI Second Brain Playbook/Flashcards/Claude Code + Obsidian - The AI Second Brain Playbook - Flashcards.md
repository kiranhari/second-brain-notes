---
title: "Claude Code + Obsidian - The AI Second Brain Playbook - Flashcards"
tags: [flashcards, book-notes, claude-code, obsidian, ai-memory]
---

# Claude Code + Obsidian — Flashcards

Spaced-repetition deck for the whole book, built for the community plugin **Obsidian Spaced Repetition** (`st3v3nmw/obsidian-spaced-repetition`). Install it from Settings -> Community plugins -> Browse -> "Spaced Repetition" to get automated daily scheduling (FSRS or SM-2, your choice in plugin settings). The cards below work as plain Markdown even without the plugin installed.

## ch1

What problem does Chapter 1 name as "the memory of a goldfish"?::Claude Code (and similar AI tools) start every session with an empty context window and retain no memory of prior sessions by default. #flashcards/claude-code-obsidian/ch1

u/SeNorMat's r/ClaudeAI thread "Claude Code + Obsidian?" received ==235== upvotes and ==108== comments. #flashcards/claude-code-obsidian/ch1

Which Reddit user posted the 41-upvote line "Otherwise Obsidian just becomes a very organised junk drawer"?::u/tensorfish #flashcards/claude-code-obsidian/ch1

Which Reddit user posted "Raw conversation dumps in Obsidian are useless noise. You need structure and discipline"?::u/adigrazia80 #flashcards/claude-code-obsidian/ch1

The r/ObsidianMD skeptic thread ("I don't see what the fuss is") received ==150== upvotes and ==99== comments. #flashcards/claude-code-obsidian/ch1

What critique did Jonathan McLemore (YouTube) make about "second brain" systems?::That it's really just a filing cabinet with a smart assistant. #flashcards/claude-code-obsidian/ch1

In Chapter 9, which Reddit user (75 upvotes on his comment) is the PM persona the book follows?::u/ch-12 #flashcards/claude-code-obsidian/ch1

According to the chapter's math, the context-loading tax costs roughly how many hours per week?::About 7.5 hours per week (≈390 hours/year). #flashcards/claude-code-obsidian/ch1

At a freelancer rate of $60/hour, the chapter's annual context-loading cost estimate is::$23,000/year #flashcards/claude-code-obsidian/ch1

At a salaried rate of $40/hour, the chapter's annual context-loading cost estimate is::$15,000/year #flashcards/claude-code-obsidian/ch1

Once built, the vault requires about ==fifteen minutes a week== of maintenance (running /weekly-review). #flashcards/claude-code-obsidian/ch1

The author's own CLAUDE.md is how many lines long?::113 lines #flashcards/claude-code-obsidian/ch1

Name the five lifecycle hooks the author configures in .claude/settings.json.::SessionStart, UserPromptSubmit, PostToolUse, PreCompact, and Stop #flashcards/claude-code-obsidian/ch1

Which open-source repository (~2,000 GitHub stars) does Chapter 8 draw its three subagents from?::breferrari/obsidian-mind #flashcards/claude-code-obsidian/ch1

A r/ClaudeAI user posted that they spent two months and ==$600== building their own cognitive system on top of Claude, a post that got 25 comments. #flashcards/claude-code-obsidian/ch1

Whose LLM Wiki gist does Chapter 3 credit as the canonical memory pattern?::Andrej Karpathy #flashcards/claude-code-obsidian/ch1

What is the book's five-folder vault schema (previewed in Ch.1, introduced fully in Ch.2)?::_inbox/, projects/, daily/, people/, _archive/ #flashcards/claude-code-obsidian/ch1

## ch2

What does the chapter call a vault that has working tags, folders, and backlinks but still can't route notes anywhere useful?::An "organized junk drawer" #flashcards/claude-code-obsidian/ch2

Roughly how many notes does the chapter say an unstructured vault reaches within its first year?::~2,000 notes #flashcards/claude-code-obsidian/ch2

According to the chapter, what does Claude read as its primary context signal in a vault?::File paths / folder structure (not tags) #flashcards/claude-code-obsidian/ch2

Name the five folders in the chapter's core schema.::`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/` #flashcards/claude-code-obsidian/ch2

Why do `_inbox/` and `_archive/` get a leading underscore?::So they sort to the top of the file tree alphabetically #flashcards/claude-code-obsidian/ch2

What is the chapter's rule for when a `projects/` entry should move to `_archive/`?::When it hasn't been touched in two weeks #flashcards/claude-code-obsidian/ch2

What is the chapter's rule for how long a note can sit unprocessed in `_inbox/`?::Seven days, then it moves to a real folder or `_archive/` #flashcards/claude-code-obsidian/ch2

What single criterion does the chapter say should decide whether to split into multiple vaults?::Privacy and access control (who reads what), not organizational mess #flashcards/claude-code-obsidian/ch2

Reddit user u/docNNST runs how many vaults, and what tool does he use to think across them?::A vault per job plus personal plus dev (3+ vaults); uses claude.ai as a cross-vault planner #flashcards/claude-code-obsidian/ch2

The chapter rejects three tempting extra folders. Name them and their real homes.::`references/` → `projects/<name>/refs/` or `_archive/refs/`; `templates/` → `.claude/` or `_archive/templates/`; `someday/`/`ideas/` → `_inbox/` #flashcards/claude-code-obsidian/ch2

What is the chapter's stated test for when a sixth top-level folder IS legitimate?::It represents a genuinely new domain with its own lifecycle that doesn't fit the existing five (example: `podcast/`) #flashcards/claude-code-obsidian/ch2

What is the chapter's instruction when a note seems to fit two folders?::Pick one without debating — ambiguous notes with two homes end up in neither #flashcards/claude-code-obsidian/ch2

What is the chapter's stated build order for the whole book?::Folders → CLAUDE.md → hooks → skills → subagents #flashcards/claude-code-obsidian/ch2

Who does the chapter credit with the foundational version of the "schema first" argument?::Andrej Karpathy (via a widely-forked, 671-comment gist), unpacked in Chapter 3 #flashcards/claude-code-obsidian/ch2

The chapter compares the "one vault or many" debate to which other well-known debate?::The tabs-vs-spaces debate #flashcards/claude-code-obsidian/ch2

Tags are a ==human== navigation tool; they do not make Claude smarter. #flashcards/claude-code-obsidian/ch2

## ch3

Who posted the `llm-wiki.md` gist that this chapter centers on?::Andrej Karpathy #flashcards/claude-code-obsidian/ch3

What are the three layers named in Karpathy's gist?::Raw, Wiki, and Schema #flashcards/claude-code-obsidian/ch3

What are the three operations named in Karpathy's gist?::Ingest, Query, and Lint #flashcards/claude-code-obsidian/ch3

Karpathy's gist names ==Raw== as the immutable source layer, ==Wiki== as the LLM-owned markdown layer, and ==Schema== as the CLAUDE.md/AGENTS.md rules layer. #flashcards/claude-code-obsidian/ch3

What does `index.md` do in the gist's pattern?::It is a topic-organized catalog of the wiki's contents, giving the LLM a starting point for Query #flashcards/claude-code-obsidian/ch3

What does `log.md` do in the gist's pattern?::It is the chronological record of every Ingest event #flashcards/claude-code-obsidian/ch3

qmd:::A local hybrid search engine for markdown files, named by Karpathy as one optional retrieval tool, not a requirement #flashcards/claude-code-obsidian/ch3

Name the three "camps" of YouTube tutorials this chapter identifies.::Markdown-purist, obsidian-plus, and tool-ensemble #flashcards/claude-code-obsidian/ch3

Which camp does this book position itself closest to, while deferring some pieces to later chapters?::Between the markdown-purist and obsidian-plus camps, with tool-ensemble pieces deferred to Chapters 9 and 10 #flashcards/claude-code-obsidian/ch3

Which three plugins are named as typical of the obsidian-plus camp?::Dataview, Templater, and obsidian-copilot #flashcards/claude-code-obsidian/ch3

Which Claude Code lifecycle hook does the chapter call "exactly the right place to run an Ingest pass"?::SessionStart #flashcards/claude-code-obsidian/ch3

The chapter's key quote on scope is: "The gist is the ==architecture==. The ==instantiation== is your problem." #flashcards/claude-code-obsidian/ch3

According to the chapter, how should a PDF dropped into `_inbox/` typically be handled before Claude reads it?::Extracted to markdown first, e.g. via `pdftotext`, since Claude handles inline PDFs unevenly across long sessions #flashcards/claude-code-obsidian/ch3

What two tools does the chapter name for transcribing audio/voice notes before ingest?::Whisper and Otter #flashcards/claude-code-obsidian/ch3

How many comment-thread entries does the chapter say Karpathy's gist has?::671 #flashcards/claude-code-obsidian/ch3

What view count does the chapter attribute to Nate Herk's "Andrej Karpathy Just 10x'd Everyone's Claude Code" video?::417,275 (as of that month) #flashcards/claude-code-obsidian/ch3

## ch4

The five folders the book's vault scaffold uses::`_inbox`, `projects`, `daily`, `people`, `_archive` #flashcards/claude-code-obsidian/ch4
Why `_inbox` and `_archive` get a leading underscore::the underscore character sorts before letters, floating both folders to the top of Obsidian's alphabetical file pane #flashcards/claude-code-obsidian/ch4
What a vault fundamentally is, per the chapter::a directory of markdown files, no database, no server #flashcards/claude-code-obsidian/ch4
What to do with notes in an existing vault before adopting the five-folder scheme::move them into `_archive/` and process them in batches during weekly review, do not delete them #flashcards/claude-code-obsidian/ch4
The exact command that creates the five-folder skeleton::`mkdir -p _inbox projects daily people _archive` #flashcards/claude-code-obsidian/ch4
The purpose of the smoke test::to prove a file Claude creates in `_inbox/` appears in Obsidian without a manual refresh, confirming the read/write loop #flashcards/claude-code-obsidian/ch4
How Claude Code's working directory actually gets set, per the chapter::there is no configuration step; `cd` into the target directory, then run `claude` #flashcards/claude-code-obsidian/ch4
Rule for archiving a project per `projects/README.md`::a project untouched for two weeks gets archived #flashcards/claude-code-obsidian/ch4
The "drift" threshold stated in `_inbox/README.md`::seven days #flashcards/claude-code-obsidian/ch4
The tool the chapter says does NOT exist, despite a Reddit post asking about it::"Claude dispatch" for migrating Apple Notes #flashcards/claude-code-obsidian/ch4
The official plugin used to migrate from Apple Notes or Notion into Obsidian::the Obsidian Importer plugin #flashcards/claude-code-obsidian/ch4
Default destination folder recommended for freshly imported/migrated notes::`_inbox/` #flashcards/claude-code-obsidian/ch4
The sync tool the author personally runs between a laptop and a home server::Syncthing #flashcards/claude-code-obsidian/ch4
The chapter's stated single most common cause of a failed smoke test::launching Claude Code from the wrong directory #flashcards/claude-code-obsidian/ch4
The two files, beyond README.md, scaffolded inside a new `projects/<slug>/` folder::`decisions.md` and `notes.md` #flashcards/claude-code-obsidian/ch4
==Two== readers the chapter says every folder README is written for: future-you and Claude. #flashcards/claude-code-obsidian/ch4

## ch5

What does the Anthropic documentation say Claude treats CLAUDE.md files as, rather than enforced configuration?::Context #flashcards/claude-code-obsidian/ch5

What is the book's tighter recommended line-count range for a main CLAUDE.md file?::80 to 150 lines #flashcards/claude-code-obsidian/ch5

What are the three named reasons a CLAUDE.md won't stick, in order?::Length, vagueness, over-prescription #flashcards/claude-code-obsidian/ch5

What is the fix for the "vagueness" failure mode?::Point every rule at a specific path, file, or example instead of a general statement #flashcards/claude-code-obsidian/ch5

What is the fix for the "over-prescription" failure mode?::Name 2-3 non-negotiable behaviors, a half-dozen strong defaults, and let Claude use judgment on the rest #flashcards/claude-code-obsidian/ch5

List the seven sections of the chapter's CLAUDE.md template, in order.::Identity, Folder Schema, Active Projects, Decision Log Pointer, People & Entities, Session-Closer Rules, Anti-Patterns #flashcards/claude-code-obsidian/ch5

Why does Identity come first in the seven-section order?:::So Claude knows who is asking and what they do before it interprets any later section #flashcards/claude-code-obsidian/ch5

How many lines does the chapter's worked freelancer CLAUDE.md example run to?::109 lines #flashcards/claude-code-obsidian/ch5

What happens to Claude's behavior if Anti-Patterns is placed first instead of last?::It hedges constantly, reading everything through a "what am I forbidden from doing" lens #flashcards/claude-code-obsidian/ch5

What is `CLAUDE.local.md` used for, and when does it load relative to CLAUDE.md?::A gitignored local override file for machine-specific or personal content; it loads after CLAUDE.md, so it wins on conflicts #flashcards/claude-code-obsidian/ch5

What is the recommended line-count target for the user-scoped `~/.claude/CLAUDE.md` file?::Under 30 lines #flashcards/claude-code-obsidian/ch5

What is the stated load cascade order across the three CLAUDE.md file types?::User scoped, then project, then local override wins #flashcards/claude-code-obsidian/ch5

What is the maximum import depth for the `@path/to/file.md` import syntax?::Five hops #flashcards/claude-code-obsidian/ch5

What causes CLAUDE.md to "hit a ceiling" in long sessions, per the chapter?::The recent conversation carries more relative attention weight than the earlier-loaded policy file as the session grows #flashcards/claude-code-obsidian/ch5

Which lifecycle hook triggers Session-Closer Rules even if the user forgets to invoke them?::The Stop hook #flashcards/claude-code-obsidian/ch5

What is the chapter's stated overall fix for CLAUDE.md's long-session ceiling problem?::Lifecycle hooks (SessionStart, UserPromptSubmit, Stop), not a longer or stricter CLAUDE.md #flashcards/claude-code-obsidian/ch5

## ch6

A hook in Claude Code is an event trigger configured where?::Inside `.claude/settings.json` (not a special folder) #flashcards/claude-code-obsidian/ch6

The `.claude/hooks/` directory is ==convention==, not a requirement enforced by the runtime. #flashcards/claude-code-obsidian/ch6

What are the five lifecycle hooks used in this chapter?::SessionStart, UserPromptSubmit, PostToolUse, PreCompact, Stop #flashcards/claude-code-obsidian/ch6

SessionStart's matcher in this chapter:::startup|resume #flashcards/claude-code-obsidian/ch6

Which two hooks in this chapter's config have no matcher field at all?::UserPromptSubmit and Stop (both always fire) #flashcards/claude-code-obsidian/ch6

PostToolUse's matcher in this chapter:::Edit|Write #flashcards/claude-code-obsidian/ch6

Why does PostToolUse skip the Bash and Read tools?::Bash is too noisy (many commands are read-only); Read would log every file Claude opens #flashcards/claude-code-obsidian/ch6

SessionStart only supports these two handler types::`command` and `mcp_tool` (not `prompt`) #flashcards/claude-code-obsidian/ch6

The JSON field a hook emits to inject text into Claude's context window is called::`additionalContext`, nested under `hookSpecificOutput` #flashcards/claude-code-obsidian/ch6

Why can't a plain shell script do PreCompact's decision-extraction job?::Only Claude, from inside the live session, has the judgment to know what counted as a "decision" #flashcards/claude-code-obsidian/ch6

PreCompact's matcher in this chapter:::manual|auto #flashcards/claude-code-obsidian/ch6

What env var does Claude Code export into every hook handler, pointing at the launch directory?::`CLAUDE_PROJECT_DIR` #flashcards/claude-code-obsidian/ch6

Stop's handler only injects its Session Closing directive when what condition is true?::Today's daily file has at least one logged `## Vault Activity` entry (written by PostToolUse) #flashcards/claude-code-obsidian/ch6

The dependency chain: if ==PostToolUse== is disabled, the Stop hook will silently do nothing, because its activity count will always be zero. #flashcards/claude-code-obsidian/ch6

The GitHub repo cited as a real example of these hook patterns:::`github.com/breferrari/obsidian-mind` (MIT-licensed) #flashcards/claude-code-obsidian/ch6

According to the chapter, hooks solve the context-blowout problem at the ==start and end== of a session, but not necessarily in the middle of a very long one. #flashcards/claude-code-obsidian/ch6

The official Anthropic documentation URL for Claude Code hooks (verified during this build)::code.claude.com/docs/en/hooks #flashcards/claude-code-obsidian/ch6

A hook fires automatically on a lifecycle event; a slash command or skill, by contrast, is::manually invoked by the user on demand #flashcards/claude-code-obsidian/ch6

## ch7

What are the five skills this chapter ships?::`/capture`, `/daily`, `/plan`, `/process-inbox`, `/weekly-review` #flashcards/claude-code-obsidian/ch7

Where does this chapter save all five skill files?:::`.claude/commands/<name>.md` #flashcards/claude-code-obsidian/ch7

What is the one frontmatter field the chapter says matters most for most skills?::`description`, used by Claude for automatic invocation #flashcards/claude-code-obsidian/ch7

A skill's body is plain-English instructions Claude follows when the slash command fires; ==skills are not scripts, they are prompts the model executes==. #flashcards/claude-code-obsidian/ch7

What does `/capture` write into, and in what filename format?::`_inbox/<today>-<slug>.md`, with `<today>` in ISO date format and a 3-5 word kebab-case slug #flashcards/claude-code-obsidian/ch7

What are the three H2 sections in the `/daily` template?::Intent, Done, Open #flashcards/claude-code-obsidian/ch7

Where does `/plan`'s output go, and why?::To stdout only, no file write — it's an ephemeral Monday-morning briefing the user reads once and acts on #flashcards/claude-code-obsidian/ch7

What two instructions fixed `/plan`'s early, hedged output?::"Be opinionated about priority" and an instruction to name obvious conflicts #flashcards/claude-code-obsidian/ch7

What does `/process-inbox` output, and what does it explicitly refuse to do?::A markdown table of current path, recommended destination, and reason — it does NOT move files automatically #flashcards/claude-code-obsidian/ch7

Why does `/process-inbox` avoid auto-moving files?::Auto-moving on AI judgment risks losing notes when Claude misroutes a file; the friction is the safety #flashcards/claude-code-obsidian/ch7

What does `/process-inbox` do when unsure of a destination?::Marks the row "needs review" and explains why, without inventing a destination #flashcards/claude-code-obsidian/ch7

What are the three H2 sections `/weekly-review` produces, and where does it write them?::Decisions, Work shipped, Open — written to `_archive/weekly-reviews/<this-friday>.md` #flashcards/claude-code-obsidian/ch7

What is the chapter's rule of thumb for when a repeated prompt should become a new skill?::Anything typed into Claude more than twice in a similar shape #flashcards/claude-code-obsidian/ch7

What three things does the chapter say skills will NOT do?::Hold state across multiple invocations, enforce schedules (cron), or make judgment calls on novel/non-routine work #flashcards/claude-code-obsidian/ch7

When does a workflow stop being a skill and become a subagent?::When it needs to read many files, hold a long context, or run multiple back-and-forth steps #flashcards/claude-code-obsidian/ch7

What percentage of daily vault friction does the chapter say the five skills together eliminate?::Roughly 80% #flashcards/claude-code-obsidian/ch7

The chapter says the discipline of writing a good skill prompt is the same discipline as writing ==CLAUDE.md== sections. #flashcards/claude-code-obsidian/ch7

## ch8

A subagent in Claude Code is defined as a markdown file at what path, with what two required frontmatter fields?::`.claude/agents/<name>.md` (project-scoped) or `~/.claude/agents/<name>.md` (user-scoped); required fields are `name` and `description` #flashcards/claude-code-obsidian/ch8

What is the core structural difference between a skill and a subagent?::Skills run inside the parent's own context window sequentially; subagents run in a fresh, isolated context window launched via the Task tool, returning only a summary to the parent #flashcards/claude-code-obsidian/ch8

brag-spotter writes its output to which file, and in what format?::`people/me/wins.md`, as a markdown document with three H2 sections each containing a dated bulleted list #flashcards/claude-code-obsidian/ch8

What must brag-spotter do if it can't find at least three wins in the daily notes?::Say so honestly rather than inventing wins to fill space #flashcards/claude-code-obsidian/ch8

slack-archaeologist updates which files, and under what editing discipline?::`people/<name>/profile.md` files, append-only — it must not modify existing content, only add a new dated section #flashcards/claude-code-obsidian/ch8

What should slack-archaeologist do when a name like "Jamie" is ambiguous between two people?::Not guess; report the ambiguity and let the user disambiguate manually #flashcards/claude-code-obsidian/ch8

cross-linker scans which four folders, and explicitly skips which one?::Scans `projects/`, `daily/`, `people/`, `_inbox/`; skips `_archive/` entirely #flashcards/claude-code-obsidian/ch8

Where does cross-linker write its proposals, and in what format?::`_archive/cross-link-suggestions.md`, as a markdown table with columns for source file, target file, quoted line, and suggested replacement text #flashcards/claude-code-obsidian/ch8

Why does cross-linker skip ambiguous noun matches rather than guess?::Because false positives cost more review time than missed links — "false positives are worse than missed links" #flashcards/claude-code-obsidian/ch8

What is the chapter's three-part test for whether a job deserves its own subagent?::Runs more than once a month, takes more than ten minutes by hand, and benefits from a fresh context #flashcards/claude-code-obsidian/ch8

What does the `tools:` frontmatter field do, and what does `model:` do?::`tools:` restricts which tools a subagent may use (an enforced allowlist); `model:` overrides the parent's model choice (sonnet, opus, haiku, or inherit) #flashcards/claude-code-obsidian/ch8

Why must a subagent's need for a parent-loaded skill be declared explicitly?::Subagents do not inherit skills from the parent automatically; a needed skill must be declared via the `skills:` frontmatter field, or the subagent silently lacks it #flashcards/claude-code-obsidian/ch8

What happens when a new subagent file is added mid-session?::The parent session does not see it until the session is restarted or `/agents` is run to reload #flashcards/claude-code-obsidian/ch8

Name Claude Code's three built-in subagents mentioned in the chapter, and one defining trait of each.::Explore (read-only scanner, runs on Haiku for cost efficiency); Plan (architect subagent, produces step-by-step plans); general-purpose (catch-all for multi-step research) #flashcards/claude-code-obsidian/ch8

The three custom subagents in this chapter are drawn from which GitHub repo, and roughly how many stars did it have?::`github.com/breferrari/obsidian-mind`, MIT-licensed, around 2,000 stars #flashcards/claude-code-obsidian/ch8

brag-spotter is only ever instructed to write to ==people/me/wins.md==, an example of the chapter's "narrower write scope, easier to trust" principle. #flashcards/claude-code-obsidian/ch8

## ch9

The vault stays generic across roles; what changes per role is the weekly review, role-specific skills, and ==how people/ gets used==. #flashcards/claude-code-obsidian/ch9

What PM-specific folder does Chapter 9 add on top of the generic vault for active sprint tracking?::`projects/sprint-<n>/` #flashcards/claude-code-obsidian/ch9

Where does the founder's `projects/decisions/` folder live relative to per-project decisions.md files?:::At the vault root, separate from and layered on top of per-project `decisions.md` files inside each project subfolder #flashcards/claude-code-obsidian/ch9

The founder decision-file template has exactly ==five== sections: context, decision, alternatives considered, expected outcome, and signals to watch for. #flashcards/claude-code-obsidian/ch9

What is the stated length cap for a founder's decision file?::Two pages max #flashcards/claude-code-obsidian/ch9

Freelancer `scope.md` and `changes.md` are ==append-only== — never edited, only added to. #flashcards/claude-code-obsidian/ch9

When does the freelancer weekly-review skill fire, per the chapter?::Thursday afternoon, before Friday invoices go out #flashcards/claude-code-obsidian/ch9

What does the chapter call the vault, relative to a team's shared issue tracker, for a PM?:::The vault is the PM's private layer; the team tracker (Linear/Jira) is the shared layer #flashcards/claude-code-obsidian/ch9

Which section of the knowledge-worker weekly review does the chapter explicitly call "load-bearing"?::Their Open Asks #flashcards/claude-code-obsidian/ch9

What is the working chain for getting WhatsApp voice notes into the vault, since there is no native Claude Code path?::WhatsApp → exported file → Whisper transcription → `_inbox/` → `/capture` #flashcards/claude-code-obsidian/ch9

Per `u/docNNST`'s setup, vaults should split along ==access-control== (privacy posture), not file-count or aesthetic preference. #flashcards/claude-code-obsidian/ch9

What is the minimum number of vaults in `u/docNNST`'s own setup, and why does it go higher?::Three (one per job, a personal vault, a dev vault); higher depending on how many jobs he's juggling simultaneously #flashcards/claude-code-obsidian/ch9

Name the five parts of `u/kaizer1c`'s production pipeline.::Email triage, weekly project review, semantic search, travel planning, voice time tracking #flashcards/claude-code-obsidian/ch9

In `u/kaizer1c`'s pipeline, what tool does voice time tracking log work blocks to?::Toggl #flashcards/claude-code-obsidian/ch9

Per the chapter, the first weekly-review run is sparse; by which run does it start "catching real things"?::The third run, three weeks in #flashcards/claude-code-obsidian/ch9

Which skill did the PM Reddit user `u/ch-12` add himself, flagged as NOT one of the five canonical Chapter 7 skills?::`/strategize` #flashcards/claude-code-obsidian/ch9

What real-world outcome did `u/kaizer1c` report after three months of running his email-triage workflow?::Reduced his inbox-zero-from-scratch tax to roughly twenty minutes #flashcards/claude-code-obsidian/ch9

## ch10

The vault typically crosses ~2,000 notes around ==month nine== of regular use, per the chapter's own heuristic. #flashcards/claude-code-obsidian/ch10

Tier one retrieval (under ~200 notes)::grep — Claude reads file paths and content patterns directly, no embeddings or MCP needed #flashcards/claude-code-obsidian/ch10

Tier two retrieval (~200-2,000+ notes)::Local semantic embeddings via the obsidian-copilot plugin plus Ollama, running entirely on the local machine #flashcards/claude-code-obsidian/ch10

Tier three retrieval (past tier two)::A custom MCP server exposing a `vault_search` tool; sketched in the chapter but not yet production-ready for typical readers #flashcards/claude-code-obsidian/ch10

What is obsidian-copilot's GitHub star count and license, per the chapter?::6,786 stars, AGPL-3.0, by logancyang #flashcards/claude-code-obsidian/ch10

What environment variable must be set, and when, before starting Ollama's server for Obsidian to connect?:::`OLLAMA_ORIGINS="app://obsidian.md*"`, set BEFORE running `ollama serve` #flashcards/claude-code-obsidian/ch10

Which embedding model does the chapter recommend trying first, and which is the slower-but-more-precise alternative?::`nomic-embed-text` first; `mxbai-embed-large` if results aren't precise enough #flashcards/claude-code-obsidian/ch10

Does `ollama pull` have a `--quantize` flag?::No — ==quantization is a model tag== (e.g. `model:q4_K_M`), not a CLI flag #flashcards/claude-code-obsidian/ch10

What is brain-mcp actually for, despite its name suggesting vault retrieval?::Searching across Claude/ChatGPT/Cursor conversation history logs, not markdown vault files #flashcards/claude-code-obsidian/ch10

Name the two real products behind the misremembered "omegamax mem."::mem0 and MemPalace #flashcards/claude-code-obsidian/ch10

What causes the "10s slowdown on MCP calls through Anthropic relay" complaint, per the chapter?::Running a remote MCP server (HTTP/SSE transport) whose traffic passes through Anthropic's relay infrastructure #flashcards/claude-code-obsidian/ch10

Why does local stdio MCP transport avoid relay latency?::It's a local process talking to Claude Code directly over a pipe — ==no network hop== #flashcards/claude-code-obsidian/ch10

Can NotebookLM crawl an Obsidian vault's folder structure directly?::No — it only accepts manually uploaded sources (PDFs, websites, docs, etc.), there is no folder-crawl integration #flashcards/claude-code-obsidian/ch10

What are embeddings weak at, per the "What Embeddings Won't Solve" section?::Exact-fact/exact-phrase retrieval, and capturing relationships between files (use grep and the wikilink graph instead) #flashcards/claude-code-obsidian/ch10

The local hybrid BM25/vector search tool for markdown Karpathy recommends, used as the basis for a sketched tier-three MCP server::`qmd` #flashcards/claude-code-obsidian/ch10

Roughly how long does indexing take for a 1,000-note vault vs. a 2,000-note vault under tier two?::About 10 minutes vs. about 20 minutes #flashcards/claude-code-obsidian/ch10

## ch11

What are the four mature-vault failure modes named in Chapter 11?::Dead-link accumulation, schema decay, privacy concerns, and abandonment. #flashcards/claude-code-obsidian/ch11

Per Chapter 11, roughly how many dead links does an unmaintained vault accumulate after three months of normal use?::Fifteen to fifty. #flashcards/claude-code-obsidian/ch11

In Chapter 11's two-part dead-link fix, what are the two parts?::A weekly cross-linker subagent run (Friday weekly review), plus a monthly dead-link checker script (Appendix B3, or `markdown-link-check` from npm). #flashcards/claude-code-obsidian/ch11

What does Chapter 11 call the recurring review that fixes schema decay, and how often does it run?::The quarterly schema review, run once every three months for about sixty minutes. #flashcards/claude-code-obsidian/ch11

In the quarterly schema review, a `projects/` subfolder counts as "active" if it meets what condition?::It has been touched within the last two weeks. #flashcards/claude-code-obsidian/ch11

What is Chapter 11's one-line summary of the privacy distinction between vault files and session content?::"The vault is local. The session traffic isn't." #flashcards/claude-code-obsidian/ch11

Per Chapter 11, what should someone do if their concern is that no content should ever touch Anthropic's API?::Use a local model, such as Ollama with a chat-capable model (plus the Copilot panel from Chapter 10), instead of Claude Code for that content. #flashcards/claude-code-obsidian/ch11

What are the three named triggers for vault abandonment in Chapter 11?::Over-engineering early, no daily ritual, and no payoff in week two. #flashcards/claude-code-obsidian/ch11

According to Chapter 11, what single ritual most reliably prevents abandonment in the first four weeks?::`/daily` every morning, plus a Friday `/weekly-review`. #flashcards/claude-code-obsidian/ch11

What moment does Chapter 11 say makes a vault "load-bearing" rather than optional?::The moment Claude answers a specific question correctly by reading a decisions file the user had processed earlier — the week-two payoff. #flashcards/claude-code-obsidian/ch11

In Chapter 11's 20-minute diagnostic, what is the dead-link-count threshold that triggers "run the cross-linker subagent immediately"?::More than five dead links. #flashcards/claude-code-obsidian/ch11

In Chapter 11's 20-minute diagnostic, what is the `_inbox/` staleness threshold that triggers "process the inbox now"?::More than three files older than seven days. #flashcards/claude-code-obsidian/ch11

In Chapter 11's 20-minute diagnostic, what is the CLAUDE.md freshness threshold that triggers an update/refresh? ::More than ninety days since last modified. #flashcards/claude-code-obsidian/ch11

Per Chapter 11, which Reddit user is quoted complaining about dead links, and which about privacy?::u/houska1 on dead links; u/ubermonkey on privacy — both on the same 150-upvote ObsidianMD thread. #flashcards/claude-code-obsidian/ch11

Per Chapter 11, what is the combined annual time cost of running the monthly diagnostic and the quarterly schema review?::About six hours per year. #flashcards/claude-code-obsidian/ch11

Chapter 11's core maintenance claim in one line::"The build is not the hard part. ==The maintenance== is the hard part." #flashcards/claude-code-obsidian/ch11

## ch12

What is the Week 1 deliverable in the Chapter 12 30-day calendar?::A working vault + CLAUDE.md, used for one week, with at least 7 daily notes captured. #flashcards/claude-code-obsidian/ch12

Per Chapter 12, why should a reader wait until Day 8 to configure hooks instead of Day 3?::Because the hooks are the highest-impact addition only after the reader has felt a few days of the friction of Claude not remembering things across sessions — the friction makes the hooks feel earned, not optional. #flashcards/claude-code-obsidian/ch12

Which single hook does Chapter 12 say to prioritize if Week 2 time runs short?:::SessionStart #flashcards/claude-code-obsidian/ch12

Chapter 12 names three common causes of hooks working in the terminal but not under Claude Code: a non-executable script, a missing dependency, and ==a relative path that resolves differently from Claude Code's working directory==. #flashcards/claude-code-obsidian/ch12

What threshold does Chapter 12 give for moving Chapter 10's semantic search into Week 3 instead of Week 4?::A vault already over 1,500 notes. #flashcards/claude-code-obsidian/ch12

What are the three Week 4 extension paths named in Chapter 12?::Plugin path (Claudian plugin), MCP path (custom MCP server for vault retrieval), and Skill path (five more role-specific skills). #flashcards/claude-code-obsidian/ch12

Which Week 4 extension path does the chapter recommend for most readers, and why?::The Skill path, because five extra skills compound into the daily flow more reliably than one big infrastructure project. #flashcards/claude-code-obsidian/ch12

Per Chapter 12's decision rule, "I want Claude to query the vault as a tool mid-session" maps to which extension path?::The MCP path #flashcards/claude-code-obsidian/ch12

What is Claudian, per Chapter 12?::An Obsidian plugin (`github.com/YishenTu/claudian`, ~9,200 stars, MIT-licensed) that embeds Claude Code as a panel inside the Obsidian editor. #flashcards/claude-code-obsidian/ch12

What does Chapter 12 call the "wrong answer" in the tool-choice debate?::A third-party tool that abstracts Claude Code behind a polished GUI for a monthly subscription, which locks context inside its own service. #flashcards/claude-code-obsidian/ch12

What is Chapter 12's composite verdict on mem0, MemPalace, and brain-mcp?::None of the three is yet production-grade for vault-scale Obsidian retrieval, the way obsidian-copilot already is. #flashcards/claude-code-obsidian/ch12

Is "omegamax mem" a real product, per Chapter 12?::No — the chapter states there is no such product; it is probably a misremembered reference to mem0 or MemPalace. #flashcards/claude-code-obsidian/ch12

What file path does Chapter 12's BUILD STEP instruct the reader to write their 30-day plan into?::`projects/vault-30day/README.md` #flashcards/claude-code-obsidian/ch12

What is Chapter 12's "90-day rule" for vault migration?::If a note hasn't been read in 90 days, it goes straight to `_archive/` without going through the Chapter 2 worksheet; notes used in the last 30 days get the worksheet treatment. #flashcards/claude-code-obsidian/ch12

What is the book's final closing line in Chapter 12?::"Your AI now remembers everything. Use it." #flashcards/claude-code-obsidian/ch12

What does Chapter 12 say about the change the reader has made by the end of the book?::It is not an upgrade — it is a different relationship with the tool the reader was already paying for. #flashcards/claude-code-obsidian/ch12

## appa

Where should the A1 CLAUDE.md template be saved?::At the root of the vault, as `CLAUDE.md` #flashcards/claude-code-obsidian/appa

The five vault folders named in A1's Folder Schema are ==`_inbox/`, `projects/`, `daily/`, `people/`, `_archive/`== #flashcards/claude-code-obsidian/appa

Which hook event injects the full CLAUDE.md file into context at the start of a session?::`SessionStart`, via `session-start.sh` #flashcards/claude-code-obsidian/appa

What does `user-prompt-submit.sh` inject on every single prompt?::A short "VAULT REMINDER" block listing the 5 folders, the active project, the default `_inbox/` destination, and anti-folder-invention rules #flashcards/claude-code-obsidian/appa

Which hook logs every Edit/Write to today's daily note under `## Vault Activity`?::`post-tool-use.py`, matched to `Edit|Write` tool calls #flashcards/claude-code-obsidian/appa

What does `stop.sh` do if today's daily note has zero `## Vault Activity` entries?:::exits silently (`exit 0`) without running the Session-Closer directive #flashcards/claude-code-obsidian/appa

Name the five A3 skill files (by `/command` name).::`/capture`, `/daily`, `/plan`, `/process-inbox`, `/weekly-review` #flashcards/claude-code-obsidian/appa

What must `/process-inbox` NOT do automatically, per its own instructions?::Move files — it only outputs a table of recommended destinations and waits for confirmation #flashcards/claude-code-obsidian/appa

The three A4 subagents are ==brag-spotter, slack-archaeologist, and cross-linker== #flashcards/claude-code-obsidian/appa

The three A4 subagents were adapted from which published repo?::`github.com/breferrari/obsidian-mind` (MIT-licensed) #flashcards/claude-code-obsidian/appa

What must `brag-spotter` do if it finds fewer than 3 wins in 14 days?::Say so honestly rather than invent wins #flashcards/claude-code-obsidian/appa

What is the key difference in write behavior between `cross-linker` and `slack-archaeologist`?::`cross-linker` only proposes link additions in a separate suggestions file and never touches source files; `slack-archaeologist` appends (never overwrites) directly into `people/<name>/profile.md` #flashcards/claude-code-obsidian/appa

Name the four A5 role-specific weekly-review variants.::PM, Founder, Freelancer, Knowledge Worker (`weekly-review-pm.md`, `-founder.md`, `-freelancer.md`, `-kw.md`) #flashcards/claude-code-obsidian/appa

Which A5 variant reads per-client `scope.md` and `changes.md` files?::`weekly-review-freelancer.md` #flashcards/claude-code-obsidian/appa

Which A5 variant's "Their Open Asks" section is described as "load-bearing"?::`weekly-review-kw.md` (Knowledge Worker) #flashcards/claude-code-obsidian/appa

The companion repo for this book is at ==github.com/regardo911/claude-obsidian-second-brain== #flashcards/claude-code-obsidian/appa

What does the companion repo's diagnostic print for "Question 4" instead of a number?::"unknown," and tells the reader to run the cross-linker subagent instead #flashcards/claude-code-obsidian/appa

## appb

What is the B1 dead-wikilink threshold that triggers "fix this now"?::More than 5 #flashcards/claude-code-obsidian/appb

What is the named fix when more than 5 dead wikilinks are found (Q1)?::Run the cross-linker subagent (or link-checker script) in reverse mode; apply suggested fixes #flashcards/claude-code-obsidian/appb

What is the B1 inbox-staleness threshold (Q2)?::More than 3 items created more than 7 days ago #flashcards/claude-code-obsidian/appb

What is the B1 stale-projects threshold (Q3)?::More than 2 project subfolders untouched in 30 days #flashcards/claude-code-obsidian/appb

What is the B1 cross-link-gaps threshold (Q4)?::More than 10 missing-link suggestions from the cross-linker subagent #flashcards/claude-code-obsidian/appb

What is the B1 CLAUDE.md freshness threshold (Q5)?::More than 90 days since last modified #flashcards/claude-code-obsidian/appb

Where should the diagnostic's one-page fix plan be written?::`_archive/diagnostics/<today>.md`, as a checklist #flashcards/claude-code-obsidian/appb

Per B2, what happens to a note that seems to fit two folders?::Ambiguous notes with two homes end up in neither, so you must pick one #flashcards/claude-code-obsidian/appb

In `link-check.sh`, what does the first pass (`=== Dead wikilinks ===`) check?::Whether a `.md` file matching each `[[wikilink]]` target exists outside `_archive/` #flashcards/claude-code-obsidian/appb

In `link-check.sh`, what does the second pass (`=== Dead path links ===`) check?::Whether each relative markdown link's path `[text](path.md)` actually exists on disk #flashcards/claude-code-obsidian/appb

For a wikilink with display text `[[Note Name|Display Text]]`, which part is used as the link target?::The part before the pipe (`Note Name`); the display text is irrelevant to the check #flashcards/claude-code-obsidian/appb

Why does `link-check.sh` skip `_archive/` by default?::Archived notes are allowed to reference each other and the live vault without needing bidirectional link integrity #flashcards/claude-code-obsidian/appb

What cadence does the appendix recommend for running `link-check.sh` on its own (separate from the monthly diagnostic)?::Quarterly #flashcards/claude-code-obsidian/appb

What is the two-tier action for `link-check.sh`'s quarterly dead-link count?::Over 20: schedule a 30-minute cleanup. Between 5 and 20: fold fixes into the next weekly review #flashcards/claude-code-obsidian/appb

What command fixes "hooks not executable" failures, per the B4 recovery-commands section?::`chmod +x .claude/hooks/*.sh` #flashcards/claude-code-obsidian/appb

==Appendix B== is the canonical, full copy-paste version of the five-question diagnostic that ==Chapter 11== previews in narrative form. #flashcards/claude-code-obsidian/appb

## appc

llm-wiki.md (gist)::Andrej Karpathy — the canonical pattern this whole book builds on #flashcards/claude-code-obsidian/appc
breferrari/obsidian-mind::GitHub repo credited as the source of the brag-spotter, slack-archaeologist, and cross-linker subagents in the book #flashcards/claude-code-obsidian/appc
logancyang/obsidian-copilot::GitHub repo — Obsidian plugin wrapping local Ollama embeddings, tier-two retrieval in Chapter 10 #flashcards/claude-code-obsidian/appc
YishenTu/claudian::GitHub repo — Obsidian plugin that embeds Claude Code as a panel in the editor #flashcards/claude-code-obsidian/appc
mordechaipotash/brain-mcp::GitHub repo — conversation-history search across Claude/ChatGPT/Cursor, not a vault-retrieval tool #flashcards/claude-code-obsidian/appc
MemPalace/mempalace::GitHub repo — a broader, heavyweight open-source memory system #flashcards/claude-code-obsidian/appc
Nate Herk | AI Automation::YouTube channel known for "Andrej Karpathy Just 10x'd Everyone's Claude Code" (~417,000 views) #flashcards/claude-code-obsidian/appc
KJ Rainey::YouTube creator known for "Build The ULTIMATE AI Second Brain" (~45,000 views) #flashcards/claude-code-obsidian/appc
Cole Medin::YouTube creator known for "Build Your Own AI Second Brain with Claude Code" (~55,000 views) #flashcards/claude-code-obsidian/appc
r/ClaudeAI vs r/ObsidianMD::r/ClaudeAI is the most active room for Claude Code discussion; r/ObsidianMD is where vault structure debates happen #flashcards/claude-code-obsidian/appc

