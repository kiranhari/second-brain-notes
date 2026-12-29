// Lecture12-two-phase-commit-sim.go
//
// Small in-process simulation of two-phase commit (2PC), built to accompany
// Lecture 12 - Distributed Transactions.md.
//
// It models:
//   - A Coordinator and N Participants, each with its own simulated durable
//     log (just a slice, representing "written to disk").
//   - A normal all-yes run that commits.
//   - A run where one participant votes "no", producing a full abort round.
//   - A crash scenario: a participant votes "yes" and durably logs its
//     prepared state, then the coordinator "crashes" before sending any
//     commit/abort. The participant is left BLOCKED - per Lecture 12,
//     section 7c, it may neither unilaterally commit nor unilaterally abort.
//     A later simulated coordinator restart replays its durably-logged
//     decision, unblocking the participant.
//
// Run with: go run Lecture12-two-phase-commit-sim.go
package main

import "fmt"

// Vote is a participant's reply to a prepare message.
type Vote int

const (
	VoteYes Vote = iota
	VoteNo
)

// Decision is the coordinator's final call for a transaction.
type Decision int

const (
	DecisionUnknown Decision = iota
	DecisionCommit
	DecisionAbort
)

// Participant holds one shard's worth of data plus its durable log.
type Participant struct {
	Name string

	// durableLog simulates "written to disk before replying yes" (Lecture 12, section 7a):
	// for each in-flight transaction we remember the new value and that we're prepared.
	durableLog map[string]preparedRecord

	// canCommit lets the simulation force a participant to vote no,
	// e.g. because its local invariant would be violated.
	canCommit func(txID string) bool
}

type preparedRecord struct {
	newValue int
	prepared bool
}

func NewParticipant(name string, canCommit func(string) bool) *Participant {
	return &Participant{
		Name:       name,
		durableLog: map[string]preparedRecord{},
		canCommit:  canCommit,
	}
}

// Prepare is the participant's handler for the coordinator's "prepare" message.
// Per the lecture: it must write its new value + the fact that it's prepared
// to durable storage BEFORE replying yes, so that a crash right after
// replying yes can still recover and honor the promise.
func (p *Participant) Prepare(txID string, newValue int) Vote {
	if p.canCommit != nil && !p.canCommit(txID) {
		fmt.Printf("  [%s] cannot commit tx %s -> voting NO\n", p.Name, txID)
		return VoteNo
	}
	// Durable write BEFORE voting yes (section 7a of the note).
	p.durableLog[txID] = preparedRecord{newValue: newValue, prepared: true}
	fmt.Printf("  [%s] durably logged prepared state for tx %s -> voting YES\n", p.Name, txID)
	return VoteYes
}

// Commit applies a transaction's effect permanently and "releases locks"
// (here: just forgets the prepared record).
func (p *Participant) Commit(txID string) {
	rec, ok := p.durableLog[txID]
	if !ok {
		// Duplicate commit for a transaction we've already forgotten (section 7a) -
		// safe to just acknowledge again.
		fmt.Printf("  [%s] got commit for unknown tx %s (already forgotten) -> re-ack\n", p.Name, txID)
		return
	}
	fmt.Printf("  [%s] COMMIT tx %s: new value = %d, locks released\n", p.Name, txID, rec.newValue)
	delete(p.durableLog, txID)
}

// Abort undoes any tentative state and releases locks.
func (p *Participant) Abort(txID string) {
	if _, ok := p.durableLog[txID]; !ok {
		fmt.Printf("  [%s] got abort for unknown tx %s -> re-ack\n", p.Name, txID)
		return
	}
	fmt.Printf("  [%s] ABORT tx %s: discarding tentative value, locks released\n", p.Name, txID)
	delete(p.durableLog, txID)
}

// IsBlocked reports whether this participant is sitting in the dangerous
// "voted yes, no decision yet" window from Lecture 12, section 7c.
func (p *Participant) IsBlocked(txID string) bool {
	rec, ok := p.durableLog[txID]
	return ok && rec.prepared
}

// Coordinator drives the whole transaction.
type Coordinator struct {
	// decisionLog simulates "written to disk before sending the first
	// commit/abort message" (Lecture 12, section 7b).
	decisionLog map[string]Decision
}

