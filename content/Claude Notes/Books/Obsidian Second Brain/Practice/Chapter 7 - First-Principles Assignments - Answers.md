---
tags: [practice, first-principles, answers]
---
# Chapter 7 — First-Principles Assignments — Answers

See questions: [[Chapter 7 - First-Principles Assignments]]

**1.** Model answer: "Keep everything related to a piece of work — its tasks, the people involved, the meetings that shaped it, and why choices were made — in one place that's easy to navigate from any entry point, instead of splitting it across several separate apps that don't reference each other."

**2.** The chapter assumes one person (or a tightly synced small group) maintains the note and updates it the moment things change. If that assumption fails — e.g. you go two weeks without touching a project note while work continues verbally in meetings — the Decisions Made log and Status field both go stale, and the dashboard starts actively lying about project state rather than just being incomplete. The whole system's value is contingent on a discipline the software can't enforce.

**3.** Ground truths needed: (a) human memory for *why* a decision was made degrades faster than memory that a decision was made at all — so a written, dated log genuinely beats relying on recall; (b) the cost of searching across several disconnected tools to reconstruct a project's history is real and nontrivial, not just a minor inconvenience; (c) most individual contributors' and small teams' actual project complexity doesn't require relational-database features (joins across clients/invoices/tasks) that a flat linked-note system can't provide. If any of these were false — e.g. if your memory for past reasoning were perfect, or if cross-tool search were instant and free — the argument for consolidation would weaken substantially.

**4.** Model rebuild (without "context"): "When a task lives by itself in a specialized tool, it's disconnected from everything that explains it — the conversation that created it, the person responsible, the reasoning behind it. When that same task lives inside a note that's linked to the meeting, the person, and the decision log, opening the note surfaces all of that automatically, through the Backlinks panel, without you having to go find those connections in other places."

**5.** A realistic boundary case: a cross-functional team of five people (not solo, not Obsidian-native) needs to jointly track a project with daily status updates visible to everyone, including non-technical stakeholders who will never install Obsidian. Here the "one linked note" model breaks down hard — there's no real-time multi-editor experience, no access for people outside the vault, and the Backlinks-driven dossier is invisible to anyone who can't open the file. A dedicated tool with native sharing and live collaborative editing would genuinely serve this case better, which is exactly the "team collaboration ceiling" the chapter's own community research flags.
