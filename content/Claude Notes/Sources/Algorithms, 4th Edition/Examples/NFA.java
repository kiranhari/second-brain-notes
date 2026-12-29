import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

// From Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 5.9 (p.802).
// Supports concatenation, |, *, and the wildcard '.' — the core operations
// covered in the book; shortcuts like [..], +, ?, {n} are left as exercises
// in the source (5.4.16-5.4.21) and are not implemented here.
public class NFA {
    private final char[] re;
    private final Digraph G;
    private final int M;

    public NFA(String regexp) {
        Deque<Integer> ops = new ArrayDeque<>();
        re = regexp.toCharArray();
        M = re.length;
        G = new Digraph(M + 1);
        for (int i = 0; i < M; i++) {
            int lp = i;
            if (re[i] == '(' || re[i] == '|')
                ops.push(i);
            else if (re[i] == ')') {
                int or = ops.pop();
                if (re[or] == '|') {
                    lp = ops.pop();
                    G.addEdge(lp, or + 1);
                    G.addEdge(or, i);
                } else {
                    lp = or;
                }
            }
            if (i < M - 1 && re[i + 1] == '*') {
                G.addEdge(lp, i + 1);
                G.addEdge(i + 1, lp);
            }
            if (re[i] == '(' || re[i] == '*' || re[i] == ')')
                G.addEdge(i, i + 1);
        }
    }

    public boolean recognizes(String txt) {
        List<Integer> pc = new ArrayList<>();
        DirectedDFS dfs = new DirectedDFS(G, 0);
        for (int v = 0; v < G.V(); v++)
            if (dfs.marked(v)) pc.add(v);

        for (int i = 0; i < txt.length(); i++) {
            List<Integer> match = new ArrayList<>();
            for (int v : pc) {
                if (v < M) {
                    if (re[v] == txt.charAt(i) || re[v] == '.')
                        match.add(v + 1);
                }
            }
            pc = new ArrayList<>();
            dfs = new DirectedDFS(G, match);
            for (int v = 0; v < G.V(); v++)
                if (dfs.marked(v)) pc.add(v);
        }

        for (int v : pc) if (v == M) return true;
        return false;
    }

    public static void main(String[] args) {
        // Book's worked example: ((A*B|AC)D) recognizes AABD, rejects AABC.
        NFA nfa1 = new NFA("((A*B|AC)D)");
        boolean r1 = nfa1.recognizes("AABD");
        boolean r2 = nfa1.recognizes("AABC");
        StdOut.println("((A*B|AC)D) recognizes AABD: " + r1 + " (expected true)");
        StdOut.println("((A*B|AC)D) recognizes AABC: " + r2 + " (expected false)");
        if (!r1 || r2) throw new RuntimeException("FAIL: NFA worked example mismatch");

        // Book's GREP-style test against tinyL.txt lines, pattern (A*B|AC)D
        // wrapped as .*pat.* to match substrings, matches ABD and ABCCBD only.
        String[] tinyL = {"AC", "AD", "AAA", "ABD", "ADD", "ABCCBD", "BABAAA", "BABBAAA"};
        String[] expectedMatches = {"ABD", "ABCCBD"};
        NFA grepNfa = new NFA("(.*(A*B|AC)D.*)");
        List<String> actualMatches = new ArrayList<>();
        for (String line : tinyL)
            if (grepNfa.recognizes(line)) actualMatches.add(line);

        StdOut.println("GREP-style matches: " + actualMatches);
        if (actualMatches.size() != expectedMatches.length)
            throw new RuntimeException("FAIL: expected " + expectedMatches.length + " matches, got " + actualMatches.size());
        for (int i = 0; i < expectedMatches.length; i++)
            if (!actualMatches.get(i).equals(expectedMatches[i]))
                throw new RuntimeException("FAIL: mismatch at index " + i);

        StdOut.println("OK: NFA matches book's worked examples.");
    }
}
