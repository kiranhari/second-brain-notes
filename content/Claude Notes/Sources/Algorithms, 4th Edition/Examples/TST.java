// Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 5.5 (p.747),
// plus longestPrefixOf()/keysWithPrefix() adapted the same way as TrieST.
import java.util.ArrayList;
import java.util.List;

public class TST<Value> {
    private Node root;

    private class Node {
        char c;
        Node left, mid, right;
        Value val;
    }

    public Value get(String key) {
        Node x = get(root, key, 0);
        if (x == null) return null;
        return x.val;
    }

    private Node get(Node x, String key, int d) {
        if (x == null) return null;
        char c = key.charAt(d);
        if (c < x.c) return get(x.left, key, d);
        else if (c > x.c) return get(x.right, key, d);
        else if (d < key.length() - 1) return get(x.mid, key, d + 1);
        else return x;
    }

    public void put(String key, Value val) { root = put(root, key, val, 0); }

    private Node put(Node x, String key, Value val, int d) {
        char c = key.charAt(d);
        if (x == null) { x = new Node(); x.c = c; }
        if (c < x.c) x.left = put(x.left, key, val, d);
        else if (c > x.c) x.right = put(x.right, key, val, d);
        else if (d < key.length() - 1) x.mid = put(x.mid, key, val, d + 1);
        else x.val = val;
        return x;
    }

    public String longestPrefixOf(String s) {
        int length = 0, x_d = 0;
        Node x = root;
        int d = 0;
        while (x != null && d < s.length()) {
            char c = s.charAt(d);
            if (x.val != null) length = d; // length so far excludes char at d; adjust below
            if (c < x.c) x = x.left;
            else if (c > x.c) x = x.right;
            else { if (x.val != null) length = d + 1; d++; x = x.mid; }
        }
        return s.substring(0, length);
    }

    public Iterable<String> keysWithPrefix(String pre) {
        List<String> q = new ArrayList<>();
        Node x = get(root, pre, 0);
        if (x == null) return q;
        if (x.val != null) q.add(pre);
        collect(x.mid, pre, q);
        return q;
    }

    private void collect(Node x, String pre, List<String> q) {
        if (x == null) return;
        collect(x.left, pre, q);
        if (x.val != null) q.add(pre + x.c);
        collect(x.mid, pre + x.c, q);
        collect(x.right, pre, q);
    }

    public static void main(String[] args) {
        TST<Integer> st = new TST<>();
        String[] keys = {"she", "sells", "sea", "shells", "by", "the", "sea", "shore"};
        for (int i = 0; i < keys.length; i++) st.put(keys[i], i);

        StdOut.println("get(\"shells\") = " + st.get("shells"));
        StdOut.println("get(\"shell\") = " + st.get("shell"));
        boolean hitOk = st.get("shells") != null && st.get("shell") == null;
        StdOut.println(hitOk ? "OK: search hit/miss behave correctly." : "FAIL.");

        String lp = st.longestPrefixOf("shellsort");
        StdOut.println("longestPrefixOf(\"shellsort\") = " + lp);
        StdOut.println(lp.equals("shells") ? "OK: matches book's result." : "FAIL.");

        StdOut.print("keysWithPrefix(\"sh\") = ");
        for (String k : st.keysWithPrefix("sh")) StdOut.print(k + " ");
        StdOut.println();
    }
}
