// From Algorithms, 4th Edition, Section 6.3: keyword-in-context indexing client.
public class KWIC {
    public static void main(String[] args) {
        In in = new In(args[0]);
        int context = Integer.parseInt(args[1]);
        String text = in.readAll().replaceAll("\\s+", " ");
        int n = text.length();
        SuffixArray sa = new SuffixArray(text);
        while (StdIn.hasNextLine()) {
            String q = StdIn.readLine();
            if (q.isEmpty()) continue;
            for (int i = sa.rank(q); i < n && sa.select(i).startsWith(q); i++) {
                int from = Math.max(0, sa.index(i) - context);
                int to = Math.min(n, from + q.length() + 2 * context);
                StdOut.println(text.substring(from, to));
            }
            StdOut.println();
        }
    }
}
