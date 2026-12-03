---
tags: [practice, quiz, answers]
---
# Chapter 7 — Quiz — Answers

See questions: [[Chapter 7 - Quiz]]

## Medium
1. **C. `Status`** — this single field determines which dashboard section the project appears under. A (Due) and D (Goal) are displayed but don't drive sectioning; B (Client) is just a reference link.
2. **B. Decisions Made** — explicitly called out as "often the most valuable part... even though most people skip it." The others are routine/mechanical sections, not the one flagged as undervalued.
3. **B. `due::`** — the Tasks-plugin inline field syntax. A, C, D are not real syntax used in the chapter.
4. **C. Dataview reading frontmatter** — it scans the Projects folder and renders live tables from frontmatter fields. B (Tasks plugin) handles checkbox queries, a related but separate mechanism; A and D don't drive the dashboard.
5. **B. n8n** — named explicitly and repeatedly as the free, self-hosted automation platform. The others are real tools but not the one the book introduces.

## Hard
1. **B. It still shows the project under "Completed," regardless of task checkbox state** — the dashboard only reads the `Status` field; it has no awareness of whether tasks inside the note are actually checked off. This is exactly the "dashboard is only as truthful as the notes" warning. A is wrong because nothing auto-reopens it; C and D describe behaviors not supported by a frontmatter-only read.
2. **C. Multi-user concurrent editing and shared views aren't natively supported** — this is the real, repeatedly-cited gap across community sources. A, B, D are either false or irrelevant technical claims.
3. **B. A deal's status changes to "Won" in the CRM** — the explicit trigger in Use Case 1. A, C, D aren't part of that workflow.
4. **B. Context** — the book's own stated reason: a task "has memory" because it sits inside a note connected to the meeting and decision that produced it. A and C are true but not the book's stated reasoning; D is false (Markdown export exists in most PM tools).
5. **B. Only tasks whose file path contains that project's name** — `path includes` is a substring filter on the task's source file path. A is wrong (it's filtered, not everything); C and D are incorrect — the syntax is valid and doesn't filter by completion status alone.

## Very Hard
1. **B. It may pull tasks from both projects since the substring "Fossil" matches both paths** — `path includes` does a substring match, not an exact folder match, so a loosely chosen filter string can accidentally span multiple similarly-named projects. This is a genuine, easy-to-miss gotcha; always use a filter string specific enough to uniquely identify one path.
2. **B. Both exist specifically to reduce the cognitive cost of re-deciding or re-deriving something you've already resolved once** — Decisions Made stores a project-specific "why," while the PARA decision tree stores a general-purpose "where does this go" so you don't re-litigate either question from scratch. A and C are factually wrong about the mechanisms involved; D dismisses a real structural parallel.
3. **B. Always a separate permanent note — Decisions Made is for project-specific choices, not general ideas, per the one-idea-per-note Zettelkasten rule** — mixing a transferable insight into a project log traps it inside one project's context, where it won't surface via links to other, unrelated future work the way a properly linked permanent note would. A conflates two different kinds of content; C discards value; D creates redundant, unsynced copies.
4. **B. The assumption that the note has a single maintainer willing to update it in real time — this breaks down under concurrent multi-person editing** — directly named in this chapter's own first-principles breakdown as the condition under which the "one source of truth" model strains, which is the same underlying cause the community research calls "the team collaboration ceiling." A, C, D are unrelated technical details, not causal explanations.
5. **B. The dashboard's three views are simple frontmatter filters/sorts — exactly what Bases, a core plugin needing no install, already covers** — confirmed in [[Bases vs Dataview - 2026 Decision Notes]] against official documentation; Dataview's remaining advantages (inline fields, task-level queries, scripting) aren't needed for this specific dashboard. A overstates Bases' performance claims with no such universal guarantee; C is false (Dataview is actively maintained, just less actively than before); D reverses which tool supports scripting (Dataview does, Bases doesn't).
