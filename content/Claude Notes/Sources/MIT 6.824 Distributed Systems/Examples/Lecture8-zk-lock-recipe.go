// Lecture8-zk-lock-recipe.go
//
// NOTE ON PROVENANCE: this file is a commented pseudocode/Go sketch of the
// classic ZooKeeper distributed-lock "recipe" built from SEQUENTIAL EPHEMERAL
// znodes plus WATCHES. Lecture 8's own recording (as fetched and transcribed
// for this vault) ends before it reaches this specific recipe by name -- it
// never says the words "ephemeral," "sequential," or "lock recipe" out loud.
// This file is included because:
//   (a) the task this note was built for explicitly asks for it, and
//   (b) it is the single most famous application of exactly the primitives
//       the lecture DOES cover in detail: znodes, watches, and the ordering
//       guarantee that a watch notification is delivered before any read
//       result that reflects a later point in the log.
// Source for the mechanism itself: the ZooKeeper paper (Hunt, Konar,
// Junqueira, Reed, USENIX ATC 2010), Section 2.4 "Simple locks," and the
// community recipes documented at zookeeper.apache.org/doc/current/recipes.html.
// Treat this as supplementary, well-established ZooKeeper knowledge layered
// on top of this lecture's material -- not a transcript-sourced claim.
//
// THE CORE IDEA
// --------------
// Naive distributed lock: every client that wants the lock tries to create
// the same znode (e.g. /locks/mylock/lock). Whoever succeeds holds the lock;
// everyone else's create() fails, and they must poll/retry. This has the
// classic "thundering herd" problem: every waiter wakes up and retries on
// every single unlock, even though at most one of them will actually get in.
//
// Better idea (this file): every client creates its OWN znode under the
// lock's directory, using two special ZooKeeper create flags:
//   - SEQUENTIAL: ZooKeeper appends a monotonically increasing, unique
//     suffix to the name you asked for (e.g. "lock-" -> "lock-0000000007").
//     This gives every waiter a globally agreed, totally ordered ticket
//     number for free, with no extra coordination.
//   - EPHEMERAL:  the znode is automatically deleted by ZooKeeper the moment
//     the creating client's session ends (crash, disconnect, explicit close).
//     This is what makes the lock "self-releasing" on client failure --
//     exactly the fault-tolerance property a plain mutex can't offer across
//     a distributed system.
//
// A client holds the lock if and only if its own sequential znode has the
// LOWEST sequence number among all znodes currently in the lock directory.
// Everyone else watches ONLY the znode immediately below their own in
// sequence order -- not the whole directory -- which means a given unlock
// wakes up at most ONE waiter, not the whole herd.

package zklockrecipe

import (
	"fmt"
	"sort"
	"strconv"
	"strings"
)

// ZKClient is a minimal interface standing in for a real ZooKeeper client
// (e.g. go-zookeeper/zk, or Apache Curator's InterProcessMutex in Java,
// which implements exactly this recipe for you -- in real code, prefer a
// battle-tested library like Curator over hand-rolling this).
type ZKClient interface {
	// CreateSequentialEphemeral creates a znode under parentPath with the
	// given name prefix, flagged SEQUENTIAL + EPHEMERAL, and returns the
	// full path actually created (e.g. "/locks/mylock/lock-0000000007").
	CreateSequentialEphemeral(parentPath, namePrefix string) (fullPath string, err error)

	// Children lists the current child znode names directly under parentPath
	// (not full paths), unsorted.
	Children(parentPath string) (names []string, err error)

	// Delete removes the znode at the given full path (used for a clean,
	// explicit unlock in addition to the automatic ephemeral cleanup).
	Delete(fullPath string) error

	// ExistsWatch checks whether fullPath currently exists and, if it does,
	// registers a watch that fires exactly once, the next time that znode
	// is deleted or otherwise changes. The lecture's own "ready file"
	// example (Part 4 of the main note) relies on this exact primitive and
	// its ordering guarantee: the watch fires at the correct point relative
	// to this client's own subsequent reads.
	ExistsWatch(fullPath string) (exists bool, watch <-chan struct{}, err error)
}

const lockDir = "/locks/mylock"
const nodePrefix = "lock-"

