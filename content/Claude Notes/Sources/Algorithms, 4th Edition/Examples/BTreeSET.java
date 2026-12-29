import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

// From Algorithms, 4th Edition, Sedgewick & Wayne, Section 6.2 (Algorithm 6.12).
// In-memory B-tree SET: Page is backed by a simple sorted ArrayList (per Exercise 6.15's
// suggestion of a BinarySearchST-based Page), not a real external file/disk page.
public class BTreeSET<Key extends Comparable<Key>> {
    private static final int M = 4; // order: each node has 2..M-1 (internal) key-link pairs

    private static final class Page<K extends Comparable<K>> {
        boolean external;
        List<K> keys = new ArrayList<>();      // external: client keys; internal: routing copies
        List<Page<K>> children = new ArrayList<>(); // internal only, one more than keys.size() - 1... see next(key)

        Page(boolean external) { this.external = external; }

        boolean isFull() { return keys.size() >= M; }

        // internal: find index of child subtree that could contain key.
        // keys.get(0) is never inspected (it may be stale after splits deep in
        // child 0's subtree) -- child 0 is always the catch-all leftmost subtree.
        int nextIndex(K key) {
            int i = 0;
            while (i < keys.size() - 1 && key.compareTo(keys.get(i + 1)) >= 0) i++;
            return i;
        }

        Page<K> next(K key) { return children.get(nextIndex(key)); }

        boolean contains(K key) { return Collections.binarySearch(keys, key) >= 0; }

        void addExternal(K key) {
            int pos = -(Collections.binarySearch(keys, key) + 1);
            if (pos >= 0) keys.add(pos, key);
        }

        // insert a new sibling immediately after the child at childIndex, which is
        // exactly where it split from -- never searched for by (possibly stale) key,
        // since only the split point itself is structurally guaranteed correct.
        void insertSiblingAfter(int childIndex, K minKey, Page<K> sib) {
            keys.add(childIndex + 1, minKey);
            children.add(childIndex + 1, sib);
        }

        K minKey() { return keys.get(0); }

        // append a child to the end (used only when building a brand-new root)
        void appendChild(K minKey, Page<K> child) {
            keys.add(minKey);
            children.add(child);
        }

        // split this (overflowed) page; return new page holding the upper half
        Page<K> split() {
            int half = keys.size() / 2;
            Page<K> sib = new Page<>(external);
            if (external) {
                sib.keys.addAll(keys.subList(half, keys.size()));
                keys = new ArrayList<>(keys.subList(0, half));
            } else {
                sib.keys.addAll(keys.subList(half, keys.size()));
                sib.children.addAll(children.subList(half, children.size()));
                keys = new ArrayList<>(keys.subList(0, half));
                children = new ArrayList<>(children.subList(0, half));
            }
            return sib;
        }
    }

    private Page<Key> root;

    public BTreeSET() { root = new Page<>(true); }

    public boolean contains(Key key) { return contains(root, key); }

    private boolean contains(Page<Key> h, Key key) {
        if (h.external) return h.contains(key);
        return contains(h.next(key), key);
    }

    public void add(Key key) {
        add(root, key);
        if (root.isFull()) {
            Page<Key> left = root;
            Page<Key> right = root.split();
            Page<Key> newRoot = new Page<>(false);
            newRoot.appendChild(left.minKey(), left);
            newRoot.appendChild(right.minKey(), right);
            root = newRoot;
        }
    }

    private void add(Page<Key> h, Key key) {
        if (h.external) { h.addExternal(key); return; }
        int i = h.nextIndex(key);
        Page<Key> next = h.children.get(i);
        add(next, key);
        if (next.isFull()) {
            Page<Key> sib = next.split();
            h.insertSiblingAfter(i, sib.minKey(), sib);
        }
    }

    // height from root to an external node (0 if root itself is external)
    public int height() {
        int h = 0;
        Page<Key> p = root;
        while (!p.external) { h++; p = p.children.get(0); }
        return h;
    }
}
