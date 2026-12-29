public class MSTDemo {
    public static void main(String[] args) {
        EdgeWeightedGraph G = new EdgeWeightedGraph(new In("tinyEWG.txt"));
        StdOut.println(G.V() + " vertices, " + G.E() + " edges");

        LazyPrimMST lazy = new LazyPrimMST(G);
        PrimMST eager = new PrimMST(G);
        KruskalMST kruskal = new KruskalMST(G);

        StdOut.println("lazy Prim weight:    " + lazy.weight());
        StdOut.println("eager Prim weight:   " + eager.weight());
        StdOut.println("Kruskal weight:       " + kruskal.weight());

        boolean weightsMatch = Math.abs(lazy.weight() - 1.81) < 1e-9
                && Math.abs(eager.weight() - 1.81) < 1e-9
                && Math.abs(kruskal.weight() - 1.81) < 1e-9;
        StdOut.println("all three match book's 1.81: " + weightsMatch);
        if (!weightsMatch) throw new AssertionError("MST weight mismatch");

        int lazyCount = 0;
        for (Edge e : lazy.edges()) lazyCount++;
        int eagerCount = 0;
        for (Edge e : eager.edges()) eagerCount++;
        int kruskalCount = 0;
        for (Edge e : kruskal.edges()) kruskalCount++;
        StdOut.println("edge counts (lazy, eager, kruskal): " + lazyCount + ", " + eagerCount + ", " + kruskalCount);
        boolean countsMatch = lazyCount == G.V() - 1 && eagerCount == G.V() - 1 && kruskalCount == G.V() - 1;
        StdOut.println("all three have V-1 = " + (G.V() - 1) + " edges: " + countsMatch);
        if (!countsMatch) throw new AssertionError("edge count mismatch");

        // Lazy and eager Prim grow the same single tree, so with distinct
        // weights (MST unique) their edge sets must be identical.
        java.util.Set<String> lazySet = new java.util.TreeSet<>();
        for (Edge e : lazy.edges()) lazySet.add(normalize(e));
        java.util.Set<String> eagerSet = new java.util.TreeSet<>();
        for (Edge e : eager.edges()) eagerSet.add(normalize(e));
        boolean sameEdges = lazySet.equals(eagerSet);
        StdOut.println("lazy and eager Prim produce identical edge sets: " + sameEdges);
        if (!sameEdges) throw new AssertionError("lazy/eager Prim edge sets differ");

        StdOut.println("OK: all MST implementations verified against the book's tinyEWG.txt output.");
    }

    private static String normalize(Edge e) {
        int v = e.either(), w = e.other(v);
        int lo = Math.min(v, w), hi = Math.max(v, w);
        return lo + "-" + hi;
    }
}
