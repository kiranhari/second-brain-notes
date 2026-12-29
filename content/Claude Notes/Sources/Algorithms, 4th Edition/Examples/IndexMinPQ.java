// Minimal IndexMinPQ, per Section 2.4 (p.320): a priority queue keyed by
// external index, supporting change(i, key) and contains(i).
public class IndexMinPQ<Key extends Comparable<Key>> {
    private int maxN;
    private int n = 0;
    private int[] pq;    // pq[1..n] = heap of indices
    private int[] qp;    // qp[i] = heap position of index i, or -1 if absent
    private Key[] keys;  // keys[i] = priority of index i

    @SuppressWarnings("unchecked")
    public IndexMinPQ(int maxN) {
        this.maxN = maxN;
        keys = (Key[]) new Comparable[maxN + 1];
        pq = new int[maxN + 1];
        qp = new int[maxN + 1];
        for (int i = 0; i <= maxN; i++) qp[i] = -1;
    }

    public boolean isEmpty() { return n == 0; }
    public boolean contains(int i) { return qp[i] != -1; }

    public void insert(int i, Key key) {
        n++;
        qp[i] = n;
        pq[n] = i;
        keys[i] = key;
        swim(n);
    }

    public void change(int i, Key key) {
        keys[i] = key;
        swim(qp[i]);
        sink(qp[i]);
    }

    public int delMin() {
        int min = pq[1];
        exch(1, n--);
        sink(1);
        qp[min] = -1;
        keys[min] = null;
        pq[n + 1] = -1;
        return min;
    }

    private boolean greater(int i, int j) { return keys[pq[i]].compareTo(keys[pq[j]]) > 0; }

    private void exch(int i, int j) {
        int t = pq[i]; pq[i] = pq[j]; pq[j] = t;
        qp[pq[i]] = i; qp[pq[j]] = j;
    }

    private void swim(int k) {
        while (k > 1 && greater(k / 2, k)) {
            exch(k / 2, k);
            k = k / 2;
        }
    }

    private void sink(int k) {
        while (2 * k <= n) {
            int j = 2 * k;
            if (j < n && greater(j, j + 1)) j++;
            if (!greater(k, j)) break;
            exch(k, j);
            k = j;
        }
    }
}
