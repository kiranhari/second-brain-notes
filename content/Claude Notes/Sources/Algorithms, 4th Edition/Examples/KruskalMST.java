// From Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 4.8 (p.627).
// Uses WeightedQuickUnionUF (Section 1.5) in place of the book's UF.
public class KruskalMST {
    private MyQueue<Edge> mst;

    public KruskalMST(EdgeWeightedGraph G) {
        mst = new MyQueue<>();
        MinPQ<Edge> pq = new MinPQ<>(G.edges());
        WeightedQuickUnionUF uf = new WeightedQuickUnionUF(G.V());
        while (!pq.isEmpty() && mst.size() < G.V() - 1) {
            Edge e = pq.delMin();
            int v = e.either(), w = e.other(v);
            if (uf.connected(v, w)) continue;
            uf.union(v, w);
            mst.enqueue(e);
        }
    }

    public Iterable<Edge> edges() { return mst; }

    public double weight() {
        double total = 0.0;
        for (Edge e : mst) total += e.weight();
        return total;
    }
}
