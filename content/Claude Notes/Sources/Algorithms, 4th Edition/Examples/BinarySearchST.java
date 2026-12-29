// Algorithms, 4th Edition, Section 3.1 — ordered-array symbol table (binary search).
import java.util.ArrayList;
import java.util.List;

public class BinarySearchST<Key extends Comparable<Key>, Value> {
    private Key[] keys;
    private Value[] vals;
    private int n = 0;

    @SuppressWarnings("unchecked")
    public BinarySearchST(int capacity) {
        keys = (Key[]) new Comparable[capacity];
        vals = (Value[]) new Object[capacity];
    }

    public int size() { return n; }
    public boolean isEmpty() { return n == 0; }

    public int rank(Key key) {
        int lo = 0, hi = n - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            int cmp = key.compareTo(keys[mid]);
            if (cmp < 0) hi = mid - 1;
            else if (cmp > 0) lo = mid + 1;
            else return mid;
        }
        return lo;
    }

    public Value get(Key key) {
        if (isEmpty()) return null;
        int i = rank(key);
        if (i < n && keys[i].compareTo(key) == 0) return vals[i];
        return null;
    }

    public void put(Key key, Value val) {
        int i = rank(key);
        if (i < n && keys[i].compareTo(key) == 0) { vals[i] = val; return; }
        for (int j = n; j > i; j--) { keys[j] = keys[j-1]; vals[j] = vals[j-1]; }
        keys[i] = key; vals[i] = val;
        n++;
    }

    public Key min() { return keys[0]; }
    public Key max() { return keys[n-1]; }
    public Key select(int k) { return keys[k]; }
    public Key ceiling(Key key) { return keys[rank(key)]; }

    public Iterable<Key> keys() {
        List<Key> list = new ArrayList<>();
        for (int i = 0; i < n; i++) list.add(keys[i]);
        return list;
    }
}
