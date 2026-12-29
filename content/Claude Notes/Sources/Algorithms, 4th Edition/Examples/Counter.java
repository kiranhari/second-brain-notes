// From Algorithms, 4th Edition, Sedgewick & Wayne, Section 1.2 (p.89).
public class Counter {
    private final String name;
    private int count;

    public Counter(String id) { name = id; }
    public void increment() { count++; }
    public int tally() { return count; }

    public String toString() { return count + " " + name; }
}
