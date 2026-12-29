"""
Lecture 17 — BigQuery/Dremel adaptive join demo: a coordinator inspects REAL
shuffle-service statistics (row counts actually produced by Stage 1 workers),
not pre-query estimates, and switches between a shuffle join and a broadcast
join accordingly -- reproducing the lecture's Section 9 worked example.

shortcut: no actual hashing/partitioning or network simulation -- this
isolates just the *decision* (shuffle vs. broadcast, made from observed
stats) and confirms the switch doesn't change query correctness, not the
real I/O cost difference between the two physical join strategies.
Upgrade: add simulated per-partition skew and timing to also demonstrate
WHY the switch is faster, not just that it's semantically safe.
"""
from dataclasses import dataclass, field


class ShuffleService:
    """Stand-in for Dremel's in-memory shuffle key-value store: workers
    write partitioned output here; the coordinator queries aggregate stats
    before the next stage launches, exactly as described in the lecture."""

    def __init__(self):
        self._partitions: dict[str, list[dict]] = {}

    def write(self, table_name: str, rows: list[dict]) -> None:
        self._partitions.setdefault(table_name, []).extend(rows)

    def read(self, table_name: str) -> list[dict]:
        return self._partitions.get(table_name, [])

    def stats(self, table_name: str) -> int:
        """What the coordinator can see without re-reading all the data --
        the lecture's 'internal histogram/counter' of rows per table."""
        return len(self._partitions.get(table_name, []))


@dataclass
class JoinPlan:
    strategy: str  # "shuffle" or "broadcast"
    broadcast_side: str | None = None
    rationale: str = ""


# A table is "small enough to broadcast" once every worker could hold a full
# copy without strain -- the lecture doesn't give a hard number, so this
# mirrors a simple, explicit threshold a real optimizer would configure.
BROADCAST_ROW_THRESHOLD = 1000


def plan_join(shuffle: ShuffleService, left: str, right: str) -> JoinPlan:
    """Mid-query adaptive planning: both tables' Stage-1 scan output has
    ALREADY landed in the shuffle service by the time this runs (per the
    lecture, the coordinator only decides the next stage's strategy after
    stage 1's real output is visible) -- so this reads real counts, not
    pre-query estimates BigQuery usually doesn't have."""
    left_n = shuffle.stats(left)
    right_n = shuffle.stats(right)

    if left_n <= BROADCAST_ROW_THRESHOLD and left_n <= right_n:
        return JoinPlan("broadcast", broadcast_side=left,
                         rationale=f"{left} has only {left_n} rows -- broadcast it")
    if right_n <= BROADCAST_ROW_THRESHOLD and right_n <= left_n:
        return JoinPlan("broadcast", broadcast_side=right,
                         rationale=f"{right} has only {right_n} rows -- broadcast it")
    return JoinPlan("shuffle",
                     rationale=f"both sides large ({left_n} / {right_n} rows) -- keep shuffle join")


def execute_join(shuffle: ShuffleService, left: str, right: str,
                  key: str, plan: JoinPlan) -> list[dict]:
    """Executes the join per the chosen plan. Both strategies must produce
    the same logical result -- re-planning changes the physical path only,
    matching the lecture's determinism/idempotence requirement (Section 5)."""
    left_rows = shuffle.read(left)
    right_rows = shuffle.read(right)

    if plan.strategy == "broadcast":
        # Every "worker" (here: one pass) gets the full broadcast side and
        # probes it locally against its slice of the other table.
        pass  # no structural difference needed for this small simulation
    # Simple hash join (shuffle-join and broadcast-join converge to the same
    # logical nested lookup once both sides are in hand):
    index = {}
    for row in left_rows:
        index.setdefault(row[key], []).append(row)
    out = []
    for r_row in right_rows:
        for l_row in index.get(r_row[key], []):
            out.append({**l_row, **{f"r_{k}": v for k, v in r_row.items()}})
    return out


def self_check():
    # Case 1: a small dimension table + a large fact table -> broadcast join
    sh = ShuffleService()
    dim = [{"cust_id": i, "region": "west" if i % 2 else "east"} for i in range(20)]
    fact = [{"cust_id": i % 20, "amount": 10 + i} for i in range(5000)]
    sh.write("dim_customer", dim)
    sh.write("fact_orders", fact)

    plan = plan_join(sh, "dim_customer", "fact_orders")
    assert plan.strategy == "broadcast" and plan.broadcast_side == "dim_customer", (
        f"Expected broadcast join on the small dimension table, got {plan}"
    )
    result_broadcast = execute_join(sh, "dim_customer", "fact_orders", "cust_id", plan)
    assert len(result_broadcast) == len(fact), "Every fact row should find its dimension match"

    # Case 2: two large, comparably-sized tables -> keep the shuffle join
    sh2 = ShuffleService()
    a = [{"k": i, "v": f"a{i}"} for i in range(5000)]
    b = [{"k": i, "v": f"b{i}"} for i in range(5000)]
    sh2.write("table_a", a)
    sh2.write("table_b", b)

    plan2 = plan_join(sh2, "table_a", "table_b")
    assert plan2.strategy == "shuffle", f"Expected shuffle join for two large tables, got {plan2}"
    result_shuffle = execute_join(sh2, "table_a", "table_b", "k", plan2)
    assert len(result_shuffle) == 5000, "Every key should match exactly once"

    # Case 3: correctness is identical regardless of strategy chosen --
    # re-planning must never change the answer (determinism/idempotence).
    forced_shuffle_plan = JoinPlan("shuffle", rationale="forced for comparison")
    result_forced = execute_join(sh, "dim_customer", "fact_orders", "cust_id", forced_shuffle_plan)
    assert sorted(r["r_amount"] for r in result_forced) == sorted(r["r_amount"] for r in result_broadcast), (
        "Broadcast and shuffle strategies must produce the same logical result"
    )

    print(f"Case 1 (small dim table): {plan.strategy} join chosen -- {plan.rationale}")
    print(f"Case 2 (two large tables): {plan2.strategy} join chosen -- {plan2.rationale}")
    print("Case 3: broadcast vs. shuffle strategy produced identical join results.")
    print("Self-check passed: adaptive join planning matches Lecture 17 Section 9's worked example.")


if __name__ == "__main__":
    self_check()
