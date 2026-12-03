---
title: "Chapter 1 - First-Principles Assignments - Answers"
tags: [book-notes, claude-code, obsidian, first-principles, answers]
---

# Chapter 1 — First-Principles Assignments — Answers

Chapter note: [[Chapter 1 - The Memory of a Goldfish]]

### 1. The $15K–$23K/year claim

1. **Plain restatement:** Forgetting and re-explaining project context to an AI assistant wastes enough time over a year to add up to a meaningful chunk of salary or freelance income.
2. **Assumption:** That the reader actually loses 45 minutes, twice a day, five days a week, to context-loading. If a reader's real number is much smaller (say, 10 minutes once a day), the dollar figure drops by roughly 80%, and the "weekend investment" may still be worth it, but the urgency framing weakens considerably.
3. **Ground truths required:** (a) LLM sessions genuinely don't retain context by default — true and verifiable; (b) the reader's time has a real opportunity cost (hourly rate or salary-equivalent) — true for most paid work; (c) the lost time is actually recoverable by a vault system, not just shifted elsewhere (e.g., into vault maintenance) — this is the weakest link and is asserted, not demonstrated.
4. **Own-words rebuild:** If you have to re-explain your project to an AI tool every day, and that re-explaining takes real minutes, those minutes add up over a year into a number worth paying attention to — but the exact number depends entirely on your own habits, not a universal constant.
5. **Boundary case:** A reader who works on short-lived, one-off tasks (scripts that are written once and never revisited) has little or no repeated context to lose, so the entire cost model collapses to near zero for them — this is explicitly the kind of reader the book's own "are you the buyer?" framing is meant to filter out.

### 2. The vault-solves-the-goldfish-problem claim

1. **Plain restatement:** Writing your project's important context into well-organized notes that the AI reads automatically at the start of every session gives the same practical effect as the AI "remembering" you.
2. **Assumption:** That the notes stay organized and current. If the vault decays into unsorted dumps (the "junk drawer" problem named in Chapter 2), the AI reading it gets noise instead of signal, and the fix can become actively worse than no vault at all.
3. **Ground truths required:** (a) retrieval of structured text is fast and cheap for an LLM — true; (b) a hook or command can reliably inject the right file(s) at the right time — true in principle, implementation-dependent; (c) the human will keep the notes accurate and current — a behavioral assumption, not a technical fact.
4. **Own-words rebuild:** The AI can't remember you between sessions, but it can read very fast. If you put the right information where it will reliably look, it behaves as if it remembers — the "memory" is really just well-aimed, automated retrieval.
5. **Boundary case:** For fast-moving projects where facts change daily (e.g., a rapidly pivoting startup's scope), a vault note can go stale within days, meaning the AI could confidently act on outdated context — arguably worse than it admitting it knows nothing.

### 3. The Reddit-upvotes-prove-demand claim

1. **Plain restatement:** Because two large Reddit threads about this exact problem got hundreds of upvotes and dozens of comments, lots of people clearly care about it.
2. **Assumption:** That upvotes and comments measure genuine unmet need rather than just topic-relatability. If people upvote because the pain is relatable but have no intention of ever building a solution (venting, not buying), the "demand" signal is weaker than it looks.
3. **Ground truths required:** (a) the threads and numbers are real and verifiable (they are, as cited); (b) the audience posting/upvoting overlaps meaningfully with the book's target buyer (plausible but not proven); (c) upvotes correlate with willingness to spend time or money on a fix (not demonstrated — this is the central leap).
4. **Own-words rebuild:** A lot of people on Reddit relate to the problem of AI forgetting everything. That's good evidence the problem is real and widely felt. It is not, by itself, evidence that those same people will act on a book's solution.
5. **Boundary case:** If most upvoters are casual Claude users who hit the problem occasionally but have no workflow complex enough to justify a weekend vault build, the "demand" is real but shallower than the sales pitch implies.

### 4. The competing-books-lack-artifacts claim

1. **Plain restatement:** The other books on this topic talk about the idea but don't give you copy-pasteable files you can actually use.
2. **Assumption:** That having concrete templates (CLAUDE.md, hook configs, subagent files) is what actually determines whether a reader succeeds, rather than, say, the reader's own follow-through. If a reader never adapts a template to their own project, having it changes little.
3. **Ground truths required:** (a) the three competing books' contents as described (true, based on a direct survey the author claims to have done, though unverifiable by the reader without buying them); (b) concrete artifacts measurably reduce setup friction compared to prose descriptions — plausible and broadly true for technical readers; (c) this book's own artifacts are correct and maintained — not something Chapter 1 can prove, only later chapters can.
4. **Own-words rebuild:** Reading about hooks and vaults in the abstract doesn't get you a working setup. Having an actual file to copy and adapt does. That's a fair, falsifiable claim about *this* book's approach versus its rivals' prose-only approach — assuming the templates in later chapters hold up.
5. **Boundary case:** A reader whose project structure is unusual enough that the provided templates don't fit (e.g., a non-developer with no `.claude/` folder concept at all) still has to do real adaptation work — the artifacts reduce friction, they don't eliminate it.

### 5. The one-weekend-setup, fifteen-minutes-a-week-maintenance claim

1. **Plain restatement:** Building the vault system takes about two days once, and after that it only takes about fifteen minutes a week to keep it useful.
2. **Assumption:** That the reader's project and workflow are simple enough to map onto the book's 5-folder schema and five skills in a single weekend. If the reader has a much more complex setup (multiple clients, multiple codebases, a team rather than solo use), both the initial setup time and the weekly maintenance time are likely understated.
3. **Ground truths required:** (a) the specific artifacts (CLAUDE.md, hooks, skills) are simple enough to install quickly, which later chapters are meant to prove, not this one; (b) fifteen minutes/week is enough to run `/weekly-review` and keep notes current, which depends heavily on how much new information the reader generates per week; (c) the "compounding payoff" claim assumes the vault doesn't decay, which the book's own Chapter 11 admits is a common failure mode (most people abandon the vault within three weeks).
4. **Own-words rebuild:** The book is betting that a small, fixed weekly habit is enough to keep a memory system alive indefinitely. That bet is plausible for simple setups and at real risk for complex ones — and the book itself later names abandonment as the most common failure mode, which is a tacit admission that the "fifteen minutes a week" promise doesn't hold for everyone.
5. **Boundary case:** A reader managing five active client projects simultaneously (the freelancer persona, scaled up) will almost certainly need more than fifteen minutes a week to keep five projects' worth of scope, decisions, and DMs current — the maintenance estimate scales with project count, which the chapter doesn't account for.

**What this surfaces, relative to the chapter note's first-principles breakdown:** The chapter note already flags that the Reddit/YouTube evidence is anecdotal, not a controlled study, and that long-context injection itself can reintroduce "context rot." These assignments add two further boundary conditions the chapter note doesn't fully spell out: (a) maintenance cost scales with project complexity, not a fixed weekly constant, and (b) the artifacts-vs-prose advantage assumes the reader's setup is "normal" enough for the templates to transfer with minimal adaptation.

Chapter note: [[Chapter 1 - The Memory of a Goldfish]]
