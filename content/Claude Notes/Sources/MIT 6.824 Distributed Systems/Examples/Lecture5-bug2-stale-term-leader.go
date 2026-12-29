// Lecture 5 worked example — Bug 2: the stale-term leader bug.
//
// DELIBERATELY MINIMAL, SIMULATED reproduction of the bug Fabian walks
// through at ~53:37-59:01 in the lecture: a candidate starts an election at
// term T, releases its lock while its vote-request RPCs are in flight (the
// correct fix from Bug 1), but then becomes leader purely based on "did I
// get a majority of votes" WITHOUT re-checking that it is still a candidate
// AND still on the same term it started the election for. In between, some
// other event (here: granting a vote to a different, higher-term candidate)
// can bump its currentTerm and/or revert it to follower — and the buggy
// code still makes it leader of the WRONG (current, not won) term.
//
// This is NOT the real lab's Raft code — it is a minimal simulation whose
// only job is to deterministically reproduce the race and show the fix.
//
// Run it:  go run Lecture5-bug2-stale-term-leader.go
package main

import (
	"fmt"
	"sync"
)

type Role int

const (
	Follower Role = iota
	Candidate
	Leader
)

func (r Role) String() string {
	switch r {
	case Follower:
		return "Follower"
	case Candidate:
		return "Candidate"
	case Leader:
		return "Leader"
	}
	return "?"
}

type Server struct {
	mu          sync.Mutex
	id          int
	role        Role
	currentTerm int
}

// grantHigherTermVote simulates this server receiving a RequestVote RPC
// from a DIFFERENT candidate at a higher term, and correctly granting it
// per the Raft spec: update currentTerm, revert to follower — regardless of
// what this server was doing before (even mid-election), exactly as
// described at ~56:18-56:43 ("what server 0 should do... set its current
// term to that term... and also revert itself to a follower").
func (s *Server) grantHigherTermVote(higherTerm int) {
	s.mu.Lock()
	defer s.mu.Unlock()
	if higherTerm > s.currentTerm {
		s.currentTerm = higherTerm
		s.role = Follower
	}
}

// ---- BUGGY VERSION: becomes leader with no re-check -----------------------

// BuggyAttemptElection starts an election at the server's current term,
// simulates the vote-tallying delay (during which grantHigherTermVote may
// run concurrently and change s.role/s.currentTerm), and then UNCONDITIONALLY
// transitions to Leader once a majority is tallied — exactly the bug at
// ~56:49 ("although it really got enough votes on term 1, it made itself a
// leader on term 2").
func (s *Server) BuggyAttemptElection(majorityGranted <-chan bool, electionStarted chan<- struct{}) {
	s.mu.Lock()
	s.role = Candidate
	s.currentTerm++
	savedTerm := s.currentTerm
	s.mu.Unlock()

	fmt.Printf("server %d: (buggy) attempting election at term %d\n", s.id, savedTerm)
	close(electionStarted) // signal the test driver that the election has officially started at savedTerm

	won := <-majorityGranted // simulates waiting for delayed vote replies to tally to a majority

	s.mu.Lock()
	defer s.mu.Unlock()
	if won {
		// BUG: no check that s.role is still Candidate or that s.currentTerm
		// still equals savedTerm. Whatever currentTerm is RIGHT NOW is what
		// gets used — even though it may have been bumped by a concurrent
		// grantHigherTermVote call while we were waiting.
		s.role = Leader
		fmt.Printf("server %d: (buggy) BECAME LEADER at term %d (started election at term %d!)\n",
			s.id, s.currentTerm, savedTerm)
	}
}

// ---- FIXED VERSION: re-validate role AND term before becoming leader -----

// FixedAttemptElection applies the lecture's fix (~57:45-58:14): before
// transitioning to leader, re-check UNDER THE LOCK that this server is
// still a candidate AND still on the exact term it started this election
// for. The Q&A at ~58:22-58:54 establishes that checking term alone is
// sufficient, but this checks both for clarity.
func (s *Server) FixedAttemptElection(majorityGranted <-chan bool, electionStarted chan<- struct{}) {
	s.mu.Lock()
	s.role = Candidate
	s.currentTerm++
	savedTerm := s.currentTerm
	s.mu.Unlock()

	fmt.Printf("server %d: (fixed) attempting election at term %d\n", s.id, savedTerm)
	close(electionStarted) // signal the test driver that the election has officially started at savedTerm

	won := <-majorityGranted

	s.mu.Lock()
	defer s.mu.Unlock()
	if !won {
		return
	}
	if s.role != Candidate || s.currentTerm != savedTerm {
		// The fix: abort. We are no longer the candidate we were when we
		// started this election, or our term has moved on — the majority
		// we won belongs to a stale election, not our current state.
		fmt.Printf("server %d: (fixed) majority won for term %d, but now role=%v term=%d — NOT becoming leader\n",
			s.id, savedTerm, s.role, s.currentTerm)
		return
	}
	s.role = Leader
	fmt.Printf("server %d: (fixed) became leader at term %d\n", s.id, s.currentTerm)
}

func main() {
	majority := make(chan bool, 1)

	fmt.Println("=== Buggy version ===")
	buggy := &Server{id: 0, currentTerm: 0}
	done := make(chan struct{})
	started := make(chan struct{})
	go func() {
		buggy.BuggyAttemptElection(majority, started)
		close(done)
	}()
	<-started // deterministically wait until the election has started (term incremented) before interleaving
	// Simulate the interleaving from the lecture: while server 0's votes are
	// "in flight," server 1 (not modeled as its own goroutine here, just the
	// effect of it) grants server 0 a higher-term vote request from a
	// DIFFERENT candidate, bumping server 0's term and reverting it to
	// follower before its own majority tally arrives.
	buggy.grantHigherTermVote(2)
	majority <- true // server 0's delayed majority finally arrives
	<-done
	fmt.Printf("final state: role=%v currentTerm=%d (bug: became Leader at term 2, not the term-1 election it won)\n\n",
		buggy.role, buggy.currentTerm)

	fmt.Println("=== Fixed version (same interleaving) ===")
	majority2 := make(chan bool, 1)
	fixed := &Server{id: 0, currentTerm: 0}
	done2 := make(chan struct{})
	started2 := make(chan struct{})
	go func() {
		fixed.FixedAttemptElection(majority2, started2)
		close(done2)
	}()
	<-started2
	fixed.grantHigherTermVote(2)
	majority2 <- true
	<-done2
	fmt.Printf("final state: role=%v currentTerm=%d (fix: correctly refused to become leader of the wrong term)\n",
		fixed.role, fixed.currentTerm)
}
