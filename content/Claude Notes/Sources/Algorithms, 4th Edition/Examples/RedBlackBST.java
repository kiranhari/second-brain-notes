// Algorithms, 4th Edition, Section 3.3 — left-leaning red-black BST.
// put()/get() only; delete() is deferred to exercises by the book itself
// and omitted here as genuinely advanced/out of scope for this note.
import java.util.ArrayList;
import java.util.List;

public class RedBlackBST<Key extends Comparable<Key>, Value> {
    private static final boolean RED = true;
    private static final boolean BLACK = false;

    private Node root;

    private class Node {
        Key key;
        Value val;
        Node left, right;
        int n;
        boolean color;
        Node(Key key, Value val, int n, boolean color) {
            this.key = key; this.val = val; this.n = n; this.color = color;
        }
    }

    private boolean isRed(Node x) { return x != null && x.color == RED; }
    private int size(Node x) { return x == null ? 0 : x.n; }
    public int size() { return size(root); }

    private Node rotateLeft(Node h) {
        Node x = h.right;
        h.right = x.left;
        x.left = h;
        x.color = h.color;
        h.color = RED;
        x.n = h.n;
        h.n = size(h.left) + size(h.right) + 1;
        return x;
    }

    private Node rotateRight(Node h) {
        Node x = h.left;
        h.left = x.right;
        x.right = h;
        x.color = h.color;
        h.color = RED;
        x.n = h.n;
        h.n = size(h.left) + size(h.right) + 1;
        return x;
    }

    private void flipColors(Node h) {
        h.color = RED;
        h.left.color = BLACK;
        h.right.color = BLACK;
    }

    public void put(Key key, Value val) {
        root = put(root, key, val);
        root.color = BLACK;
    }

    private Node put(Node h, Key key, Value val) {
        if (h == null) return new Node(key, val, 1, RED);
        int cmp = key.compareTo(h.key);
        if (cmp < 0) h.left = put(h.left, key, val);
        else if (cmp > 0) h.right = put(h.right, key, val);
        else h.val = val;

        if (isRed(h.right) && !isRed(h.left)) h = rotateLeft(h);
        if (isRed(h.left) && isRed(h.left.left)) h = rotateRight(h);
        if (isRed(h.left) && isRed(h.right)) flipColors(h);
        h.n = size(h.left) + size(h.right) + 1;
        return h;
    }

    public Value get(Key key) {
        Node x = root;
        while (x != null) {
            int cmp = key.compareTo(x.key);
            if (cmp < 0) x = x.left;
            else if (cmp > 0) x = x.right;
            else return x.val;
        }
        return null;
    }

    public boolean contains(Key key) { return get(key) != null; }

    public Iterable<Key> keys() {
        List<Key> list = new ArrayList<>();
        inorder(root, list);
        return list;
    }
    private void inorder(Node x, List<Key> list) {
        if (x == null) return;
        inorder(x.left, list);
        list.add(x.key);
        inorder(x.right, list);
    }

    // Verifies perfect black balance (every root-to-null path has the same
    // number of black links) and that no node has two consecutive red links.
    public boolean isBalanced() {
        int black = 0;
        Node x = root;
        while (x != null) { if (!isRed(x)) black++; x = x.left; }
        return isBalanced(root, black) && noConsecutiveRed(root);
    }
    private boolean isBalanced(Node x, int black) {
        if (x == null) return black == 0;
        if (!isRed(x)) black--;
        return isBalanced(x.left, black) && isBalanced(x.right, black);
    }
    private boolean noConsecutiveRed(Node x) {
        if (x == null) return true;
        if (isRed(x) && (isRed(x.left) || isRed(x.right))) return false;
        return noConsecutiveRed(x.left) && noConsecutiveRed(x.right);
    }
}
