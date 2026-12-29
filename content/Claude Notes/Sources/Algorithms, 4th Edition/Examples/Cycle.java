// From Algorithms, 4th Edition, Sedgewick & Wayne, Section 4.1 (p.547).
// Assumes no self-loops or parallel edges.
public class Cycle {
    private boolean[] marked;
    private boolean hasCycle;

    public Cycle(Graph G) {
        marked = new boolean[G.V()];
        for (int s = 0; s < G.V(); s++)
            if (!marked[s]) dfs(G, s, s);
    }

    private void dfs(Graph G, int v, int u) {
        marked[v] = true;
        for (int w : G.adj(v)) {
            if (!marked[w]) dfs(G, w, v);
            else if (w != u) hasCycle = true;
        }
    }

    public boolean hasCycle() { return hasCycle; }
}
