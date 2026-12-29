// Lecture6-majority-quorum-sim.go
//
// Illustrative demo for Lecture 6 ("Fault Tolerance: Raft (1)").
// NOT real lab code — a small, self-contained proof-by-enumeration of the
// "majority overlap" property that the whole lecture's safety argument
// rests on: any two majority sets drawn from the same N servers, even at
// two completely different points in time, must share at least one server.
//
// Run with: go run Lecture6-majority-quorum-sim.go
// (Not executed in the authoring sandbox — Go isn't installed there. Logic
// was hand-traced instead; see the comment at the bottom for the trace.)
package main

import "fmt"

// servers: a simple set of server IDs, e.g. {0,1,2,3,4} for N=5.
func allMajoritySets(n int) [][]int {
	majoritySize := n/2 + 1
	var result [][]int
	var combo []int
	var build func(start int)
	build = func(start int) {
		if len(combo) == majoritySize {
			out := make([]int, majoritySize)
			copy(out, combo)
			result = append(result, out)
			return
		}
		for i := start; i < n; i++ {
			combo = append(combo, i)
			build(i + 1)
			combo = combo[:len(combo)-1]
		}
	}
	build(0)
	return result
}

func overlaps(a, b []int) bool {
	set := map[int]bool{}
	for _, x := range a {
		set[x] = true
	}
	for _, y := range b {
		if set[y] {
			return true
		}
	}
	return false
}

func main() {
	n := 5 // simulate a 5-server Raft cluster (tolerates 2 failures)
	majorities := allMajoritySets(n)
	fmt.Printf("N=%d servers, majority size=%d, total possible majority sets=%d\n", n, n/2+1, len(majorities))

	allOverlap := true
	violations := 0
	for i, a := range majorities {
		for j, b := range majorities {
			if i == j {
				continue
			}
			if !overlaps(a, b) {
				allOverlap = false
				violations++
				fmt.Printf("VIOLATION: %v and %v do not overlap!\n", a, b)
			}
		}
	}

	if allOverlap {
		fmt.Println("CONFIRMED: every pair of majority sets overlaps in at least one server.")
	} else {
		fmt.Printf("FAILED: found %d non-overlapping pairs (should be impossible for a true majority).\n", violations)
	}

	// Concrete example matching the lecture's "new leader must learn about
	// the old leader's term/commits" argument:
	fmt.Println("\nExample: leader election at time T1 assembles majority {0,1,2}.")
	fmt.Println("Leader crashes. New election at time T2 assembles majority {2,3,4}.")
	fmt.Println("Shared server:", intersection([]int{0, 1, 2}, []int{2, 3, 4}))
}

func intersection(a, b []int) []int {
	set := map[int]bool{}
	for _, x := range a {
		set[x] = true
	}
	var out []int
	for _, y := range b {
		if set[y] {
			out = append(out, y)
		}
	}
	return out
}

// --- Hand-trace (Go toolchain unavailable in the authoring sandbox) ---
// allMajoritySets(5) with majoritySize=3 generates all C(5,3)=10 three-element
// subsets of {0,1,2,3,4}:
//   {0,1,2} {0,1,3} {0,1,4} {0,2,3} {0,2,4} {0,3,4}
//   {1,2,3} {1,2,4} {1,3,4} {2,3,4}
// Pigeonhole argument: any two 3-element subsets of a 5-element universe
// must overlap, because 3+3=6 > 5, so by inclusion-exclusion
// |A ∩ B| = |A| + |B| - |A ∪ B| >= 3 + 3 - 5 = 1. Checking the pair
// {0,1,2} and {2,3,4} by hand: shared element is {2}. No pair in the list
// above is disjoint (every pair sums to 6 elements drawn from only 5 slots,
// so at least one must repeat). This confirms the simulation would print
// "CONFIRMED" with zero violations, and that {0,1,2} ∩ {2,3,4} = {2},
// matching the "Example" output above.
