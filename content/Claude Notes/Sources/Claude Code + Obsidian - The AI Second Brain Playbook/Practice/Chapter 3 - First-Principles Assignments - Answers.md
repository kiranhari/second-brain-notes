---
tags: [book-notes, claude-code, obsidian, first-principles, answers]
chapter: 3
---

# Chapter 3 - First-Principles Assignments - Answers

Back to [[Chapter 3 - Karpathy's Trick]].

## 1. Three-layer architecture (Raw/Wiki/Schema)
1. **Plain sentence:** Keep your original files untouched, let the AI keep its own separate notes about them, and write down the rules that govern how those two talk to each other.
2. **Assumption:** the model can be trusted to only ever write to the Wiki layer and never silently alter the Raw layer. If false, the "immutable source of truth" guarantee breaks and you can no longer trust the Wiki's citations back to Raw.
3. **Ground truths needed:** LLM context windows are finite and don't persist across sessions by default; plain text files are something an LLM can both read and write reliably; separating mutable from immutable storage is a known reliability pattern in computing generally, not unique to LLMs.
4. **Rebuilt in your own words:** think of it like a library with a locked archive room (the originals), a staff notebook anyone on shift can update (the summaries), and a handbook on the front desk telling staff exactly how to use the archive and the notebook together.
5. **Boundary case:** if two people (or two AI sessions) edit the Wiki layer concurrently without any merge or lock mechanism, the "Schema governs behavior" guarantee doesn't prevent conflicting edits — the architecture, as described in the chapter, assumes a single primary maintainer at a time.

## 2. Three operations (Ingest, Query, Lint) are sufficient
1. **Plain sentence:** regularly adding new material, asking questions, and periodically tidying up should be enough to keep the notes useful over time.
2. **Assumption:** Lint actually happens on a regular cadence. If false (nobody runs Lint for months), dead links and stale notes accumulate exactly like the "junk drawer" problem this is meant to prevent, just inside markdown instead of inside an app.
3. **Ground truths needed:** maintenance debt compounds if left unaddressed in any knowledge system, human or AI-maintained; an LLM is capable of detecting some classes of staleness (contradictions, orphan pages) when explicitly asked to look for them.
4. **Rebuilt in your own words:** it's the add/ask/tidy cycle — nothing works long-term without the tidy step actually running, no matter how good the add and ask steps are.
5. **Boundary case:** a solo user who ingests constantly but never schedules or triggers a Lint pass (no hook, no reminder) will still end up with a messy Wiki — the three operations are sufficient in principle but not in practice if one of them is never exercised.

## 3. Markdown-purist first, add complexity later
1. **Plain sentence:** start with the simplest possible setup, and only add fancier tools once you've actually hit the limits of the simple one.
2. **Assumption:** the reader will actually outgrow the simple version at some point rather than needing the fancier capabilities from day one. If false (e.g., someone who already has 10,000 notes and needs semantic search immediately), starting simple just delays getting to a workable setup.
3. **Ground truths needed:** added tooling has nonzero ongoing maintenance cost (true of software generally); most new users' actual note volume and query complexity in week one is low enough that grep-level search is sufficient.
4. **Rebuilt in your own words:** don't buy a power drill on day one if a screwdriver will do the job for the next six months — upgrade when the screwdriver actually starts failing you, not before.
5. **Boundary case:** a user migrating an existing 5,000-note Roam or Notion database into this system on day one may already be past the point where markdown-purist search is workable, making "start simple" bad advice for that specific starting condition.

## 4. Vault-you-control beats a third-party memory product
1. **Plain sentence:** owning your own files on your own laptop is more durable than trusting a company's product to keep working the way you need it to.
2. **Assumption:** the user will actually maintain and back up their own vault responsibly. If false, a self-hosted vault with no backup discipline can be lost entirely, which a managed third-party product might have protected against via its own infrastructure.
3. **Ground truths needed:** third-party products can and do change pricing, features, or shut down entirely, which is an observed pattern in software generally, not specific to any one named product; plain markdown files are a durable, tool-independent format that will remain readable regardless of which company exists in five years.
4. **Rebuilt in your own words:** it's the classic rent-versus-own trade — owning means more setup responsibility now, but nobody can take it away from you or change the terms later.
5. **Boundary case:** a user with very limited time or technical comfort may be genuinely better served by a managed tool's reliability and support, even accepting the lock-in risk — the chapter's "I picked the second trade" is a personal preference stated as a recommendation, not a universal law.

## 5. Format-coverage gap is small and solvable
1. **Plain sentence:** PDFs, audio, and images just need one small extra conversion step before they fit into this system, so this isn't a fundamental flaw.
2. **Assumption:** a reliable, low-effort conversion tool exists for every format the user actually needs (text extraction, transcription, captioning). If false for some format or language the user needs, the "small adapter" framing understates the real cost.
3. **Ground truths needed:** text extraction and transcription tools (pdftotext, pypdf, Whisper, Otter) are mature and generally reliable for common cases; the LLM itself only needs to operate on text, so any adapter that produces clean text closes the gap completely.
4. **Rebuilt in your own words:** the system only speaks one language (text), so anything that doesn't start as text just needs a translator bolted on at the door — the core system itself doesn't need to change.
5. **Boundary case:** heavily visual material (diagrams, hand-drawn sketches, charts with no accompanying text) doesn't reduce cleanly to a text adapter — captioning a complex diagram loses information a human reader would get instantly, which is a real limitation the chapter only gestures at ("you need a captioning step somewhere") without resolving.

Back to [[Chapter 3 - Karpathy's Trick]].
