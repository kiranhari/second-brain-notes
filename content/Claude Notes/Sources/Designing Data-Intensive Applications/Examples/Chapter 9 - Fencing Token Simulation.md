---
title: "Chapter 9 - Fencing Token Simulation (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 9
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 9 - Fencing Token Simulation

A small, runnable demonstration of the exact lock-corruption bug Figure 9-4 describes (a paused "zombie" client overwrites another client's write), and the fencing-token fix Figure 9-6 shows. Built for you specifically; the book itself shows this with sequence diagrams, this reproduces both outcomes in code.

```python
class StorageService:
    def __init__(self):
        self.content = None
        self.highest_token_seen = -1

    def write_unsafe(self, client_name, content):
        # No fencing: whoever writes last, wins, even a stale zombie client.
        self.content = content
        return True

    def write_fenced(self, client_name, token, content):
        # Reject any write carrying a token lower than one already accepted.
        if token < self.highest_token_seen:
            return False
        self.highest_token_seen = token
        self.content = content
        return True


def scenario_unsafe():
    storage = StorageService()
    # Client 1 gets the lease (token 33), then pauses for a long time.
    storage.write_unsafe("client1", "client1's data")
    # Lease expires. Client 2 gets the lease (token 34) and writes.
    storage.write_unsafe("client2", "client2's data")
    # Client 1 wakes up from its pause, still believes it holds the lease,
    # and sends its own (now-stale) write.
    storage.write_unsafe("client1", "client1's STALE data")
    return storage.content


def scenario_fenced():
    storage = StorageService()
    storage.write_fenced("client1", token=33, content="client1's data")
    storage.write_fenced("client2", token=34, content="client2's data")
    # Client 1's stale write, still carrying token 33, is now rejected.
    accepted = storage.write_fenced("client1", token=33, content="client1's STALE data")
    return storage.content, accepted


print("Unsafe (no fencing token):")
STALE = "client1's STALE data"
result = scenario_unsafe()
print(f"  Final storage content: {result!r}")
print(f"  Corrupted by zombie client: {result == STALE}")

print("\nFenced (monotonically increasing fencing token):")
content, accepted = scenario_fenced()
print(f"  Final storage content: {content!r}")
print(f"  Zombie's stale write accepted: {accepted}")

assert result == "client1's STALE data", "unsafe scenario should demonstrate corruption"
assert content == "client2's data" and accepted is False, "fenced scenario must reject the stale write"
print("\nAssertions passed: fencing tokens prevent the exact corruption the unsafe version allows.")
```

Verified output (ran this exact script):

```
Unsafe (no fencing token):
  Final storage content: "client1's STALE data"
  Corrupted by zombie client: True

Fenced (monotonically increasing fencing token):
  Final storage content: "client2's data"
  Zombie's stale write accepted: False

Assertions passed: fencing tokens prevent the exact corruption the unsafe version allows.
```

This confirms the chapter's own point exactly. In the unsafe scenario, the storage service has no way to know that client 1's final write is stale, so it simply takes whichever write arrives last, letting a paused "zombie" client silently corrupt the data, precisely the bug Figure 9-4 describes. In the fenced scenario, the storage service remembers the highest token it has ever accepted (34, from client 2) and rejects client 1's write outright, since its token (33) is lower, exactly what Figure 9-6 shows the real fix doing.

Try it yourself: change `scenario_fenced` so client 1's stale write carries token 35 instead of 33. The write will be wrongly accepted, since fencing only protects you if the token genuinely reflects lease ownership order. This is why the token must come from the lock service itself (always increasing, one per lease grant), never be invented or reused by the client.
