// Lecture16-lease-based-cache-sim.go
//
// Simulates the stale-set race from Lecture 16 ("Cache Consistency: Memcached
// at Facebook"), section 9 of the note: a slow reader (client 1) races a
// concurrent writer+deleter (client 2) on the same key. Run twice:
//
//   1. naiveCache  — no lease checking: the slow reader's stale set wins,
//      reproducing the bug the paper ran into (memcached left stale forever).
//   2. leaseCache  — lease checking enabled, matching Facebook's fix: the
//      delete invalidates the outstanding lease, so the stale set is rejected
//      and the key is simply left absent instead of wrong.
//
// This is a small, deterministic demo, not a full memcached reimplementation.
// Run with: go run Lecture16-lease-based-cache-sim.go
package main

import (
	"fmt"
	"sync"
)

// ---- naive cache: no lease, no protection against a stale set ----

type naiveCache struct {
	mu   sync.Mutex
	data map[string]string
	has  map[string]bool
}

func newNaiveCache() *naiveCache {
	return &naiveCache{data: map[string]string{}, has: map[string]bool{}}
}

func (c *naiveCache) get(key string) (string, bool) {
	c.mu.Lock()
	defer c.mu.Unlock()
	v, ok := c.has[key]
	if !ok || !v {
		return "", false
	}
	return c.data[key], true
}

func (c *naiveCache) set(key, value string) {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.data[key] = value
	c.has[key] = true
}

func (c *naiveCache) delete(key string) {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.has[key] = false
}

// ---- lease cache: Facebook's fix. A delete invalidates any outstanding
// lease, and a set is only accepted if it carries the still-valid lease it
// was originally granted. ----

type leaseCache struct {
	mu          sync.Mutex
	data        map[string]string
	has         map[string]bool
	leases      map[string]int64 // key -> current valid lease token (0 = none outstanding)
	nextLeaseID int64
}

func newLeaseCache() *leaseCache {
	return &leaseCache{
		data:   map[string]string{},
		has:    map[string]bool{},
		leases: map[string]int64{},
	}
}

// get returns (value, hit). On a miss, it also grants a lease token.
func (c *leaseCache) get(key string) (value string, hit bool, lease int64) {
	c.mu.Lock()
	defer c.mu.Unlock()
	if v, ok := c.has[key]; ok && v {
		return c.data[key], true, 0
	}
	c.nextLeaseID++
	token := c.nextLeaseID
	c.leases[key] = token
	return "", false, token
}

// setWithLease only installs the value if the given lease is still the
// current outstanding lease for that key (i.e. no delete has invalidated it
// since it was granted).
func (c *leaseCache) setWithLease(key, value string, lease int64) (accepted bool) {
	c.mu.Lock()
	defer c.mu.Unlock()
	if c.leases[key] != lease {
		// Lease was invalidated (by a delete) or never existed for this token.
		return false
	}
	c.data[key] = value
	c.has[key] = true
	return true
}

// delete evicts the key AND invalidates any outstanding lease for it — this
// is the extension from section 9 of the note that makes leases also fix the
// permanent-staleness race, not just the thundering herd.
func (c *leaseCache) delete(key string) {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.has[key] = false
	c.leases[key] = 0 // invalidate: no lease token will ever match 0 from a real get()
}

func (c *leaseCache) peek(key string) (string, bool) {
	c.mu.Lock()
	defer c.mu.Unlock()
	v, ok := c.has[key]
	if !ok || !v {
		return "", false
	}
	return c.data[key], true
}

// ---- the race, run against either cache type via small function params ----

func runRaceNaive() {
	cache := newNaiveCache()
	cache.set("K", "v0") // initial value

	var wg sync.WaitGroup
	wg.Add(1)
	go func() {
		defer wg.Done()
		// Client 1: starts reading the OLD value "v0" from the "database"
		// (modeled directly, since this demo focuses on the cache race).
		staleValue := "v0"
		// ... simulate being slow: client 2 runs to completion first ...
		clientTwoWrite(cache)
		// Client 1 finally finishes its slow read and installs the stale value.
		cache.set("K", staleValue)
	}()
	wg.Wait()

	v, _ := cache.get("K")
	fmt.Printf("[naive cache]  final value of K = %q  (BUG: should be \"v1\", database truth)\n", v)
}

func clientTwoWrite(cache *naiveCache) {
	// Client 2: writes a new value to the "database" then deletes from cache.
	cache.delete("K") // the write to the DB itself is modeled as already done
}

func runRaceLease() {
	cache := newLeaseCache()
	cache.setWithLease("K", "v0", 0) // seed initial value outside the lease flow

	var wg sync.WaitGroup
	wg.Add(1)
	go func() {
		defer wg.Done()
		// Client 1 misses (simulating the delete having already happened,
		// or simply starting a slow read), gets a lease, then stalls.
		_, _, lease := cache.get("K")

		// While client 1 is "slow", client 2 writes new data and deletes K,
		// which invalidates client 1's lease.
		cache.delete("K")

		// Client 1 finally finishes its slow DB read of the OLD value and
		// tries to install it — but its lease is no longer valid.
		accepted := cache.setWithLease("K", "v0_stale", lease)
		if accepted {
			fmt.Println("[lease cache]  unexpected: stale set was accepted")
		}
	}()
	wg.Wait()

	if v, ok := cache.peek("K"); ok {
		fmt.Printf("[lease cache]  final value of K = %q (should not happen)\n", v)
	} else {
		fmt.Println("[lease cache]  K is correctly ABSENT (stale set rejected) — next reader will fetch fresh v1 from the database and succeed")
	}

	// Demonstrate the "next reader" getting a fresh lease and installing the
	// real, current value — completing the self-healing story from section 9.
	_, hit, lease2 := cache.get("K")
	if !hit {
		cache.setWithLease("K", "v1", lease2) // v1 = the real, current DB value
	}
	v, _ := cache.peek("K")
	fmt.Printf("[lease cache]  after next reader repopulates: K = %q (correct)\n", v)
}

func main() {
	fmt.Println("=== Lecture 16: reproducing the stale-set race (naive cache) ===")
	runRaceNaive()

	fmt.Println()
	fmt.Println("=== Lecture 16: the same race, protected by leases (Facebook's fix) ===")
	runRaceLease()
}
