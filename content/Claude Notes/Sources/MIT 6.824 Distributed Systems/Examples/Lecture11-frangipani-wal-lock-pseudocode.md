# Lecture 11 — Frangipani write-ahead log + lock protocol (worked pseudocode)

Demo artifact for [[Lecture 11 - Cache Consistency Frangipani]]. Two pieces: (1) the normal-case acquire/read/modify/write-before-release protocol, and (2) the version-number-gated crash-recovery replay loop, worked through on the exact stale-delete-vs-new-create scenario from the note's section 7.

## Part 1 — Normal-case operation (workstation side)

```python
# Pseudocode — one workstation's Frangipani module

def do_operation(op, blocks_needed):
    """
    op: e.g. "create", "rename", "delete"
    blocks_needed: list of Petal block ids this operation will read/modify
    """
    # ATOMICITY: acquire every lock the whole operation needs, up front,
    # before touching any data. None are released until the end.
    held_locks = []
    for block_id in blocks_needed:
        lock = acquire_lock(block_id)   # Request -> (wait for Grant)
        held_locks.append(lock)

    # COHERENCE precondition: only after holding the lock do we read
    modifications = []
    for block_id in blocks_needed:
        current_data, current_version = petal_read(block_id)
        new_data = apply_op(op, current_data)
        modifications.append((block_id, current_version + 1, new_data))

    # CRASH RECOVERY precondition: log the *complete* set of
    # modifications BEFORE any of them is written to Petal.
    log_entry = LogEntry(
        seq=next_seq_number(),
        mods=modifications,   # [(block_id, new_version, new_data), ...]
    )
    append_to_log(log_entry)          # may stay in memory for now
    flush_log_to_petal_if_forced()    # forced on revoke or 30s timer

    # Now, and only now, write the actual data blocks to Petal.
    for block_id, new_version, new_data in modifications:
        petal_write(block_id, version=new_version, data=new_data)

    # ATOMICITY: only after ALL writes are durable do we give any lock back.
    for lock in held_locks:
        release_lock(lock)   # Release message to lock server


def on_revoke(block_id):
    """Called when the lock server asks us to give up a lock we're idly holding."""
    flush_log_to_petal_if_forced()           # 1. log first, always
    if is_dirty(block_id):
        write_back_modified_block(block_id)  # 2. then just this block's data
    send_release(block_id)                    # 3. only then release
```

## Part 2 — Crash recovery replay (recovery workstation side)

```python
# Pseudocode — a DIFFERENT, live workstation recovering a crashed one's log.
# Runs with NO locks held at all (see note section 7 for why this is safe).

def recover(crashed_workstation_log_location):
    log_entries = scan_log_until_sequence_numbers_stop_increasing(
        crashed_workstation_log_location
    )  # only COMPLETE entries (checksum-verified) are trusted

    for entry in log_entries:
        for (block_id, log_version, new_data) in entry.mods:
            petal_version = petal_read_version_only(block_id)

            if log_version > petal_version:
                # Nobody has written anything newer since the crash --
                # this update is still needed. Apply it.
                petal_write(block_id, version=log_version, data=new_data)
            else:
                # petal_version >= log_version: some other workstation
                # already wrote this block at or after this version.
                # The log entry is STALE. Skip it -- do NOT overwrite.
                pass

    notify_lock_server_recovery_complete()
    # Lock server now releases all of the crashed workstation's locks.
```

## Worked trace of the section-7 stale-delete scenario

```
t0: Workstation 1 acquires lock(D), reads D at version=3
t1: Workstation 1 deletes file F from directory D
      -> log entry: [block=D, new_version=4, data=D-without-F]
t2: Workstation 1 writes D to Petal (Petal: D is now version=4)
t3: Workstation 1 releases lock(D)
t4: Workstation 2 acquires lock(D), reads D at version=4
t5: Workstation 2 creates a NEW file, also named F, in D
      -> log entry: [block=D, new_version=5, data=D-with-new-F]
t6: Workstation 2 writes D to Petal (Petal: D is now version=5)
t7: Workstation 2 releases lock(D)
t8: Workstation 1 crashes (unrelated -- e.g. its log for D from t1
    was never cleaned out of its circular log area)
t9: Workstation 3 is asked to recover Workstation 1's log,
    and finds the OLD log entry from t1: [block=D, log_version=4, ...]

recover():
    petal_version_of_D = 5        # Workstation 2's write already landed
    log_version_of_entry = 4      # Workstation 1's stale delete

    log_version_of_entry (4) > petal_version_of_D (5)?  -> FALSE
    => SKIP. Workstation 1's stale delete is correctly NOT replayed.
    => Workstation 2's new file F survives, exactly as it should.
```

If the version-number check were omitted (naive blind replay), step `t9`
would overwrite D with `D-without-F` from `t1`'s log entry, silently
deleting Workstation 2's brand-new file — the exact bug this lecture's
version-number mechanism exists to prevent.
