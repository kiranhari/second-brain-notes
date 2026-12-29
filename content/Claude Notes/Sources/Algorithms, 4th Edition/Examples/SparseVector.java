// Algorithms, 4th Edition, Section 3.5 (p.503) — sparse vector with an O(nonzeros) dot product.
public class SparseVector {
    private final LinearProbingHashST<Integer, Double> st = new LinearProbingHashST<>();

    public int size() { return st.size(); }
    public void put(int i, double x) { st.put(i, x); }

    public double get(int i) {
        if (!st.contains(i)) return 0.0;
        else return st.get(i);
    }

    public double dot(double[] that) {
        double sum = 0.0;
        for (int i : st.keys()) sum += that[i] * this.get(i);
        return sum;
    }
}
