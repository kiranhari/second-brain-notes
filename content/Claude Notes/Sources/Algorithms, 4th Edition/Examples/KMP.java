// Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 5.6 (p.768).
public class KMP {
    private final int R = 256;
    private int[][] dfa;
    private String pat;

    public KMP(String pat) {
        this.pat = pat;
        int M = pat.length();
        dfa = new int[R][M];
        dfa[pat.charAt(0)][0] = 1;
        for (int X = 0, j = 1; j < M; j++) {
            for (int c = 0; c < R; c++)
                dfa[c][j] = dfa[c][X];
            dfa[pat.charAt(j)][j] = j + 1;
            X = dfa[pat.charAt(j)][X];
        }
    }

    public int search(String txt) {
        int M = pat.length();
        int i, j, N = txt.length();
        for (i = 0, j = 0; i < N && j < M; i++)
            j = dfa[txt.charAt(i)][j];
        if (j == M) return i - M;
        else return N;
    }

    public static void main(String[] args) {
        String txt = "FINDINAHAYSTACKNEEDLE";
        String pat = "NEEDLE";
        KMP kmp = new KMP(pat);
        int i = kmp.search(txt);
        StdOut.println("match at index " + i);
        StdOut.println(i == Brute.search(pat, txt) ? "OK: matches Brute's result." : "FAIL.");
    }
}
