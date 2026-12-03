---
tags: [practice, first-principles, answers]
---
# Chapter 1 — First-Principles Assignments — Answers

**1. Local/plain-text storage**
- **Plain restatement:** Keeping your notes as ordinary text files you control beats keeping them locked inside one company's app.
- **Assumption:** that plain text remains universally readable far into the future. If this were false — if, say, "Markdown" itself became obsolete or unreadable — the advantage would disappear, since the whole argument rests on universal, timeless readability of plain text.
- **Ground truths:** text files require no special software to open; any programming language can parse them; no company can "sunset" a file format that's just characters.
- **Rebuilt:** write your thoughts in a format so simple that literally any computer, now or decades from now, can open it with nothing more than a basic text viewer.
- **Boundary case:** real-time collaboration with a team — plain files don't solve concurrent edits, conflict resolution, or permissions the way a cloud-native collaborative tool does. This same boundary is flagged in the Chapter 1 note's own first-principles breakdown and resurfaces as a real limitation in Chapter 7's community research.

**2. Double brackets as the most important feature**
- **Plain restatement:** Connecting related notes to each other matters more than any other single feature.
- **Assumption:** that most of a note's long-term value comes from its relationships to other notes, not from existing in isolation. If false — if notes were mostly useful standalone, like a grocery list — linking would be a nice-to-have, not "the most important feature."
- **Ground truths:** retrieval and insight in any knowledge system improve when related information can be found from multiple entry points; an isolated note is only findable if you remember its exact title or location.
- **Rebuilt:** the real value isn't any single note, it's being able to jump between related ideas without manually remembering where everything is.
- **Boundary case:** for someone with very few notes (under ~20), the benefit is negligible — there's nothing meaningfully "networked" yet, so for a brand-new user in week one, learning Markdown formatting basics may matter more day-to-day than mastering linking.

**3. Quick Open and Command Palette first**
- **Plain restatement:** Learn the two fastest ways to navigate and act before learning anything else.
- **Assumption:** that navigation/action speed is the main daily friction point for a new user, more than, say, note structure or formatting. If false — if a user's real bottleneck is deciding *what* to write, not *how fast* to navigate — this prioritization wouldn't help much.
- **Ground truths:** repeated actions (opening notes, running commands) happen many times per session, so even small per-action time savings compound; keyboard-driven navigation is objectively faster than mouse navigation for text-heavy work once memorized.
- **Rebuilt:** if you're going to do something dozens of times a day, it's worth a few minutes now to make each repetition faster forever.
- **Boundary case:** a user who writes rarely and only has 5-10 notes total gets almost no benefit from these shortcuts — the time saved per use, multiplied by low usage frequency, is negligible; for them, learning to write good notes matters far more than navigation speed.
