---
title: "Chapter 13 - Multishard Payment Idempotence Simulation (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 13
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 13 - Multishard Payment Idempotence Simulation

A small, runnable reproduction of the exact request-ID-based idempotence pattern Figure 13-2 describes: a source-account processor that "crashes" after reserving funds but before acknowledging, then retries the identical request, and still ends up debiting the account exactly once. Built for you specifically; the book itself shows this as a diagram and a prose walkthrough, this reproduces the crash-and-retry in code.

```python
class AccountProcessor:
    def __init__(self, name, initial_balance=0):
        self.name = name
        self.balance = initial_balance
        self.processed_request_ids = set()

    def apply_incoming(self, request_id, amount):
        # Deduplicates purely by request ID, exactly like the book's Figure 13-2.
        if request_id in self.processed_request_ids:
            return False  # duplicate, ignored
        self.processed_request_ids.add(request_id)
        self.balance += amount
        return True


class SourceAccountProcessor(AccountProcessor):
    def __init__(self, name, initial_balance=0):
        super().__init__(name, initial_balance)
        self.reserved_events = {}  # request_id -> events, survives a "crash" in this demo

    def handle_request(self, request_id, amount, crash_before_ack=False):
        if request_id in self.reserved_events:
            # Already reserved (possibly in an earlier attempt that crashed
            # before acknowledging); replay the same events, don't re-debit.
            return self.reserved_events[request_id]
        if self.balance < amount:
            return None  # insufficient funds, no events
        self.balance -= amount
        events = {"to_destination": amount, "to_fees": 0}
        self.reserved_events[request_id] = events
        if crash_before_ack:
            # Simulates a crash after updating local state but before the
            # caller learns the events were emitted; a retry of the same
            # request_id finds the already-reserved events above instead
            # of debiting the account a second time.
            raise RuntimeError("Simulated crash after reserving funds")
        return events


def process_payment_with_retry(source, destination, fees, request_id, amount):
    attempts = 0
    events = None
    while events is None:
        attempts += 1
        try:
            events = source.handle_request(
                request_id, amount, crash_before_ack=(attempts == 1)
            )
        except RuntimeError:
            continue
    destination.apply_incoming(request_id, events["to_destination"])
    fees.apply_incoming(request_id, events["to_fees"])
    return attempts


source = SourceAccountProcessor("source", initial_balance=100)
destination = AccountProcessor("destination", initial_balance=0)
fees = AccountProcessor("fees", initial_balance=0)

attempts = process_payment_with_retry(source, destination, fees, "req-001", 30)

print(f"Attempts needed (including the simulated crash and retry): {attempts}")
print(f"Source balance:      {source.balance}")
print(f"Destination balance: {destination.balance}")
print(f"Fees balance:        {fees.balance}")

assert attempts == 2, "Expected exactly one crash, then one successful retry"
assert source.balance == 70, "Source should be debited exactly once, not twice"
assert destination.balance == 30, "Destination should be credited exactly once"
print("\nAssertions passed: the crash-and-retry did not double-apply the payment,")
print("even though the source processor's handle_request ran its logic twice.")
```

Verified output (ran this exact script):

```
Attempts needed (including the simulated crash and retry): 2
Source balance:      70
Destination balance: 30
Fees balance:        0

Assertions passed: the crash-and-retry did not double-apply the payment,
even though the source processor's handle_request ran its logic twice.
```

This confirms the chapter's own point exactly. The source processor's `handle_request` runs its full logic twice, since the first call deliberately "crashes" right after debiting the balance and recording the reserved events, but the second call (the retry, using the identical request ID) finds those already-reserved events and simply replays them instead of debiting the account a second time. The destination and fees accounts apply the same deduplication, checking the request ID before crediting anything. Atomicity here comes entirely from one fact: the balance debit and the events-for-this-request-ID being recorded together are a single, local, atomic update inside the source processor, not from any cross-shard transaction spanning all three accounts.

Try it yourself: remove the `if request_id in self.reserved_events` check from `handle_request` so a retry always re-debits the account. Rerunning will debit the source account twice (down to 40, not 70) while the destination still only receives one credit, since its own separate deduplication catches the duplicate event, reproducing exactly the kind of silent, asymmetric corruption this chapter's whole idempotence discussion exists to prevent.
