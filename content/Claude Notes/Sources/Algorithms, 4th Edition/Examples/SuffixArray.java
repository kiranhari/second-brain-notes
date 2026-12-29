import java.util.Arrays;

// From Algorithms, 4th Edition, Sedgewick & Wayne, Section 6.3, Algorithm 6.13
// (elementary implementation; uses Arrays.sort instead of hand-rolled 3-way string
// quicksort, since Quick3string is already built/verified in this vault's Chapter 5.1).
public class SuffixArray {
    private final String[] suffixes;
    private final int n;

    public SuffixArray(String s) {
        n = s.length();
        suffixes = new String[n];
        for (int i = 0; i < n; i++) suffixes[i] = s.substring(i);
        Arrays.sort(suffixes);
    }

    public int length() { return n; }
    public String select(int i) { return suffixes[i]; }
    public int index(int i) { return n - suffixes[i].length(); }

    public int lcp(int i) { return lcp(suffixes[i], suffixes[i - 1]); }

    private static int lcp(String s, String t) {
        int len = Math.min(s.length(), t.length());
        for (int i = 0; i < len; i++)
            if (s.charAt(i) != t.charAt(i)) return i;
        return len;
    }

    public int rank(String key) {
        int lo = 0, hi = n - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            int cmp = key.compareTo(suffixes[mid]);
            if (cmp < 0) hi = mid - 1;
            else if (cmp > 0) lo = mid + 1;
            else return mid;
        }
        return lo;
    }
}
