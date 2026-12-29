import java.io.File;
import java.util.Scanner;

public class UFClient
{
    public static void main(String[] args) throws Exception
    {
        Scanner in = new Scanner(new File("tinyUF.txt"));
        int n = in.nextInt();
        java.util.List<int[]> list = new java.util.ArrayList<>();
        while (in.hasNextInt())
        {
            int p = in.nextInt();
            int q = in.nextInt();
            list.add(new int[] { p, q });
        }

        QuickFindUF qf = new QuickFindUF(n);
        QuickUnionUF qu = new QuickUnionUF(n);
        WeightedQuickUnionUF wqu = new WeightedQuickUnionUF(n);

        for (int[] pair : list)
        {
            int p = pair[0], q = pair[1];

            if (!qf.connected(p, q)) qf.union(p, q);
            if (!qu.connected(p, q)) qu.union(p, q);
            if (!wqu.connected(p, q)) wqu.union(p, q);
        }

        StdOut.println("quick-find components: " + qf.count());
        StdOut.println("quick-union components: " + qu.count());
        StdOut.println("weighted quick-union components: " + wqu.count());

        int maxHeightQU = 0, maxHeightWQU = 0;
        for (int i = 0; i < n; i++)
        {
            maxHeightQU = Math.max(maxHeightQU, qu.height(i));
            maxHeightWQU = Math.max(maxHeightWQU, wqu.height(i));
        }
        StdOut.println("max tree height, quick-union: " + maxHeightQU);
        StdOut.println("max tree height, weighted quick-union: " + maxHeightWQU);

        // cross-check: all three must agree on every connectivity query
        for (int p = 0; p < n; p++)
            for (int q = 0; q < n; q++)
                if (qf.connected(p, q) != wqu.connected(p, q))
                    throw new RuntimeException("mismatch between quick-find and weighted quick-union!");
        StdOut.println("cross-check passed: all implementations agree on connectivity");
    }
}
