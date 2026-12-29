public class DoublingRatio
{
    public static double timeTrial(int n)
    {
        int max = 1000000;
        int[] a = new int[n];
        for (int i = 0; i < n; i++)
            a[i] = StdRandom.uniform(-max, max);
        Stopwatch timer = new Stopwatch();
        ThreeSum.count(a);
        return timer.elapsedTime();
    }

    public static void main(String[] args)
    {
        double prev = timeTrial(250);
        for (int n = 500; true; n += n)
        {
            double time = timeTrial(n);
            StdOut.printf("%7d %7.1f %5.1f%n", n, time, time / prev);
            prev = time;
            if (n >= 4000) break;
        }
    }
}
