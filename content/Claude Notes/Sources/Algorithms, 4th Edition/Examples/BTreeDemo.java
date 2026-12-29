import java.util.ArrayList;
import java.util.List;

public class BTreeDemo {
    public static void main(String[] args) {
        BTreeSET<Integer> set = new BTreeSET<>();
        List<Integer> inserted = new ArrayList<>();
        int N = 5000;
        for (int i = 0; i < N; i++) {
            int key = StdRandom.uniform(0, 1_000_000);
            set.add(key);
            inserted.add(key);
        }
        boolean allFound = true;
        for (int key : inserted) if (!set.contains(key)) allFound = false;
        System.out.println(allFound ? "OK: all " + N + " inserted keys found." : "FAIL: a key was missing.");

        boolean noFalsePositive = true;
        for (int i = 0; i < 1000; i++) {
            int probe = -1 - StdRandom.uniform(1, 1000); // guaranteed negative, never inserted
            if (set.contains(probe)) noFalsePositive = false;
        }
        System.out.println(noFalsePositive ? "OK: no false positives on absent keys." : "FAIL: false positive found.");

        System.out.println("Tree height for N=" + N + " keys: " + set.height()
                + " (order M=4 here, deliberately small to exercise splitting often;"
                + " Proposition B's dramatic 4-5-probe claim needs M in the hundreds/thousands,"
                + " but height staying ~constant rather than growing with N is the same effect)");
    }
}
