"""
Grokking Algorithms — Chapter 8: Balanced Trees
A story-style learning file for the src/ folder.

The chapter's journey:
1. Why trees can combine useful properties of arrays and linked lists.
2. How a Binary Search Tree (BST) orders values.
3. Why height determines search performance.
4. How an AVL tree uses rotations to rebalance itself.
5. How height and balance factor help detect imbalance.
6. How splay trees adapt to how values are looked up (concept only).
7. How B-trees reduce disk access (concept only).

This is a teaching example, not a complete production AVL implementation.
The book explicitly says it covers only one rotation case and does not
attempt to teach every AVL rotation case.
"""


# ============================================================
# Scene 0 — Why Trees?
# ============================================================


def tell_the_motivation_story():
    print("\nSCENE 0 — Why trees?")
    print("Sorted array:  search O(log n), insertion O(n).")
    print("Linked list:   search O(n),     insertion O(1) at a known position.")
    print("Balanced BST:  search O(log n), insertion O(log n).")
    print("A balanced BST is fast at both.")


# ============================================================
# Scene 1 — The BST's Rule
# ============================================================


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# This class is an ordinary BST: no rotations, no balancing.
# Scene 0 describes a balanced BST; the code here shows the problem
# that balancing (AVL) solves.
class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Insert a value using the BST ordering rule."""
        if self.root is None:
            self.root = Node(value)
            return

        current = self.root

        while True:
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    return
                current = current.left
            else:
                # Duplicate values are inserted into the right subtree.
                # This is a design choice of this implementation; the book's
                # rule only says that larger values go to the right.
                if current.right is None:
                    current.right = Node(value)
                    return
                current = current.right

    def search(self, value):
        """Search follows only one branch at each comparison."""
        current = self.root

        while current is not None:
            if value == current.value:
                return current
            if value < current.value:
                current = current.left
            else:
                current = current.right

        return None

    # Teaching addition, not from the book.
    def inorder(self, node=None, values=None):
        """Visit left subtree, node, then right subtree.

        In a BST, this produces the values in ascending order.
        """
        if values is None:
            values = []
        if node is None:
            node = self.root
            if node is None:
                return values

        if node.left is not None:
            self.inorder(node.left, values)
        values.append(node.value)
        if node.right is not None:
            self.inorder(node.right, values)
        return values

    # Teaching addition, not from the book.
    def height(self, node=None):
        """Height measured in edges; an empty tree has height -1."""
        if node is None:
            return -1 if self.root is None else self._height(self.root)
        return self._height(node)

    def _height(self, node):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))


# ============================================================
# Scene 2 — The Problem: Sorted Insertions Can Make a Tall Tree
# ============================================================


def tell_the_skewed_tree_story():
    print("\nSCENE 2 — Insert values in sorted order")

    tree = BinarySearchTree()
    for value in [10, 20, 30, 40, 50]:
        tree.insert(value)

    print("Values:", tree.inorder())
    print("Height:", tree.height())
    print("The tree becomes a chain, much like a linked list.")
    print("Search can degrade to O(n) when tree height is O(n).")


# ============================================================
# Scene 3 — A Rotation Changes the Shape, Not the BST Ordering
# ============================================================


def rotate_left(root):
    r"""
    Perform one left rotation around root.

          A                  B
           \                /
            B      ->      A
           /                \
          T2                 T2

    The middle subtree T2 is moved so the BST ordering remains valid.
    This demonstrates the left rotation discussed in the chapter.
    It is not, by itself, a complete AVL balancing algorithm.
    """
    if root is None or root.right is None:
        return root

    new_root = root.right
    middle_subtree = new_root.left

    new_root.left = root
    root.right = middle_subtree

    return new_root


# Teaching helpers, not from the book.
def inorder_from(node):
    if node is None:
        return []
    return inorder_from(node.left) + [node.value] + inorder_from(node.right)


def height_from(node):
    if node is None:
        return -1
    return 1 + max(height_from(node.left), height_from(node.right))


def tell_the_rotation_story():
    print("\nSCENE 3 — Rotate a three-node right-heavy tree")

    # Before rotation:
    #
    #     10
    #       \
    #        20
    #          \
    #           30
    #
    root = Node(10)
    root.right = Node(20)
    root.right.right = Node(30)

    print("Before rotation:", inorder_from(root))
    print("Before height:", height_from(root))

    root = rotate_left(root)

    # After rotation:
    #
    #       20
    #      /  \
    #    10    30
    #
    print("After rotation:", inorder_from(root))
    print("After height:", height_from(root))
    print("The inorder order is unchanged, so the BST ordering is preserved.")
    print("A rotation changes the tree's shape but preserves the BST ordering,")
    print("so search still works after it.")


# ============================================================
# Scene 4 — Height and Balance Factor
# ============================================================


def balance_factor(node):
    """
    Balance factor convention used in this teaching example:
    height(left subtree) - height(right subtree).

    A factor of -1, 0, or 1 is acceptable for an AVL node.
    A value below -1 or above 1 indicates imbalance.

    Here the heights are recomputed from scratch on every call, so this
    function takes O(n) time in the worst case. In a real AVL tree, each
    node stores either its height or its balance factor (not necessarily
    both), so the check takes O(1) time.
    """
    if node is None:
        return 0
    return height_from(node.left) - height_from(node.right)


def tell_the_balance_factor_story():
    print("\nSCENE 4 — Read the balance factor")

    root = Node(20)
    root.left = Node(10)
    root.right = Node(30)

    print("Balanced tree height:", height_from(root))
    print("Root balance factor:", balance_factor(root))

    # Built by hand so we can inspect the imbalance. In a real AVL tree, the
    # rotation would happen right after 50 is inserted, at the lowest
    # unbalanced ancestor (node 30).
    root.right.right = Node(40)
    root.right.right.right = Node(50)

    # After an insertion, check the new node's ancestors from the bottom up.
    path_to_new_node = [root, root.right, root.right.right, root.right.right.right]

    print("After inserting 50, check from the new node up to the root:")
    for node in reversed(path_to_new_node):
        factor = balance_factor(node)
        print(f"  Node {node.value}: balance factor {factor}")
        if factor < -1 or factor > 1:
            print(
                f"  Node {node.value} is the lowest unbalanced ancestor: rotate here."
            )
            break

    print("A balance factor outside -1..1 signals that rebalancing is needed.")
    print("After inserting a value, an AVL tree:")
    print("1. Inserts it as in an ordinary BST.")
    print("2. Updates height or balance-factor information for its ancestors.")
    print("3. Rotates at an unbalanced ancestor, if there is one.")
    print("According to the book, at most one rebalancing is needed.")


# ============================================================
# Scene 5 — Splay Trees (concept only)
# ============================================================


def tell_the_splay_tree_story():
    print("\nSCENE 5 — Splay trees (concept only)")
    print("A splay tree moves a node to the root whenever it is looked up.")
    print("Recently looked-up values tend to stay close to the root.")
    print("Trade-off: a single operation is not guaranteed to be O(log n),")
    print("but over a sequence of n searches the total time is O(n log n),")
    print("which is an amortized O(log n) per search.")


# ============================================================
# Scene 6 — B-Trees (concept only)
# ============================================================


def tell_the_b_tree_story():
    print("\nSCENE 6 — B-trees (concept only)")
    print("A B-tree is a generalized form of binary tree.")
    print("A node can hold more than one key and have more than two children.")
    print("An internal node with k keys has k + 1 children.")
    print("The tree is wide and shallow, so fewer levels must be read.")
    print("Databases use B-trees because reading from disk (seek time) is slow;")
    print("a node is typically sized so that one read brings in many keys.")


# ============================================================
# Final Mental Model
# ============================================================


def main():
    print("Grokking Algorithms — Chapter 8: Balanced Trees")
    print("=" * 54)

    tell_the_motivation_story()
    tell_the_skewed_tree_story()
    tell_the_rotation_story()
    tell_the_balance_factor_story()
    tell_the_splay_tree_story()
    tell_the_b_tree_story()

    print("\nCHAPTER TAKEAWAYS")
    print("- A BST sends smaller values left and larger values right.")
    print("- Search performance depends on tree height.")
    print("- Height O(log n) gives O(log n) search and insertion.")
    print("- A skewed BST can have height O(n), making search O(n).")
    print("- AVL trees self-balance using rotations.")
    print("- AVL balance factors are -1, 0, or 1; outside that range, rebalance.")
    print("- A splay tree moves each looked-up node to the root: amortized")
    print("  O(log n) per search, but no guarantee for a single operation.")
    print("- A B-tree holds many keys per node and is wide and shallow, which")
    print("  suits databases where disk access is costly.")
    print("- This file demonstrates concepts; it is not a complete AVL tree,")
    print("  splay tree, or B-tree.")


if __name__ == "__main__":
    main()
