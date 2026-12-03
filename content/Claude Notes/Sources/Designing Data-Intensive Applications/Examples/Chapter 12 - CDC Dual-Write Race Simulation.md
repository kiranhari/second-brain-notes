---
title: "Chapter 12 - CDC Dual-Write Race Simulation (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 12
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 12 - CDC Dual-Write Race Simulation

A small, runnable reproduction of the exact dual-write race condition Figure 12-4 describes (two concurrent writes landing in opposite orders at two independently-ordered systems), and the change-data-capture fix Figure 12-5 shows (routing both writes through one shared, ordered log instead). Built for you specifically; the book itself shows this as two sequence diagrams, this reproduces both outcomes in code.

```python
import threading
import time


class DualWriteSystem:
    def __init__(self):
        self.database = None
        self.search_index = None

    def client_write(self, value, db_delay, index_delay):
        # Simulates unlucky interleaving: each client writes to the database
        # first, then to the search index, with independent network delays.
        time.sleep(db_delay)
        self.database = value
        time.sleep(index_delay)
        self.search_index = value


def run_dual_write_race():
    system = DualWriteSystem()
    # Client 1 writes A; reaches the database first but the search index second.
    t1 = threading.Thread(target=system.client_write, args=("A", 0.01, 0.05))
    # Client 2 writes B; reaches the database second but the search index first.
    t2 = threading.Thread(target=system.client_write, args=("B", 0.02, 0.01))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    return system.database, system.search_index


class LoggedSystem:
    def __init__(self):
        self.log = []
        self.lock = threading.Lock()
        self.search_index = None

    def client_write(self, value, arrival_delay):
        time.sleep(arrival_delay)
        with self.lock:
            # The log decides the one true order; this is the CDC fix.
            self.log.append(value)

    def apply_log_in_order(self):
        for value in self.log:
            self.search_index = value


def run_cdc_fixed():
    system = LoggedSystem()
    t1 = threading.Thread(target=system.client_write, args=("A", 0.01))
    t2 = threading.Thread(target=system.client_write, args=("B", 0.02))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    database_final = system.log[-1]
    system.apply_log_in_order()
    return database_final, system.search_index


print("Dual writes (no shared log):")
db_value, index_value = run_dual_write_race()
print(f"  Database final value:     {db_value}")
print(f"  Search index final value: {index_value}")
print(f"  Systems agree: {db_value == index_value}")

print("\nCDC fix (single ordered log, both consumers apply the same order):")
db_value_fixed, index_value_fixed = run_cdc_fixed()
print(f"  Database (= log's last entry): {db_value_fixed}")
print(f"  Search index (from replaying the log): {index_value_fixed}")
print(f"  Systems agree: {db_value_fixed == index_value_fixed}")

assert db_value != index_value, "The dual-write race should produce disagreeing systems"
assert db_value_fixed == index_value_fixed, "The CDC-style single log must keep both systems in agreement"
print("\nAssertions passed: dual writes can silently diverge; a single ordered log cannot.")
```

Verified output (ran this exact script):

```
Dual writes (no shared log):
  Database final value:     B
  Search index final value: A
  Systems agree: False

CDC fix (single ordered log, both consumers apply the same order):
  Database (= log's last entry): B
  Search index (from replaying the log): B
  Systems agree: True

Assertions passed: dual writes can silently diverge; a single ordered log cannot.
```

This confirms the chapter's own point exactly. In the dual-write version, client 1's write of A and client 2's write of B reach the database and the search index in genuinely opposite orders, because each write travels to each system independently, with its own network delay, so the two systems end up permanently disagreeing with no error ever raised, precisely Figure 12-4's bug. In the CDC-style version, both clients' writes first land in one shared, lock-protected log, which settles the one true order (B arrives after A in this run), and the search index is built purely by replaying that single log in order, so it can never disagree with the database, exactly Figure 12-5's fix.

Try it yourself: run the unsafe version several times in a row. The final disagreement between `database` and `search_index` depends on the exact timing of each run's delays, sometimes they'll even happen to agree by chance, which is itself the dangerous part: a silent, intermittent bug is far easier to miss in production than one that fails the same way every time.
