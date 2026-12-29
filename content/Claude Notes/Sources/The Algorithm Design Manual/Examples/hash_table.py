"""
Hash table with chaining (Skiena, ADM 2nd ed., Section 3.7), using the book's
own base-alpha polynomial string-hash, plus the Rabin-Karp rolling hash
(Section 3.7.2) for O(1)-per-shift substring search.
"""

ALPHA = 256   # alphabet size used as the polynomial base
TABLE_SIZE = 1009  # a prime, per the book's advice for good distribution


def string_hash(s, m=TABLE_SIZE, alpha=ALPHA):
    """H(S) mod m, treating characters as base-alpha digits (book, p.89)."""
    h = 0
    for ch in s:
        h = (h * alpha + ord(ch)) % m
    return h


class HashTable:
    """Dictionary via chaining: array of buckets (linked lists via Python lists)."""

    def __init__(self, size=TABLE_SIZE):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def insert(self, key, value=True):
        slot = string_hash(key, self.size)
        for i, (k, _) in enumerate(self.buckets[slot]):
            if k == key:
                self.buckets[slot][i] = (key, value)
                return
        self.buckets[slot].append((key, value))

    def search(self, key):
        slot = string_hash(key, self.size)
        for k, v in self.buckets[slot]:
            if k == key:
                return v
        return None

    def delete(self, key):
        slot = string_hash(key, self.size)
        bucket = self.buckets[slot]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return True
        return False


def rabin_karp_search(text, pattern, m_mod=1_000_000_007, alpha=ALPHA):
    """
    Rabin-Karp substring search using the book's rolling-hash update:
    H(S,j+1) = alpha*(H(S,j) - alpha^(m-1)*char(s_j)) + char(s_(j+m))  (mod M)
    Returns list of all starting indices where pattern occurs in text.
    """
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return []

    high_order = pow(alpha, m - 1, m_mod)

    pattern_hash = 0
    window_hash = 0
    for i in range(m):
        pattern_hash = (pattern_hash * alpha + ord(pattern[i])) % m_mod
        window_hash = (window_hash * alpha + ord(text[i])) % m_mod

    matches = []
    for j in range(n - m + 1):
        if window_hash == pattern_hash and text[j:j + m] == pattern:
            matches.append(j)
        if j < n - m:
            window_hash = (
                (window_hash - ord(text[j]) * high_order) * alpha
                + ord(text[j + m])
            ) % m_mod
            window_hash %= m_mod  # keep positive
    return matches


if __name__ == "__main__":
    # --- Hash table with chaining self-check ---
    ht = HashTable(size=8)  # small table to force real collisions
    words = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
    for w in words:
        ht.insert(w, len(w))

    collisions = sum(1 for b in ht.buckets if len(b) > 1)
    print(f"Inserted {len(words)} words into {ht.size} buckets; "
          f"buckets with a collision (len>1): {collisions}")
    for w in words:
        assert ht.search(w) == len(w), f"lookup failed for {w}"
    assert ht.search("missing") is None
    ht.delete("fig")
    assert ht.search("fig") is None
    print("Hash table self-check passed: all inserted keys found, deleted key gone.")

    # --- Rabin-Karp self-check ---
    text = "abracadabra_abra_cadabra_rocks"
    pattern = "abra"
    naive = [i for i in range(len(text) - len(pattern) + 1)
             if text[i:i + len(pattern)] == pattern]
    rk = rabin_karp_search(text, pattern)
    print(f"Rabin-Karp matches of {pattern!r} in text: {rk}")
    assert rk == naive, f"Rabin-Karp {rk} != naive {naive}"
    print("Rabin-Karp self-check passed: matches agree exactly with naive scan.")
