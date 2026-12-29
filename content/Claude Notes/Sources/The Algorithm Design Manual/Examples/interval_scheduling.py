"""interval_scheduling.py

Reproduces, as runnable code, the three movie-scheduling heuristics from
Chapter 1.2 "Selecting the Right Jobs" of The Algorithm Design Manual
(Skiena, 2nd ed., pp. 9-11):

  - earliest_job_first : WRONG   (Figure 1.6(l) counter-example: a long job
                                   that starts first blocks everything else)
  - shortest_job_first : WRONG   (Figure 1.6(r) counter-example: greedily
                                   grabbing the shortest job can still block
                                   two other jobs that together beat it)
  - optimal_scheduling  : CORRECT (accept-earliest-finish-time greedy, the
                                   book's actual answer to the problem)

Run directly to see all three heuristics disagree on the book's own
counter-example instances.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Job:
    name: str
    start: float
    finish: float

    def overlaps(self, other: "Job") -> bool:
        return self.start < other.finish and other.start < self.finish


def earliest_job_first(jobs):
    """Greedily accept the job with the earliest start time that doesn't
    conflict with anything already accepted. The book shows this is wrong:
    a long early job (e.g. "War and Peace") can block everything else."""
    remaining = sorted(jobs, key=lambda j: j.start)
    accepted = []
    for j in remaining:
        if not any(j.overlaps(a) for a in accepted):
            accepted.append(j)
    return accepted


def shortest_job_first(jobs):
    """Greedily accept the shortest remaining job, discarding anything that
    conflicts with it. The book shows this can also lose: it can block two
    other jobs that together would have been a better total."""
    remaining = list(jobs)
    accepted = []
    while remaining:
        shortest = min(remaining, key=lambda j: j.finish - j.start)
        accepted.append(shortest)
        remaining = [j for j in remaining if j is not shortest and not j.overlaps(shortest)]
    return accepted


def optimal_scheduling(jobs):
    """The book's correct, efficient algorithm: always accept whichever
    remaining job finishes earliest, then discard anything it conflicts
    with. Proven optimal in the chapter's walkthrough."""
    remaining = sorted(jobs, key=lambda j: j.finish)
    accepted = []
    for j in remaining:
        if not any(j.overlaps(a) for a in accepted):
            accepted.append(j)
    return accepted


def names(jobs):
    return [j.name for j in jobs]


if __name__ == "__main__":
    # Figure 1.6(l): "War and Peace" starts first and is long enough to
    # block everything else if you greedily take the earliest start.
    fig_1_6_left = [
        Job("War and Peace", 0, 10),
        Job("Short A", 1, 3),
        Job("Short B", 3, 5),
        Job("Short C", 5, 7),
        Job("Short D", 7, 9),
    ]

    # Figure 1.6(r): the shortest job blocks two other jobs that together
    # would have been strictly better.
    fig_1_6_right = [
        Job("Shortest", 4, 6),
        Job("Left", 0, 5),
        Job("Right", 5, 10),
    ]

    for label, instance in [("Figure 1.6(l)", fig_1_6_left), ("Figure 1.6(r)", fig_1_6_right)]:
        print(f"--- {label} ---")
        print("earliest_job_first:", names(earliest_job_first(instance)))
        print("shortest_job_first:", names(shortest_job_first(instance)))
        print("optimal_scheduling:", names(optimal_scheduling(instance)))
        print()

    # Self-check (shortcut: fixed instances only, not a fuzz test) --
    # optimal_scheduling must never return overlapping jobs, and on
    # Figure 1.6(l) it must beat earliest_job_first's count.
    opt_left = optimal_scheduling(fig_1_6_left)
    assert all(
        not a.overlaps(b) for i, a in enumerate(opt_left) for b in opt_left[i + 1:]
    ), "optimal_scheduling returned overlapping jobs!"
    assert len(opt_left) > len(earliest_job_first(fig_1_6_left)), (
        "optimal_scheduling should strictly beat earliest_job_first on Figure 1.6(l)"
    )
    print("Self-check passed: optimal_scheduling is conflict-free and beats "
          "earliest_job_first on the book's own counter-example.")
