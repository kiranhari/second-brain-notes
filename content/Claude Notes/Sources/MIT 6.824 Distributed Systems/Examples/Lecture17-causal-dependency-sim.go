// Lecture17-causal-dependency-sim.go
//
// Demo built for Lecture 17 — COPS, Causal Consistency (MIT 6.824, Spring 2020).
// This is a small, self-contained SKETCH (not production code, no real networking)
// simulating two of the lecture's core mechanisms:
//
//   1. A causally-dependent write chain across two simulated "datacenters":
//      put(photo) then put(photo_list) [depends on photo] — replicated
//      asynchronously to a remote datacenter that must delay applying the
//      photo_list write until the photo dependency is satisfied locally.
//      This models section 7 of the note and fixes the "anomaly" from
//      section 3 (list entry visible before the thing it points to).
//
//   2. A genuinely concurrent conflict: two "clients" write the same key with
//      no causal relationship between them. Resolved deterministically via
//      Lamport-clock-based last-writer-wins (section 4/5 of the note), run
//      twice with messages delivered in reversed order to demonstrate that
//      both runs converge on the identical winning value — the convergence
//      property that makes this "causal+" rather than plain causal.
//
// Run: go run Lecture17-causal-dependency-sim.go
package main

import (
	"fmt"
)

// ---- Versioning: a tiny Lamport-clock-style version number ----
// version.Seq is the Tmax-derived logical counter; version.DC is the
// tiebreaker (datacenter id) used when two writes land on the same Seq.
type Version struct {
	Seq int
	DC  string
}

func (v Version) Less(o Version) bool {
	if v.Seq != o.Seq {
		return v.Seq < o.Seq
	}
	return v.DC < o.DC
}

func (v Version) String() string {
	return fmt.Sprintf("v{%d,%s}", v.Seq, v.DC)
}

// ---- A write message as it would travel between datacenters ----
type WriteMsg struct {
	Key          string
	Value        string
	Version      Version
	Dependencies map[string]Version // COPS dependency list: key -> required version
}

// ---- A simulated shard server at one datacenter ----
type Shard struct {
	Name     string
	store    map[string]struct {
		Value   string
		Version Version
	}
	pending []WriteMsg // writes held back because a dependency isn't satisfied yet
}

func NewShard(name string) *Shard {
	s := &Shard{Name: name}
	s.store = make(map[string]struct {
		Value   string
		Version Version
	})
	return s
}

func (s *Shard) localVersion(key string) (Version, bool) {
	e, ok := s.store[key]
	return e.Version, ok
}

// dependenciesSatisfied checks, for every dependency in the write, whether
// this shard has already applied a version >= the required one locally.
func (s *Shard) dependenciesSatisfied(w WriteMsg) bool {
	for depKey, depVer := range w.Dependencies {
		localVer, ok := s.localVersion(depKey)
		if !ok || localVer.Less(depVer) {
			return false // dependency missing or too old — must keep waiting
		}
	}
	return true
}

// Apply either installs the write now (if all dependencies are visible
// locally) or parks it in `pending` — modeling COPS's dependency-blocking.
// Also applies last-writer-wins: a write only overwrites an existing value
// if its version is higher.
func (s *Shard) Apply(w WriteMsg) {
	if !s.dependenciesSatisfied(w) {
		fmt.Printf("  [%s] HOLDING %s=%q (%s) — dependency not yet visible locally\n",
			s.Name, w.Key, w.Value, w.Version)
		s.pending = append(s.pending, w)
		return
	}
	s.install(w)
	s.drainPending() // a newly-installed write may unblock other held writes
}

func (s *Shard) install(w WriteMsg) {
	existing, had := s.store[w.Key]
	if had && !existing.Version.Less(w.Version) {
		// Last-writer-wins: existing version is >= incoming — incoming loses.
		fmt.Printf("  [%s] CONFLICT on %s: keeping %q (%s), discarding %q (%s) — last-writer-wins\n",
			s.Name, w.Key, existing.Value, existing.Version, w.Value, w.Version)
		return
	}
	s.store[w.Key] = struct {
		Value   string
		Version Version
	}{w.Value, w.Version}
	fmt.Printf("  [%s] APPLIED %s=%q (%s)\n", s.Name, w.Key, w.Value, w.Version)
}

