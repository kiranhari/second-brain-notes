// Minimal reimplementation of the methods used in this source's examples from the
// booksite's StdRandom.java (Sedgewick & Wayne). Not a full reproduction of theirs.
public final class StdRandom {
    private static final java.util.Random R = new java.util.Random();
    private StdRandom() { }

    public static double random() { return R.nextDouble(); }
    public static boolean bernoulli(double p) { return R.nextDouble() < p; }
    public static int uniform(int lo, int hi) { return lo + R.nextInt(hi - lo); }
    public static int uniform(int N) { return R.nextInt(N); }

    public static void shuffle(Object[] a) {
        int N = a.length;
        for (int i = 0; i < N; i++) {
            int r = i + uniform(N - i);
            Object temp = a[i]; a[i] = a[r]; a[r] = temp;
        }
    }
}
