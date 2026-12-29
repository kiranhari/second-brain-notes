import java.util.Arrays;

// Demo client for Section 2.1: runs Selection, Insertion, and Shell on the
// same random input, checking each result with isSorted().
public class SortDemo {
    public static void main(String[] args) {
        Integer[] base = new Integer[20];
        for (int i = 0; i < base.length; i++) base[i] = StdRandom.uniform(100);
        StdOut.println("input:    " + Arrays.toString(base));

        Integer[] a1 = base.clone();
        Selection.sort(a1);
        StdOut.println("Selection: " + Arrays.toString(a1) + "  sorted=" + Selection.isSorted(a1));

        Integer[] a2 = base.clone();
        Insertion.sort(a2);
        StdOut.println("Insertion: " + Arrays.toString(a2) + "  sorted=" + Insertion.isSorted(a2));

        Integer[] a3 = base.clone();
        Shell.sort(a3);
        StdOut.println("Shell:     " + Arrays.toString(a3) + "  sorted=" + Shell.isSorted(a3));
    }
}
