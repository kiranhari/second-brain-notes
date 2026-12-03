Chapter note: [[Chapter 8 - Three Subagents That Pay Rent]]

# Chapter 8 - First-Principles Assignments - Answers

**Assignment 1 — Context isolation**

1. Plain restatement: giving a task its own separate workspace means the main conversation does not get cluttered with everything that task had to read.
2. Assumption: the subagent's summary accurately represents what it found. If false (the subagent drops detail, hallucinates, or misreports), the parent's clean context comes at the cost of trusting an unverified middleman.
3. Ground truths required: the Task tool genuinely spins up a separate context window (a structural/architectural fact about Claude Code, confirmed independently via Anthropic's own subagent documentation), and the subagent's final reply is the only channel back to the parent.
4. Rebuilt argument: if you hand a big reading job to someone else and only ask for their conclusion, your own desk stays uncluttered, but you are now trusting their conclusion without having seen the source material yourself.
5. Boundary case: for a task where you genuinely need to inspect the source material yourself (e.g., a legal document where exact wording matters for a decision only you can make), a subagent's summary is a liability, not a convenience — the isolation that helps for bulk scanning actively hurts when the full, unsummarized detail is the point.

**Assignment 2 — Narrow tool scope builds trust**

1. Plain restatement: a helper that can only touch one specific file is safer to rely on unsupervised than a helper that can touch anything.
2. Assumption: the `tools:` allowlist is actually enforced by Claude Code, not just advisory text in the prompt. If false (if the allowlist were merely a suggestion the subagent could ignore), the entire trust argument collapses, since the scope restriction is what makes the worst case bounded.
3. Ground truths required: the `tools:` frontmatter field is a real, enforced mechanism (confirmed via Anthropic's own documentation describing `tools` and `disallowedTools` as functioning allowlists/denylists), and each subagent's prompt additionally reinforces the intended write target in plain language.
4. Rebuilt argument: if an assistant is physically unable to open any drawer except the one you gave them a key to, the most damage they can do is make a mess of that one drawer, so you can hand them real responsibility without worrying about the rest of the office.
5. Boundary case: scope restriction does not protect against bad data inside the allowed scope. A subagent can still write incorrect or low-quality content to its one allowed file (e.g., brag-spotter inventing a win despite instructions not to); narrow write scope bounds the blast radius of a mistake but does not guarantee the content within that radius is accurate.

**Assignment 3 — The three-part subagent test**

1. Plain restatement: only build a dedicated specialist for a task that keeps coming back, takes real time by hand, and genuinely needs its own separate workspace to do well.
2. Assumption: the ten-minutes-by-hand and once-a-month thresholds are the right cutoffs for the effort of authoring and maintaining a subagent (the book states roughly thirty minutes to write one). If false (if authoring actually took, say, three hours, or the job only saved two minutes), the thirty-minute setup cost might never pay back even for a monthly task.
3. Ground truths required: the time cost of writing a subagent is genuinely on the order of thirty minutes (an anecdotal claim from the book, not independently verified here), and the recurring task's by-hand time and frequency are stable enough to estimate.
4. Rebuilt argument: don't build a specialized tool for a one-off chore; build one only when the maintenance cost of writing it is clearly smaller than the total time you'll save across however many times you'll use it.
5. Boundary case: a task that is extremely infrequent (once a year) but extremely painful and error-prone by hand each time (e.g., annual tax-document extraction) might still deserve a subagent even though it fails the "more than once a month" condition, because the ten-minutes and fresh-context conditions can outweigh low frequency when the per-instance pain is severe. The three-part test as stated treats frequency as a hard gate, but the book's own underlying logic (time saved versus setup cost) suggests frequency alone is not always decisive.

**Assignment 4 — Parallel subagents save time**

1. Plain restatement: running several specialist helpers at the same time gets you several results back in about the time it takes to get just one.
2. Assumption: the helpers' jobs are independent of each other, with no step in one needing the output of another. If false (if cross-linker's output needed brag-spotter's wins file as input, for instance), true parallel dispatch would break and sequential chaining would be required instead, as the community research in this unit's chapter note explicitly notes.
3. Ground truths required: the Task tool can genuinely launch multiple subagents concurrently (an architectural fact, though the book notes this depends on how the parent issues the request, since no universal `background: true` field is guaranteed), and the jobs in question have no hidden dependency on each other's output.
4. Rebuilt argument: if you give three independent errands to three different people at the same time, you get all three done in about as long as the slowest single errand takes, instead of adding up all three times back to back — but only because none of them needed to wait on another's result first.
5. Boundary case: when subtasks do have real dependencies (as the community research notes), or when the aggregate token/API cost of several simultaneous context windows matters more to you than wall-clock time, parallel dispatch either breaks (dependency case) or isn't worth it (cost case) even though it remains technically available.

**Assignment 5 — Append-only beats rewrite for evolving profiles**

1. Plain restatement: adding new dated notes to a person's file over time, rather than rewriting the whole file each time, lets you see how your understanding of them changed and protects against one partial conversation erasing earlier, more complete information.
2. Assumption: later information does not fully supersede or contradict earlier information in a way that makes the old entries actively misleading if left in place. If false (e.g., a person's role genuinely changed and old entries now describe a now-inaccurate situation as if current), an append-only file can accumulate stale information that a reader might mistake for still-true without checking dates carefully.
3. Ground truths required: each append is reliably dated (the subagent's own instruction enforces this), and the reader is expected to read the file chronologically rather than only reading the top as the current truth.
4. Rebuilt argument: instead of erasing yesterday's version of what you thought about someone every time you learn something new, keep a dated running log, so a partial, possibly wrong read of one conversation never silently destroys everything you previously knew.
5. Boundary case: for fast-changing facts where only the current state matters and old states are actively misleading clutter (e.g., someone's current project assignment, where last year's assignment is noise, not history), a pure append-only file without any "current status" summary at the top becomes harder to scan at a glance — the chapter's own design doesn't include a mechanism for marking older entries as superseded, which is a real gap for fast-changing facts versus the slower-changing relationship signals it's designed for.

---
Chapter note: [[Chapter 8 - Three Subagents That Pay Rent]]
