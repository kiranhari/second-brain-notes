// Lecture 5 worked example — Bug 1: holding a lock across an RPC call.
//
// This is a DELIBERATELY MINIMAL, SIMULATED (no real network) reproduction of
// the deadlock Fabian walks through at ~46:13-52:42 in the lecture: two Raft
// peers simultaneously send each other a RequestVote RPC, and if each peer
// holds its own mutex for the entire duration of its outgoing RPC call, the
// two peers' incoming RPC *handlers* can never acquire the lock they need to
// even start processing the other side's request — classic circular wait.
//
// This is NOT the real lab's RPC code (real Raft uses labrpc/net/rpc) — it
// simulates "sending an RPC" with a function call across goroutines plus a
// channel, just enough to reproduce the locking mistake and its fix.
//
// Run it:  go run Lecture5-bug1-lock-across-rpc.go
package main

import (
	"fmt"
	"sync"
	"time"
)

// ---- Shared simulated "server" state -------------------------------------

type Peer struct {
	mu          sync.Mutex
	id          int
	other       *Peer // the one other peer in this toy 2-server cluster
	currentTerm int
}

// handleRequestVote simulates the RPC HANDLER that runs on the RECEIVING
// side. In the real lecture example, this is the function invoked when
// another server's RequestVote RPC arrives. It must acquire the lock to
// safely read/update currentTerm.
func (p *Peer) handleRequestVote(callerTerm int) (granted bool) {
	p.mu.Lock()
	defer p.mu.Unlock()
	if callerTerm > p.currentTerm {
		p.currentTerm = callerTerm
	}
	return true
}

// ---- BUGGY VERSION: lock held across the simulated RPC call --------------

// BuggyCallRequestVote acquires the lock BEFORE making the simulated RPC
// call and does not release it until the function returns (defer at the
// top) — exactly the mistake described at ~49:57 in the lecture ("the reason
// that we're deadlocking is because we're holding this lock through our RPC
// calls").
func (p *Peer) BuggyCallRequestVote(done chan<- string) {
	p.mu.Lock()
	defer p.mu.Unlock() // lock is held for the ENTIRE function, including the "RPC"

	term := p.currentTerm
	fmt.Printf("server %d: (buggy) sending RequestVote to server %d\n", p.id, p.other.id)

	// Simulate the blocking network call: this calls into the OTHER peer's
	// handler, which itself needs to Lock() that peer's mutex. If the other
	// peer is doing the exact same thing to us at the same time, neither
	// handler can ever acquire its lock, because each peer's own outgoing
	// call is holding it. That's the deadlock.
	granted := p.other.handleRequestVote(term)

	done <- fmt.Sprintf("server %d: got reply, granted=%v", p.id, granted)
}

// RunBuggyDeadlock reproduces the deadlock. It will hang forever (or trigger
// Go's own deadlock detector if nothing else is runnable) exactly like the
// real lecture demo — left here for reference, NOT called from main(),
// since it never returns.
func RunBuggyDeadlock() {
	a := &Peer{id: 0, currentTerm: 1}
	b := &Peer{id: 1, currentTerm: 1}
	a.other, b.other = b, a

	done := make(chan string, 2)
	go a.BuggyCallRequestVote(done)
	go b.BuggyCallRequestVote(done)

	// Both goroutines above will block forever: each is waiting inside
	// handleRequestVote() for the OTHER peer's mutex, which that peer is
	// holding for the duration of ITS OWN outgoing call. Nothing below this
	// line will ever print.
	fmt.Println(<-done)
	fmt.Println(<-done)
}

// ---- FIXED VERSION: unlock before the RPC call, relock only if needed ----

// FixedCallRequestVote applies the lecture's actual fix (~51:21-52:10):
// read the term under the lock, release the lock BEFORE performing the
// (simulated) RPC call, and only reacquire the lock afterward if the reply
// needs to be processed against shared state.
func (p *Peer) FixedCallRequestVote(done chan<- string) {
	p.mu.Lock()
	term := p.currentTerm
	p.mu.Unlock() // <-- the fix: release before the blocking call

	fmt.Printf("server %d: (fixed) sending RequestVote to server %d\n", p.id, p.other.id)
	granted := p.other.handleRequestVote(term) // handler can now acquire its own lock freely

	// Re-acquire only if we need to process the reply against shared state.
	p.mu.Lock()
	// (nothing to update in this minimal example, but this is where a real
	// implementation would tally votes, check the term, etc.)
	p.mu.Unlock()

	done <- fmt.Sprintf("server %d: got reply, granted=%v", p.id, granted)
}

func RunFixedVersion() {
	a := &Peer{id: 0, currentTerm: 1}
	b := &Peer{id: 1, currentTerm: 1}
	a.other, b.other = b, a

	done := make(chan string, 2)
	go a.FixedCallRequestVote(done)
	go b.FixedCallRequestVote(done)

	// Both complete cleanly because neither handler is ever blocked waiting
	// for a lock the caller is holding across the RPC.
	for i := 0; i < 2; i++ {
		select {
		case msg := <-done:
			fmt.Println(msg)
		case <-time.After(2 * time.Second):
			fmt.Println("unexpected: fixed version should not hang")
		}
	}
}

func main() {
	fmt.Println("=== Fixed version (lock released before the RPC call) ===")
	RunFixedVersion()

	fmt.Println()
	fmt.Println("RunBuggyDeadlock() is intentionally NOT called here — it")
	fmt.Println("reproduces the lecture's deadlock and would hang forever.")
	fmt.Println("Read its source above, or call it yourself to see Go's")
	fmt.Println("deadlock detector fire (if both goroutines are the only")
	fmt.Println("runnable work), matching the lecture's ~48:26 demo.")
}
