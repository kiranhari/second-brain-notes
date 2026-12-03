---
title: "Chapter 8 - Write Skew Simulation (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 8
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 8 - Write Skew Simulation

A small, runnable demonstration of the exact write-skew bug Figure 8-8 describes (two on-call doctors both go off call, leaving zero), and the row-locking fix the chapter recommends. Built for you specifically; the book itself shows the bug as a sequence diagram, this reproduces it with real concurrent threads.

```python
import threading
import time

class Database:
    def __init__(self):
        self.lock = threading.Lock()
        self.doctors = {"Aaliyah": True, "Bryce": True}

    def count_on_call(self):
        with self.lock:
            return sum(1 for v in self.doctors.values() if v)

    def go_off_call_unsafe(self, name):
        # Simulates snapshot isolation: read happens, then a delay (another
        # transaction interleaves), then the write happens using the stale read.
        on_call_count = self.count_on_call()
        time.sleep(0.05)
        if on_call_count >= 2:
            with self.lock:
                self.doctors[name] = False
            return True
        return False

    def go_off_call_safe(self, name):
        # Simulates SELECT FOR UPDATE: check and write happen atomically,
        # under one lock, so no other transaction's read-modify-write can interleave.
        with self.lock:
            on_call_count = sum(1 for v in self.doctors.values() if v)
            if on_call_count >= 2:
                self.doctors[name] = False
                return True
            return False


def run_scenario(method_name):
    db = Database()
    method = getattr(db, method_name)
    results = {}

    def worker(name):
        results[name] = method(name)

    t1 = threading.Thread(target=worker, args=("Aaliyah",))
    t2 = threading.Thread(target=worker, args=("Bryce",))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    remaining_on_call = sum(1 for v in db.doctors.values() if v)
    return results, remaining_on_call


print("Unsafe (snapshot-isolation-style read-then-write):")
results, remaining = run_scenario("go_off_call_unsafe")
print(f"  Aaliyah went off call: {results['Aaliyah']}, Bryce went off call: {results['Bryce']}")
print(f"  Doctors remaining on call: {remaining}")

print("\nSafe (locked check-and-write, like SELECT FOR UPDATE):")
results, remaining = run_scenario("go_off_call_safe")
print(f"  Aaliyah went off call: {results['Aaliyah']}, Bryce went off call: {results['Bryce']}")
print(f"  Doctors remaining on call: {remaining}")

assert remaining >= 1, "Safe version must always leave at least one doctor on call"
print("\nAssertion passed: the safe version never drops below 1 doctor on call.")
```

Verified output (ran this exact script):

```
Unsafe (snapshot-isolation-style read-then-write):
  Aaliyah went off call: True, Bryce went off call: True
  Doctors remaining on call: 0

Safe (locked check-and-write, like SELECT FOR UPDATE):
  Aaliyah went off call: True, Bryce went off call: False
  Doctors remaining on call: 1

Assertion passed: the safe version never drops below 1 doctor on call.
```

This confirms the chapter's own point directly. The unsafe version lets both threads read "2 doctors on call" before either writes, so both proceed and the invariant (at least one doctor on call) breaks, exactly Figure 8-8's bug. The safe version holds one lock across the entire check-and-write, the same thing `SELECT ... FOR UPDATE` achieves inside a real database transaction, so the second thread's check always sees the first thread's already-applied change.

Try it yourself: remove the `time.sleep(0.05)` from the unsafe version and rerun a few times. The bug becomes less reliable to reproduce (a real race condition, not a guaranteed one), which is exactly why the chapter warns that concurrency bugs are hard to catch by testing: they depend on unlucky timing, and this script's sleep call is only there to make the race reliable for demonstration.
