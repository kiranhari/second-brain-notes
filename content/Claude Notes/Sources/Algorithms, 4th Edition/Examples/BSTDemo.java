// Demo client for Section 3.2: builds a BST, verifies sorted in-order output,
// the rank/select inverse relationship, and that delete() keeps the tree valid.
public class BSTDemo {
    public static void main(String[] args) {
        BST<String, Integer> bst = new BST<>();
        String[] input = "S E A R C H E X A M P L E".split(" ");
        for (int i = 0; i < input.length; i++) bst.put(input[i], i);

        StringBuilder sb = new StringBuilder();
        for (String k : bst.keys()) sb.append(k);
        String sorted = sb.toString();
        System.out.println("In-order keys: " + sorted);
        if (!sorted.equals("ACEHLMPRSX")) throw new AssertionError("Expected sorted ACEHLMPRSX, got " + sorted);

        for (int i = 0; i < bst.size(); i++) {
            String k = bst.select(i);
            if (bst.rank(k) != i) throw new AssertionError("rank(select(" + i + ")) != " + i);
        }
        System.out.println("OK: rank(select(i)) == i for all i.");

        if (bst.get("E") != 12) throw new AssertionError("Expected E -> 12");
        System.out.println("OK: E -> 12 (last occurrence), matches book's trace.");

        bst.delete("E");
        if (bst.get("E") != null) throw new AssertionError("E should be deleted");
        StringBuilder sb2 = new StringBuilder();
        for (String k : bst.keys()) sb2.append(k);
        System.out.println("After delete(E): " + sb2);
        if (!sb2.toString().equals("ACHLMPRSX")) throw new AssertionError("Unexpected keys after delete: " + sb2);
        System.out.println("OK: delete(E) leaves a valid, correctly sorted tree.");
    }
}
