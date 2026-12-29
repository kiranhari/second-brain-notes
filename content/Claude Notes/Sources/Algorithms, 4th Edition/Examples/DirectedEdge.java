// From Algorithms, 4th Edition, Sedgewick & Wayne, Section 4.4 (p.642).
public class DirectedEdge {
    private final int v;
    private final int w;
    private final double weight;

    public DirectedEdge(int v, int w, double weight) {
        this.v = v;
        this.w = w;
        this.weight = weight;
    }

    public double weight() { return weight; }
    public int from() { return v; }
    public int to() { return w; }

    public String toString() { return String.format("%d->%d %.2f", v, w, weight); }
}
