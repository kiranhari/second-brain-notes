// Lecture18-merkle-log-sim.go
//
// Demo for MIT 6.824 Lecture 18 (Certificate Transparency).
// Builds a toy Merkle-tree-backed append-only log over a handful of
// "certificate" entries, computes the signed tree head (STH), and
// produces/verifies:
//   1. An inclusion proof  — "is entry X really in this log, at this STH?"
//   2. A consistency proof — "is this older STH's log a prefix of this
//      newer STH's log?" (the mechanism behind "fork consistency")
// and finally demonstrates that a log server which tries to fork two
// parties onto incompatible histories CANNOT produce a valid consistency
// proof between the two forked STHs — exactly the guarantee the lecture
// describes.
//
// This is a teaching sketch, not production CT code: real CT logs handle
// arbitrary (non-power-of-two) sizes and a formally specified tree-hashing
// algorithm (RFC 9162 §4). Here the log is assumed to grow by doubling,
// exactly as the lecture simplifies it, to keep the tree-construction code
// readable.
//
// Run: go run Lecture18-merkle-log-sim.go
package main

import (
	"crypto/sha256"
	"fmt"
)

type Hash [32]byte

func leafHash(entry string) Hash {
	return sha256.Sum256([]byte("leaf:" + entry))
}

func nodeHash(left, right Hash) Hash {
	buf := append(append([]byte{}, left[:]...), right[:]...)
	return sha256.Sum256(buf)
}

// MerkleTree holds a power-of-two-sized tree as a simple array of levels.
// levels[0] = leaf hashes, levels[len-1] = single root hash (the STH).
type MerkleTree struct {
	entries []string
	levels  [][]Hash
}

func buildTree(entries []string) *MerkleTree {
	n := len(entries)
	if n == 0 || n&(n-1) != 0 {
		panic("this toy implementation only supports power-of-two log sizes, per the lecture's own simplification")
	}
	leaves := make([]Hash, n)
	for i, e := range entries {
		leaves[i] = leafHash(e)
	}
	levels := [][]Hash{leaves}
	cur := leaves
	for len(cur) > 1 {
		next := make([]Hash, len(cur)/2)
		for i := 0; i < len(next); i++ {
			next[i] = nodeHash(cur[2*i], cur[2*i+1])
		}
		levels = append(levels, next)
		cur = next
	}
	return &MerkleTree{entries: append([]string{}, entries...), levels: levels}
}

func (t *MerkleTree) STH() Hash {
	top := t.levels[len(t.levels)-1]
	return top[0]
}

// InclusionProof returns the sibling hashes on the path from leaf `idx`
// up to the root — exactly what the lecture describes a log server
// handing a browser that asks "is certificate X at position idx really
// in your log?"
func (t *MerkleTree) InclusionProof(idx int) []Hash {
	var proof []Hash
	levelIdx := idx
	for lvl := 0; lvl < len(t.levels)-1; lvl++ {
		siblingIdx := levelIdx ^ 1 // flip last bit: sibling in the pair
		proof = append(proof, t.levels[lvl][siblingIdx])
		levelIdx /= 2
	}
	return proof
}

// VerifyInclusion recomputes the root from a claimed entry, its claimed
// position, and the proof, and checks it against a trusted STH — the
// same check a browser performs per section 8 of the note.
func VerifyInclusion(entry string, idx int, proof []Hash, trustedSTH Hash) bool {
	h := leafHash(entry)
	for _, sibling := range proof {
		if idx%2 == 0 {
			h = nodeHash(h, sibling)
		} else {
			h = nodeHash(sibling, h)
		}
		idx /= 2
	}
	return h == trustedSTH
}

// ConsistencyProof returns the hashes needed to prove that the log
// described by `old`'s STH (size oldSize) is a prefix of the log
// described by the current (larger) tree — the mechanism behind
// "fork consistency" in section 10/11 of the note. This toy version only
// handles the doubling case the lecture itself simplifies to: oldSize
// must be exactly half of the current tree's size.
func (t *MerkleTree) ConsistencyProof(oldSize int) []Hash {
	n := len(t.entries)
	if oldSize*2 != n {
		panic("toy implementation: consistency proof only supported from exactly half-size to full-size, per the lecture's doubling simplification")
	}
	// The old tree's root is the hash of the first half's subtree root,
	// i.e. levels[len-2][0] in a doubled tree. The proof is simply the
	// top hash of the second half's subtree, "the other side" of the root.
	topLevel := len(t.levels) - 1
	secondHalfHash := t.levels[topLevel-1][1]
	return []Hash{secondHalfHash}
}

