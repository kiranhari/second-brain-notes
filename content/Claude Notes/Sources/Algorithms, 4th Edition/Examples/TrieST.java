// Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 5.4 (p.737),
// plus keys()/keysWithPrefix()/longestPrefixOf() from pp.738-740.
import java.util.ArrayList;
import java.util.List;

public class TrieST<Value> {
    private static final int R = 256;
    private Node root;

    private static class Node {
        private Object val;
        private Node[] next = new Node[R];
    }

    @SuppressWarnings("unchecked")
    public Value get(String key) {
        Node x = get(root, key, 0);
        if (x == null) return null;
        return (Value) x.val;
    }

    private Node get(Node x, String key, int d) {
        if (x == null) return null;
        if (d == key.length()) return x;
        char c = key.charAt(d);
        return get(x.next[c], key, d + 1);
    }

    public void put(String key, Value val) { root = put(root, key, val, 0); }

    private Node put(Node x, String key, Value val, int d) {
        if (x == null) x = new Node();
        if (d == key.length()) { x.val = val; return x; }
        char c = key.charAt(d);
        x.next[c] = put(x.next[c], key, val, d + 1);
        return x;
    }

    public Iterable<String> keysWithPrefix(String pre) {
        List<String> q = new ArrayList<>();
        collect(get(root, pre, 0), pre, q);
        return q;
    }

    private void collect(Node x, String pre, List<String> q) {
        if (x == null) return;
        if (x.val != null) q.add(pre);
        for (char c = 0; c < R; c++)
            collect(x.next[c], pre + c, q);
    }

    public String longestPrefixOf(String s) {
        int length = search(root, s, 0, 0);
        return s.substring(0, length);
    }

    private int search(Node x, String s, int d, int length) {
        if (x == null) return length;
        if (x.val != null) length = d;
        if (d == s.length()) return length;
        char c = s.charAt(d);
        return search(x.next[c], s, d + 1, length);
    }

    public static void main(String[] args) {
        TrieST<Integer> st = new TrieST<>();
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
