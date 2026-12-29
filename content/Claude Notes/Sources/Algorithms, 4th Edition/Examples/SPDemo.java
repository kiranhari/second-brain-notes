public class SPDemo {
    public static void main(String[] args) {
        // Dijkstra's on tinyEWD.txt, source 0 — book's own stated output (p.645).
        EdgeWeightedDigraph G = new EdgeWeightedDigraph(new In("tinyEWD.txt"));
        DijkstraSP sp = new DijkstraSP(G, 0);
        double[] expected = {0.00, 1.05, 0.26, 0.99, 0.38, 0.73, 1.51, 0.60};
        StdOut.println("Dijkstra's on tinyEWD.txt from source 0:");
        boolean dijkstraOK = true;
        for (int t = 0; t < G.V(); t++) {
            StdOut.printf("0 to %d (%4.2f), expected %4.2f%n", t, sp.distTo(t), expected[t]);
            if (Math.abs(sp.distTo(t) - expected[t]) > 1e-9) dijkstraOK = false;
        }
        StdOut.println("Dijkstra matches book's tinyEWD.txt output: " + dijkstraOK);
        if (!dijkstraOK) throw new AssertionError("Dijkstra mismatch");

        // AcyclicSP on tinyEWDAG.txt, source 5 — book's own stated output (p.660).
        EdgeWeightedDigraph dag = new EdgeWeightedDigraph(new In("tinyEWDAG.txt"));
        AcyclicSP asp = new AcyclicSP(dag, 5);
        double[] expectedDag = {0.73, 0.32, 0.62, 0.61, 0.35, 0.00, 1.13, 0.28};
        StdOut.println("AcyclicSP on tinyEWDAG.txt from source 5:");
        boolean acyclicOK = true;
        for (int t = 0; t < dag.V(); t++) {
            StdOut.printf("5 to %d (%4.2f), expected %4.2f%n", t, asp.distTo(t), expectedDag[t]);
            if (Math.abs(asp.distTo(t) - expectedDag[t]) > 1e-9) acyclicOK = false;
        }
        StdOut.println("AcyclicSP matches book's tinyEWDAG.txt output: " + acyclicOK);
        if (!acyclicOK) throw new AssertionError("AcyclicSP mismatch");

        // BellmanFordSP negative-cycle detection on tinyEWDnc.txt (has cycle 4->5->4, weight -0.01).
        EdgeWeightedDigraph ncg = new EdgeWeightedDigraph(new In("tinyEWDnc.txt"));
        BellmanFordSP bf = new BellmanFordSP(ncg, 0);
        StdOut.println("BellmanFordSP on tinyEWDnc.txt: hasNegativeCycle = " + bf.hasNegativeCycle());
        if (!bf.hasNegativeCycle()) throw new AssertionError("expected a negative cycle");
        StdOut.print("negative cycle: ");
        for (DirectedEdge e : bf.negativeCycle()) StdOut.print(e + " ");
        StdOut.println();

        // BellmanFordSP on the ordinary (no negative cycle) tinyEWD.txt should agree with Dijkstra.
        BellmanFordSP bfOrdinary = new BellmanFordSP(G, 0);
        boolean bellmanOK = !bfOrdinary.hasNegativeCycle();
        for (int t = 0; t < G.V(); t++)
            if (Math.abs(bfOrdinary.distTo(t) - sp.distTo(t)) > 1e-9) bellmanOK = false;
        StdOut.println("Bellman-Ford agrees with Dijkstra on tinyEWD.txt: " + bellmanOK);
        if (!bellmanOK) throw new AssertionError("Bellman-Ford/Dijkstra mismatch");

        StdOut.println("OK: all shortest-paths implementations verified.");
    }
}
