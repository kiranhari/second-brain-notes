// Algorithms, 4th Edition, Sedgewick & Wayne, p.760.
public class Brute {
    public static int search(String pat, String txt) {
        int M = pat.length();
        int N = txt.length();
        for (int i = 0; i <= N - M; i++) {
            int j;
            for (j = 0; j < M; j++)
                if (txt.charAt(i + j) != pat.charAt(j)) break;
            if (j == M) return i;
        }
        return N;
    }

    public static void main(String[] args) {
        String txt = "FINDINAHAYSTACKNEEDLE";
        String pat = "NEEDLE";
        int i = search(pat, txt);
        StdOut.println("match at index " + i);
        StdOut.println(i == 15 ? "OK: matches expected position." : "FAIL.");
    }
}
