// Lecture2-webcrawler-concurrent-mutex.go
//
// DEMO FILE — the "shared-memory + locks" concurrent crawler from ~41:26-1:11:21
// of Lecture 2 (RPC and Threads). Same web-crawl problem as the serial version,
// but now every recursive call runs in its own goroutine, and the shared
// `fetched` map is protected by a sync.Mutex so concurrent goroutines can't
// race on the classic "check-then-set" bug Morris walks through at ~43:53-46:07.
//
// Two variants are included:
//   - ConcurrentMutexBroken: the lock REMOVED, reproducing the race the
//     lecture deliberately triggers (~1:04:05) to show the race detector catch it.
//   - ConcurrentMutex: the correct, locked version.
//
// Run the correct version with `go run -race` (after wiring up main() and a
// real/fake Fetcher) to see Go's built-in race detector stay silent, and the
// broken version to see it report the exact race: a read at the "already
// fetched?" check line with no intervening lock against the write at the
// "mark fetched" line — the same diagnostic Morris shows on screen at ~1:06:19.

package crawler

import (
	"fmt"
	"sync"
)

// fetchState groups the lock and the map it protects. Per the lecture
// (~46:43-47:53): Go attaches NO special meaning to this grouping — the
// association between `mu` and `fetched` exists only in the programmer's
// head. `f.mu.Lock()` acquires the lock object and nothing else; it is the
// programmer's job to make sure every piece of code touching `f.fetched`
// does so only while holding `f.mu`.
type fetchState struct {
	mu      sync.Mutex
	fetched map[string]bool
}

func makeState() *fetchState {
	f := &fetchState{}
	f.fetched = make(map[string]bool)
	return f
}

// ConcurrentMutex is the correct, locked version.
func ConcurrentMutex(url string, fetcher Fetcher, f *fetchState) {
	f.mu.Lock()
	already := f.fetched[url]
	f.fetched[url] = true
	f.mu.Unlock()
	// Lines above are the "atomic" check-and-set the lecture insists on:
	// read the current table contents and update them without any other
	// goroutine interleaving in between (~45:33-45:57).

	if already {
		return
	}

	_, urls, err := fetcher.Fetch(url)
	if err != nil {
		return
	}

	var wg sync.WaitGroup
	for _, u := range urls {
		wg.Add(1) // one Add() per goroutine launched (~51:33-52:07)
		go func(u string) {
			defer wg.Done() // defer => Done() runs even if this goroutine panics (~53:06-53:34)
			ConcurrentMutex(u, fetcher, f)
		}(u) // <-- u passed as an ARGUMENT, not captured from the loop variable.
		// Lecture's own closure-variable bug (~56:01-1:00:24): the for-loop's
		// `u` is ONE variable, overwritten on every iteration. A closure that
		// referenced `u` directly (instead of taking it as a parameter) would
		// have every launched goroutine see whatever `u` happens to be by the
		// time it actually runs — usually the LAST url in the list, not the
		// one that was current when the goroutine was created. Passing u as an
		// argument forces Go to copy its current value into the goroutine's own
		// stack frame at launch time.
	}
	wg.Wait() // blocks until every child goroutine's wg.Done() has run (~1:03:24-1:03:49)
}

func CrawlMutex(url string, fetcher Fetcher) {
	f := makeState()
	ConcurrentMutex(url, fetcher, f)
}

// ConcurrentMutexBroken is ConcurrentMutex with the lock removed — reproduces
// the race Morris demonstrates live at ~1:04:05-1:07:10. On the lecture's own
// 5-URL test graph the race almost never manifests (too few instructions,
// too short a window — see "First-principles breakdown" in the unit note),
// but `go run -race` still flags it deterministically by instrumenting every
// memory access, not by observing an actual bad interleaving.
func ConcurrentMutexBroken(url string, fetcher Fetcher, f *fetchState) {
	already := f.fetched[url] // UNSYNCHRONIZED read
	f.fetched[url] = true     // UNSYNCHRONIZED write — race detector flags this pair

	if already {
		return
	}

	_, urls, err := fetcher.Fetch(url)
	if err != nil {
		return
	}

	var wg sync.WaitGroup
	for _, u := range urls {
		wg.Add(1)
		go func(u string) {
			defer wg.Done()
			ConcurrentMutexBroken(u, fetcher, f)
		}(u)
	}
	wg.Wait()
}

// --- Hand-trace of the race condition (no Go runtime needed) -------------
// Suppose URL "X" is linked from two different pages, so two goroutines G1
// and G2 both reach ConcurrentMutexBroken("X", ...) at roughly the same time:
//   G1: reads f.fetched["X"] -> false          (already = false)
//   G2: reads f.fetched["X"] -> false          (already = false)   <- BOTH see false
//   G1: writes f.fetched["X"] = true
//   G2: writes f.fetched["X"] = true           (redundant, harmless by itself)
//   G1: already was false -> proceeds to fetcher.Fetch("X")
//   G2: already was false -> ALSO proceeds to fetcher.Fetch("X")   <- BUG: fetched twice
// With the mutex (ConcurrentMutex), G2's Lock() call blocks until G1's
// Unlock() completes, so G2's read of f.fetched["X"] is guaranteed to see
// G1's write (true) — exactly the "make lines read+write atomic" goal the
// lecture describes at ~27:05-27:13 and ~45:33-45:57.
