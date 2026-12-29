// Algorithms, 4th Edition, Section 3.5 (p.489) — removes duplicates from standard input.
public class DeDup {
    public static void main(String[] args) {
        HashSET<String> set = new HashSET<>();
        while (!StdIn.isEmpty()) {
            String key = StdIn.readString();
            if (!set.contains(key)) {
                set.add(key);
                StdOut.println(key);
            }
        }
    }
}
