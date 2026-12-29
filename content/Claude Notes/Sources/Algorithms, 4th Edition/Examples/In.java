import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
import java.util.StringTokenizer;

// Minimal reimplementation of the booksite's In.java (Sedgewick & Wayne):
// the static readInts() used since Section 1.1, plus the instance-based
// line/token reading used by the Section 3.5 dictionary and indexing clients.
public class In {
    private final String content;
    private List<String> lines;
    private int lineIndex = 0;
    private Scanner tokenScanner;

    public In(String name) { content = readAll(name); }
    public In(java.io.File file) { content = readAll(file.getPath()); }

    private static String readAll(String name) {
        try {
            return new String(Files.readAllBytes(Paths.get(name)));
        } catch (IOException e) {
            throw new RuntimeException("Could not read " + name, e);
        }
    }

    private void ensureLines() {
        if (lines == null) {
            lines = new ArrayList<>();
            for (String line : content.split("\n", -1)) lines.add(line);
            if (!lines.isEmpty() && lines.get(lines.size() - 1).isEmpty())
                lines.remove(lines.size() - 1);
        }
    }

    public boolean hasNextLine() { ensureLines(); return lineIndex < lines.size(); }
    public String readLine() { ensureLines(); return lines.get(lineIndex++); }
    public String readAll() { return content; }

    private void ensureTokens() { if (tokenScanner == null) tokenScanner = new Scanner(content); }
    public boolean isEmpty() { ensureTokens(); return !tokenScanner.hasNext(); }
    public String readString() { ensureTokens(); return tokenScanner.next(); }
    public int readInt() { ensureTokens(); return tokenScanner.nextInt(); }
    public double readDouble() { ensureTokens(); return tokenScanner.nextDouble(); }

    public static int[] readInts(String name) {
        String text = readAll(name);
        StringTokenizer st = new StringTokenizer(text);
        List<Integer> values = new ArrayList<>();
        while (st.hasMoreTokens()) values.add(Integer.parseInt(st.nextToken()));
        int[] a = new int[values.size()];
        for (int i = 0; i < a.length; i++) a[i] = values.get(i);
        return a;
    }
}
