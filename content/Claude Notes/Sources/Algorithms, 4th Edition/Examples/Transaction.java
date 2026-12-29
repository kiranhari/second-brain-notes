import java.util.Comparator;

public class Transaction implements Comparable<Transaction> {
    private final String who;
    private final int when;
    private final double amount;

    public Transaction(String who, int when, double amount) {
        this.who = who;
        this.when = when;
        this.amount = amount;
    }

    public String who() { return who; }
    public int when() { return when; }
    public double amount() { return amount; }

    public int compareTo(Transaction that) {
        return Double.compare(this.amount, that.amount);
    }

    public String toString() {
        return who + " " + when + " " + amount;
    }

    public static class WhoOrder implements Comparator<Transaction> {
        public int compare(Transaction v, Transaction w) {
            return v.who.compareTo(w.who);
        }
    }

    public static class WhenOrder implements Comparator<Transaction> {
        public int compare(Transaction v, Transaction w) {
            return Integer.compare(v.when, w.when);
        }
    }

    public static class HowMuchOrder implements Comparator<Transaction> {
        public int compare(Transaction v, Transaction w) {
            return Double.compare(v.amount, w.amount);
        }
    }
}
