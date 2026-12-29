// Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 5.3 (p.720).
// 3-way string quicksort.
public class Quick3string {
    private static int charAt(String s, int d) {
        if (d < s.length()) return s.charAt(d);
        else return -1;
    }

    public static void sort(String[] a) {
        sort(a, 0, a.length - 1, 0);
    }

    private static void sort(String[] a, int lo, int hi, int d) {
        if (hi <= lo) return;
        int lt = lo, gt = hi;
        int v = charAt(a[lo], d);
        int i = lo + 1;
        while (i <= gt) {
            int t = charAt(a[i], d);
            if (t < v) exch(a, lt++, i++);
            else if (t > v) exch(a, i, gt--);
            else i++;
        }
        sort(a, lo, lt - 1, d);
        if (v >= 0) sort(a, lt, gt, d + 1);
        sort(a, gt + 1, hi, d);
    }

    private static void exch(String[] a, int i, int j) {
        String t = a[i]; a[i] = a[j]; a[j] = t;
    }

    public static void main(String[] args) {
        String[] a = {"she", "sells", "seashells", "by", "the", "sea", "shore",
                      "the", "shells", "she", "sells", "are", "surely", "seashells"};
        sort(a);
        boolean sorted = true;
        for (int i = 1; i < a.length; i++)
            if (a[i - 1].compareTo(a[i]) > 0) sorted = false;
        for (String s : a) StdOut.println(s);
        StdOut.println(sorted ? "OK: Quick3string sort produced sorted output." : "FAIL: not sorted.");
    }
}