func (s *Shard) drainPending() {
	for {
		progressed := false
		var stillPending []WriteMsg
		for _, w := range s.pending {
			if s.dependenciesSatisfied(w) {
				s.install(w)
				progressed = true
			} else {
				stillPending = append(stillPending, w)
			}
		}
		s.pending = stillPending
		if !progressed {
			return
		}
	}
}

func main() {
	fmt.Println("=== Demo 1: causally-dependent write chain (photo -> photo_list) ===")
	demoCausalChain()

	fmt.Println()
	fmt.Println("=== Demo 2: concurrent conflicting writes, convergence under reordering ===")
	demoConvergence()
}

// demoCausalChain models section 7 of the note: a client at datacenter "DC1"
// puts a photo, then puts an updated photo_list that depends on it. Both
// writes are forwarded asynchronously to remote datacenter "DC3". We
// deliberately deliver the photo_list write BEFORE the photo write arrives,
// to show the remote shard holding it until the dependency shows up —
// exactly preventing the straw-man-1 anomaly from section 3 of the note.
func demoCausalChain() {
	dc3 := NewShard("DC3")

	photoWrite := WriteMsg{
		Key:          "photo:42",
		Value:        "<jpeg bytes>",
		Version:      Version{Seq: 1, DC: "DC1"},
		Dependencies: map[string]Version{}, // no dependency — it's the first write
	}
	listWrite := WriteMsg{
		Key:     "photo_list:alice",
		Value:   "[photo:1, photo:42]",
		Version: Version{Seq: 2, DC: "DC1"},
		Dependencies: map[string]Version{
			"photo:42": {Seq: 1, DC: "DC1"}, // this put depends on the photo put
		},
	}

	fmt.Println(" Delivering photo_list write FIRST (simulating network reordering):")
	dc3.Apply(listWrite) // should be held — photo:42 not yet visible at DC3

	fmt.Println(" Now delivering the photo write it depended on:")
	dc3.Apply(photoWrite) // this should also unblock the held photo_list write

	fmt.Println(" Final state at DC3:")
	for k, e := range dc3.store {
		fmt.Printf("  %s = %q (%s)\n", k, e.Value, e.Version)
	}
	fmt.Println(" --> A reader who sees the updated photo_list is now guaranteed")
	fmt.Println("     to also be able to read the photo itself. No anomaly.")
}

// demoConvergence models sections 4/5: two clients write the SAME key with
// no causal relationship between them (concurrent writes). We run the same
// pair of writes through two shards in opposite delivery order and confirm
// both converge on the identical final value — the "+" in causal+.
func demoConvergence() {
	writeA := WriteMsg{Key: "cart:bob", Value: "clientA-write", Version: Version{Seq: 5, DC: "DC1"}}
	writeB := WriteMsg{Key: "cart:bob", Value: "clientB-write", Version: Version{Seq: 5, DC: "DC2"}}
	// Same Seq -> tiebreak on DC name. "DC2" > "DC1" lexically, so writeB should win everywhere.

	dcX := NewShard("DC-X (receives A then B)")
	dcX.Apply(writeA)
	dcX.Apply(writeB)

	dcY := NewShard("DC-Y (receives B then A)")
	dcY.Apply(writeB)
	dcY.Apply(writeA)

	fmt.Printf(" DC-X final value for cart:bob: %q\n", dcX.store["cart:bob"].Value)
	fmt.Printf(" DC-Y final value for cart:bob: %q\n", dcY.store["cart:bob"].Value)
	if dcX.store["cart:bob"].Value == dcY.store["cart:bob"].Value {
		fmt.Println(" --> CONVERGED: both datacenters picked the same winner despite opposite arrival order.")
	} else {
		fmt.Println(" --> BUG: datacenters disagree — this should never happen with deterministic LWW.")
	}
	fmt.Println(" --> Note: as the lecture flags (section 5), last-writer-wins SILENTLY DISCARDS")
	fmt.Println("     the losing write. If these were two cart-additions instead of a single-value")
	fmt.Println("     put, this is exactly the lost-update problem the lecture says COPS does NOT solve.")
}
