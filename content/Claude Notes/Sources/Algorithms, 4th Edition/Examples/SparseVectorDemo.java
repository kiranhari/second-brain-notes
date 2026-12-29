// Verifies SparseVector.dot() against the book's worked example matrix row
// (p.502) and against brute-force dense dot product on a larger random case.
public class SparseVectorDemo {
    public static void main(String[] args) {
        double[] x = {.90, .36, .36, .18, .04};
        SparseVector row = new SparseVector();
        row.put(1, .36); row.put(2, .36); row.put(3, .18);
        double expected = x[1]*.36 + x[2]*.36 + x[3]*.18;
        if (Math.abs(row.dot(x) - expected) > 1e-12) throw new AssertionError("Row dot mismatch");
        if (row.size() != 3) throw new AssertionError("Expected 3 nonzero entries");
        System.out.println("OK: SparseVector.dot() matches the book's row-2 example (" + row.dot(x) + ").");

        int n = 2000;
        double[] dense = new double[n];
        SparseVector sparse = new SparseVector();
        for (int i = 0; i < n; i += 37) { dense[i] = i * 0.5; sparse.put(i, i * 0.5); }
        double[] other = new double[n];
        for (int i = 0; i < n; i++) other[i] = (i % 7) - 3;
        double denseDot = 0.0;
        for (int i = 0; i < n; i++) denseDot += dense[i] * other[i];
        if (Math.abs(sparse.dot(other) - denseDot) > 1e-9) throw new AssertionError("Sparse/dense mismatch");
        System.out.println("OK: sparse dot product matches brute-force dense dot product for " + n + " entries.");
    }
}
