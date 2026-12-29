"""
LRU-K (K=2) eviction trace — CMU 15-445/645 Lecture 4 (~53:00-57:04).

Mirrors the whiteboard example exactly: a buffer pool with 3 frames, initially
holding pages 0, 1, 2 (accessed at logical timestamps 1, 2, 3). A query's IN
clause then accesses pages in this order: 1, 3, 1, 4.

Eviction rule (K=2): for each resident page, compute
    distance = now - timestamp_of_its_2nd-most-recent_access
using +inf if the page has fewer than 2 recorded accesses. Evict the page
with the LARGEST distance (least "backward-recent"); ties broken by the
page with the oldest single most-recent access. A ghost cache preserves
access history for evicted pages so re-admission doesn't start from scratch.

shortcut: fixed K=2 and a toy in-process clock; a real buffer pool manager
would also track pin counts, dirty bits, and disk I/O. Upgrade if this needs
to plug into an actual storage engine instead of teaching the algorithm.
"""
from dataclasses import dataclass, field


@dataclass
class PageHistory:
    k: int
    accesses: list = field(default_factory=list)  # most recent last

    def record(self, ts: int):
        self.accesses.append(ts)
        if len(self.accesses) > self.k:
            self.accesses.pop(0)

    def backward_k_distance(self, now: int) -> float:
        if len(self.accesses) < self.k:
            return float("inf")
        return now - self.accesses[0]  # oldest of the k retained accesses

    def oldest_access(self) -> int:
        return self.accesses[0] if self.accesses else float("inf")


class LRUKBufferPool:
    def __init__(self, capacity: int, k: int = 2):
        self.capacity = capacity
        self.k = k
        self.clock = 0
        self.resident: dict[int, PageHistory] = {}
        self.ghost: dict[int, PageHistory] = {}

    def access(self, page_id: int) -> str:
        self.clock += 1
        if page_id in self.resident:
            self.resident[page_id].record(self.clock)
            return f"HIT  page {page_id} (t={self.clock})"

        # miss: evict if full
        action = f"MISS page {page_id} (t={self.clock})"
        if len(self.resident) >= self.capacity:
            victim = self._pick_victim()
            self.ghost[victim] = self.resident.pop(victim)
            action += f" -> evict page {victim}"

        hist = self.ghost.pop(page_id, None) or PageHistory(k=self.k)
        hist.record(self.clock)
        self.resident[page_id] = hist
        return action

    def _pick_victim(self) -> int:
        def sort_key(pid):
            h = self.resident[pid]
            dist = h.backward_k_distance(self.clock)
            return (-dist, h.oldest_access())  # largest distance first, then oldest tiebreak
        return sorted(self.resident, key=sort_key)[0]


def main():
    pool = LRUKBufferPool(capacity=3, k=2)
    # Seed: pages 0, 1, 2 accessed at t=1,2,3 (matches the whiteboard's starting state)
    for pid in (0, 1, 2):
        print(pool.access(pid))

    print("--- query's IN clause starts here ---")
    for pid in (1, 3, 1, 4):
        print(pool.access(pid))

    print("\nFinal resident set:", sorted(pool.resident))


def _self_check():
    """Minimal assert: page 1 (accessed twice, recently) must survive
    eviction while page 0 (accessed once, long ago) and page 2 get evicted
    before it, matching the lecture's own worked trace."""
    pool = LRUKBufferPool(capacity=3, k=2)
    for pid in (0, 1, 2):
        pool.access(pid)
    for pid in (1, 3, 1, 4):
        pool.access(pid)
    assert 1 in pool.resident, "page 1 (hot, 2 recent accesses) should still be resident"
    assert 0 not in pool.resident, "page 0 (single old access) should have been evicted first"
    print("self-check passed")


if __name__ == "__main__":
    main()
    print()
    _self_check()
