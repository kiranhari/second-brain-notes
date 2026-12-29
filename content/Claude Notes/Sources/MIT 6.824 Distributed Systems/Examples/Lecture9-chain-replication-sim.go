// Lecture9-chain-replication-sim.go
//
// Demo sketch for Lecture 9 — More Replication, CRAQ (MIT 6.824, Spring 2020).
// NOT production code — a small, clearly-labeled simulation illustrating:
//   1. A write propagating head -> middle -> tail through a 3-node chain
//      (plain chain replication, Part 2 of the note).
//   2. A read being served from the tail (plain chain replication).
//   3. A minimal CRAQ-style dirty/clean version tag per node, showing the
//      fast-path (clean -> answer locally) vs slow-path (dirty -> ask the
//      tail for the latest committed version number) read logic from Part 3.
//
// Run with: go run Lecture9-chain-replication-sim.go

package main

import "fmt"

// ---------------------------------------------------------------------
// Part A — plain chain replication: write propagation head -> tail,
// read served by the tail only.
// ---------------------------------------------------------------------

// node is one server in the chain. In plain chain replication every node
// just holds the latest value it has applied.
type node struct {
	name  string
	value string
}

// chain is an ordered list of nodes: chain[0] is the head, chain[len-1]
// is the tail.
type chain []*node

// write simulates a client write entering at the head and propagating,
// in order, to every node down to the tail. Each node applies the value
// (overwrites its copy) before forwarding to its successor — mirroring
// the note's claim that a write cannot reach node i+1 before node i has
// already applied it.
func (c chain) write(v string) {
	for i, n := range c {
		n.value = v
		fmt.Printf("  [write] %s (position %d) applied value %q\n", n.name, i, v)
	}
	fmt.Printf("  [write] committed — tail %q acknowledges client\n", c[len(c)-1].name)
}

// read in plain chain replication always goes to the tail.
func (c chain) read() string {
	tail := c[len(c)-1]
	fmt.Printf("  [read] served by tail %q -> %q\n", tail.name, tail.value)
	return tail.value
}

// ---------------------------------------------------------------------
// Part B — CRAQ: per-object dirty/clean version history, reads from any
// node, "ask the tail for the latest committed version number" slow path.
// ---------------------------------------------------------------------

type versionState int

const (
	dirty versionState = iota // applied locally, not yet confirmed committed by tail
	clean                     // confirmed committed by the tail; ack has propagated back
)

// versionedValue is one tagged version of an object, as CRAQ keeps per node.
type versionedValue struct {
	version int
	value   string
	state   versionState
}

// craqNode keeps a short history of recent versions for one object,
// instead of a single current value.
type craqNode struct {
	name    string
	history []versionedValue
}

func (n *craqNode) latest() versionedValue {
	return n.history[len(n.history)-1]
}

// applyWrite appends a new DIRTY version (the node has received the write
// via normal head-to-tail forwarding, but does not yet know if the tail
// has committed it).
func (n *craqNode) applyWrite(version int, value string) {
	n.history = append(n.history, versionedValue{version: version, value: value, state: dirty})
	fmt.Printf("  [craq-write] %s applied version %d (%q) as DIRTY\n", n.name, version, value)
}

// ackCommit marks a specific version CLEAN once the tail's commit
// acknowledgment has propagated backward to this node.
func (n *craqNode) ackCommit(version int) {
	for i := range n.history {
		if n.history[i].version == version {
			n.history[i].state = clean
			fmt.Printf("  [craq-ack] %s marks version %d CLEAN\n", n.name, version)
			return
		}
	}
}

// craqChain is an ordered list of craqNodes; the last one is the tail,
// which is always authoritative about what's committed.
type craqChain []*craqNode

// tailCommittedVersion simulates the cheap "ask the tail" slow-path
// question: the tail answers with just a version NUMBER, not the data.
func (c craqChain) tailCommittedVersion() int {
	tail := c[len(c)-1]
	return tail.latest().version // tail's own writes are committed the instant it applies them
}

// read implements CRAQ's dirty/clean read-serving logic at an arbitrary
// (non-tail) node, per the note's Part 3.3.
func (n *craqNode) read(c craqChain) string {
	v := n.latest()
	if v.state == clean {
		fmt.Printf("  [craq-read] %s: latest version %d is CLEAN -> fast path, answer locally (%q)\n",
			n.name, v.version, v.value)
		return v.value
	}

	fmt.Printf("  [craq-read] %s: latest version %d is DIRTY -> slow path, asking tail for latest committed version\n",
		n.name, v.version)
	committedVersion := c.tailCommittedVersion()
	for _, hv := range n.history {
		if hv.version == committedVersion {
			fmt.Printf("  [craq-read] %s: tail says committed version is %d -> serving %q from local history\n",
				n.name, committedVersion, hv.value)
			return hv.value
		}
	}
	fmt.Printf("  [craq-read] %s: does not yet have committed version %d locally (would need to fetch it)\n",
		n.name, committedVersion)
	return ""
}

// ---------------------------------------------------------------------

func main() {
	fmt.Println("=== Part A: plain chain replication (3 nodes) ===")
	c := chain{
		{name: "Head"},
		{name: "Middle"},
		{name: "Tail"},
	}
	c.write("v1")
	_ = c.read()

	fmt.Println()
	fmt.Println("=== Part B: CRAQ dirty/clean read logic ===")

	head := &craqNode{name: "Head"}
	mid := &craqNode{name: "Middle"}
	tail := &craqNode{name: "Tail"}
	craq := craqChain{head, mid, tail}

	// Write v1 propagates head -> middle -> tail. The tail's own apply IS
	// the commit point, so we mark it clean immediately there; the ack
	// then flows backward to middle and head.
	head.applyWrite(1, "v1")
	mid.applyWrite(1, "v1")
	tail.applyWrite(1, "v1")
	tail.ackCommit(1) // tail commits its own write instantly
	mid.ackCommit(1)  // ack has now propagated back to middle
	// NOTE: head has NOT yet received the ack — demonstrates the "dirty
	// window" the note's first-principles section discusses.

	fmt.Println()
	fmt.Println("-- reads while head is still dirty, middle & tail are clean --")
	_ = tail.read(craq) // fast path: clean
	_ = mid.read(craq)  // fast path: clean
	_ = head.read(craq) // slow path: dirty -> asks tail for latest committed version

	fmt.Println()
	fmt.Println("-- ack finally reaches head --")
	head.ackCommit(1)
	_ = head.read(craq) // now fast path too
}
