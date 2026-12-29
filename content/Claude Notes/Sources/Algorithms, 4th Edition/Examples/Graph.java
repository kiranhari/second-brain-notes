import java.util.ArrayList;
import java.util.List;

// From Algorithms, 4th Edition, Sedgewick & Wayne, Section 4.1 (p.526).
// Uses ArrayList<Integer> per vertex in place of the book's own Bag ADT
// (functionally equivalent for this API: O(1) add, O(1) amortized iteration).
public class Graph {
    private final int V;
    private int E;
    private final List<Integer>[] adj;

    @SuppressWarnings("unchecked")
    public Graph(int V) {
        this.V = V;
        this.E = 0;
        adj = (List<Integer>[]) new List[V];
        for (int v = 0; v < V; v++) adj[v] = new ArrayList<>();
    }

    public Graph(In in) {
        this(in.readInt());
        int E = in.readInt();
        for (int i = 0; i < E; i++) {
            int v = in.readInt();
            int w = in.readInt();
            addEdge(v, w);
        }
    }

    public int V() { return V; }
    public int E() { return E; }

    public void addEdge(int v, int w) {
        adj[v].add(w);
        adj[w].add(v);
        E++;
    }

    public Iterable<Integer> adj(int v) { return adj[v]; }

    public String toString() {
        StringBuilder s = new StringBuilder(V + " vertices, " + E + " edges\n");
        for (int v = 0; v < V; v++) {
            s.append(v).append(": ");
            for (int w : adj(v)) s.append(w).append(" ");
            s.append("\n");
        }
        return s.toString();
    }
}
