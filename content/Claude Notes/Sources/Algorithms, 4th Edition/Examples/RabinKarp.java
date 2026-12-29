// Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 5.8 (p.777).
public class RabinKarp {
    private String pat;
    private long patHash;
    private int M;
    private long Q;
    private int R = 256;
    private long RM;

    public RabinKarp(String pat) {
        this.pat = pat;
        this.M = pat.length();
        Q = 1_000_000_007L;
        RM = 1;
        for (int i = 1; i <= M - 1; i++) RM = (R * RM) % Q;
        patHash = hash(pat, M);
    }

    private long hash(String key, int M) {
        long h = 0;
        for (int j = 0; j < M; j++)
            h = (R * h + key.charAt(j)) % Q;
        return h;
    }

    public int search(String txt) {
        int N = txt.length();
        if (N < M) return N;
        long txtHash = hash(txt, M);
        if (patHash == txtHash) return 0;
        for (int i = M; i < N; i++) {
            txtHash = (txtHash + Q - RM * txt.charAt(i - M) % Q) % Q;
            txtHash = (txtHash * R + txt.charAt(i)) % Q;
            if (patHash == txtHash) return i - M + 1;
        }
        return N;
    }

    public static void main(String[] args) {
        String txt = "FINDINAHAYSTACKNEEDLE";
        String pat = "NEEDLE";
        RabinKarp rk = new RabinKarp(pat);
        int i = rk.search(txt);
        StdOut.println("match at index " + i);
        StdOut.println(i == Brute.search(pat, txt) ? "OK: matches Brute's result." : "FAIL.");
    }
}
