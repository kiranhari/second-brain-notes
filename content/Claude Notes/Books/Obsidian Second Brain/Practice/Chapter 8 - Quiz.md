---
tags: [practice, quiz]
---
# Chapter 8 — Quiz

See [[Chapter 8 - AI Inside Your Second Brain]]. Answers: [[Chapter 8 - Quiz - Answers]]

## Medium

1. What does Smart Connections build from your notes to enable semantic search?
   A. A keyword index
   B. Local embeddings
   C. A relational database
   D. A tag hierarchy

2. What free automation platform does the book use to connect external services (Pocket, Kindle) to Obsidian?
   A. Zapier
   B. n8n
   C. Make
   D. IFTTT

3. According to the book's division of labor, what is Copilot's main strength relative to Smart Connections?
   A. Finding notes you didn't think to search for
   B. Synthesizing/summarizing once the relevant notes are already identified
   C. Running entirely offline
   D. Managing project dashboards

4. What is the book's stated cost estimate for running Smart Connections via the OpenAI API on a personal vault?
   A. $50+/month
   B. A few cents per month
   C. Free, always
   D. $10/month flat fee

5. What does the book say is the core risk of over-relying on AI for your second brain?
   A. API costs become unaffordable
   B. The vault stops sounding like you — AI does the thinking instead of amplifying it
   C. Plugins become unstable
   D. Notes get too long

## Hard

1. In the book's n8n weekly-review workflow, what does the AI-generated summary get written into?
   A. A brand-new note each week
   B. The Daily Note
   C. The Weekly Note, before the user's own review session
   D. An email only, never the vault

2. What's the functional difference between Smart Connections' "Smart View" sidebar and its "Smart Chat" panel?
   A. There is no difference, they're the same feature
   B. Smart View passively surfaces related notes as you write; Smart Chat answers direct natural-language questions
   C. Smart View only works with Copilot installed
   D. Smart Chat doesn't cite sources, Smart View does

3. Why might pointing Smart Connections and Copilot at a local Ollama instance matter specifically for this vault's owner?
   A. Ollama is required for Obsidian to function at all
   B. Ollama already runs for an existing project, so no new infrastructure is needed
   C. OpenAI doesn't support Obsidian plugins
   D. Local models are always more accurate than cloud models

4. What must you do before Ollama can be reached from another device on your network?
   A. Nothing, it's exposed by default
   B. Explicitly set `OLLAMA_HOST` to expose it beyond loopback
   C. Install a separate networking plugin
   D. Buy Obsidian Sync

5. What is the stated purpose of the "My Thoughts" section left blank in the book's Pocket-to-Obsidian n8n template?
   A. It's filled in automatically by the AI
   B. It's reserved for the user's own reaction, explicitly not pre-filled
   C. It's deprecated and unused
   D. It stores the raw HTML of the article

## Very Hard

1. The book's n8n weekly digest reads "all notes created or modified in the past 7 days." What's a subtle risk if you also edit old permanent notes to add new links during that same week?
   A. No risk — only new captures should ever be surfaced
   B. Editing an old note updates its modified-time, so it may get pulled into the "this week" summary even though its core content is old, mixing stale and fresh material in the AI's framing
   C. It will cause an error in n8n
   D. Old notes are automatically excluded by file creation date, so this isn't possible

2. Chapter 8's first-principles breakdown flags a risk specific to trusting AI-generated weekly summaries over time. What is it?
   A. API costs increase linearly with vault size
   B. Vigilance about critically evaluating the summary tends to drop as the automation proves reliable over months, risking uncritical anchoring on a wrong pattern
   C. The summaries become technically impossible to generate past a certain vault size
   D. n8n stops supporting the OpenAI node after enough runs

3. How does the "permanent-note bottleneck" risk from Chapter 4 specifically compound with this chapter's AI tools?
   A. It doesn't — they're unrelated
   B. AI summarization can make it easier to feel like you've "processed" a source without ever writing the effortful original permanent note the bottleneck already makes rare
   C. AI tools fix the permanent-note bottleneck automatically
   D. The permanent-note bottleneck only applies to Zettelkasten, not AI-assisted vaults

4. Why does the book's closing metaphor ("coming home to your own mind" vs. "consulting a well-read stranger") function as a genuinely testable check, not just a nice phrase?
   A. It isn't testable — it's purely poetic
   B. It translates into a concrete question you can ask of any specific note: does this sound like something I actually think, or something assembled from my notes by someone else's voice?
   C. It can only be evaluated by a professional editor
   D. It requires a plugin to measure

5. Given this vault is itself being built by an AI with direct filesystem access (beyond what Chapter 8 describes), what is the single highest-stakes implication for the user specifically?
   A. None — direct filesystem access is strictly safer than Smart Connections
   B. The book's "writing builds understanding" warning applies with extra force, since even more of the vault's current content is AI-authored commentary rather than the user's own permanent notes
   C. Filesystem access means Smart Connections is no longer needed at all
   D. It means Copilot must be disabled permanently
