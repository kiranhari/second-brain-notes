Unit note: [[Appendix A - The Copy-Paste Artifacts Pack]]

# Appendix A - Exercises

1. You are starting a fresh vault with no earlier chapters built yet. Walk through the exact order you would copy and wire up the A1-A4 artifacts (CLAUDE.md, hooks, skills, subagents) so that the first session you open already has working context injection. What would break if you installed the skills before the hooks?

2. Pick one of the four A5 weekly-review role variants (PM, Founder, Freelancer, Knowledge Worker) that does *not* match your own work. Explain, using the actual folder paths each one reads (e.g. `projects/sprint-*/`, `projects/decisions/`, per-client `scope.md`), why running it against a generic vault would produce a mostly-empty or misleading review.

3. The `post-tool-use.py` hook only fires on `Edit|Write` tool calls. Name two kinds of vault activity (actions a user or Claude might take) that this hook would never log, and explain whether that's a gap or an intentional design choice given what `stop.sh` and `pre-compact.sh` already do.

4. The book says the cross-linker subagent must "skip ambiguous matches" and "do NOT modify source files." Propose a concrete scenario where a note mentions a name that could match two different `people/` profiles, and describe exactly what the subagent should output for that case per its own instructions.

5. Compare the A1 CLAUDE.md template's "Anti-Patterns" section to the A2 hooks and A3 skills. Find one rule in Anti-Patterns that is *also* independently enforced (in a weaker or stronger form) by at least one hook or skill, and one rule that relies on Claude reading CLAUDE.md with no technical backstop at all.

6. This vault already has `Examples/Ch6-Hooks/` built from Chapter 6, with numbered filenames (`01-session-start.sh`, etc.) and this appendix's `Examples/Appendix-A-Artifacts/.claude/hooks/` with plain filenames. If you were setting up a real vault today, which copy would you actually deploy, and what (if anything) would you need to change in `settings.json` depending on which naming convention you chose?

---
Unit note: [[Appendix A - The Copy-Paste Artifacts Pack]]
