---
tags: [book-notes, claude-code, obsidian, exercises, answers]
chapter: 3
---

# Chapter 3 - Exercises - Answers

Back to [[Chapter 3 - Karpathy's Trick]].

1. **Reading the primary source.** Karpathy's gist is short and deliberately abstract. Most readers find the chapter's summary accurate but compressed: the gist spends more words on worked examples of what an Ingest pass looks like than the chapter reproduces, and it includes the "images need a separate read pass" caveat only as a brief aside, exactly as the chapter notes. A careful reader should notice the chapter faithfully preserves the three-layer/three-operation structure and the two named index files, but necessarily leaves out the gist's own prose voice and any worked examples beyond what's quoted.

2. **Camp classification.** Apply the chapter's own test: if plugin names or a vector-store name appear in the first 60 seconds, it's camp two or three; if only "Claude Code" is named and the workflow stays in markdown, it's camp one. A video that opens by installing Dataview or discussing embeddings is camp two or three respectively; a video that opens with "create a folder, paste this prompt" is camp one. The point of the exercise is practicing the sorting rule, not getting a specific video "right."

3. **Non-text inputs and adapters.** Example mapping: saved PDFs → `pdftotext` or a `pypdf` script to extract markdown before ingest; meeting recordings → Whisper (local) or Otter (managed) to produce a transcript; WhatsApp voice notes → the same transcription step, with date and source encoded in the filename as the chapter recommends; screenshots → a captioning step (not specified in detail by the chapter, which only says "you need a captioning step somewhere in your Ingest pipeline"). If you generate none of these regularly, the honest answer is that you may not need any adapter yet, which is itself a valid answer.

4. **Personal Schema rules.** Examples: "Always check `_inbox/` for anything dated in the last 7 days before answering a Query about current projects" or "Never summarize a raw meeting transcript as a decision unless the transcript contains an explicit decision sentence." The exercise is testing that the rule is specific to your domain (not generic boilerplate) and that it is the kind of instruction Karpathy explicitly declined to write because his domain differs from yours.

5. **"Less is faster, until it isn't."** The chapter's argument is that every added tool (a plugin, a vector database, an MCP server) is not free just because it's powerful; it is a new thing that can break, needs updating, and needs debugging when something goes wrong. In the short run, skipping those tools is faster because there's less to set up and maintain. The "until it isn't" qualifier means that past a certain point (e.g., once you have thousands of notes and grep genuinely stops working), the simple setup becomes the slower option, and that's when the added complexity starts paying for itself. The exercise is checking that the answer captures both halves of the trade, not just "simpler is always better."

6. **Vault-you-control vs. third-party tool.** A reasonable answer: you'd prefer the vault-you-control approach for anything involving sensitive personal or business data you don't want living on a third-party server, or for a workflow you expect to use for years (since a vault of markdown files outlives any one company's product). A third-party tool might be preferable for a very short-term, low-stakes use case where you want zero setup time and don't care if the tool changes or disappears later (e.g., a one-off brainstorming session). The chapter itself only presents the trade-off, so answers reasonably differ as long as both sides of the trade are addressed.

Back to [[Chapter 3 - Karpathy's Trick]].
