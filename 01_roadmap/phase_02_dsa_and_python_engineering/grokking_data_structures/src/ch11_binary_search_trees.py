"""
Chapter 11 — Binary Search Trees: A Balanced Container
A story in runnable Python.

Mira is organizing numbered cards. She chooses a Binary Search Tree (BST):
values <= a node go left; values > a node go right.

This script demonstrates the chapter's core topics:
search, insertion, traversal, minimum/maximum, deletion, predecessor/successor,
and why a plain BST can become skewed. It does not implement AVL, red-black,
or 2–3 trees; the chapter mentions balanced-tree families but does not teach
their full implementations.
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Insert while preserving the chapter's BST rule; duplicates go left."""
        if self.root is None:
            self.root = Node(value)
            return

        current = self.root
        while True:
            if value <= current.value:
                if current.left is None:
                    current.left = Node(value)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(value)
                    return
                current = current.right

    def search(self, target):
        """Return the matching node, or None."""
        current = self.root
        while current is not None:
            if target == current.value:
                return current
            current = current.left if target < current.value else current.right
        return None

    def minimum(self, node=None):
        current = self.root if node is None else node
        if current is None:
            return None
        while current.left is not None:
            current = current.left
        return current

    def maximum(self, node=None):
        current = self.root if node is None else node
        if current is None:
            return None
        while current.right is not None:
            current = current.right
        return current

    def preorder(self):
        """Node, left, right."""
        result = []

        def visit(node):
            if node is not None:
                result.append(node.value)
                visit(node.left)
                visit(node.right)

        visit(self.root)
        return result

    def inorder(self):
        """Left, node, right — produces sorted values in a BST."""
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.value)
                visit(node.right)

        visit(self.root)
        return result

    def postorder(self):
        """Left, right, node."""
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                visit(node.right)
                result.append(node.value)

        visit(self.root)
        return result

    def delete(self, target):
        """Remove one node with the given value, if there is one.

        If the value is not in the tree, nothing happens and no exception is
        raised. The chapter's version raises ValueError instead; that is an
        API difference, not a bug.
        """
        self.root = self._delete(self.root, target)

    def _delete(self, node, target):
        if node is None:
            return None

        if target < node.value:
            node.left = self._delete(node.left, target)
        elif target > node.value:
            node.right = self._delete(node.right, target)
        else:
            # Case 1: leaf — remove the node.
            if node.left is None and node.right is None:
                return None
            # Case 2: one child — promote that child.
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Case 3: two children — replace with predecessor:
            # the maximum value in the left subtree.
            predecessor = self.maximum(node.left)
            # This overwrites the node's value in place, so nodes in this
            # script are mutable. The chapter's node values cannot change after
            # creation, so its deletion replaces the node itself instead.
            # This is a simplification of the same idea.
            node.value = predecessor.value
            node.left = self._delete(node.left, predecessor.value)

        return node

    def predecessor(self, target):
        """Return the greatest stored value strictly smaller than target.

        The target does not need to exist in the tree, and stored duplicates
        do not change the result. Works without parent links: walk down from
        the root and remember the last node where we went right.
        """
        current = self.root
        candidate = None
        while current is not None:
            if target <= current.value:
                current = current.left
            else:
                candidate = current
                current = current.right
        return None if candidate is None else candidate.value

    def successor(self, target):
        """Return the smallest stored value strictly greater than target.

        The target does not need to exist in the tree, and stored duplicates
        do not change the result. Works without parent links: walk down from
        the root and remember the last node where we went left.
        """
        current = self.root
        candidate = None
        while current is not None:
            if target >= current.value:
                current = current.right
            else:
                candidate = current
                current = current.left
        return None if candidate is None else candidate.value

    def height(self):
        """Height in links; this script defines an empty tree's height as -1."""

        def measure(node):
            if node is None:
                return -1
            return 1 + max(measure(node.left), measure(node.right))

        return measure(self.root)


def tell_the_story():
    print("STORY 1 — Mira builds a card cabinet")
    tree = BinarySearchTree()
    for value in [8, 4, 12, 2, 6, 10, 14, 5, 7]:
        tree.insert(value)

    print("In-order (sorted):", tree.inorder())
    print("Pre-order:", tree.preorder())
    print("Post-order:", tree.postorder())
    found = tree.search(10)
    print("Search 10:", found.value if found else None)
    print("Search 99:", tree.search(99))
    print("Minimum / maximum:", tree.minimum().value, "/", tree.maximum().value)
    print("Predecessor / successor of 8:", tree.predecessor(8), "/", tree.successor(8))

    print("\nSTORY 2 — Mira removes cards")
    tree.delete(2)  # Leaf case.
    print("After deleting leaf 2:", tree.inorder())
    tree.delete(4)  # One-child case in the updated tree.
    print("After deleting 4:", tree.inorder())
    tree.delete(8)  # Two-child case: predecessor replaces the root value.
    print("After deleting 8:", tree.inorder())

    print("\nSTORY 3 — The trap of sorted insertion")
    skewed = BinarySearchTree()
    for value in [1, 2, 3, 4, 5]:
        skewed.insert(value)
    print("In-order:", skewed.inorder())
    print("Height:", skewed.height())
    print(
        "Lesson: operations take O(h), where h is tree height. "
        "A balanced tree has h = O(log n); a skewed tree can have h = O(n)."
    )
    print(
        "Repeated deletions using the predecessor (the maximum of the "
        "left subtree) can make the left side smaller over time, causing "
        "the tree to become skewed. Randomly alternating between "
        "predecessor and successor may help, but does not guarantee balance."
    )


if __name__ == "__main__":
    tell_the_story()
