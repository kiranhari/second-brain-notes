// Algorithms, 4th Edition, Section 3.4 — hashing with linear probing.
import java.util.ArrayList;
import java.util.List;

public class LinearProbingHashST<Key, Value> {
    private int n;
    private int m = 16;
    private Key[] keys;
    private Value[] vals;

    @SuppressWarnings("unchecked")
    public LinearProbingHashST() {
        keys = (Key[]) new Object[m];
        vals = (Value[]) new Object[m];
    }

    private int hash(Key key) { return (key.hashCode() & 0x7fffffff) % m; }

    public int size() { return n; }
    public double loadFactor() { return (double) n / m; }

    public boolean contains(Key key) { return get(key) != null; }

    public void put(Key key, Value val) {
        if (n >= m / 2) resize(2 * m);
        int i;
        for (i = hash(key); keys[i] != null; i = (i + 1) % m)
            if (keys[i].equals(key)) { vals[i] = val; return; }
        keys[i] = key;
        vals[i] = val;
        n++;
    }

    public Value get(Key key) {
        for (int i = hash(key); keys[i] != null; i = (i + 1) % m)
            if (keys[i].equals(key)) return vals[i];
        return null;
    }

    public void delete(Key key) {
        if (!contains(key)) return;
        int i = hash(key);
        while (!key.equals(keys[i])) i = (i + 1) % m;
        keys[i] = null;
        vals[i] = null;
        i = (i + 1) % m;
        while (keys[i] != null) {
            Key keyToRedo = keys[i];
            Value valToRedo = vals[i];
            keys[i] = null;
            vals[i] = null;
            n--;
            put(keyToRedo, valToRedo);
            i = (i + 1) % m;
        }
        n--;
        if (n > 0 && n <= m / 8) resize(m / 2);
    }

    @SuppressWarnings("unchecked")
    private void resize(int cap) {
        LinearProbingHashST<Key, Value> t = new LinearProbingHashST<>();
        t.keys = (Key[]) new Object[cap];
        t.vals = (Value[]) new Object[cap];
        t.m = cap;
        for (int i = 0; i < m; i++)
            if (keys[i] != null) t.put(keys[i], vals[i]);
        keys = t.keys;
        vals = t.vals;
        m = t.m;
    }

    public Iterable<Key> keys() {
        List<Key> list = new ArrayList<>();
        for (int i = 0; i < m; i++) if (keys[i] != null) list.add(keys[i]);
        return list;
    }
}
