import java.util.Scanner;

// Minimal reimplementation of the methods BinarySearch.java needs from the
// booksite's StdIn.java (Sedgewick & Wayne). Not a full reproduction of theirs.
public final class StdIn {
    private static final Scanner SCANNER = new Scanner(System.in);
    private StdIn() { }

    public static boolean isEmpty() { return !SCANNER.hasNext(); }
    public static int readInt() { return SCANNER.nextInt(); }
    public static double readDouble() { return SCANNER.nextDouble(); }
    public static String readString() { return SCANNER.next(); }
    public static String readLine() { return SCANNER.nextLine(); }
    public static boolean hasNextLine() { return SCANNER.hasNextLine(); }
    public static String readAll() {
        StringBuilder sb = new StringBuilder();
        while (SCANNER.hasNextLine()) sb.append(SCANNER.nextLine()).append('\n');
        return sb.toString();
    }
}
