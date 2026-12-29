"""
Lecture 11 -- UDF "row-by-agonizing-row" (RBAR) vs. batched/vectorized
equivalent, reproducing the core performance failure mode the lecture
describes (Microsoft's "scalar functions are evil" blog, the TPC-H Q12
UDF example going from 0.8s to 13 hours) in a small, self-contained demo.

The real-world mechanism is: a scalar UDF invoked once per row pays a
per-call dispatch/interpretation overhead *and* the query optimizer can't
see inside it to push down predicates, parallelize, or batch any lookups
the UDF itself performs. This demo isolates exactly that: a per-row
Python function call with its own "lookup" (dict access, standing in for
the UDF's internal query) versus the same logic applied as one batched,
vectorized pass that does the lookup once per unique key and broadcasts
the result -- mirroring the lecture's batching approach (Section on the
CMU 15-721 batching project), which converts per-row UDF invocation into
one shared computation across many rows at once via a state table.

shortcut: "lookup cost" and "per-call overhead" are simulated with a
small sleep and a dict access rather than a real SQL engine invoking a
real PL/pgSQL function per row -- this isolates the RBAR-vs-batched
*shape* of the problem, not real SQL Server/Postgres internals.
Upgrade: run the equivalent UDF against a real Postgres/DuckDB instance
(CREATE FUNCTION ... vs. a batched CTE/generate_series rewrite) to see
real engine numbers, the way Pavlo does live in the lecture.
"""
import time

# A "customers" table: customer_id -> total lifetime spend. In the real
# UDF (see the note's "customer_level" example), this would be computed
# by a per-row nested aggregate query against an orders table; here it's
# precomputed to isolate the per-row dispatch/lookup overhead itself.
NUM_CUSTOMERS = 2000
CUSTOMER_SPEND = {cid: (cid * 37) % 2_000_000 for cid in range(NUM_CUSTOMERS)}

PER_CALL_OVERHEAD_S = 0.0003  # stands in for UDF invocation/interpretation cost


def customer_level_udf(customer_id: int) -> str:
    """The UDF, called once per row -- exactly the RBAR pattern the
    lecture describes: a function invoked per tuple that does its own
    internal lookup, invisible to the query optimizer."""
    time.sleep(PER_CALL_OVERHEAD_S)  # the per-invocation dispatch cost
    total = CUSTOMER_SPEND[customer_id]
    return "platinum" if total > 1_000_000 else "regular"


def rbar_scan(customer_ids):
    """Equivalent of: SELECT customer_id, dbo.customer_level(customer_id)
    FROM customers -- one UDF call per row, exactly as the optimizer
    would execute it before inlining/batching."""
    return [customer_level_udf(cid) for cid in customer_ids]


def batched_scan(customer_ids):
    """Equivalent of what Froid-style inlining or the batching approach
    produces: one set-oriented pass with no per-row function-call
    overhead -- the CASE WHEN total > 1,000,000 logic applied across the
    whole set at once, the way the lecture's inlined query ends up as a
    single LEFT OUTER JOIN plus a CASE expression."""
    return [
        "platinum" if CUSTOMER_SPEND[cid] > 1_000_000 else "regular"
        for cid in customer_ids
    ]


def self_check():
    customer_ids = list(range(NUM_CUSTOMERS))

    start = time.perf_counter()
    rbar_result = rbar_scan(customer_ids)
    rbar_time = time.perf_counter() - start

    start = time.perf_counter()
    batched_result = batched_scan(customer_ids)
    batched_time = time.perf_counter() - start

    print(f"RBAR (per-row UDF call):      {rbar_time:.4f}s for {NUM_CUSTOMERS} rows")
    print(f"Batched (inlined/vectorized): {batched_time:.4f}s for {NUM_CUSTOMERS} rows")
    print(f"Speedup: {rbar_time / batched_time:.1f}x")

    # Correctness: both paths must agree on every row -- inlining/batching
    # must never change the UDF's actual output, only how cheaply it's computed.
    assert rbar_result == batched_result, (
        "Batched result diverged from the row-by-row UDF result -- the "
        "whole point of inlining/batching is that it's a pure optimization, "
        "not a behavior change."
    )
    # The per-call overhead should make RBAR meaningfully slower on 2000 rows.
    assert rbar_time > batched_time * 5, (
        "Expected RBAR to be substantially slower than the batched pass -- "
        "if this fails, PER_CALL_OVERHEAD_S may need to be raised."
    )
    print("Self-check passed: batched/inlined execution matches RBAR output and is faster.")


if __name__ == "__main__":
    self_check()
