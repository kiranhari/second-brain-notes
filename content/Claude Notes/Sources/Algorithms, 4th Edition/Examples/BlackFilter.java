// Algorithms, 4th Edition, Section 3.5 (p.491) — WhiteFilter with the test negated:
// passes through only keys NOT found in the given list.
public class BlackFilter {
    public static void main(String[] args) {
        HashSET<String> set = new HashSET<>();
        In in = new In(args[0]);
        while (!in.isEmpty()) set.add(in.readString());
        while (!StdIn.isEmpty()) {
            String word = StdIn.readString();
            if (!set.contains(word)) StdOut.println(word);
        }
    }
}
