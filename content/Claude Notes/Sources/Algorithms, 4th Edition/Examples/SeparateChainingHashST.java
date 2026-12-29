// Algorithms, 4th Edition, Section 3.4 — hashing with separate chaining.
public class SeparateChainingHashST<Key, Value> {
    private int n;
    private int m;
    private SequentialSearchST<Key, Value>[] st;

    @SuppressWarnings("unchecked")
    public SeparateChainingHashST() { this(997); }

    @SuppressWarnings("unchecked")
    public SeparateChainingHashST(int m) {
        this.m = m;
        st = (SequentialSearchST<Key, Value>[]) new SequentialSearchST[m];
        for (int i = 0; i < m; i++) st[i] = new SequentialSearchST<>();
    }

    private int hash(Key key) { return (key.hashCode() & 0x7fffffff) % m; }

    public Value get(Key key) { return st[hash(key)].get(key); }

    public void put(Key key, Value val) {
        if (st[hash(key)].get(key) == null) n++;
        st[hash(key)].put(key, val);
    }

    public int size() { return n; }
}
