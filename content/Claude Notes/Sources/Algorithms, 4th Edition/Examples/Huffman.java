import java.util.PriorityQueue;

// From Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 5.10 (p.836).
// In-memory version: operates on a String instead of BinaryStdIn/BinaryStdOut,
// since this vault has no Picture/BinaryIn-BinaryOut infrastructure. The trie
// construction, code table, and compress/expand logic are unchanged from the book.
public class Huffman {
    private static final int R = 256;

    private static class Node implements Comparable<Node> {
        private final char ch;
        private final int freq;
        private final Node left, right;

        Node(char ch, int freq, Node left, Node right) {
            this.ch = ch;
            this.freq = freq;
            this.left = left;
            this.right = right;
        }

        boolean isLeaf() { return left == null && right == null; }

        public int compareTo(Node that) { return this.freq - that.freq; }
    }

    private static Node buildTrie(int[] freq) {
        PriorityQueue<Node> pq = new PriorityQueue<>();
        for (char c = 0; c < R; c++)
            if (freq[c] > 0) pq.add(new Node(c, freq[c], null, null));
        while (pq.size() > 1) {
            Node x = pq.poll();
            Node y = pq.poll();
            pq.add(new Node('\0', x.freq + y.freq, x, y));
        }
        return pq.poll();
    }

    private static void buildCode(String[] st, Node x, String s) {
        if (x.isLeaf()) { st[x.ch] = s; return; }
        buildCode(st, x.left, s + '0');
        buildCode(st, x.right, s + '1');
    }

    // Returns the bit-encoded trie, the input length, and the code bits, concatenated as a string of '0'/'1'.
    public static String compress(String input) {
        int[] freq = new int[R];
        for (char c : input.toCharArray()) freq[c]++;
        Node root = buildTrie(freq);

        String[] st = new String[R];
        buildCode(st, root, "");

        StringBuilder out = new StringBuilder();
        writeTrie(root, out);
        out.append(Integer.toBinaryString(0x10000 | input.length()).substring(1)); // 16-bit length
        for (char c : input.toCharArray()) out.append(st[c]);
        return out.toString();
    }

    private static void writeTrie(Node x, StringBuilder out) {
        if (x.isLeaf()) {
            out.append('1');
            out.append(Integer.toBinaryString(0x100 | x.ch).substring(1)); // 8-bit char
            return;
        }
        out.append('0');
        writeTrie(x.left, out);
        writeTrie(x.right, out);
    }

    private static int pos; // read cursor, shared across the single compress/expand call

    public static String expand(String bits) {
        pos = 0;
        Node root = readTrie(bits);
        int n = Integer.parseInt(bits.substring(pos, pos + 16), 2);
        pos += 16;
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            Node x = root;
            while (!x.isLeaf())
                x = (bits.charAt(pos++) == '1') ? x.right : x.left;
            out.append(x.ch);
        }
        return out.toString();
    }

    private static Node readTrie(String bits) {
        if (bits.charAt(pos++) == '1') {
            char ch = (char) Integer.parseInt(bits.substring(pos, pos + 8), 2);
            pos += 8;
            return new Node(ch, 0, null, null);
        }
        return new Node('\0', 0, readTrie(bits), readTrie(bits));
    }

    public static void main(String[] args) {
        String[] tests = {"ABRACADABRA!", "it was the best of times it was the worst of times"};
        for (String s : tests) {
            String compressed = compress(s);
            String expanded = expand(compressed);
            StdOut.println("input: " + s);
            StdOut.println("compressed bits: " + compressed.length() + " (original ASCII: " + (s.length() * 8) + ")");
            StdOut.println("round-trip matches: " + expanded.equals(s));
            if (!expanded.equals(s)) throw new RuntimeException("FAIL: Huffman round-trip mismatch for \"" + s + "\"");
        }
        StdOut.println("OK: Huffman compress/expand round-trips correctly on both test cases.");
    }
}
