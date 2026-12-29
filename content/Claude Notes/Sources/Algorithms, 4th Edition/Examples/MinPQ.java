// Resizable binary-heap min-priority queue, per Section 2.4's MaxPQ (inverted).
import java.util.ArrayList;
import java.util.List;

public class MinPQ<Key extends Comparable<Key>> {
    private List<Key> pq = new ArrayList<>();

    public MinPQ() { pq.add(null); }

    public MinPQ(Iterable<Key> items) {
        pq.add(null);
        for (Key item : items) insert(item);
    }

    public boolean isEmpty() { return pq.size() == 1; }
    public int size() { return pq.size() - 1; }
    public Key min() { return pq.get(1); }

    public void insert(Key v) {
        pq.add(v);
        swim(pq.size() - 1);
    }

    public Key delMin() {
        Key min = pq.get(1);
        exch(1, pq.size() - 1);
        pq.remove(pq.size() - 1);
        sink(1);
        return min;
    }

    private void swim(int k) {
        while (k > 1 && greater(k / 2, k)) {
            exch(k / 2, k);
            k = k / 2;
        }
    }

    private void sink(int k) {
        int N = pq.size() - 1;
        while (2 * k <= N) {
            int j = 2 * k;
            if (j < N && greater(j, j + 1)) j++;
            if (!greater(k, j)) break;
            exch(k, j);
            k = j;
        }
    }

    private boolean greater(int i, int j) { return pq.get(i).compareTo(pq.get(j)) > 0; }
    private void exch(int i, int j) { Key t = pq.get(i); pq.set(i, pq.get(j)); pq.set(j, t); }
}
