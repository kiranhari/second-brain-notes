// Algorithms, 4th Edition, Section 3.5 — ordered SET, a wrapper around
// RedBlackBST that drops the Value half of the API (Exercise 3.5.1/3.5.3).
public class SET<Key extends Comparable<Key>> implements Iterable<Key> {
    private final RedBlackBST<Key, Object> st = new RedBlackBST<>();
    private static final Object DUMMY = new Object();

    public void add(Key key) { st.put(key, DUMMY); }
    public boolean contains(Key key) { return st.contains(key); }
    public boolean isEmpty() { return st.size() == 0; }
    public int size() { return st.size(); }
    public java.util.Iterator<Key> iterator() { return st.keys().iterator(); }
}
