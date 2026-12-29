// Lecture7-nextindex-backtrack-sim.go
//
// Demo for MIT 6.824 Lecture 7 ("Fault Tolerance: Raft (2)").
// Illustrates two mechanisms from the lecture, in isolation from a real
// Raft cluster, so their logic can be traced by hand:
//
//   1. The leader-side nextIndex backtracking loop (section 0 of the note):
//      given a leader's log and a divergent follower's log, find the point
//      of agreement by decrementing nextIndex on each rejection, then
//      overwrite the follower's suffix wholesale.
//
//   2. The Section 5.4.1 election-restriction check (section 2 of the
//      note): wouldGrantVote decides whether a voter should grant its vote
//      to a candidate, based on comparing last-log-entry term and length.
//      Run against the Lecture 7 "server 1 revives" counter-example from
//      section 1 of the note, to confirm server 1 is correctly denied the
//      vote despite having the longest log.
//
// This is a standalone illustration, not a full Raft implementation -
// there is no networking, no persistence, and no concurrency. Logic was
// sanity-checked by hand against the lecture's worked examples; it has not
// been run through `go build`/`go test` in this environment.

package main

import "fmt"

// LogEntry mirrors Figure 2's log entry: just a term number for this demo
// (the actual client command is irrelevant to the mechanics being shown).
type LogEntry struct {
	Term int
}

// ---------------------------------------------------------------------
// Part 1: nextIndex backtracking (note section 0)
// ---------------------------------------------------------------------

// AppendEntriesArgs mirrors the relevant subset of Figure 2's RPC.
type AppendEntriesArgs struct {
	PrevLogIndex int // index of the slot just before the new entries (1-based, 0 = "no previous entry")
	PrevLogTerm  int // term that slot is supposed to hold
	Entries      []LogEntry
}

type AppendEntriesReply struct {
	Success bool
}

// followerConsistencyCheck implements the check a follower performs before
// accepting new entries: its own entry at PrevLogIndex must have term
// PrevLogTerm. followerLog is 1-indexed logically; followerLog[i-1] is slot i.
func followerConsistencyCheck(followerLog []LogEntry, args AppendEntriesArgs) bool {
	if args.PrevLogIndex == 0 {
		return true // no previous entry required; always consistent
	}
	if args.PrevLogIndex > len(followerLog) {
		return false // follower doesn't even have that slot (e.g. server 1 at slot 12/11)
	}
	return followerLog[args.PrevLogIndex-1].Term == args.PrevLogTerm
}

// applyAppendEntries simulates a follower accepting an AppendEntries RPC:
// delete everything after PrevLogIndex, then append the new entries.
func applyAppendEntries(followerLog []LogEntry, args AppendEntriesArgs) []LogEntry {
	truncated := append([]LogEntry{}, followerLog[:args.PrevLogIndex]...)
	return append(truncated, args.Entries...)
}

// backupAndRepair simulates the leader's nextIndex backtracking loop for a
// single follower, exactly as described in note section 0: start nextIndex
// at len(leaderLog)+1, retry with a decremented PrevLogIndex on each
// rejection, and once the follower accepts, it has effectively adopted the
// leader's entire remaining log from that point forward.
func backupAndRepair(leaderLog []LogEntry, followerLog []LogEntry) (repairedFollowerLog []LogEntry, roundTrips int) {
	nextIndex := len(leaderLog) + 1

	for {
		prevLogIndex := nextIndex - 1
		prevLogTerm := 0
		if prevLogIndex > 0 {
			prevLogTerm = leaderLog[prevLogIndex-1].Term
		}

		args := AppendEntriesArgs{
			PrevLogIndex: prevLogIndex,
			PrevLogTerm:  prevLogTerm,
			Entries:      leaderLog[prevLogIndex:], // "complete remainder of the leader's log after that point"
		}

		roundTrips++

		if followerConsistencyCheck(followerLog, args) {
			followerLog = applyAppendEntries(followerLog, args)
			return followerLog, roundTrips
		}

		// Rejected: decrement nextIndex and retry (note section 0, step-by-step loop).
		nextIndex--
		if nextIndex < 1 {
			// Degenerate case: back up to the very beginning (note's
			// "leader may have to send the whole log" worst case).
			args = AppendEntriesArgs{PrevLogIndex: 0, PrevLogTerm: 0, Entries: leaderLog}
			followerLog = applyAppendEntries(nil, args)
			roundTrips++
			return followerLog, roundTrips
		}
	}
}

