import java.util.Arrays;

// Demo client for Section 2.3: verifies Quick and Quick3way on a distinct-keys
// array and on a heavily-duplicated array.
public class QuickDemo {
    public static void main(String[] args) {
        Integer[] distinct = new Integer[30];
        for (int i = 0; i < distinct.length; i++) distinct[i] = i;
        StdRandom.shuffle(distinct);
        Integer[] d1 = distinct.clone();
        Quick.sort(d1);
        Integer[] d2 = distinct.clone();
        Quick3way.sort(d2);
        StdOut.println("distinct keys -> Quick sorted=" + Quick.isSorted(d1) + ", Quick3way sorted=" + Quick3way.isSorted(d2));

        Integer[] dup = new Integer[30];
        for (int i = 0; i < dup.length; i++) dup[i] = i % 4; // only 4 distinct values
        Integer[] u1 = dup.clone();
        Quick.sort(u1);
        Integer[] u2 = dup.clone();
        Quick3way.sort(u2);
        StdOut.println("duplicate keys -> Quick sorted=" + Quick.isSorted(u1) + ", Quick3way sorted=" + Quick3way.isSorted(u2));
        StdOut.println("duplicate-key result: " + Arrays.toString(u2));
    }
}
