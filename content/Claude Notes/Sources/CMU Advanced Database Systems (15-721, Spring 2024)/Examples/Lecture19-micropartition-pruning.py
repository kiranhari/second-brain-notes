"""
Lecture 19 - Snowflake Data Warehouse Internals
Worked example: micro-partition pruning via min/max zone maps.

The lecture (Chapter 9, ~55:48-58:37) states that Snowflake's optimizer tries to
decide "which micro-partitions or files it can throw away as soon as possible
before it even starts running" using only basic zone-map (min/max) statistics
per column per micro-partition -- no histograms, no sketches. This script
simulates that: it builds a synthetic table broken into micro-partitions
(Snowflake's target is ~16MB compressed per partition; here we use row counts
as a stand-in unit), records per-partition min/max for one column, then
compares "scan everything" against "prune using zone maps" for a selective
range predicate -- the exact mechanism the lecture says lets Snowflake skip
whole micro-partitions without touching their data.

shortcut: uses in-memory lists, not real columnar files or compression --
upgrade to real Parquet row-group stats (via pyarrow) if you want this to
double as a real-world pruning estimator for your own data.
"""
import random

random.seed(721)

NUM_PARTITIONS = 200
ROWS_PER_PARTITION = 500  # stand-in for "a micro-partition's worth of rows"
VALUE_RANGE = 1_000_000


def build_micropartitions():
    """Each micro-partition holds ROWS_PER_PARTITION rows of a clustered
    'order_date_key'-like integer column, plus the zone map (min, max) that
    Snowflake's catalog stores for it per the lecture's §9 description."""
    partitions = []
    # Simulate clustering: each partition's values cluster around a band,
    # mirroring the lecture's claim that Snowflake periodically reclusters
    # micro-partitions in the background to keep ranges tight (§8, 47:11-47:28).
    band_width = VALUE_RANGE // NUM_PARTITIONS
    for i in range(NUM_PARTITIONS):
        band_start = i * band_width
        rows = [random.randint(band_start, band_start + band_width - 1)
                for _ in range(ROWS_PER_PARTITION)]
        partitions.append({
            "id": i,
            "rows": rows,
            "zone_min": min(rows),
            "zone_max": max(rows),
        })
    return partitions


def scan_all(partitions, lo, hi):
    """No pruning: touch every partition's rows (the 'external table, no
    stats' case the lecture contrasts against, §9 55:39-55:48)."""
    matches = 0
    partitions_touched = 0
    for p in partitions:
        partitions_touched += 1
        matches += sum(1 for v in p["rows"] if lo <= v <= hi)
    return matches, partitions_touched


def scan_with_zone_map_pruning(partitions, lo, hi):
    """Zone-map pruning: skip any partition whose [zone_min, zone_max] range
    cannot overlap the predicate range -- exactly the min/max-only pruning
    the lecture says is the optimizer's first and biggest goal (§9)."""
    matches = 0
    partitions_touched = 0
    for p in partitions:
        if p["zone_max"] < lo or p["zone_min"] > hi:
            continue  # pruned: catalog's zone map proves no row can match
        partitions_touched += 1
        matches += sum(1 for v in p["rows"] if lo <= v <= hi)
    return matches, partitions_touched


def main():
    partitions = build_micropartitions()

    # A selective range predicate touching roughly 3 of the 200 clustered
    # partitions' worth of value-space -- the common case the lecture frames
    # as the payoff for clustering + zone maps.
    lo, hi = 300_000, 314_999

    baseline_matches, baseline_touched = scan_all(partitions, lo, hi)
    pruned_matches, pruned_touched = scan_with_zone_map_pruning(partitions, lo, hi)

    print(f"partitions = {NUM_PARTITIONS}, rows/partition = {ROWS_PER_PARTITION}")
    print(f"predicate: {lo} <= value <= {hi}")
    print(f"scan-all:        touched {baseline_touched}/{NUM_PARTITIONS} partitions, "
          f"found {baseline_matches} matching rows")
    print(f"zone-map pruned: touched {pruned_touched}/{NUM_PARTITIONS} partitions, "
          f"found {pruned_matches} matching rows")
    pruned_pct = 100 * (1 - pruned_touched / baseline_touched)
    print(f"partitions skipped: {pruned_pct:.1f}%")

    # Self-check: pruning must find the identical result set as the full
    # scan (correctness) while touching far fewer partitions (the point).
    assert pruned_matches == baseline_matches, "pruning changed the result set!"
    assert pruned_touched < baseline_touched * 0.1, "pruning didn't skip enough partitions"
    print("\nSelf-check passed: zone-map pruning found the same rows while "
          "touching under 10% of the partitions a full scan would.")


if __name__ == "__main__":
    main()
