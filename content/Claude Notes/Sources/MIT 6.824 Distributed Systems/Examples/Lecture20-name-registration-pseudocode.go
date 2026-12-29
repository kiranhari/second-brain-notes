// Lecture 20 - Blockstack: a small, runnable sketch of first-come-first-served
// name registration "piggybacked" on an ordered log, the way Blockstack
// piggybacks name-registration records on the Bitcoin blockchain.
//
// This is NOT real cryptography or real Bitcoin/Blockstack code. It models
// only the *logic* from the note's section 9: given a single, globally
// agreed, ORDERED log of records (Blockstack gets this for free from
// Bitcoin), a trivial "earliest valid claim wins" rule is enough to turn
// "agreed order" into "agreed, decentralized, unique name ownership" with
// no extra consensus protocol.
//
// Run with: go run Lecture20-name-registration-pseudocode.go
package main

import "fmt"

// Record models a hidden Blockstack registration record riding inside what
// would, in real life, also be a valid Bitcoin transaction.
type Record struct {
	Name      string // the human-readable name being claimed, e.g. "RTM95587"
	PublicKey string // the registrant's public key (stand-in for real crypto)
	Claimant  string // just a human label for this demo's output
}

// Chain models the single, globally-agreed, ORDERED log that every honest
// Blockstack server watches. In real Blockstack this is literally the
// Bitcoin blockchain; here it's just an ordered slice, because the only
// property we're modeling is "everyone sees the same order."
type Chain struct {
	records []Record
}

func (c *Chain) Append(r Record) {
	c.records = append(c.records, r)
}

// NameDatabase is what each Blockstack naming-system server independently
// builds by replaying the chain from the start, applying the
// first-come-first-served rule from the note's section 9. Because every
// honest server replays the SAME ordered chain with the SAME rule, every
// honest server ends up with the SAME database -- no further agreement
// protocol needed.
type NameDatabase struct {
	owner map[string]Record // name -> the record that first claimed it
}

func BuildNameDatabase(c *Chain) *NameDatabase {
	db := &NameDatabase{owner: make(map[string]Record)}
	for _, rec := range c.records {
		if _, taken := db.owner[rec.Name]; taken {
			// Section 9: "if a name is already allocated it can't be
			// allocated a second time and the Blockstack servers will
			// ignore this attempted registration."
			fmt.Printf("REJECTED: %-8s tried to register %-10q (already owned) -> ignored\n",
				rec.Claimant, rec.Name)
			continue
		}
		db.owner[rec.Name] = rec
		fmt.Printf("ACCEPTED: %-8s registered %-10q first -> owns it\n",
			rec.Claimant, rec.Name)
	}
	return db
}

func (db *NameDatabase) Resolve(name string) (Record, bool) {
	rec, ok := db.owner[name]
	return rec, ok
}

func main() {
	chain := &Chain{}

	// Honest registrant claims "RTM95587" first.
	chain.Append(Record{Name: "RTM95587", PublicKey: "pubkey-of-RTM", Claimant: "RTM"})

	// Some other, unrelated registration -- just noise on the shared chain.
	chain.Append(Record{Name: "ALICE001", PublicKey: "pubkey-of-Alice", Claimant: "Alice"})

	// An attacker later tries to steal "RTM95587" for their own public key.
	// Because the chain is ORDERED and everyone replays it in the same
	// order, every honest server sees RTM's claim first and the
	// attacker's claim second -- so every honest server independently,
	// deterministically rejects the attacker, with no coordination needed
	// between servers.
	chain.Append(Record{Name: "RTM95587", PublicKey: "pubkey-of-ATTACKER", Claimant: "Attacker"})

	fmt.Println("--- Server A replays the chain ---")
	dbA := BuildNameDatabase(chain)

	fmt.Println("\n--- Server B independently replays the SAME chain ---")
	dbB := BuildNameDatabase(chain)

	// Demonstrate that two independently-built databases agree, which is
	// the whole point: decentralization (anyone can run a server and reach
	// the same answer) plus uniqueness (no ambiguity about who owns what).
	recA, _ := dbA.Resolve("RTM95587")
	recB, _ := dbB.Resolve("RTM95587")
	fmt.Printf("\nServer A resolves RTM95587 -> owned by %s (pubkey %s)\n", recA.Claimant, recA.PublicKey)
	fmt.Printf("Server B resolves RTM95587 -> owned by %s (pubkey %s)\n", recB.Claimant, recB.PublicKey)
	if recA.PublicKey == recB.PublicKey {
		fmt.Println("MATCH: both independently-replaying servers agree -- this is the Zooko's-triangle trick.")
	}
}
