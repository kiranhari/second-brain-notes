// Lecture2-webcrawler-serial.go
//
// DEMO FILE — illustrates the "serial crawler" Robert Morris walks through at
// ~38:40-41:26 in Lecture 2 (RPC and Threads). This is the baseline, non-concurrent
// version: a plain depth-first search over the web graph, with one shared
// "fetched" map (passed by reference, since a Go map is itself a pointer to
// heap data) used to avoid re-fetching a URL and to avoid infinite loops on
// cyclic page graphs.
//
// Deliberately NOT concurrent — this is the "why doesn't this scale" starting
// point before Lecture2-webcrawler-concurrent-mutex.go and
// Lecture2-webcrawler-concurrent-channels.go add goroutines on top of it.
//
// Not wired up to a real HTTP fetcher — Fetcher is the same interface the
// course's own crawler.go tutorial code uses, so you can drop in a fake/mock
// fetcher for testing without hitting the real network.

package crawler

import "fmt"

// Fetcher returns the body of a URL and a slice of URLs found on that page.
type Fetcher interface {
	Fetch(url string) (body string, urls []string, err error)
}

// Serial performs a depth-first crawl of the web graph starting at url.
// `fetched` is shared by every recursive call (passed by reference, since
// map is a reference type in Go) so that:
//  1. a URL is never fetched twice, and
//  2. cycles in the page graph terminate instead of recursing forever.
func Serial(url string, fetcher Fetcher, fetched map[string]bool) {
	if fetched[url] {
		return
	}
	fetched[url] = true

	body, urls, err := fetcher.Fetch(url)
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Printf("found: %s %q\n", url, body)

	for _, u := range urls {
		// Recursive call — each call shares the SAME fetched map (a pointer
		// under the hood), not a copy, which is exactly why this works at
		// all: the outer call must see every URL fetched by its children.
		Serial(u, fetcher, fetched)
	}
}

// --- Hand-trace (sanity check, no Go runtime needed) ---------------------
// Using the lecture's own worked example (crawler.go's fakeFetcher), the graph is:
//   "https://golang.org/"      -> ["https://golang.org/pkg/", "https://golang.org/cmd/"]
//   "https://golang.org/pkg/"  -> ["https://golang.org/", "https://golang.org/cmd/",
//                                  "https://golang.org/pkg/fmt/", "https://golang.org/pkg/os/"]
//   "https://golang.org/cmd/"  -> []
//   "https://golang.org/pkg/fmt/" -> []
//   "https://golang.org/pkg/os/"  -> []
//
// Serial("https://golang.org/", fetcher, map[string]bool{}):
//   1. fetched[""/"golang.org/"] is false -> mark true, fetch it.
//      prints "found: https://golang.org/ ..."
//      urls = [pkg/, cmd/]
//   2. recurse into pkg/: not fetched -> mark true, fetch, prints it.
//      urls = [golang.org/, cmd/, pkg/fmt/, pkg/os/]
//        a. recurse golang.org/ -> ALREADY fetched (step 1) -> return immediately (cycle avoided)
//        b. recurse cmd/ -> not fetched -> mark true, fetch, prints it, urls=[] -> done
//        c. recurse pkg/fmt/ -> not fetched -> mark true, fetch, prints it, urls=[] -> done
//        d. recurse pkg/os/  -> not fetched -> mark true, fetch, prints it, urls=[] -> done
//   3. back in step 1's loop, recurse into cmd/ -> ALREADY fetched (step 2b) -> return
// Final output: exactly 5 "found:" lines (golang.org/, pkg/, cmd/, pkg/fmt/, pkg/os/),
// each exactly once — matches what Morris shows running this code live at ~41:00-41:16
// ("five lines, five different web pages are fetched").
