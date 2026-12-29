# Examples/where_to_go_next.py
# shortcut: toy-scale demos only (small bit array, tiny DH primes) — not production-grade or cryptographically secure.

import hashlib
import heapq


# ---- 1. Bloom filter (membership test, false positives possible, false negatives impossible) ----

class BloomFilter:
    def __init__(self, size=64, num_hashes=2):
        self.size = size
        self.num_hashes = num_hashes
        self.bits = [0] * size

    def _hash_positions(self, item):
        positions = []
        for i in range(self.num_hashes):
            digest = hashlib.sha256(f"{i}:{item}".encode()).hexdigest()
            positions.append(int(digest, 16) % self.size)
        return positions

    def add(self, item):
        for pos in self._hash_positions(item):
            self.bits[pos] = 1

    def might_contain(self, item):
        return all(self.bits[pos] == 1 for pos in self._hash_positions(item))


# ---- 2. Min heap / priority queue via heapq (peek O(1)-ish via index, extract-min O(log n)) ----

def heapsort(values):
    heap = list(values)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]


# ---- 3. Toy Diffie-Hellman key exchange (small numbers — NOT cryptographically secure) ----

def diffie_hellman_demo(p, g, private_a, private_b):
    public_a = pow(g, private_a, p)   # client's public key
    public_b = pow(g, private_b, p)   # server's public key
    shared_secret_client = pow(public_b, private_a, p)
    shared_secret_server = pow(public_a, private_b, p)
    return shared_secret_client, shared_secret_server


if __name__ == "__main__":
    # Bloom filter checks
    bf = BloomFilter(size=64, num_hashes=2)
    bf.add("adit.io")
    bf.add("manning.com")
    assert bf.might_contain("adit.io") is True
    assert bf.might_contain("manning.com") is True
    assert bf.might_contain("definitely-never-added.example") is False  # no guaranteed false negative

    # Heapsort check
    assert heapsort([5, 3, 8, 1, 9, 2]) == [1, 2, 3, 5, 8, 9]
    assert heapsort([]) == []  # boundary: empty input

    # Diffie-Hellman check: both sides must derive the identical shared secret
    p, g = 23, 5  # small public prime and generator, book's own toy-number spirit
    secret_client, secret_server = diffie_hellman_demo(p, g, private_a=6, private_b=15)
    assert secret_client == secret_server

    print("All Bloom filter / heapsort / Diffie-Hellman checks passed.")
    print(f"Shared secret derived by both sides: {secret_client}")
