// Adapted from Section 4.2's DirectedCycle (Exercise 4.4.12), for
// EdgeWeightedDigraph/DirectedEdge — used by BellmanFordSP to find a
// negative cycle within the edgeTo[] subgraph.
public class EdgeWeightedCycleFinder {
    private boolean[] marked;
    private DirectedEdge[] edgeTo;
    private boolean[] onStack;
    private MyStack<DirectedEdge> cycle;

    public EdgeWeightedCycleFinder(EdgeWeightedDigraph G) {
        marked = new boolean[G.V()];
        onStack = new boolean[G.V()];
        edgeTo = new DirectedEdge[G.V()];
        for (int v = 0; v < G.V(); v++)
            if (!marked[v]) dfs(G, v);
    }

    private void dfs(EdgeWeightedDigraph G, int v) {
        onStack[v] = true;
        marked[v] = true;
        for (DirectedEdge e : G.adj(v)) {
            int w = e.to();
            if (this.hasCycle()) return;
            else if (!marked[w]) { edgeTo[w] = e; dfs(G, w); }
            else if (onStack[w]) {
                cycle = new MyStack<>();
                DirectedEdge f = e;
                while (f.from() != w) {
                    cycle.push(f);
                    f = edgeTo[f.from()];
                }
                cycle.push(f);
            }
        }
        onStack[v] = false;
    }

    public boolean hasCycle() { return cycle != null; }
    public Iterable<DirectedEdge> cycle() { return cycle; }
}
