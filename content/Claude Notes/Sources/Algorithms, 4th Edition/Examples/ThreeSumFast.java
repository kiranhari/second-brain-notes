import java.util.Arrays;

public class ThreeSumFast
{
    public static int count(int[] a)
    {
        Arrays.sort(a);
        int n = a.length;
        int cnt = 0;
        for (int i = 0; i < n; i++)
        {
            for (int j = i + 1; j < n; j++)
            {
                int lo = j + 1, hi = n - 1;
                int target = -(a[i] + a[j]);
                while (lo <= hi)
                {
                    int mid = lo + (hi - lo) / 2;
                    if (a[mid] == target) { cnt++; break; }
                    else if (a[mid] < target) lo = mid + 1;
                    else hi = mid - 1;
                }
            }
        }
        return cnt;
    }

    public static void main(String[] args)
    {
        int[] a = { 30, -40, -20, -10, 40, 0, 10, 5 };
        StdOut.println("triples summing to zero: " + count(a));
    }
}
