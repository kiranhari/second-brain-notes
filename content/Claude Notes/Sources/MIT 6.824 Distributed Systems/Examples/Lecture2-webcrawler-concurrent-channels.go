// Lecture2-webcrawler-concurrent-channels.go
//
// DEMO FILE — the third crawler style from ~1:11:21-1:20:21 of Lecture 2
// (RPC and Threads): no shared memory, no locks at all. One master
// goroutine owns the `fetched` map privately; worker goroutines never touch
// it, and never talk to each other — they only ever send their result back
// to the master over a single shared channel. This is Go's "share memory by
// communicating" style (see the unit note's community-research section).

package crawler

// worker fetches one URL and reports the URLs it found back to the master
// over ch. It touches no shared state at all — note there is no `fetched`
// map reference anywhere in this function.
func worker(url string, ch chan []string, fetcher Fetcher) {
	_, urls, err := fetcher.Fetch(url)
	if err != nil {
		ch <- []string{}
	} else {
		ch <- urls
	}
}

// master owns the only copy of `fetched` — entirely private to this
// goroutine, so it never needs a lock. It tracks `n`, the number of
// workers it has started but not yet heard back from; when n drops to
// zero, every worker has reported in and the crawl is complete.
func master(ch chan []string, fetcher Fetcher) {
	n := 1 // one outstanding worker: the seed URL fired off by ConcurrentChannel below
	fetched := make(map[string]bool)
	for urls := range ch { // blocks here until SOME worker sends on ch (~1:13:07-1:13:24)
		for _, u := range urls {
			if !fetched[u] {
				fetched[u] = true
				n += 1
				go worker(u, ch, fetcher) // only the master ever launches workers
			}
		}
		n -= 1
		if n == 0 {
			break // every worker has reported back; crawl is done (~1:16:00-1:16:32)
		}
	}
}

// ConcurrentChannel kicks the whole thing off: since master's loop (above)
// immediately tries to read from ch, something has to be in the channel
// first, or that read would block forever (~1:17:12-1:17:44). A tiny
// goroutine seeds the channel with the starting URL wrapped in a one-element
// slice, then master takes over.
func ConcurrentChannel(url string, fetcher Fetcher) {
	ch := make(chan []string)
	go func() {
		ch <- []string{url}
	}()
	master(ch, fetcher)
}

// --- Hand-trace (no Go runtime needed) ------------------------------------
// ConcurrentChannel("A", fetcher) where A -> [B, C], B -> [], C -> []:
//   1. seed goroutine sends []string{"A"} on ch.
//   2. master: n=1, fetched={}. Reads {"A"} off ch.
//        - u="A": not fetched -> fetched={"A"}, n=2, launch worker("A").
//        - n -= 1 -> n=1 (not zero, loop continues)
//   3. worker("A") fetches A, finds [B, C], sends []string{"B","C"} on ch.
//   4. master reads {"B","C"} off ch.
//        - u="B": not fetched -> fetched={"A","B"}, n=2, launch worker("B")
//        - u="C": not fetched -> fetched={"A","B","C"}, n=3, launch worker("C")
//        - n -= 1 -> n=2
//   5. worker("B") fetches B, finds [], sends []string{} on ch.
//      worker("C") fetches C, finds [], sends []string{} on ch.
//      (these two sends can arrive in either order — master processes
//      whichever lands on the channel first, same final result either way)
//   6. master reads {} (from B or C) -> inner loop does nothing -> n -= 1 -> n=1
//   7. master reads {} (from the other one) -> n -= 1 -> n=0 -> break.
// Every URL (A, B, C) fetched exactly once; no lock was ever needed because
// `fetched` is read and written only inside the single master goroutine.
