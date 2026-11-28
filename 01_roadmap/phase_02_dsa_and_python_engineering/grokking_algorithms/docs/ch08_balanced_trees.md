# Chapter 8 — Balanced Trees

> *Grokking Algorithms, 2nd Edition — Aditya Bhargava*

## 1. Why Trees?

Trees are data structures that organize values hierarchically.

They are useful because the simpler structures each have a weakness:

| Structure | Search | Insertion |
|---|---|---|
| Sorted array | `O(log n)` (binary search) | `O(n)` (elements must shift) |
| Linked list | `O(n)` | `O(1)` (at a known position, such as the front) |

We want a structure that is fast at both. A **balanced binary search tree** offers `O(log n)` for both search and insertion.

## 2. Binary Search Trees (BSTs)

A **Binary Search Tree (BST)** stores values so that, for every node:

- Every value in its left subtree is smaller than the node.
- Every value in its right subtree is larger than the node.

The rule applies to the **whole subtree**, not only to the node's direct children.

This ordering allows a search to discard an entire subtree at each step. In a balanced tree, that is about half of the remaining values.

## 3. Searching a Binary Search Tree

To search for a value:

1. Start at the root.
2. If the target equals the current node, it is found.
3. If the target is smaller, move left.
4. If the target is larger, move right.
5. If the required child does not exist, the target is absent.

Example:

```text
      10
     /  \
    5    15
     \
      7
```

To find `7`:

- `7 < 10` → move left.
- `7 > 5` → move right.
- Found `7`.

Note that `7` is the right child of `5`, yet it is still smaller than `10`, because it lies in `10`'s left subtree.

The BST ordering property avoids checking unrelated subtrees.

## 4. Tree Height and Performance

The **height** of a tree is the number of edges on its longest root-to-leaf path.

Two trees can contain the same number of nodes but have very different heights.

### Best-case shape

A tree with a balanced shape has height proportional to `log n`.

```text
       4
      / \
     2   6
    / \ / \
   1  3 5  7
```

### Worst-case shape

A tree can become a chain when values are inserted in sorted order.

```text
1
 \
  2
   \
    3
     \
      4
```

This tree behaves like a linked list.

| Tree shape | Height | Search time |
|---|---:|---:|
| Balanced | `O(log n)` | `O(log n)` |
| Highly skewed | `O(n)` | `O(n)` |

**Key idea:** A BST is not automatically fast. Its performance depends on its height.

## 5. Why Unbalanced Trees Are a Problem

Consider inserting increasingly large values:

```text
insert(1)
insert(2)
insert(3)
insert(4)
insert(5)
```

Each new value is larger than the previous one, so it repeatedly becomes a right child.

The result is a skewed tree whose height grows with the number of nodes.

Searching such a tree may require visiting almost every node. The BST has lost the main performance advantage that motivated using it.

## 6. Balancing a Tree

**Balancing** means maintaining a tree shape that prevents its height from growing unnecessarily.

The goal is to keep the height proportional to `log n`, so search and insertion remain efficient as the tree grows.

A perfectly balanced shape is not required for every operation; the important goal is to control the height.

A tree that keeps itself balanced automatically as values are inserted and deleted is called a **self-balancing tree**. The AVL tree, described next, is one example.

## 7. AVL Trees

An **AVL tree** is a self-balancing binary search tree. It keeps the ordinary BST ordering and adds one rule about shape:

- For every node, the heights of its left and right subtrees differ by at most 1.

Because of this rule, the height of an AVL tree with `n` nodes stays `O(log n)`, so the tree can never degrade into a chain.

### Balance Factor

The **balance factor** of a node measures how lopsided it is:

```text
balance factor = height(left subtree) − height(right subtree)
```

In an AVL tree, every node must have a balance factor of `-1`, `0`, or `1`. A positive value means the node is left-heavy; a negative value means it is right-heavy. *(Some sources use the opposite sign convention.)*

To maintain the rule:

1. Insert a value as in an ordinary BST.
2. Recompute the balance factor of each node on the path back up to the root.
3. If a balance factor reaches `2` or `-2`, that node is unbalanced; fix it with a **rotation**.

After insertion, the AVL tree updates the balance factors of the node's ancestors. According to the book, at most one rebalancing is needed.

Example: insert `1`, then `2`, then `3`.

- After `1` and `2`: node `1` has nothing on its left and one level on its right, so its balance factor is `-1`. Still allowed.
- After `3`: the right side of node `1` is now two levels deep while the left side is still empty, so its balance factor becomes `-2`. A rotation is needed.

