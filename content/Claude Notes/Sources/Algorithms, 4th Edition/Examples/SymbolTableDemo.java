// Demo client for Section 3.1: builds both ST implementations from
// "S E A R C H E X A M P L E" and confirms the associative-array convention.
public class SymbolTableDemo {
    public static void main(String[] args) {
        String[] input = "S E A R C H E X A M P L E".split(" ");

        SequentialSearchST<String, Integer> seq = new SequentialSearchST<>();
        BinarySearchST<String, Integer> bin = new BinarySearchST<>(32);
        for (int i = 0; i < input.length; i++) {
            seq.put(input[i], i);
            bin.put(input[i], i);
        }

        System.out.println("SequentialSearchST (unordered):");
        for (String k : seq.keys()) System.out.println("  " + k + " -> " + seq.get(k));

        System.out.println("BinarySearchST (sorted):");
        for (String k : bin.keys()) System.out.println("  " + k + " -> " + bin.get(k));

        int eSeq = seq.get("E");
        int eBin = bin.get("E");
        if (eSeq != 12 || eBin != 12) throw new AssertionError("Expected E -> 12 (last occurrence), got " + eSeq + "/" + eBin);
        System.out.println("OK: E correctly maps to 12 (its last occurrence index) in both.");
    }
}
