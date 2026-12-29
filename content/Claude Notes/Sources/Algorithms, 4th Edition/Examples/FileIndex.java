// Algorithms, 4th Edition, Section 3.5 (p.501) — builds an inverted index of a set of files.
import java.io.File;

public class FileIndex {
    public static void main(String[] args) {
        RedBlackBST<String, SET<FileName>> st = new RedBlackBST<>();
        for (String filename : args) {
            FileName file = new FileName(filename);
            In in = new In(new File(filename));
            while (!in.isEmpty()) {
                String word = in.readString();
                if (!st.contains(word)) st.put(word, new SET<FileName>());
                SET<FileName> set = st.get(word);
                set.add(file);
            }
        }
        while (!StdIn.isEmpty()) {
            String query = StdIn.readString();
            if (st.contains(query))
                for (FileName file : st.get(query)) StdOut.println("  " + file);
        }
    }

    // Comparable wrapper so a set of files can live in the ordered SET<Key> API.
    private static class FileName implements Comparable<FileName> {
        final String name;
        FileName(String name) { this.name = name; }
        public int compareTo(FileName other) { return name.compareTo(other.name); }
        public String toString() { return name; }
    }
}