## 8. Rotations

A **rotation** is a small, local rearrangement of a few nodes. It reduces the height on the tall side while keeping the BST ordering valid.

Example: inserting `1`, `2`, `3` in sorted order creates a chain whose right side is too tall.

```text
Before                    After a left rotation

1                              2
 \                            / \
  2                          1   3
   \
    3
```

In a **left rotation**, the right child moves up and the unbalanced node becomes its left child.

### Additional Note: More About Rotations

> *Beyond the book's explanation; included for completeness.*

- **Right rotation:** the mirror image of a left rotation, used when the left side is too tall.
- **The BST ordering is preserved:** reading the values in sorted order gives the same sequence before and after.
- **They are cheap:** a rotation changes only a constant number of links, so it takes `O(1)` time.
- **Double rotations:** sometimes the extra height is on the "inner" side, for example a left child whose taller subtree is on its right. In that case two rotations are needed: one on the child, then one on the unbalanced node.

## 9. Complexity and Performance

Let `n` be the number of nodes and `h` be the tree height.

Searching and inserting in a BST follow a path from the root, so each takes `O(h)` time.

- If `h = O(log n)`, each operation takes `O(log n)`.
- If `h = O(n)`, each operation can take `O(n)`.

An AVL tree keeps `h = O(log n)`, so search and insertion take `O(log n)`. The extra work of checking balance and rotating does not change that bound.

The central objective of balancing is to keep the height logarithmic, preserving efficient operations as the number of stored values increases.

### Additional Note: Deletion

> *Beyond the book's explanation; included for completeness.*

Deleting a value also follows a path from the root, so it too takes `O(h)` time: `O(log n)` in an AVL tree. Balance is restored after a deletion with the same kinds of rotations.

## 10. Splay Trees

A **splay tree** is a self-adjusting binary search tree. Instead of enforcing a shape rule, it reorganizes itself around how it is used:

- Whenever a node is looked up, it is moved to the root.
- Recently looked-up values tend to stay close to the root.

**Trade-off:**

- It does **not** guarantee `O(log n)` for a single operation; one operation can be slow.
- Over a sequence of `n` searches, the total time is guaranteed to be `O(n log n)`, giving an amortized `O(log n)` per search.

## 11. B-Trees

A **B-tree** is a generalized form of binary tree:

- A node can hold **more than one key** (kept in sorted order) and can have **more than two children**.
- An internal node with `k` keys has `k + 1` children; the keys separate the value ranges of the child subtrees.

Because each node has many children, a B-tree is wide and shallow: fewer levels to follow.

**Where it is used:** databases and storage systems. Reading a node from disk is slow (seek time), and a node is typically sized so that one read brings in many keys. A B-tree therefore reduces the cost of actually reaching the data.

### Additional Note: Leaf Depth

> *Beyond the book's explanation; included for completeness.*

In standard B-trees, all leaves are at the same depth, which keeps the tree balanced.

## 12. Key Takeaways

- A BST uses ordering to guide searches: everything in a node's left subtree is smaller, everything in its right subtree is larger.
- Sorted arrays search fast but insert slowly; linked lists insert fast but search slowly; a balanced BST offers `O(log n)` for both.
- Tree height, not just node count, determines the cost of search and insertion.
- A skewed BST can degrade to `O(n)`; sorted insertion can create a worst-case tree.
- An AVL tree keeps the subtree heights of every node within 1 (balance factor `-1`, `0`, or `1`), which keeps the height `O(log n)`; rotations restore balance.
- A splay tree moves each looked-up node to the root: no `O(log n)` guarantee for a single operation, but `O(log n)` amortized over a sequence.
- A B-tree has many keys and children per node, making it wide and shallow, which suits databases where disk access is costly.

## 13. Review Questions

1. Why can a BST with many nodes still have `O(n)` search time?
2. What happens when sorted values are inserted into an ordinary BST?
3. Why does keeping tree height at `O(log n)` improve search performance?
4. What rule does an AVL tree enforce for every node?
5. What does a rotation change, and what does it preserve?
6. After inserting `1`, `2`, `3` into an AVL tree, what does the tree look like, and why?
7. How is the balance factor of a node computed, and when is a rotation needed?
8. What does a splay tree guarantee for a single operation, and what for a sequence of operations?
9. Why is a B-tree a good fit for databases?
