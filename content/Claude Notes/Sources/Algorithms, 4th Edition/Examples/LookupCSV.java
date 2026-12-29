// Algorithms, 4th Edition, Section 3.5 (p.495) — looks up values in a comma-separated-value file.
public class LookupCSV {
    public static void main(String[] args) {
        In in = new In(args[0]);
        int keyField = Integer.parseInt(args[1]);
        int valField = Integer.parseInt(args[2]);
        RedBlackBST<String, String> st = new RedBlackBST<>();
        while (in.hasNextLine()) {
            String line = in.readLine();
            String[] tokens = line.split(",");
            String key = tokens[keyField];
            String val = tokens[valField];
            st.put(key, val);
        }
        while (!StdIn.isEmpty()) {
            String query = StdIn.readString();
            if (st.contains(query)) StdOut.println(st.get(query));
        }
    }
}
