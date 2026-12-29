import java.util.HashMap;
import java.util.Map;

// Demo/verification client for Section 4.2 (Directed Graphs).
public class DigraphDemo {
    public static void main(String[] args) {
        Digraph G = new Digraph(new In("tinyDG.txt"));
        System.out.println(G);

        DirectedCycle cycle = new DirectedCycle(G);
        System.out.println("tinyDG.txt hasCycle: " + cycle.hasCycle());
        if (!cycle.hasCycle()) throw new AssertionError("expected tinyDG.txt to have a cycle");
        System.out.println("OK: directed cycle correctly detected in tinyDG.txt.");

        KosarajuSCC scc = new KosarajuSCC(G);
        System.out.println("strong components: " + scc.count() + " (book says 5)");
        if (scc.count() != 5) throw new AssertionError("expected 5 strong components");
        System.out.println("OK: strong component count matches the book.");

        Digraph dag = new Digraph(new In("tinyDAG.txt"));
        Topological topo = new Topological(dag);
        System.out.println("tinyDAG.txt isDAG: " + topo.isDAG());
        if (!topo.isDAG()) throw new AssertionError("expected tinyDAG.txt to be a DAG");

        Map<Integer, Integer> position = new HashMap<>();
        int i = 0;
        for (int v : topo.order()) position.put(v, i++);
        boolean valid = true;
        for (int v = 0; v < dag.V(); v++)
            for (int w : dag.adj(v))
                if (position.get(v) >= position.get(w)) valid = false;
        System.out.println("topological order respects every edge: " + valid);
        if (!valid) throw new AssertionError("topological order violated an edge");
        System.out.println("OK: topological order is valid (every edge points earlier-to-later).");
    }
}
