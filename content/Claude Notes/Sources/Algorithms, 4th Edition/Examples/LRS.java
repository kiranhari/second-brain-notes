// From Algorithms, 4th Edition, Section 6.3: longest repeated substring client.
public class LRS {
    public static void main(String[] args) {
        String text = StdIn.readAll();
        int n = text.length();
        SuffixArray sa = new SuffixArray(text);
        String lrs = "";
        for (int i = 1; i < n; i++) {
            int length = sa.lcp(i);
            if (length > lrs.length())
                lrs = sa.select(i).substring(0, length);
        }
        StdOut.println(lrs);
    }
}
