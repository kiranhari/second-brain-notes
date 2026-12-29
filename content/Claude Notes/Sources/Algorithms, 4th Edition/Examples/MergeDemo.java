import java.util.Arrays;

// Demo client for Section 2.2: runs Merge (top-down) and MergeBU (bottom-up)
// on the same random input, checking both results with isSorted() and comparing them.
public class MergeDemo {
    public static void main(String[] args) {
        Integer[] base = new Integer[23]; // non-power-of-2 length on purpose
        for (int i = 0; i < base.length; i++) base[i] = StdRandom.uniform(100);
        StdOut.println("input: " + Arrays.toString(base));

        Integer[] a1 = base.clone();
        Merge.sort(a1);
        StdOut.println("Merge (top-down):   " + Arrays.toString(a1) + "  sorted=" + Merge.isSorted(a1));

        Integer[] a2 = base.clone();
        MergeBU.sort(a2);
        StdOut.println("MergeBU (bottom-up): " + Arrays.toString(a2) + "  sorted=" + MergeBU.isSorted(a2));

        StdOut.println("both implementations agree: " + Arrays.equals(a1, a2));
    }
}
