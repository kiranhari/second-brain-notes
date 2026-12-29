import java.util.Arrays;

public class AppsDemo {
    public static void main(String[] args) {
        Transaction[] a = {
            new Transaction("Turing", 20151130, 5000.00),
            new Transaction("von Neumann", 20150114, 4100.00),
            new Transaction("Dijkstra", 20150112, 350.00),
            new Transaction("Hopper", 20150121, 4900.00),
            new Transaction("Knuth", 20150114, 825.10),
        };

        Transaction[] byAmount = a.clone();
        Insertion.sort(byAmount);
        StdOut.println("Natural order (by amount):");
        for (Transaction t : byAmount) StdOut.println("  " + t);

        Transaction[] byWho = a.clone();
        Insertion.sort(byWho, new Transaction.WhoOrder());
        StdOut.println("By name:");
        for (Transaction t : byWho) StdOut.println("  " + t);

        Transaction[] byWhen = a.clone();
        Insertion.sort(byWhen, new Transaction.WhenOrder());
        StdOut.println("By date:");
        for (Transaction t : byWhen) StdOut.println("  " + t);

        // Cross-check Select.select() against a full sort for the median.
        int n = 101;
        Integer[] vals = new Integer[n];
        for (int i = 0; i < n; i++) vals[i] = StdRandom.uniform(1000);
        Integer[] sortedCopy = vals.clone();
        Quick.sort(sortedCopy);
        int k = n / 2;
        Comparable median = Select.select(vals.clone(), k);
        StdOut.println("select() median: " + median + ", Quick.sort() median: " + sortedCopy[k]
            + ", match=" + median.equals(sortedCopy[k]));
    }
}