func demoNextIndexBacktrack() {
	fmt.Println("=== Part 1: nextIndex backtracking (note section 0) ===")

	// Leader's log (server 3, term 6): slots 1..12 agreed, now sending slot 13 (term 6).
	leaderLog := []LogEntry{
		{Term: 1}, {Term: 1}, {Term: 1}, {Term: 2}, {Term: 2}, {Term: 2},
		{Term: 3}, {Term: 3}, {Term: 3}, {Term: 3}, {Term: 3}, {Term: 3}, // slots 1-12, slot 12 = term 3
		{Term: 6}, // slot 13: leader's new entry for its own current term
	}

	// Server 2: matches leader through slot 11 (term 3), but slot 12 is
	// wrong (term 4, not 3) - the Lecture 6 divergence.
	server2Log := []LogEntry{
		{Term: 1}, {Term: 1}, {Term: 1}, {Term: 2}, {Term: 2}, {Term: 2},
		{Term: 3}, {Term: 3}, {Term: 3}, {Term: 3}, {Term: 3}, // slots 1-11, agree
		{Term: 4}, // slot 12: WRONG - should be term 3
	}

	// Server 1: only has entries through slot 10 - missing 11 and 12 entirely.
	server1Log := []LogEntry{
		{Term: 1}, {Term: 1}, {Term: 1}, {Term: 2}, {Term: 2}, {Term: 2},
		{Term: 3}, {Term: 3}, {Term: 3}, {Term: 3}, // slots 1-10 only
	}

	repaired2, trips2 := backupAndRepair(leaderLog, server2Log)
	fmt.Printf("Server 2 repaired in %d round trip(s); final log length = %d, matches leader = %v\n",
		trips2, len(repaired2), logsEqual(repaired2, leaderLog))

	repaired1, trips1 := backupAndRepair(leaderLog, server1Log)
	fmt.Printf("Server 1 repaired in %d round trip(s); final log length = %d, matches leader = %v\n",
		trips1, len(repaired1), logsEqual(repaired1, leaderLog))

	// Expected (matches the lecture's board walkthrough):
	//   Server 2: round 1 (prevLogIndex=12) rejected, round 2 (prevLogIndex=11) accepted -> 2 round trips.
	//   Server 1: rejected at 12 and 11, accepted at 10 -> 3 round trips.
}

func logsEqual(a, b []LogEntry) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i].Term != b[i].Term {
			return false
		}
	}
	return true
}

// ---------------------------------------------------------------------
// Part 2: Section 5.4.1 election restriction (note section 2)
// ---------------------------------------------------------------------

// wouldGrantVote implements Raft's Section 5.4.1 "up-to-date" check: the
// voter grants its vote only if the candidate's log is at least as
// up-to-date as its own, comparing last-log-entry term first, then length.
func wouldGrantVote(candidateLastTerm, candidateLogLen, voterLastTerm, voterLogLen int) bool {
	if candidateLastTerm != voterLastTerm {
		return candidateLastTerm > voterLastTerm
	}
	return candidateLogLen >= voterLogLen
}

func demoElectionRestriction() {
	fmt.Println()
	fmt.Println("=== Part 2: Section 5.4.1 election restriction (note section 2) ===")

	// Lecture 7, section 1's counter-example after the dust settles:
	//   Server 1 (revived): log [...,5,6,7]  - last term 7, length say 7.
	//   Server 2 & 3:        log [...,5,8]   - last term 8, length say 6.
	// "Longest log wins" would (wrongly) let server 1 become leader.
	// Section 5.4.1's actual rule must deny server 1 the vote.

	type scenario struct {
		name                                   string
		candTerm, candLen, voterTerm, voterLen int
		wantGrant                              bool
	}

	scenarios := []scenario{
		{
			name:     "Server 1 (longest log, stale term 7) requests vote from Server 2 (term 8)",
			candTerm: 7, candLen: 7,
			voterTerm: 8, voterLen: 6,
			wantGrant: false, // MUST be denied - this is the whole point of section 2
		},
		{
			name:     "Server 2 (term 8) requests vote from Server 3 (term 8, same length)",
			candTerm: 8, candLen: 6,
			voterTerm: 8, voterLen: 6,
			wantGrant: true, // equal term, equal-or-greater length -> grant
		},
		{
			name:     "Candidate with equal term but SHORTER log requests vote",
			candTerm: 8, candLen: 5,
			voterTerm: 8, voterLen: 6,
			wantGrant: false, // equal term, but candidate's log is shorter -> deny
		},
	}

	for _, s := range scenarios {
		got := wouldGrantVote(s.candTerm, s.candLen, s.voterTerm, s.voterLen)
		status := "OK"
		if got != s.wantGrant {
			status = "MISMATCH"
		}
		fmt.Printf("[%s] %s -> grant=%v (expected %v)\n", status, s.name, got, s.wantGrant)
	}
}

func main() {
	demoNextIndexBacktrack()
	demoElectionRestriction()
}
