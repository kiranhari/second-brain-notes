import java.util.ArrayList;
import java.util.List;

// From Algorithms, 4th Edition, Sedgewick & Wayne, Algorithm 5.11 (pp.842,844).
// In-memory version: operates on int[] codewords instead of a raw bitstream
// (this vault has no BinaryStdIn/BinaryStdOut infrastructure); the dictionary
// construction and the "tricky situation" fix are unchanged from the book.
public class LZW {
    private static final int R = 256;
    private static final int L = 4096;

    public static List<Integer> compress(String input) {
        TST<Integer> st = new TST<>();
        for (int i = 0; i < R; i++) st.put("" + (char) i, i);
        int code = R + 1;

        List<Integer> out = new ArrayList<>();
        while (input.length() > 0) {
            String s = st.longestPrefixOf(input);
            out.add(st.get(s));
            int t = s.length();
            if (t < input.length() && code < L)
                st.put(input.substring(0, t + 1), code++);
            input = input.substring(t);
        }
        out.add(R); // EOF
        return out;
    }

    public static String expand(List<Integer> codewords) {
        String[] st = new String[L];
        int i;
        for (i = 0; i < R; i++) st[i] = "" + (char) i;
        st[i++] = " "; // unused lookahead slot for EOF

        int idx = 0;
        int codeword = codewords.get(idx++);
        String val = st[codeword];
        StringBuilder out = new StringBuilder();
        while (true) {
            out.append(val);
            codeword = codewords.get(idx++);
            if (codeword == R) break;
            String s = st[codeword];
            if (i == codeword) // tricky situation: lookahead codeword not yet in table
                s = val + val.charAt(0);
            if (i < L) st[i++] = val + s.charAt(0);
            val = s;
        }
        return out.toString();
    }

    public static void main(String[] args) {
        String[] tests = {"ABRACADABRABRABRA", "ABABABA"};
        for (String s : tests) {
            List<Integer> compressed = compress(s);
            String expanded = expand(compressed);
            StdOut.println("input: " + s);
            StdOut.println("codewords (" + compressed.size() + "): " + compressed);
            StdOut.println("round-trip matches: " + expanded.equals(s));
            if (!expanded.equals(s)) throw new RuntimeException("FAIL: LZW round-trip mismatch for \"" + s + "\"");
        }
        StdOut.println("OK: LZW compress/expand round-trips correctly on both test cases, including the tricky cScSc situation (ABABABA).");
    }
}
