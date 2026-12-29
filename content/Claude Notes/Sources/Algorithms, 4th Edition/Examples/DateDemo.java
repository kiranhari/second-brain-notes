// Demo/test client for Date.java, exercising construction, toString(), equals(),
// and the aliasing-vs-equality distinction discussed in Section 1.2.
public class DateDemo {
    public static void main(String[] args) {
        Date a = new Date(12, 31, 1999);
        Date b = new Date(12, 31, 1999); // separate object, same field values
        Date c = a;                       // aliased reference, same object as a

        StdOut.println("a = " + a);
        StdOut.println("b = " + b);
        StdOut.println("a == b: " + (a == b));           // false: different objects
        StdOut.println("a.equals(b): " + a.equals(b));    // true: same state
        StdOut.println("a == c: " + (a == c));             // true: aliased
        StdOut.println("a.equals(c): " + a.equals(c));     // true
        StdOut.println("a.equals(null): " + a.equals(null)); // false, per contract
    }
}
