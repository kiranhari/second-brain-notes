"""
Binary search tree (Skiena, ADM 2nd ed., Section 3.4.1).
Insert/search follow the book's recursive C routines; delete handles all
three cases (leaf, one child, two children via in-order-successor relabel).
"""


class Node:
    __slots__ = ("item", "left", "right", "parent")

    def __init__(self, item, parent=None):
        self.item = item
        self.left = None
        self.right = None
        self.parent = parent


class BST:
    def __init__(self):
        self.root = None

    def insert(self, x):
        if self.root is None:
            self.root = Node(x)
            return
        node = self.root
        while True:
            if x < node.item:
                if node.left is None:
                    node.left = Node(x, node)
                    return
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(x, node)
                    return
                node = node.right

    def search(self, x):
        node = self.root
        while node is not None:
            if x == node.item:
                return node
            node = node.left if x < node.item else node.right
        return None

    def find_min(self, node=None):
        node = self.root if node is None else node
        if node is None:
            return None
        while node.left is not None:
            node = node.left
        return node

    def traverse(self):
        """In-order traversal -> sorted order (book, p.79)."""
        out = []

        def _walk(n):
            if n is None:
                return
            _walk(n.left)
            out.append(n.item)
            _walk(n.right)

        _walk(self.root)
        return out

    def delete(self, x):
        node = self.search(x)
        if node is None:
            return False
        self._delete_node(node)
        return True

    def _delete_node(self, node):
        # Case: two children -> relabel with in-order successor, delete that node instead.
        if node.left is not None and node.right is not None:
            succ = self.find_min(node.right)
            node.item = succ.item
            self._delete_node(succ)
            return

        # Case: zero or one child -> splice the single child (or None) up.
        child = node.left if node.left is not None else node.right
        parent = node.parent
        if child is not None:
            child.parent = parent
        if parent is None:
            self.root = child
        elif parent.left is node:
            parent.left = child
        else:
            parent.right = child


if __name__ == "__main__":
    t = BST()
    values = [5, 2, 8, 1, 3, 7, 9, 4, 6]
    for v in values:
        t.insert(v)

    sorted_out = t.traverse()
    print("Inserted:", values)
    print("In-order traversal (sorted):", sorted_out)
    assert sorted_out == sorted(values), "BST in-order traversal must yield sorted order"

    # Leaf deletion (1 has no children)
    t.delete(1)
    after_leaf = t.traverse()
    print("After deleting leaf 1:", after_leaf)
    assert after_leaf == sorted([v for v in values if v != 1])

    # One-child deletion (after removing 1, node 2 has only child 3)
    t.delete(2)
    after_one_child = t.traverse()
    print("After deleting one-child node 2:", after_one_child)
    assert after_one_child == sorted([v for v in values if v not in (1, 2)])

    # Two-children deletion (8 has children 7 and 9)
    t.delete(8)
    after_two_children = t.traverse()
    print("After deleting two-child node 8:", after_two_children)
    assert after_two_children == sorted([v for v in values if v not in (1, 2, 8)])

    assert t.search(5) is not None and t.search(1) is None
    print("Self-check passed: deletions preserve BST sortedness and search correctness.")
