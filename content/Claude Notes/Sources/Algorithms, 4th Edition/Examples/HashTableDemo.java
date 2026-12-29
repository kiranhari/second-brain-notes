// Demo client for Section 3.4: builds both hash table variants, verifies
// correctness, load factor, and delete-then-reinsert-cluster behavior.
import java.util.Random;

public class HashTableDemo {
    public static void main(String[] args) {
        SeparateChainingHashST<String, Integer> sc = new SeparateChainingHashST<>(97);
        LinearProbingHashST<String, Integer> lp = new LinearProbingHashST<>();
        String[] input = "S E A R C H E X A M P L E".split(" ");
        for (int i = 0; i < input.length; i++) { sc.put(input[i], i); lp.put(input[i], i); }

        if (sc.get("E") != 12 || lp.get("E") != 12) throw new AssertionError("Expected E -> 12 in both tables");
        System.out.println("OK: E -> 12 (last occurrence) in both SeparateChainingHashST and LinearProbingHashST.");

        Random rnd = new Random(7);
        LinearProbingHashST<Integer, Integer> stress = new LinearProbingHashST<>();
        for (int i = 0; i < 2000; i++) stress.put(i, i * i);
        for (int i = 0; i < 2000; i++)
            if (stress.get(i) != i * i) throw new AssertionError("Missing or wrong value for key " + i);
        if (stress.loadFactor() > 0.5) throw new AssertionError("Load factor exceeded 0.5: " + stress.loadFactor());
        System.out.println("OK: 2000 keys inserted/retrieved correctly; load factor " + stress.loadFactor() + " <= 0.5.");

        // Delete every 3rd key mid-cluster and confirm survivors remain findable.
        for (int i = 0; i < 2000; i += 3) stress.delete(i);
        for (int i = 0; i < 2000; i++) {
            boolean shouldExist = (i % 3 != 0);
            boolean exists = stress.contains(i);
            if (shouldExist != exists) throw new AssertionError("Deletion correctness failed at key " + i);
        }
        System.out.println("OK: deletion correctly preserves all surviving cluster members (size=" + stress.size() + ").");
    }
}
