// Lecture4-output-rule-sim.go
//
// A small, self-contained simulation of the "output rule" timing problem
// from MIT 6.824 Lecture 4 (Primary-Backup Replication / VMware FT).
//
// This does NOT emulate VM instructions, memory, or interrupts — it isolates
// just the logical timing argument behind the output rule: a primary must not
// release output to a client until the backup has acknowledged the log entry
// that produced it, or a failover can expose the client to an impossible
// duplicate / inconsistent result (the "double-11" scenario from the lecture).
//
// Run with the output rule disabled (default) to reproduce the disaster;
// run with -outputRule to see the output rule prevent it.
//
//   go run Lecture4-output-rule-sim.go
//   go run Lecture4-output-rule-sim.go -outputRule
package main

import (
	"flag"
	"fmt"
	"math/rand"
	"sync"
	"time"
)

// logEntry models one event forwarded from primary to backup over the
// "logging channel" (lecture section 11/14): here, just an increment request.
type logEntry struct {
	reqID int
	value int // the value the primary computed, i.e. the output it wants to send
}

// counterService models the toy database server from lecture section 16:
// a single counter, replicated across primary and backup.
type counterService struct {
	mu    sync.Mutex
	value int
}

func (c *counterService) increment() int {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.value++
	return c.value
}

func main() {
	outputRule := flag.Bool("outputRule", false, "enforce the output rule before releasing output")
	dropLogEntry := flag.Bool("dropLog", true, "simulate the log entry for the crashing request being lost")
	flag.Parse()

	rand.Seed(time.Now().UnixNano())

	primary := &counterService{value: 10}
	backup := &counterService{value: 10}

	// loggingChannel stands in for the network link the primary uses to
	// forward inputs to the backup (lecture section 11).
	loggingChannel := make(chan logEntry, 10)
	ackChannel := make(chan int, 10) // backup -> primary acks, used only if outputRule is set

	var clientRepliesMu sync.Mutex
	var clientReplies []string

	reply := func(format string, args ...interface{}) {
		clientRepliesMu.Lock()
		defer clientRepliesMu.Unlock()
		clientReplies = append(clientReplies, fmt.Sprintf(format, args...))
	}

	fmt.Println("=== Lecture 4: Output Rule simulation ===")
	fmt.Printf("outputRule enforced: %v | log entry for the crashing request dropped: %v\n\n", *outputRule, *dropLogEntry)

	// --- Request 1: processed normally, primary "crashes" right after ---
	reqID := 1
	newVal := primary.increment()
	entry := logEntry{reqID: reqID, value: newVal}

	// Lecture section 16: the primary's VMM must forward the log entry
	// BEFORE releasing output, and (if outputRule is set) wait for the ack.
	logDelivered := !*dropLogEntry
	if logDelivered {
		loggingChannel <- entry
	} else {
		fmt.Println("[network] log entry for request 1 is LOST before reaching the backup")
	}

	if *outputRule {
		if !logDelivered {
			fmt.Println("[primary] output rule: no ack possible (log entry lost) -> output NEVER released")
			fmt.Println("[primary] (this is the safe outcome: client never sees a reply for request 1)")
		} else {
			// Backup receives the entry and acks it before primary releases output.
			received := <-loggingChannel
			fmt.Printf("[backup]  buffered log entry reqID=%d value=%d, sending ack\n", received.reqID, received.value)
			ackChannel <- received.reqID
			<-ackChannel
			reply("client sees reply to request %d: %d", reqID, newVal)
			fmt.Printf("[primary] output rule satisfied (backup acked) -> releasing reply %d to client\n", newVal)
		}
	} else {
		// No output rule: primary releases output immediately, regardless of
		// whether the backup has seen the log entry yet. This reproduces the
		// lecture's disaster scenario when the log entry is also lost.
		reply("client sees reply to request %d: %d", reqID, newVal)
		fmt.Printf("[primary] (no output rule) releasing reply %d to client immediately\n", newVal)
	}

	// --- "Primary crashes" here ---
	fmt.Println("\n[!] primary crashes now (fail-stop, per lecture section 2)")

	// --- Backup goes live (lecture section 12) ---
	fmt.Println("[backup]  stops seeing logging-channel traffic -> goes live")

	if !logDelivered && !*outputRule {
		// This is exactly the lecture's double-11 disaster: backup never saw
		// request 1, so when a second increment request arrives, it computes
		// the SAME "new" value the primary already returned, but for a
		// different logical request -- an answer no single, non-replicated
		// server could ever have produced.
		reqID2 := 2
		dupVal := backup.increment()
		reply("client sees reply to request %d: %d  <-- DUPLICATE of request %d's value, backup never processed request %d!", reqID2, dupVal, reqID, reqID)
		fmt.Printf("[backup]  processes request %d fresh (never knew about request %d) -> %d\n", reqID2, reqID, dupVal)
	} else if logDelivered {
		// Lecture section 18: backup must first consume/catch up on any
		// buffered-but-not-yet-executed log entries before it's safe to go
		// live. Doing so may re-produce the identical output -- a HARMLESS
		// duplicate, because (in the real system) TCP sequence numbers let
		// the client silently discard it. Here we just label it as such.
		fmt.Println("[backup]  catching up: re-applies buffered log entry before going live")
		dupVal := backup.increment()
		reply("client sees reply to request %d AGAIN: %d  (harmless duplicate -- real TCP stack would discard by sequence number)", reqID, dupVal)
	}

	fmt.Println("\n=== Client-visible replies, in order ===")
	for i, r := range clientReplies {
		fmt.Printf("%d. %s\n", i+1, r)
	}

	fmt.Println("\n=== Final state ===")
	fmt.Printf("primary.value (frozen at crash) = %d\n", primary.value)
	fmt.Printf("backup.value (now live)         = %d\n", backup.value)

	if !*outputRule && *dropLogEntry {
		fmt.Println("\n>>> Disaster reproduced: client observed an impossible duplicate/inconsistent sequence of replies.")
		fmt.Println(">>> Re-run with -outputRule to see this prevented.")
	} else if *outputRule {
		fmt.Println("\n>>> Output rule held: no impossible client-visible anomaly occurred (any duplicate is a safe, detectable repeat).")
	}
}
