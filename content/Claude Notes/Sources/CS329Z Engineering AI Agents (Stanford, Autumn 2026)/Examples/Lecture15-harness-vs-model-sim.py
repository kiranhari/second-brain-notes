"""
Lecture 15 worked example: harness design vs. model capability.

Simulates SWE-agent's central empirical finding (Lecture 15, section 8):
the SAME fixed "model" decision logic resolves a toy bug-fix task when run
under a scaffolded harness (annotated empty output, bounds-checked editor,
linter gate) but fails under a raw harness (literal empty output, naive
unchecked string-replace edit) -- demonstrating that the harness layer, not
the model's reasoning, is what determines success here.

This is a teaching simulation, not a call to a real LLM API.
"""

from dataclasses import dataclass, field


@dataclass
class FileState:
    lines: list

    def text(self):
        return "\n".join(self.lines)


@dataclass
class Trace:
    events: list = field(default_factory=list)

    def log(self, msg):
        self.events.append(msg)


# --- The fixed "model" policy -----------------------------------------
# A deterministic 3-step plan: (1) run the failing command to reproduce the
# bug, (2) edit line 2 (an off-by-one bug: "return x" should be "return x + 1"),
# (3) re-run to confirm the fix. The policy is identical across both harnesses.

PLAN = [
    ("run", "python3 buggy.py"),
    ("edit", {"line": 2, "old": "return x", "new": "return x + 1"}),
    ("run", "python3 buggy.py"),
]


def model_step(step, observation, trace):
    """Deterministic model logic: react to the harness's observation.

    The model only gets confused by an *unannotated* empty observation --
    this mirrors the lecture's ChatGPT-3.5-era example of a model reading
    silence as social disapproval after `rm -rf` returned no stdout.
    """
    action_type, payload = step
    if observation == "":
        # Raw harness: no annotation means the model (per the lecture's
        # real anecdote) misreads silence and aborts instead of proceeding.
        trace.log("MODEL: observation was empty with no annotation -- "
                   "assuming something is wrong, aborting task.")
        return False
    trace.log(f"MODEL: proceeding to {action_type} ({payload})")
    return True


# --- Raw harness (pre-SWE-agent) ---------------------------------------

def run_raw_harness(file_state: FileState) -> bool:
    trace = Trace()
    trace.log("--- RAW HARNESS ---")
    for step in PLAN:
        action_type, payload = step
        if action_type == "run":
            # Running the buggy program before the fix produces no stdout
            # on success paths in this toy example, and the raw harness
            # passes that through completely unannotated.
            observation = ""
            trace.log(f"HARNESS: ran `{payload}` -> stdout: '' (unannotated)")
            if not model_step(step, observation, trace):
                for e in trace.events:
                    print(e)
                return False
        elif action_type == "edit":
            # Raw harness: naive, unchecked substring replace -- no bounds
            # or line-range validation, exactly like unguarded `sed`.
            idx = payload["line"] - 1
            if payload["old"] not in file_state.lines[idx]:
                trace.log("HARNESS: edit target not found -- silently no-ops")
            else:
                file_state.lines[idx] = file_state.lines[idx].replace(
                    payload["old"], payload["new"]
                )
                trace.log(f"HARNESS: applied unchecked edit -> {file_state.lines[idx]!r}")
    for e in trace.events:
        print(e)
    return "x + 1" in file_state.text()


# --- Scaffolded harness (SWE-agent-style interventions) ----------------

def run_scaffolded_harness(file_state: FileState) -> bool:
    trace = Trace()
    trace.log("--- SCAFFOLDED HARNESS ---")
    for step in PLAN:
        action_type, payload = step
        if action_type == "run":
            raw_observation = ""
            # Intervention 1: annotate empty output explicitly, per
            # Lecture 15's documented SWE-agent fix.
            observation = raw_observation if raw_observation else "(no standard output)"
            trace.log(f"HARNESS: ran `{payload}` -> stdout: {observation!r}")
            if not model_step(step, observation if observation != "(no standard output)" else "ok", trace):
                for e in trace.events:
                    print(e)
                return False
        elif action_type == "edit":
            # Intervention 2: bounds-checked, line-range-validated editor.
            idx = payload["line"] - 1
            if not (0 <= idx < len(file_state.lines)):
                trace.log("HARNESS: edit rejected -- line out of range")
                continue
            if payload["old"] not in file_state.lines[idx]:
                trace.log("HARNESS: edit rejected -- target text not found on that line")
                continue
            candidate = file_state.lines[idx].replace(payload["old"], payload["new"])
            # Intervention 3: linter gate -- reject edits that would break
            # syntax (simulated here as a simple paren/quote balance check).
            if candidate.count("(") != candidate.count(")"):
                trace.log("HARNESS: linter blocked edit -- unbalanced parens")
                continue
            file_state.lines[idx] = candidate
            trace.log(f"HARNESS: applied validated edit -> {candidate!r}")
    for e in trace.events:
        print(e)
    return "x + 1" in file_state.text()


def main():
    raw_file = FileState(lines=["def f(x):", "    return x"])
    scaffolded_file = FileState(lines=["def f(x):", "    return x"])

    raw_success = run_raw_harness(raw_file)
    print()
    scaffolded_success = run_scaffolded_harness(scaffolded_file)

    print()
    print(f"Raw harness succeeded:        {raw_success}")
    print(f"Scaffolded harness succeeded: {scaffolded_success}")

    # Self-check: same model policy, harness-dependent outcome.
    assert raw_success is False, "expected raw harness to fail (per the lecture's anecdote)"
    assert scaffolded_success is True, "expected scaffolded harness to succeed"
    print("\nOK: identical model logic, harness alone determined success/failure.")


if __name__ == "__main__":
    main()
