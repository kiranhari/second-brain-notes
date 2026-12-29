// Lecture19-proof-of-work-sim.go
//
// Small demo built for Lecture 19 (Bitcoin). Two parts:
//
//  1. mineBlock(): a toy proof-of-work miner. Brute-forces a nonce so that
//     sha256(blockData + nonce) has a configurable number of leading hex
//     zeros — the same "hard to find, easy to verify" asymmetry the lecture
//     describes in section 4 ("Proof of Work Mining"). Try bumping
//     `difficulty` up and watch the attempt count explode exponentially —
//     this is exactly why Bitcoin can tune average block time by tuning
//     the required number of leading zero bits.
//
//  2. Fork simulation: builds two competing chains forking off the same
//     parent block, mines each to a different length, and applies the
//     longest-chain rule from section 7 ("Handling Chain Forks") to decide
//     which chain — and which chain's transactions — survive.
//
// Run with: go run Lecture19-proof-of-work-sim.go
package main

import (
	"crypto/sha256"
	"encoding/hex"
	"fmt"
	"strconv"
)

// Block is a deliberately simplified stand-in for a real Bitcoin block:
// just enough fields to demonstrate hash-linking and proof-of-work.
type Block struct {
	Index        int
	PrevHash     string
	Transactions string // pretend this is "Y pays Z 1 coin; ..." etc.
	Nonce        int
	Hash         string
}

// hashBlock computes sha256(index|prevHash|transactions|nonce) as hex.
func hashBlock(b Block) string {
	data := fmt.Sprintf("%d|%s|%s|%d", b.Index, b.PrevHash, b.Transactions, b.Nonce)
	sum := sha256.Sum256([]byte(data))
	return hex.EncodeToString(sum[:])
}

// leadingZeroHexDigits counts how many leading '0' hex characters a hash has.
func leadingZeroHexDigits(hash string) int {
	n := 0
	for _, c := range hash {
		if c != '0' {
			break
		}
		n++
	}
	return n
}

// mineBlock brute-forces nonces until the block's hash has at least
// `difficulty` leading zero hex digits, mirroring the lecture's description
// of mining: "try different random values for the nonce... compute the
// hash... check how many leading zeros... if not enough, try another nonce."
func mineBlock(index int, prevHash, transactions string, difficulty int) Block {
	b := Block{Index: index, PrevHash: prevHash, Transactions: transactions}
	attempts := 0
	for nonce := 0; ; nonce++ {
		b.Nonce = nonce
		h := hashBlock(b)
		attempts++
		if leadingZeroHexDigits(h) >= difficulty {
			b.Hash = h
			fmt.Printf("  mined block %d after %d attempts -> hash=%s\n", index, attempts, h)
			return b
		}
	}
}

// buildChain mines a simple linear chain of `length` blocks starting from
// genesisHash, labeling each block's transactions uniquely so forks are
// easy to tell apart when printed.
func buildChain(label string, genesisHash string, length, difficulty int) []Block {
	chain := make([]Block, 0, length)
	prev := genesisHash
	for i := 1; i <= length; i++ {
		txns := label + "-tx" + strconv.Itoa(i)
		blk := mineBlock(i, prev, txns, difficulty)
		chain = append(chain, blk)
		prev = blk.Hash
	}
	return chain
}

func main() {
	fmt.Println("=== Part 1: proof-of-work nonce search (toy difficulty) ===")
	genesis := mineBlock(0, "0000000000", "genesis", 2) // low difficulty for a fast demo
	fmt.Println()

	fmt.Println("=== Part 2: two forks off the same parent block ===")
	fmt.Println("Fork A (honest miners, slightly slower):")
	forkA := buildChain("A", genesis.Hash, 3, 2)
	fmt.Println("Fork B (wins the race, one block longer):")
	forkB := buildChain("B", genesis.Hash, 4, 2)

	fmt.Println()
	fmt.Println("=== Applying the longest-chain rule (Lecture 19, section 7) ===")
	winner, loser, winnerName, loserName := forkA, forkB, "A", "B"
	if len(forkB) > len(forkA) {
		winner, loser, winnerName, loserName = forkB, forkA, "B", "A"
	}
	fmt.Printf("Fork %s has %d blocks, Fork %s has %d blocks.\n", winnerName, len(winner), loserName, len(loser))
	fmt.Printf("Rule: everyone adopts the LONGER chain -> Fork %s wins.\n", winnerName)
	fmt.Printf("Fork %s's transactions are permanently discarded, no merge attempted:\n", loserName)
	for _, b := range loser {
		fmt.Printf("  discarded: %s\n", b.Transactions)
	}
	fmt.Printf("Fork %s's transactions are now the accepted history:\n", winnerName)
	for _, b := range winner {
		fmt.Printf("  accepted:  %s\n", b.Transactions)
	}
}
