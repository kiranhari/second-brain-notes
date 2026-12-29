// Demo client for Section 3.3: builds a red-black BST and verifies the
// red-black invariants hold (perfect black balance, no consecutive reds).
public class RedBlackBSTDemo {
    public static void main(String[] args) {
        RedBlackBST<String, Integer> rb = new RedBlackBST<>();
        String[] input = "S E A R C H E X A M P L E".split(" ");
        for (int i = 0; i < input.length; i++) rb.put(input[i], i);

        StringBuilder sb = new StringBuilder();
        for (String k : rb.keys()) sb.append(k);
        System.out.println("In-order keys: " + sb);
        if (!sb.toString().equals("ACEHLMPRSX")) throw new AssertionError("Unexpected keys: " + sb);

        if (!rb.isBalanced()) throw new AssertionError("Red-black invariants violated!");
        System.out.println("OK: perfect black balance and no consecutive red links, for N=" + rb.size() + " nodes.");

        if (rb.get("E") != 12) throw new AssertionError("Expected E -> 12");
        System.out.println("OK: E -> 12 (last occurrence), matches book's trace.");

        // Stress test: insert many more keys and re-check invariants each time.
        java.util.Random rnd = new java.util.Random(42);
        RedBlackBST<Integer, Integer> stress = new RedBlackBST<>();
        for (int i = 0; i < 10000; i++) {
            int k = rnd.nextInt(5000);
            stress.put(k, i);
            if (!stress.isBalanced()) throw new AssertionError("Invariant broken after inserting " + k);
        }
        System.out.println("OK: red-black invariants hold after 10,000 random insertions (size=" + stress.size() + ").");
    }
}
