# Chapter 11 — Binary Search Trees: A Balanced Container

> *Grokking Data Structures — Marcello La Rocca*

## 1. What Makes a Tree?

A **tree** is a composite data structure made of nodes connected by links. Each node stores a value and may have links to child nodes.

### Basic terminology

- **Root:** The node with no parent.
- **Parent / Child:** Nodes directly connected by a parent-child link.
- **Leaf:** A node with no children.
- **Internal node:** A node with one or more children.
- **Ancestor / Descendant:** Nodes above or below another node along a path.
- **Siblings:** Nodes sharing the same parent.
- **Subtree:** A node together with all its descendants.
- **Height:** The length of the longest path from the root to a leaf, measured in links.

A well-formed tree has exactly one parent for every node except the root, which has none. There are no cycles, and each node is reachable from the root through a unique path.

### Trees vs. Linked Lists

A linked list represents a linear sequence: each node has a successor link. A tree represents branching relationships, where a node may have multiple children.

Trees are useful for hierarchical relationships and branching choices. Examples include decision trees, random forests, heaps, B-trees, and kd-trees.

## 2. Binary Trees

A **binary tree** restricts each node to at most two children:

- Left child
- Right child

A node may have zero, one, or two children. The distinction between left and right matters in some binary trees, but not all.

A **binary search tree (BST)** adds an ordering rule to a binary tree, making it useful as a general-purpose container.

## 3. Binary Search Tree (BST)

A BST stores values according to the **BST property**:

For any node containing value `v`:

- Every value in its left subtree is `<= v`.
- Every value in its right subtree is `> v`.

The rule applies to the entire subtrees, not just the immediate children.

Duplicates are placed on the left in the chapter's implementation. This is a convention; the important requirement is to handle duplicates consistently.

### Why use a BST?

A BST can provide fast searching, similar to binary search on a sorted array. Unlike a sorted array, it can also support insertion and deletion without shifting a sequence of elements.

The trade-off is that trees require extra memory for links and are more complex to implement.

## 4. BST Implementation Structure

The chapter separates the implementation into two classes:

- **`Node`:** Represents a value and its left and right child references.
- **`BinarySearchTree`:** Provides the public interface and stores the root reference.

A node's value is treated as immutable in the presented design. This is a design choice of the chapter's implementation, not a rule for all BSTs. Its child links can change when the tree is modified.

An empty BST has `root = None`.

## 5. Searching

To search for a target:

1. Start at the root.
2. If the target equals the current node's value, the search succeeds.
3. If the target is smaller, move to the left child.
4. If the target is greater, move to the right child.
5. If the required child does not exist, the target is absent.

The BST property eliminates one subtree at each comparison. However, the efficiency depends on the tree's height.

## 6. Insertion

To insert a value:

1. Start at the root.
2. Compare the value with the current node.
3. Move left if the value is smaller than or equal to the current value.
4. Move right if it is greater.
5. Insert the new node at the first available position.

Insertion preserves the BST property, but it does not automatically preserve balance.

The order in which values are inserted affects the resulting shape of the tree.

## 7. Traversal

Traversal means visiting the nodes of a tree in a defined order.

The chapter describes three depth-first traversal orders:

- **Pre-order:** Visit the node, then its left subtree, then its right subtree.
- **Post-order:** Visit the left subtree, then the right subtree, then the node.
- **In-order:** Visit the left subtree, then the node, then the right subtree.

For a BST, **in-order traversal produces the values in sorted order**.

For a three-node tree with root `B`, left child `A`, and right child `C`:

- Pre-order: `B A C`
- Post-order: `A C B`
- In-order: `A B C`

## 8. Minimum and Maximum

The BST property makes these operations straightforward:

- **Minimum:** Follow left-child links until no left child exists.
- **Maximum:** Follow right-child links until no right child exists.

The final node reached contains the minimum or maximum value, respectively.

## 9. Deletion

Deletion is more complicated than searching or insertion because the tree must remain valid after removing a node.

### Case 1: Deleting a leaf

Remove the link from the parent to the leaf. If the leaf is the root, the tree becomes empty.

### Case 2: Deleting a node with one child

Connect the node's parent directly to its child, bypassing the deleted node. If the deleted node is the root, update the root reference to its child.

The child's subtree is preserved.

### Case 3: Deleting a node with two children

The chapter replaces the node's value with its **predecessor within that node's subtree**:

