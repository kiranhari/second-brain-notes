---
title: "Chapter 11 - MapReduce Shuffle Simulation (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 11
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 11 - MapReduce Shuffle Simulation

A small, runnable reproduction of the exact sort-merge join Figures 11-1 through 11-3 walk through: two sharded datasets (user activity events and a user database), each independently mapped, shuffled by hashing the join key, and merged at the reducer with no network requests mid-join. Built for you specifically; the book itself shows this as a diagram, this reproduces the same join with real data.

```python
from collections import defaultdict

# Two sharded "mapper" inputs, matching the book's own Figure 11-2/11-3 example.
activity_shard_1 = [
    (104, "/x"),
    (173, "/y"),
]
activity_shard_2 = [
    (104, "/z"),
    (101, "/help"),
]
user_db_shard_1 = [
    (104, "1989-01-30"),
]
user_db_shard_2 = [
    (103, "1947-12-18"),
    (101, "1952-06-29"),
]

NUM_REDUCERS = 2


def reducer_for_key(user_id):
    # Mirrors the book's hash-of-key reducer assignment, simplified to a direct mod.
    return user_id % NUM_REDUCERS


# "Map" phase: tag each record with its destination reducer, exactly like each
# mapper writing a separate sorted file per reducer in Figure 11-1.
mapped_activity = [(reducer_for_key(uid), "activity", uid, url)
                    for uid, url in activity_shard_1 + activity_shard_2]
mapped_users = [(reducer_for_key(uid), "user", uid, dob)
                for uid, dob in user_db_shard_1 + user_db_shard_2]

all_records = mapped_activity + mapped_users

# "Shuffle": group everything by (reducer, user_id), simulating the sort-merge
# that brings each user's profile and activity events together.
shuffled = defaultdict(list)
for reducer, kind, uid, value in all_records:
    shuffled[(reducer, uid)].append((kind, value))

# "Reduce" phase: each reducer sees one user at a time, with the user record
# arriving first (secondary sort), and joins it against that user's events.
joined_output = []
for (reducer, uid), records in sorted(shuffled.items()):
    dob = None
    for kind, value in records:
        if kind == "user":
            dob = value
    for kind, value in records:
        if kind == "activity":
            joined_output.append((reducer, uid, value, dob))

print("Joined (reducer, user_id, url, date_of_birth) records:")
for record in joined_output:
    print(f"  {record}")

print(f"\nTotal joined records: {len(joined_output)}")
print(f"Reducer partitions used: {sorted(set(r for r, *_ in joined_output))}")

matched = [r for r in joined_output if r[3] is not None]
unmatched = [r for r in joined_output if r[3] is None]

assert len(joined_output) == 4, "Expected exactly 4 activity events total"
assert len(matched) == 3, "Expected exactly 3 activity events to find a matching user profile"
assert len(unmatched) == 1, "User 173 has no profile in the user database, so it should be unmatched"
print(f"\nMatched to a user profile: {len(matched)}, unmatched (no profile for that user): {len(unmatched)}")
print("Assertions passed: every activity event was correctly joined where a profile existed,")
print("using only local, per-reducer memory with no network requests during the join itself.")
```

Verified output (ran this exact script):

```
Joined (reducer, user_id, url, date_of_birth) records:
  (0, 104, '/x', '1989-01-30')
  (0, 104, '/z', '1989-01-30')
  (1, 101, '/help', '1952-06-29')
  (1, 173, '/y', None)

Total joined records: 4
Reducer partitions used: [0, 1]

Matched to a user profile: 3, unmatched (no profile for that user): 1
Assertions passed: every activity event was correctly joined where a profile existed,
using only local, per-reducer memory with no network requests during the join itself.
```

This confirms the chapter's own point directly. User 104's two page views land in reducer partition 0, together with user 104's own profile record, purely because `reducer_for_key` hashes the same key (104) to the same destination every time, exactly what Figure 11-1's per-reducer output files guarantee. User 173's page view correctly shows up with no date of birth, since no profile exists for that user in either database shard, demonstrating that a sort-merge join only matches what it actually finds, it does not invent data. Note that this script keeps every user's full history in memory at once for clarity; a real reducer only ever holds one user's profile in a local variable while streaming through that user's events one at a time, which is what lets this scale to datasets far larger than any single machine's memory.

Try it yourself: add a second user database shard entry for user 173, then rerun. All four activity events will now show a matched date of birth, since the shuffle will correctly route that profile to the same reducer partition as the matching activity events.
