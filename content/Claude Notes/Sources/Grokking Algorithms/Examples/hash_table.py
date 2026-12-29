# Examples/hash_table.py
# A minimal hash table using separate chaining, mirroring the book's own
# collision-resolution choice (a linked list, here a Python list, per slot).
# shortcut: fixed-size array, no resizing logic -> load factor grows unbounded
# as you insert; see Chapter 5 note's "load factor" section for the real fix
# (resize once load factor > 0.7). Fine for a teaching-scale demo, not production.

class HashTable:
    def __init__(self, size=8):
        self.size = size
        self.buckets = [[] for _ in range(size)]   # each bucket is a chain (list of [key, value])

    def _hash(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        bucket = self.buckets[self._hash(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value          # key already exists: overwrite
                return
        bucket.append([key, value])      # new key: append to this slot's chain

    def get(self, key):
        bucket = self.buckets[self._hash(key)]
        for k, v in bucket:
            if k == key:
                return v
        raise KeyError(key)

    def __contains__(self, key):
        bucket = self.buckets[self._hash(key)]
        return any(k == key for k, _ in bucket)

    def load_factor(self):
        occupied = sum(1 for b in self.buckets if b)
        return occupied / self.size


if __name__ == "__main__":
    # The book's own worked example: a price book
    book = HashTable(size=8)
    book.put("apple", 0.67)
    book.put("milk", 1.49)
    book.put("avocado", 1.49)
    assert book.get("apple") == 0.67
    assert book.get("avocado") == 1.49
    assert "milk" in book
    assert "banana" not in book

    # Boundary case: force a real collision into the same bucket on purpose,
    # by using a tiny table size, then confirm both keys still resolve correctly.
    tiny = HashTable(size=1)          # every key hashes to slot 0 - guaranteed collision
    tiny.put("apples", 0.67)
    tiny.put("avocados", 1.49)        # collides with "apples" in the same chain
    tiny.put("almonds", 3.99)         # collides again - chain now has 3 entries
    assert tiny.get("apples") == 0.67
    assert tiny.get("avocados") == 1.49
    assert tiny.get("almonds") == 3.99
    assert tiny.load_factor() == 1.0  # only 1 slot exists, and it's occupied

    # Overwrite check: re-putting an existing key updates value, doesn't duplicate it
    tiny.put("apples", 0.70)
    assert tiny.get("apples") == 0.70
    assert len(tiny.buckets[0]) == 3  # still 3 entries, not 4 - no duplicate created

    # Use-case demo: duplicate detection (the book's voting-booth example)
    voted = {}
    def check_voter(name):
        if name in voted:
            return "kick them out!"
        voted[name] = True
        return "let them vote!"

    assert check_voter("tom") == "let them vote!"
    assert check_voter("mike") == "let them vote!"
    assert check_voter("mike") == "kick them out!"   # boundary: same key, second time

    print("All hash_table checks passed (including the forced-collision boundary case).")