1. Find the maximum value in the node's left subtree.
2. Replace the target node's value with that predecessor's value.
3. Delete the predecessor node from its original position.

The predecessor cannot have a right child, so removing it reduces to one of the simpler deletion cases.

This strategy preserves the BST property, but repeatedly choosing predecessors can contribute to imbalance.

## 10. Predecessor and Successor

For a collection without duplicates:

- **Predecessor:** The greatest value smaller than the given value.
- **Successor:** The smallest value greater than the given value.

### Finding the predecessor

- If the node has a left subtree, its predecessor is the maximum of that subtree.
- Otherwise, move upward until you reach a node that is the right child of its parent. That parent is the predecessor. (If the starting node is already a right child, its parent is the predecessor.)
- If you reach the root without ever moving up from a right child, the node is the minimum and has no predecessor.

Finding a predecessor without parent links can require backtracking or additional traversal.

### Finding the successor

- If the node has a right subtree, its successor is the minimum of that subtree.
- Otherwise, move upward until you reach a node that is the left child of its parent. That parent is the successor. (If the starting node is already a left child, its parent is the successor.)
- If you reach the root without ever moving up from a left child, the node is the maximum and has no successor.

Duplicates complicate predecessor handling, so the chapter discusses them separately.

Both operations take `O(h)` time, where `h` is the tree's height.

## 11. BST Performance

Let:

- `n` = number of nodes
- `h` = height of the tree

The main BST operations—search, insertion, deletion, minimum, maximum, predecessor, and successor—take `O(h)` time.

| Operation | General BST | Balanced (`h = O(log n)`) | Skewed (`h = O(n)`) |
|---|---|---|---|
| Search | `O(h)` | `O(log n)` | `O(n)` |
| Insertion | `O(h)` | `O(log n)` | `O(n)` |
| Deletion | `O(h)` | `O(log n)` | `O(n)` |
| Minimum / Maximum | `O(h)` | `O(log n)` | `O(n)` |
| Predecessor / Successor | `O(h)` | `O(log n)` | `O(n)` |

A balanced tree has logarithmic height. A skewed tree with `n` nodes can reach a height of `n - 1` (measured in links), which is `O(n)`.

A BST therefore does **not** guarantee logarithmic performance merely because it follows the BST property.

## 12. Why BSTs Become Unbalanced

### Adversarial insertion sequences

Inserting values in ascending or descending order can produce a tree that resembles a linked list.

For example, inserting `1, 2, 3, 4, 5` in that order creates a right-skewed tree.

The height becomes proportional to the number of nodes, eliminating the expected search advantage.

Partially ordered insertion sequences can also create substantial imbalance.

### Duplicates and deletion

The chapter identifies two additional sources of imbalance:

- Sending duplicates consistently to the left can make the left branches larger on average.
- Always replacing deleted nodes with the maximum of the left subtree can gradually skew the tree toward the right.

### Possible mitigation

If the insertion sequence is under our control, shuffling it can reduce the likelihood of an ordered sequence creating a highly skewed tree.

Randomly alternating between predecessor and successor when replacing deleted values can also help.

However, these are heuristics: **they do not guarantee a maximum tree height**.

## 13. Balanced Trees

A binary tree is **height-balanced** when, at every node:

1. The heights of its left and right subtrees differ by at most one.
2. Both subtrees are themselves balanced.

Height-balanced is one strict definition of balance. Balanced search trees in general are structures that guarantee a logarithmic height; they do not all enforce the strict rule that subtree heights differ by at most one.

The chapter introduces balanced search trees as structures that address the limitations of ordinary BSTs.

It mentions:

- **Randomized heaps:** A randomized approach discussed as a way to obtain a nondeterministically balanced search tree.
- **Red-black trees**
- **2–3 trees**

These are references to more advanced structures; the chapter does not develop their full implementations.

With a balanced binary search tree (BBST), the height is guaranteed to be `O(log n)`, so search, insertion, deletion, and the other height-dependent operations have logarithmic running time.

## Key Takeaways

- Trees represent branching and hierarchical relationships.
- A binary tree allows at most two children per node.
- A BST adds an ordering rule that makes searching efficient when the tree is balanced.
- In-order traversal of a BST returns sorted values.
- Deletion has three cases; deleting a node with two children requires replacing it with a suitable value.
- BST operations take `O(h)`, not automatically `O(log n)`.
- Ordered insertion and repeated deletion choices can create skewed trees.
- Balanced search trees provide a height guarantee and protect logarithmic performance.
