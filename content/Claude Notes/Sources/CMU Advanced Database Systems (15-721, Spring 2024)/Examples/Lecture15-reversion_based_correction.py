"""
Lecture 15 — Reversion-based plan correction demo, reproducing the lecture's
own worked numbers: hash-join plan (est=1000, actual=1000) vs. a newer
index-nested-loop-join plan that looks cheaper on paper (est=800) but
regresses in practice (actual=1200) after a DBA adds indexes.

shortcut: "running" a plan here just means looking up a pre-recorded actual
cost rather than executing anything real — there's no real optimizer, cost
model, or execution engine. This isolates only the revert/no-revert decision
rule itself. Upgrade: wire this into a toy cost model (e.g. the morsel
scheduler demo in Lecture 8's Examples/) if you want the estimate itself to
be computed rather than hand-supplied.
"""
from dataclasses import dataclass, field


@dataclass
class PlanRecord:
    name: str
    estimated_cost: float
    actual_cost: float


@dataclass
class ExecutionHistory:
    """Keyed by query signature; keeps every plan ever run for that query."""
    records: dict[str, list[PlanRecord]] = field(default_factory=dict)

    def record(self, query_sig: str, plan: PlanRecord) -> None:
        self.records.setdefault(query_sig, []).append(plan)

    def best_actual(self, query_sig: str) -> PlanRecord | None:
        history = self.records.get(query_sig, [])
        if not history:
            return None
        return min(history, key=lambda p: p.actual_cost)


def choose_plan(history: ExecutionHistory, query_sig: str,
                 new_plan: PlanRecord) -> PlanRecord:
    """Reversion-based plan correction: adopt the new plan unless a
    historically-recorded plan for this query actually performed better."""
    best_known = history.best_actual(query_sig)
    history.record(query_sig, new_plan)
    if best_known is not None and best_known.actual_cost < new_plan.actual_cost:
        return best_known  # revert — the new plan would regress performance
    return new_plan


def self_check():
    history = ExecutionHistory()
    sig = "SELECT * FROM a,b,c,d WHERE b.v=? AND d.v=?"

    # Invocation 1: original plan, hash joins — matches its own estimate.
    original = PlanRecord("hash_join_plan", estimated_cost=1000, actual_cost=1000)
    history.record(sig, original)

    # Invocation 2: DBA adds indexes on b.v and d.v; optimizer picks a new,
    # apparently-cheaper plan — but it regresses in practice.
    new_plan = PlanRecord("index_nl_join_plan", estimated_cost=800, actual_cost=1200)
    chosen = choose_plan(history, sig, new_plan)

    print(f"Original plan actual cost:  {original.actual_cost}")
    print(f"New plan estimated cost:    {new_plan.estimated_cost} (looked cheaper)")
    print(f"New plan actual cost:       {new_plan.actual_cost} (regression!)")
    print(f"Chosen plan after reversion check: {chosen.name} (cost {chosen.actual_cost})")

    assert chosen.name == "hash_join_plan", (
        "Expected reversion logic to revert to the historically better plan "
        "when the new plan's actual cost regresses — check choose_plan()."
    )
    print("Self-check passed: reverted to the historically better plan.")


if __name__ == "__main__":
    self_check()