// Lock acquires the distributed lock, blocking until it succeeds.
// It returns the full path of this client's own lock znode, which the
// caller must hold onto and pass to Unlock later.
func Lock(zk ZKClient) (myNodePath string, err error) {
	// Step 1: announce intent to acquire the lock by creating our own
	// sequential + ephemeral ticket. ZooKeeper assigns the sequence number;
	// we don't pick it, and we don't need any extra coordination to avoid
	// collisions -- ZooKeeper's own single, ordered log (Zab) is what makes
	// "give me the next sequence number" safe even with many concurrent
	// clients racing to create under the same parent.
	myNodePath, err = zk.CreateSequentialEphemeral(lockDir, nodePrefix)
	if err != nil {
		return "", fmt.Errorf("failed to create lock ticket: %w", err)
	}
	mySeq := sequenceSuffix(myNodePath)

	for {
		// Step 2: list all current waiters and sort by sequence number.
		// This list changes over time (people acquire and release the
		// lock), so we re-read it on every loop iteration rather than
		// caching it.
		children, err := zk.Children(lockDir)
		if err != nil {
			return myNodePath, fmt.Errorf("failed to list lock dir: %w", err)
		}
		sort.Strings(children) // "lock-0000000001" < "lock-0000000002" lexicographically, by construction

		// Step 3: are we the lowest sequence number? If so, we hold the lock.
		if children[0] == lastSegment(myNodePath) {
			return myNodePath, nil
		}

		// Step 4: we are NOT the lowest. Find the waiter immediately ahead
		// of us in line (the one with the largest sequence number that is
		// still smaller than ours) and watch ONLY that znode -- this is the
		// crucial anti-herd-effect trick. If we watched every znode in the
		// directory, every single release would wake up every single
		// waiter, all of whom would re-list the directory and re-check,
		// even though at most one of them (the new lowest) actually cares.
		// Watching only our immediate predecessor means exactly one waiter
		// wakes up per release: the one who is now next in line.
		predecessor := findPredecessor(children, mySeq)
		predecessorPath := lockDir + "/" + predecessor

		exists, watch, err := zk.ExistsWatch(predecessorPath)
		if err != nil {
			return myNodePath, fmt.Errorf("failed to watch predecessor: %w", err)
		}
		if !exists {
			// Our predecessor's znode is already gone (it released, or its
			// session died and ZooKeeper cleaned it up automatically via
			// the EPHEMERAL flag) -- loop around and recheck immediately;
			// we might already be the new lowest.
			continue
		}

		// Block until ZooKeeper notifies us that our predecessor's znode
		// was deleted. This is the exact watch-ordering guarantee the main
		// note's Part 4 describes for the "ready file" example: the
		// notification is guaranteed to arrive before any read result that
		// reflects a later point in the log, so we never miss a release.
		<-watch

		// Loop back to step 2: re-list, re-check, possibly watch a new
		// (closer) predecessor if ours is STILL not gone for some reason,
		// or acquire the lock if we're now the lowest.
	}
}

// Unlock releases the lock by deleting this client's own ticket znode.
// Note: even if the caller crashes WITHOUT calling Unlock, ZooKeeper's
// EPHEMERAL flag guarantees the znode is removed automatically once the
// client's session is detected as dead -- this is the fault-tolerance
// property that makes this recipe safe to use for real distributed locks,
// unlike a plain in-memory mutex which has no notion of "the lock holder's
// process died, release it for them."
func Unlock(zk ZKClient, myNodePath string) error {
	return zk.Delete(myNodePath)
}

// --- helpers -----------------------------------------------------------

// sequenceSuffix extracts the numeric sequence suffix ZooKeeper appended,
// e.g. "/locks/mylock/lock-0000000007" -> 7.
func sequenceSuffix(fullPath string) int {
	last := lastSegment(fullPath)
	numPart := strings.TrimPrefix(last, nodePrefix)
	n, _ := strconv.Atoi(numPart)
	return n
}

func lastSegment(fullPath string) string {
	parts := strings.Split(fullPath, "/")
	return parts[len(parts)-1]
}

// findPredecessor returns the name (not full path) of the waiter with the
// largest sequence number that is still smaller than mySeq -- i.e. the
// znode directly "in front of" us in line.
func findPredecessor(sortedChildren []string, mySeq int) string {
	best := ""
	bestSeq := -1
	for _, c := range sortedChildren {
		s := sequenceSuffix(c)
		if s < mySeq && s > bestSeq {
			best = c
			bestSeq = s
		}
	}
	return best
}

// --- sketch of leader election built on the SAME primitives ------------
//
// Leader election is the same recipe with one line changed: instead of
// "block until I am the lowest," a client that successfully becomes lowest
// simply acts as leader (and every other client, instead of trying to
// acquire exclusive access to a resource, just watches its predecessor the
// same way, and whichever one becomes lowest next becomes the new leader
// when the current leader's ephemeral znode disappears on crash/disconnect).
// A barrier (all N clients must arrive before any proceeds) is a third,
// closely related variant: each client creates its own ephemeral znode
// under a barrier directory and then watches the DIRECTORY (not just a
// predecessor) until it contains N children, then proceeds -- the one case
// in the standard recipes where watching the whole directory, not just one
// predecessor, is actually the right call, since every waiter genuinely
// does need to know about every other arrival, not just the one ahead of it.
