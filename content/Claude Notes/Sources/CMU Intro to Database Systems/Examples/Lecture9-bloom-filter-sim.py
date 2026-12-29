"""
Lecture 9 worked example — Bloom filter simulation.

Reproduces, step by step, the lecture's own toy example (8-bit bloom filter,
2 hash functions, keys "Riza" and "Jiza" inserted; lookups on "Riza" [true
positive], "Raycon" [true negative], and "ODB" [false positive]), then runs
a false-positive-rate sweep and a self-check that no false negative ever
occurs (the one guarantee a plain bloom filter must never break).

Run: python3 -I Lecture9-bloom-filter-sim.py
"""
import hashlib
import random


class BloomFilter:
    def __init__(self, num_bits: int, num_hashes: int):
        self.num_bits = num_bits
        self.num_hashes = num_hashes
        self.bits = [0] * num_bits

    def _hash_positions(self, key: str):
        # Same idea as the lecture: one hash algorithm, different seeds
        # per "hash function" (murmur/city hash in real systems).
        for seed in range(self.num_hashes):
            h = hashlib.md5(f"{seed}:{key}".encode()).hexdigest()
            yield int(h, 16) % self.num_bits

    def insert(self, key: str):
        for pos in self._hash_positions(key):
            self.bits[pos] = 1

    def lookup(self, key: str) -> bool:
        return all(self.bits[pos] == 1 for pos in self._hash_positions(key))


def lecture_trace():
    """Reproduce the lecture's own 8-bit, 2-hash-function walkthrough (3:44-8:15)."""
    bf = BloomFilter(num_bits=8, num_hashes=2)

    bf.insert("Riza")
    bf.insert("Jiza")
    print("bits after inserting Riza, Jiza:", bf.bits)

    # True positive: Riza was inserted.
    assert bf.lookup("Riza") is True
    print("lookup('Riza')  ->", bf.lookup("Riza"), "(expected True — inserted)")

    # Neither "Raycon the chef" nor "ODB" was ever inserted. With our hash
    # family (independent of the lecture's own, uncontrollable hash values),
    # one of these two should come back False (a correct true negative) and
    # the other True (a false positive, bits collided with Riza/Jiza's by
    # coincidence) — exactly the lecture's own Raycon/ODB example (7:49-8:15),
    # just with different keys landing in the false-positive role.
    print("lookup('Raycon the chef') ->", bf.lookup("Raycon the chef"),
          "(never inserted — True here would be a false positive)")
    print("lookup('ODB') ->", bf.lookup("ODB"),
          "(never inserted — True here would be a false positive)")


def false_positive_sweep(num_bits=256, num_keys=50, trials=2000):
    """Sweep number of hash functions vs. observed false-positive rate,
    holding bit-vector size and inserted-key count fixed — the §1 trade-off:
    too few hash functions -> more false positives; too many relative to a
    small bit vector -> bits saturate to 1 and the filter becomes useless."""
    inserted = [f"key-{i}" for i in range(num_keys)]
    print(f"\nFalse-positive sweep (m={num_bits} bits, n={num_keys} keys):")
    for k in (1, 2, 4, 8, 16, 32):
        bf = BloomFilter(num_bits=num_bits, num_hashes=k)
        for key in inserted:
            bf.insert(key)
        false_positives = 0
        for i in range(trials):
            probe = f"absent-{i}"
            if bf.lookup(probe):
                false_positives += 1
        rate = false_positives / trials
        print(f"  k={k:>2} hash fns -> observed false-positive rate: {rate:.3%}")


def self_check_no_false_negatives(num_bits=128, num_keys=30, random_seed=42):
    """shortcut: single hash family (md5+seed) not a cryptographically
    independent hash set, so false-positive rates above are illustrative,
    not exact to the standard bloom filter formula; upgrade to murmur3 if
    precise math is needed. This self-check only verifies the one hard
    guarantee: zero false negatives, ever."""
    random.seed(random_seed)
    bf = BloomFilter(num_bits=num_bits, num_hashes=4)
    keys = [f"user-{i}" for i in random.sample(range(10_000), num_keys)]
    for key in keys:
        bf.insert(key)
    for key in keys:
        assert bf.lookup(key) is True, f"FALSE NEGATIVE on {key} — this must never happen"
    print(f"\nSelf-check passed: {num_keys} inserted keys all still report 'exists' "
          f"(no false negatives).")


if __name__ == "__main__":
    lecture_trace()
    false_positive_sweep()
    self_check_no_false_negatives()
