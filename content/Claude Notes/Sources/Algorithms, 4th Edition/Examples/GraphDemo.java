// Demo/verification client for Section 4.1 (Undirected Graphs).
public class GraphDemo {
    public static void main(String[] args) {
        Graph G = new Graph(new In("tinyG.txt"));
        System.out.println(G);

        CC cc = new CC(G);
        System.out.println("components: " + cc.count() + " (book says 3)");
        if (cc.count() != 3) throw new AssertionError("expected 3 components");
        System.out.println("OK: component count matches the book.");

        DepthFirstPaths dfp = new DepthFirstPaths(G, 0);
        BreadthFirstPaths bfp = new BreadthFirstPaths(G, 0);
        for (int v = 0; v < G.V(); v++) {
            if (!cc.connected(0, v)) continue;
            int dfsLen = 0, bfsLen = 0;
            for (int x : dfp.pathTo(v)) dfsLen++;
            for (int x : bfp.pathTo(v)) bfsLen++;
            if (bfsLen > dfsLen)
                throw new AssertionError("BFS path longer than DFS path to " + v);
        }
        System.out.println("OK: BFS path length never exceeds DFS path length, for every reachable vertex.");

        Cycle cycle = new Cycle(G);
        System.out.println("hasCycle: " + cycle.hasCycle());
        if (!cycle.hasCycle()) throw new AssertionError("expected a cycle in tinyG.txt");
        System.out.println("OK: cycle correctly detected.");

        TwoColor tc = new TwoColor(G);
        System.out.println("isBipartite: " + tc.isBipartite());
        if (tc.isBipartite()) throw new AssertionError("expected tinyG.txt to NOT be bipartite (it has a triangle 0-5-4-6-0... check odd cycle)");
        System.out.println("OK: two-colorability check ran and found the graph non-bipartite.");
    }
}
