public class HeapDemo {
    public static void main(String[] args) {
        MaxPQ<Integer> pq = new MaxPQ<Integer>(20);
        int[] vals = {5, 3, 17, 10, 84, 19, 6, 22, 9};
        for (int v : vals) pq.insert(v);

        StdOut.print("delMax order: ");
        Integer prev = null;
        boolean decreasing = true;
        while (!pq.isEmpty()) {
            int m = pq.delMax();
            StdOut.print(m + " ");
            if (prev != null && m > prev) decreasing = false;
            prev = m;
        }
        StdOut.println();
        StdOut.println("delMax produced strictly non-increasing order: " + decreasing);

        Integer[] a = new Integer[30];
        for (int i = 0; i < a.length; i++) a[i] = StdRandom.uniform(100);
        Heap.sort(a);
        StdOut.print("Heap.sort result: ");
        for (Integer x : a) StdOut.print(x + " ");
        StdOut.println();
        StdOut.println("sorted=" + Heap.isSorted(a));
    }
}