// VerifyConsistency checks that oldSTH, combined with the proof, really
// does produce newSTH — i.e. the old log really is a prefix of the new
// one. If this fails, that is unforgeable evidence of a fork (section 10).
func VerifyConsistency(oldSTH Hash, proof []Hash, newSTH Hash) bool {
	if len(proof) != 1 {
		return false
	}
	recomputed := nodeHash(oldSTH, proof[0])
	return recomputed == newSTH
}

func main() {
	fmt.Println("=== Step 1: build a 4-certificate log and its Merkle tree ===")
	certsV1 := []string{"cert-gmail-2024", "cert-microsoft-2024", "cert-mit-2024", "cert-github-2024"}
	treeV1 := buildTree(certsV1)
	sthV1 := treeV1.STH()
	fmt.Printf("Signed Tree Head v1 (log server would sign this): %x\n", sthV1)

	fmt.Println("\n=== Step 2: inclusion proof — is 'cert-mit-2024' really in the log? ===")
	idx := 2 // cert-mit-2024
	proof := treeV1.InclusionProof(idx)
	ok := VerifyInclusion(certsV1[idx], idx, proof, sthV1)
	fmt.Printf("Inclusion proof for %q at position %d verifies against STH v1: %v\n", certsV1[idx], idx, ok)

	fmt.Println("\n=== Step 3: a malicious attempt — claim a bogus cert is in the log ===")
	bogus := "cert-gmail-STOLEN-rogue-CA"
	okBogus := VerifyInclusion(bogus, idx, proof, sthV1)
	fmt.Printf("Inclusion proof for bogus cert %q reusing cert-mit's proof verifies: %v (must be false)\n", bogus, okBogus)

	fmt.Println("\n=== Step 4: the log grows legitimately — append 4 more certs ===")
	certsV2 := append(append([]string{}, certsV1...), "cert-stripe-2024", "cert-amazon-2024", "cert-netflix-2024", "cert-apple-2024")
	treeV2 := buildTree(certsV2)
	sthV2 := treeV2.STH()
	fmt.Printf("Signed Tree Head v2 (after legitimate growth): %x\n", sthV2)

	fmt.Println("\n=== Step 5: consistency proof — is v1's log really a prefix of v2's log? ===")
	consistency := treeV1 // old tree is what we're proving is a prefix
	_ = consistency
	cproof := treeV2.ConsistencyProof(len(certsV1))
	consistencyOK := VerifyConsistency(sthV1, cproof, sthV2)
	fmt.Printf("Consistency proof v1 -> v2 verifies (legitimate growth, no fork): %v\n", consistencyOK)

	fmt.Println("\n=== Step 6: simulate a FORK — log server shows a different v2 to a victim ===")
	// The malicious log server shows the "real" world certsV2, but tells
	// one victim browser a DIFFERENT set of 8 certs that still contains
	// certsV1 as a prefix on the surface, but actually swaps in a bogus
	// cert instead of a legitimate one, creating a genuinely different tree.
	forkedCertsV2 := append(append([]string{}, certsV1...), "cert-stripe-2024", "cert-amazon-2024", "cert-netflix-2024", "cert-apple-FORGED")
	forkedTreeV2 := buildTree(forkedCertsV2)
	forkedSTH := forkedTreeV2.STH()
	fmt.Printf("Forked STH shown to victim: %x\n", forkedSTH)
	fmt.Printf("Real STH shown to everyone else: %x\n", sthV2)
	fmt.Printf("These differ, as expected: %v\n", forkedSTH != sthV2)

	fmt.Println("\n=== Step 7: gossip happens — victim and a monitor compare notes ===")
	// The victim and the monitor both hold sthV1 as their common ancestor.
	// Each independently computed a consistency proof for THEIR OWN v2.
	// When the victim's consistency proof (for the forked tree) is checked
	// against the REAL sthV2 that the monitor has, it must fail — this is
	// exactly the unforgeable evidence of forking the lecture describes.
	victimProof := forkedTreeV2.ConsistencyProof(len(certsV1))
	crossCheckAgainstRealSTH := VerifyConsistency(sthV1, victimProof, sthV2)
	fmt.Printf("Victim's consistency proof, checked against the REAL STH v2: %v (must be false — fork exposed!)\n", crossCheckAgainstRealSTH)

	selfCheckAgainstForkedSTH := VerifyConsistency(sthV1, victimProof, forkedSTH)
	fmt.Printf("Victim's consistency proof, checked against the FORKED STH it was given: %v (true — internally self-consistent, which is exactly how a fork can look fine in isolation)\n", selfCheckAgainstForkedSTH)

	fmt.Println("\nConclusion: a forking log server can keep any ONE party internally consistent," +
		"\nbut cannot produce a consistency proof that satisfies two parties who were shown" +
		"\ndifferent histories and who ever compare notes (gossip). That gap is the whole" +
		"\npoint of 'fork consistency' as this lecture (and, separately, SUNDR) defines it.")
}
