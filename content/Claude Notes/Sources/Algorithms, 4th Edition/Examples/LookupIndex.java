// Algorithms, 4th Edition, Section 3.5 (p.499) — builds an index and its inverted index
// from a file like aminoI.txt, then answers queries against both.
public class LookupIndex {
    public static void main(String[] args) {
        In in = new In(args[0]);
        String sp = args[1];
        RedBlackBST<String, MyQueue<String>> st = new RedBlackBST<>();
        RedBlackBST<String, MyQueue<String>> ts = new RedBlackBST<>();
        while (in.hasNextLine()) {
            String[] a = in.readLine().split(sp);
            String key = a[0];
            for (int i = 1; i < a.length; i++) {
                String val = a[i];
                if (!st.contains(key)) st.put(key, new MyQueue<String>());
                if (!ts.contains(val)) ts.put(val, new MyQueue<String>());
                st.get(key).enqueue(val);
                ts.get(val).enqueue(key);
            }
        }
        while (!StdIn.isEmpty()) {
            String query = StdIn.readLine();
            if (st.contains(query))
                for (String s : st.get(query)) StdOut.println("  " + s);
            if (ts.contains(query))
                for (String s : ts.get(query)) StdOut.println("  " + s);
        }
    }
}