func NewCoordinator() *Coordinator {
	return &Coordinator{decisionLog: map[string]Decision{}}
}

// RunTransaction executes the full 2PC happy/unhappy path against a set of
// participants, each with the new value it should write if committed.
// crashBeforeDeciding, if true, simulates the coordinator vanishing right
// after collecting votes but before writing/sending its decision - this is
// how we produce the blocking scenario for the third test below.
func (c *Coordinator) RunTransaction(txID string, parts []*Participant, newValues map[string]int, crashBeforeDeciding bool) Decision {
	fmt.Printf("\n--- Transaction %s: PREPARE phase ---\n", txID)
	allYes := true
	for _, p := range parts {
		vote := p.Prepare(txID, newValues[p.Name])
		if vote == VoteNo {
			allYes = false
		}
	}

	decision := DecisionAbort
	if allYes {
		decision = DecisionCommit
	}

	if crashBeforeDeciding {
		fmt.Printf("--- Transaction %s: coordinator CRASHES before writing/sending its decision ---\n", txID)
		fmt.Println("    Participants that voted yes are now BLOCKED: they can neither")
		fmt.Println("    safely commit (some other participant might have voted no)")
		fmt.Println("    nor safely abort (other participants might already be committing).")
		for _, p := range parts {
			if p.IsBlocked(txID) {
				fmt.Printf("    [%s] BLOCKED on tx %s, holding all its locks indefinitely.\n", p.Name, txID)
			}
		}
		// The coordinator's decision is NOT durably logged yet in this branch -
		// that's the whole point. We return early; a later call to Recover
		// simulates the coordinator coming back and finally deciding.
		return DecisionUnknown
	}

	// Durable write BEFORE sending any commit/abort (section 7b of the note).
	c.decisionLog[txID] = decision
	fmt.Printf("--- Transaction %s: coordinator durably logs decision = %v ---\n", txID, decisionName(decision))

	fmt.Printf("--- Transaction %s: COMMIT/ABORT phase ---\n", txID)
	for _, p := range parts {
		if decision == DecisionCommit {
			p.Commit(txID)
		} else {
			p.Abort(txID)
		}
	}
	return decision
}

// Recover simulates the coordinator restarting after the crash above,
// finally deciding (here: choosing to commit, as if it recovers its
// pre-crash vote tally from some external record) and replaying that
// decision to every participant - unblocking them.
func (c *Coordinator) Recover(txID string, parts []*Participant, decision Decision) {
	fmt.Printf("\n--- Coordinator RECOVERS for tx %s: replaying decision = %v ---\n", txID, decisionName(decision))
	c.decisionLog[txID] = decision
	for _, p := range parts {
		if decision == DecisionCommit {
			p.Commit(txID)
		} else {
			p.Abort(txID)
		}
	}
}

func decisionName(d Decision) string {
	switch d {
	case DecisionCommit:
		return "COMMIT"
	case DecisionAbort:
		return "ABORT"
	default:
		return "UNKNOWN"
	}
}

func main() {
	// Scenario 1: normal, all-yes run that commits cleanly.
	coord1 := NewCoordinator()
	x := NewParticipant("server-X", nil)
	y := NewParticipant("server-Y", nil)
	z := NewParticipant("server-Z", nil)
	coord1.RunTransaction("tx-100", []*Participant{x, y, z},
		map[string]int{"server-X": 11, "server-Y": 9, "server-Z": 10}, false)

	// Scenario 2: one participant votes no (e.g. would overdraw) -> full abort.
	coord2 := NewCoordinator()
	a := NewParticipant("server-A", nil)
	b := NewParticipant("server-B", func(txID string) bool { return false }) // always refuses
	coord2.RunTransaction("tx-200", []*Participant{a, b},
		map[string]int{"server-A": 5, "server-B": -1}, false)

	// Scenario 3: the crash/blocking scenario from the note's section 7c.
	coord3 := NewCoordinator()
	p1 := NewParticipant("server-P1", nil)
	p2 := NewParticipant("server-P2", nil)
	coord3.RunTransaction("tx-300", []*Participant{p1, p2},
		map[string]int{"server-P1": 42, "server-P2": 7}, true /* crashBeforeDeciding */)

	// ... time passes, a human repairs the coordinator ...
	coord3.Recover("tx-300", []*Participant{p1, p2}, DecisionCommit)
}
