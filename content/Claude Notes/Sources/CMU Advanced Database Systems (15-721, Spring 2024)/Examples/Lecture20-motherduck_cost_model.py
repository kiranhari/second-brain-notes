"""
Lecture 20 - DuckDB Embedded Database System
Worked example: MotherDuck's remote/local execution-location decision (Section 8).

Per the lecture, MotherDuck decides whether to ship a local table up to the cloud
or pull a remote table down locally based purely on a DATA-TRANSFER-COST comparison
(not computational/join complexity) -- then the actual join is computed by DuckDB
wherever the data ends up. This script actually drives real DuckDB (0.8.0 confirmed
installed via `pip show duckdb`) for the join itself, and implements the lecture's
described cost model directly.
"""
import duckdb


def decide_execution_side(local_rows: int, local_row_width: int,
                           remote_rows: int, remote_row_width: int) -> str:
    """Reproduce the lecture's MotherDuck cost model: compare estimated transfer
    bytes for each side and ship whichever is cheaper to move. Ties default to
    shipping local (shortcut: a real system would also weigh result-transfer
    cost; the lecture's worked example only compares source-table transfer)."""
    local_bytes = local_rows * local_row_width
    remote_bytes = remote_rows * remote_row_width
    return "ship_local_up" if local_bytes <= remote_bytes else "ship_remote_down"


def run_join(con: duckdb.DuckDBPyConnection) -> tuple[int, float]:
    """Execute the actual join in DuckDB and return (row_count, total_amount).
    Mirrors the lecture's point that the ship-direction decision never changes
    the query's answer, only where/how the data physically travels."""
    row = con.execute(
        "SELECT COUNT(*), SUM(s.amount) "
        "FROM sales s JOIN customers c ON s.customer_id = c.customer_id"
    ).fetchone()
    return row[0], row[1]


def self_check() -> None:
    # Scenario 1: small local "sales", large remote "customers" -> ship local up
    assert decide_execution_side(100, 50, 1_000_000, 200) == "ship_local_up"
    # Scenario 2 (inverted): large local, small remote -> ship remote down
    assert decide_execution_side(1_000_000, 200, 100, 50) == "ship_remote_down"
    # Scenario 3: exact tie -> defaults to shipping local
    assert decide_execution_side(100, 50, 100, 50) == "ship_local_up"

    # Build the lecture's worked example in real DuckDB: small local sales table,
    # larger "remote" customers table (both just live in-process here -- the
    # lecture's local/remote distinction is a planning-time label, not a second
    # physical database, so this is a faithful small-scale reproduction).
    con = duckdb.connect()
    con.execute("CREATE TABLE sales (customer_id INTEGER, amount DOUBLE)")
    con.execute(
        "INSERT INTO sales VALUES (1, 10.0), (2, 20.0), (3, 30.0), (1, 5.0)"
    )
    con.execute("CREATE TABLE customers (customer_id INTEGER, name VARCHAR)")
    con.execute(
        "INSERT INTO customers VALUES (1, 'Alice'), (2, 'Bob'), (3, 'Carol')"
    )

    decision = decide_execution_side(4, 16, 3, 40)  # sales smaller -> ship local up
    assert decision == "ship_local_up"

    row_count, total = run_join(con)
    # The join result must be identical no matter which side a real MotherDuck
    # would have shipped -- the cost model only picks a transfer path, never
    # alters query semantics.
    assert row_count == 4
    assert total == 65.0

    con.close()
    print(f"OK: decision={decision}, joined_rows={row_count}, total_amount={total}")


if __name__ == "__main__":
    self_check()
