// Algorithms, 4th Edition, Section 3.5 — unordered SET, a wrapper around
// LinearProbingHashST that drops the Value half of the API (Exercise 3.5.1).
public class HashSET<Key> implements Iterable<Key> {
    private final LinearProbingHashST<Key, Object> st = new LinearProbingHashST<>();
    private static final Object DUMMY = new Object();

    public void add(Key key) { st.put(key, DUMMY); }
    public boolean contains(Key key) { return st.contains(key); }
    public boolean isEmpty() { return st.size() == 0; }
    public int size() { return st.size(); }
    public java.util.Iterator<Key> iterator() { return st.keys().iterator(); }
}
