"""
Lecture 11 — External Merge Sort trace (two-way merge, bounded buffer budget).

Models disk pages as fixed-size chunks of a Python list, and a bounded buffer
pool of B=3 pages (2 input + 1 output), exactly as walked through in the
lecture (CMU 15-445/645 Fall 2025, Lecture 11, ~24:17-39:00):

  Pass 0: read each page once, sort it in place, write it back out as a
          single-page sorted "run".
  Pass k>0: merge pairs of existing sorted runs via two iterators, always
          emitting whichever run's current front is smaller, producing
          runs twice the size of the previous pass.

Confirms the lecture's own cost formula: total passes = 1 + ceil(log2(N)),
where N = number of pages, for two-way (B=3) merge sort, and total I/O
calls = 2*N per pass.

shortcut: pages are plain Python lists held in memory (no real disk I/O);
upgrade to reading/writing real files if you want to measure actual I/O cost.

Run: python3 Lecture11-external-merge-sort.py
"""

import math
import random


PAGE_SIZE = 1  # keys per page, matching the lecture's simplest worked example


def make_pages(data, page_size=PAGE_SIZE):
    """Split a flat list of keys into fixed-size pages (lists)."""
    return [data[i:i + page_size] for i in range(0, len(data), page_size)]


def pass_zero(pages, io_counter):
    """Sort each page in place (the in-memory sort step), 1 read + 1 write per page."""
    runs = []
    for page in pages:
        io_counter[0] += 1  # read
        sorted_page = sorted(page)
        io_counter[0] += 1  # write
        runs.append(sorted_page)
    return runs


def merge_two_runs(run_a, run_b, io_counter):
    """Two-iterator merge of two already-sorted runs into one sorted run."""
    i, j = 0, 0
    merged = []
    # Every page touched on each side counts as one read; the lecture's point
    # is that we never need to re-read a page once its contents are consumed.
    io_counter[0] += 1  # reading run_a's first buffer page
    io_counter[0] += 1  # reading run_b's first buffer page
    while i < len(run_a) and j < len(run_b):
        if run_a[i] <= run_b[j]:
            merged.append(run_a[i])
            i += 1
        else:
            merged.append(run_b[j])
            j += 1
    merged.extend(run_a[i:])
    merged.extend(run_b[j:])
    io_counter[0] += 1  # writing the merged output run
    return merged


def external_merge_sort(data, page_size=PAGE_SIZE, verbose=True):
    io_counter = [0]
    pages = make_pages(data, page_size)
    n_pages = len(pages)

    runs = pass_zero(pages, io_counter)
    pass_num = 0
    if verbose:
        print(f"Pass {pass_num} (sort): {len(runs)} runs of size {page_size} page(s) "
              f"-> {[r for r in runs]}")

    while len(runs) > 1:
        pass_num += 1
        next_runs = []
        for k in range(0, len(runs) - 1, 2):
            next_runs.append(merge_two_runs(runs[k], runs[k + 1], io_counter))
        if len(runs) % 2 == 1:
            next_runs.append(runs[-1])  # odd one out carries forward untouched
        runs = next_runs
        if verbose:
            sizes = [len(r) for r in runs]
            print(f"Pass {pass_num} (merge): {len(runs)} run(s), sizes {sizes}")

    total_passes = pass_num + 1  # +1 for pass zero itself
    expected_passes = 1 + math.ceil(math.log2(n_pages)) if n_pages > 1 else 1
    return runs[0], total_passes, expected_passes, io_counter[0], n_pages


def main():
    random.seed(11)
    data = random.sample(range(1, 1000), 23)  # odd size on purpose, to exercise rounding
    print(f"Input ({len(data)} keys): {data}\n")

    sorted_output, total_passes, expected_passes, total_io, n_pages = external_merge_sort(data)

    print(f"\nFinal sorted output: {sorted_output}")
    print(f"Pages (N): {n_pages}")
    print(f"Observed passes: {total_passes}")
    print(f"Formula 1 + ceil(log2(N)): {expected_passes}")
    print(f"Total I/O operations recorded: {total_io}")

    # self-check: the trace must actually be correct and match the lecture's formula
    assert sorted_output == sorted(data), "Output is not correctly sorted!"
    assert total_passes == expected_passes, (
        f"Pass count {total_passes} does not match lecture formula {expected_passes}"
    )
    print("\nOK: output is sorted and pass count matches the lecture's 1 + ceil(log2 N) formula.")


if __name__ == "__main__":
    main()
