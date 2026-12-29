// Algorithms, 4th Edition, Section 3.1 — unordered linked-list symbol table.
public class SequentialSearchST<Key, Value> {
    private Node first;

    private class Node {
        Key key;
        Value val;
        Node next;
        Node(Key key, Value val, Node next) {
            this.key = key;
            this.val = val;
            this.next = next;
        }
    }

    public Value get(Key key) {
        for (Node x = first; x != null; x = x.next)
            if (key.equals(x.key)) return x.val;
        return null;
    }

    public void put(Key key, Value val) {
        for (Node x = first; x != null; x = x.next)
            if (key.equals(x.key)) { x.val = val; return; }
        first = new Node(key, val, first);
    }

    public boolean contains(Key key) { return get(key) != null; }

    public int size() {
        int n = 0;
        for (Node x = first; x != null; x = x.next) n++;
        return n;
    }

    public Iterable<Key> keys() {
        java.util.List<Key> list = new java.util.ArrayList<>();
        for (Node x = first; x != null; x = x.next) list.add(x.key);
        return list;
    }
}
