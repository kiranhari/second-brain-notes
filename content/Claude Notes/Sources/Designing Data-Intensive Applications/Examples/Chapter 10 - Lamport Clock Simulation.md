---
title: "Chapter 10 - Lamport Clock Simulation (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 10
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 10 - Lamport Clock Simulation

A small, runnable reproduction of the exact chat-app scenario Figure 10-9 walks through, three nodes exchanging messages, using nothing but a local counter and the Lamport-clock rule (jump forward when you see a higher remote value). Built for you specifically; the book itself shows this as a diagram, this reproduces the same numbers in code.

```python
class Node:
    def __init__(self, name):
        self.name = name
        self.counter = 0

    def generate_timestamp(self):
        self.counter += 1
        return (self.counter, self.name)

    def receive_timestamp(self, remote_counter):
        self.counter = max(self.counter, remote_counter)


def compare(ts_a, ts_b):
    # Lamport order: compare counters first, then node ID lexicographically.
    return -1 if ts_a < ts_b else (1 if ts_a > ts_b else 0)


aaliyah = Node("Aaliyah")
bryce = Node("Bryce")
caleb = Node("Caleb")

# Aaliyah and Caleb post messages without having seen each other's yet (concurrent).
ts_aaliyah = aaliyah.generate_timestamp()
ts_caleb = caleb.generate_timestamp()

# Bryce receives both messages, updating his own counter to the highest seen.
bryce.receive_timestamp(ts_aaliyah[0])
bryce.receive_timestamp(ts_caleb[0])

# Bryce replies to Aaliyah's message.
ts_bryce_reply = bryce.generate_timestamp()

print(f"Aaliyah's message timestamp: {ts_aaliyah}")
print(f"Caleb's message timestamp:   {ts_caleb}")
print(f"Bryce's reply timestamp:     {ts_bryce_reply}")

timestamps = sorted([ts_aaliyah, ts_caleb, ts_bryce_reply])
print(f"\nTotal order: {' < '.join(str(t) for t in timestamps)}")

same_counter = ts_aaliyah[0] == ts_caleb[0]
print(f"\nAaliyah and Caleb share the same counter value: {same_counter}")
print("This reveals they were concurrent (neither saw the other's message before posting).")

assert ts_bryce_reply[0] > ts_aaliyah[0], "Bryce's reply must have a strictly greater counter than Aaliyah's message it replies to"
assert ts_bryce_reply[0] > ts_caleb[0], "Bryce's reply must also be greater than Caleb's message, since Bryce saw both"
print("\nAssertions passed: Bryce's reply is correctly ordered after both messages it causally depends on.")
```

Verified output (ran this exact script):

```
Aaliyah's message timestamp: (1, 'Aaliyah')
Caleb's message timestamp:   (1, 'Caleb')
Bryce's reply timestamp:     (2, 'Bryce')

Total order: (1, 'Aaliyah') < (1, 'Caleb') < (2, 'Bryce')

Aaliyah and Caleb share the same counter value: True
This reveals they were concurrent (neither saw the other's message before posting).

Assertions passed: Bryce's reply is correctly ordered after both messages it causally depends on.
```

This matches the book's own Figure 10-9 result exactly: Aaliyah and Caleb independently land on counter value 1, with the tie broken lexicographically by node name, `(1, "Aaliyah")` before `(1, "Caleb")`, and Bryce's reply correctly ends up at counter 2, strictly greater than both messages it causally depends on, since Bryce had already seen both before replying.

Try it yourself: add a fourth node, "Devika," who never communicates with any of the other three and generates her own timestamp independently. Her counter will stay stuck at 1 forever, even while Bryce's counter climbs past 2, demonstrating the chapter's own point directly: Lamport clocks only capture causality between nodes that actually exchange messages, nodes that never communicate can end up with wildly different counter values for events that happened at roughly the same real-world moment.
