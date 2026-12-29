// Adapted from Section 4.2's Topological/DepthFirstOrder (Exercise 4.4.12),
// for EdgeWeightedDigraph/DirectedEdge. Assumes the input is acyclic.
public class EdgeWeightedTopological {
    private boolean[] marked;
    private MyStack<Integer> reversePost;

    public EdgeWeightedTopological(EdgeWeightedDigraph G) {
        marked = new boolean[G.V()];
        reversePost = new MyStack<>();
        for (int v = 0; v < G.V(); v++)
            if (!marked[v]) dfs(G, v);
    }

    private void dfs(EdgeWeightedDigraph G, int v) {
        marked[v] = true;
        for (DirectedEdge e : G.adj(v)) {
            int w = e.to();
            if (!marked[w]) dfs(G, w);
        }
        reversePost.push(v);
    }

    public Iterable<Integer> order() { return reversePost; }
}
