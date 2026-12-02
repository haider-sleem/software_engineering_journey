# Chapter 10 — Priority Queues and Heaps

> *Grokking Data Structures — Marcello La Rocca*

## 1. Priority Queues

A regular queue follows the **FIFO (First In, First Out)** policy: the oldest element is processed first.

A **Priority Queue** generalizes this idea. Instead of processing elements according to their insertion order, it processes them according to their priority.

For example, in an emergency room, the most urgent patient is treated first, regardless of arrival time.

### Priority Queue ADT

A priority queue stores:
- A sequence of elements.
- A priority associated with each element.

It provides two main operations:

- `insert(x, p)`: Adds element `x` with priority `p`.
- `top()`: Removes and returns the element with the highest priority.

The ADT defines *what* these operations do, not *how* they are implemented.

Different names for `top()` include `pull_highest_priority_element` and `extract_max`.

### Priority Queues vs. Regular Queues and Stacks

By choosing an appropriate priority, a priority queue can behave like other containers:

- FIFO queue: Older elements receive higher priority.
- LIFO stack: Newer elements receive higher priority.

### Additional Note: Equal Priorities

> *Beyond the book's explanation; included for completeness.*

The ADT does not say which element comes out first when two elements have the same priority. A binary heap does not preserve insertion order among equal priorities. To get FIFO behavior for ties, include the arrival order (for example, a counter) as a secondary part of the priority.

## 2. Implementing a Priority Queue

There are two main strategies:

1. Keep elements sorted by priority.
2. Keep elements unsorted and search for the highest-priority element when needed.

### Sorted Arrays and Linked Lists

Elements are maintained in priority order.

- In a sorted linked list, elements are stored from highest priority at the head to lowest at the tail.
- In a sorted array, the highest-priority element is kept at the end to make its removal efficient.

The `top()` operation is fast because the highest-priority element is already in a known position.

However, `insert()` requires finding the correct position and maintaining the order.

### Unsorted Arrays and Linked Lists

Insertion is simple because a new element can be added wherever convenient.

However, `top()` must examine all elements to find the highest-priority one.

### Performance Comparison

| Implementation | insert() | top() | Dynamic Size |
|---|---:|---:|---|
| Sorted static array | O(n) | O(1) | No |
| Unsorted static array | O(1) | O(n) | No |
| Sorted linked list | O(n) | O(1) | Yes |
| Unsorted linked list | O(1) | O(n) | Yes |

Neither strategy provides good performance for both operations.

### Partial Ordering

A sorted array is **totally ordered**: the relative order of every pair of elements is known.

An unsorted array provides no ordering information.

Maintaining more ordering information requires more work. The key idea is to find a balance: maintain only enough ordering information to efficiently find the next highest-priority element.

This is called **partial ordering**, and it is the foundation of heaps.

## 3. Heaps

A **Heap** is a special tree-based data structure used to implement priority queues efficiently.

This chapter focuses on **binary heaps**.

A binary heap must satisfy three properties:

### Property 1: Binary Tree

Each node can have at most two children.

Binary heaps are not the only possible type of heap, but they are simple and sufficient for most common needs.

### Property 2: Almost Complete Tree

A heap must be an **almost complete binary tree**:

- Every level, except possibly the last, is completely filled.
- Nodes on the last level are placed as far left as possible.

This structure ensures that the tree remains compact and balanced.

### Property 3: Heap Property

Each node must have a priority greater than or equal to the priorities of its children.

In other words:

`priority(parent) >= priority(child)`

This guarantees that the highest-priority element is always at the root.

### Paths and Partial Ordering

Every path from the root to a leaf is ordered by priority.

However, elements in different branches are not necessarily ordered relative to each other.

A heap therefore maintains partial ordering rather than sorting all elements.

### Heap Height

Because a binary heap is almost complete, its height is logarithmic:

`O(log n)`

This is important because insertion and extraction can be performed by moving along a single path through the tree.

## 4. Max-Heaps and Min-Heaps

Two common heap variations are:

- **Max-Heap:** Each parent has a value greater than or equal to its children. The largest value is at the root.
- **Min-Heap:** Each parent has a value smaller than or equal to its children. The smallest value is at the root.

The book recommends thinking in terms of **priority**, rather than treating max-heaps and min-heaps as fundamentally different structures.

A heap always places the highest-priority element at the root.

For example, to make smaller numbers have higher priority, define:

`priority(x) = -x`

This allows the same heap implementation to support different priority rules.

## 5. Why Store a Heap in an Array?

Although a heap is conceptually a tree, it is usually implemented using an array.

The reason is its almost-complete structure.

If we assign indexes to nodes level by level, from left to right, starting at zero, the tree maps directly to a compact array without gaps.

For a node at index `i`:

| Relationship | Index |
|---|---|
| Parent | `(i - 1) // 2` |
| Left child | `2 * i + 1` |
| Right child | `2 * i + 2` |

These formulas allow us to navigate the tree without storing explicit pointers between nodes.

### Heap Implementation Helpers

A heap implementation can use helper methods to:

- Compare the priorities of two elements.
- Find a node's parent.
- Find its children.
- Identify the child with the highest priority.

The book uses an `element_priority` function to determine an element's priority. This separates priority rules from the heap's internal implementation.

> **Implementation Note:** The complexity analysis assumes the array has enough space. If the heap is stored in a Python `list` (a dynamic array), `insert()` and `top()` are `O(log n)` **amortized** rather than strictly worst-case, because the list may occasionally need to resize.

## 6. Inserting an Element

To insert a new element:

1. Append it to the end of the array.
2. Check whether its priority is higher than its parent's.
3. If it is, move the parent down and move the new element up.
4. Continue until the heap property is restored or the element reaches the root.

This operation is called **Bubble Up** (also known as Push Up).

The new element moves along a path from a leaf toward the root.

Because the maximum number of levels is logarithmic:

`insert() = O(log n)`

### Bubble Up Optimization

Instead of repeatedly swapping the new element with its parent, the implementation can move parent elements down and place the new element directly in its final position.

This avoids unnecessary assignments.

## 7. Extracting the Highest-Priority Element: top()

The `top()` operation removes and returns the root.

Simply deleting the root would break the heap's structure.

The book uses the following approach:

1. Save the root element to return it later.
2. Move the last element in the array to the root.
3. Remove the last array element.
4. Restore the heap property by moving the new root downward.

Moving the last element to the root preserves the almost-complete tree structure.

However, the heap property may still be violated.

### Push Down

To restore the heap property:

1. Find the child with the highest priority.
2. Compare that child with the current element.
3. If the child has higher priority, move the child up.
4. Continue down the tree.
5. Stop when the current element has sufficient priority or reaches a leaf.

The implementation handles nodes with:
- No children.
- Only one child.
- Two children.

When there are two children, it must select the higher-priority child.

The book also optimizes this operation by moving child elements upward and placing the original element in its final position, instead of repeatedly swapping.

### Edge Cases

- If the heap is empty, `top()` raises a `ValueError`.
- If the heap contains one element, `top()` simply removes and returns it.

Since Push Down traverses at most the height of the heap:

`top() = O(log n)`

### Peek

`peek()` returns the root without removing it.

Unlike `top()`, it does not modify the heap.

Accessing the root takes:

`O(1)`

The book uses `peek()` in its k-largest-elements example to inspect the smallest element in a min-heap before deciding whether to replace it.

## 8. Heapify

**Heapify** means building a valid heap from an existing array whose elements may be in any order.

It is specific to heaps and is not part of the general Priority Queue ADT.

### Simple Approaches

There are two straightforward ways to build a heap:

1. Sort the array from highest to lowest priority. An array sorted this way is already a valid heap.
2. Create an empty heap and insert all elements one by one.

Both approaches take:

`O(n log n)`

### Bottom-Up Heap Construction

A more efficient approach builds valid subheaps from the bottom upward.

The reasoning is:

- Every leaf is already a valid heap.
- Only internal nodes may violate the heap property.
- A subtree becomes a valid heap when its root is pushed down, assuming its child subtrees are already valid heaps.

The algorithm:

1. Copy the input elements into the heap's internal array.
2. Find the first leaf.
3. Start from the last internal node.
4. Apply Push Down to each internal node, moving backward toward the root.

The book uses:

`first_leaf_index = n // 2`

Therefore:

`last_internal_node_index = first_leaf_index - 1`

The nodes at indexes `first_leaf_index` through `n - 1` are leaves, and every leaf is already a valid heap. Push Down is therefore applied only to the internal nodes, from `first_leaf_index - 1` down to `0`.

The internal nodes must be processed from the last one to the root. This ensures that the children of each node are already valid heaps before processing their parent.

### Heapify Complexity

Although individual Push Down operations can take logarithmic time, most nodes are close to the leaves and require very little work.

The total number of comparisons and assignments is linear:

`heapify() = O(n)`

This is more efficient than sorting or inserting all elements individually.

## 9. Finding the K Largest Elements

The chapter demonstrates how a heap can efficiently find the `k` largest elements from an array of `n` elements.

Suppose we need the six most frequently drawn lottery numbers.

### Approach 1: Sorting

Sort all elements, then take the largest `k`.

Complexity:

`O(n log n + k)`

### Approach 2: Heapify and Extract

1. Build a heap containing all `n` elements.
2. Extract the highest-priority element `k` times.

Complexity:

`O(n + k log n)`

Additional space:

`O(n)`

### Approach 3: A Heap of Size K

A more efficient solution maintains a heap containing only the `k` largest elements found so far.

The approach uses a **Min-Heap**:

1. Create an empty heap.
2. Insert elements until the heap contains `k` elements.
3. For each remaining element:
   - Compare it with the root, which is the smallest element in the heap.
   - If the new element is larger, remove the root and insert the new element.
   - Otherwise, ignore the new element.
4. At the end, the heap contains the `k` largest elements.

The heap uses the opposite of each element's frequency as its priority, so the smallest frequency is at the root.

### Complexity

`O(n log k + k)` time

`O(k)` additional space

This approach avoids storing all `n` elements in the heap.

## 10. Complexity Summary

| Operation | Time Complexity |
|---|---:|
| Priority Queue insert using a heap | O(log n) |
| Priority Queue top using a heap | O(log n) |
| Heap peek | O(1) |
| Heapify | O(n) |
| Find k largest using a heap of size k | O(n log k + k) |
| Find k largest using sorting | O(n log n + k) |

The heap's logarithmic performance for insertion and extraction comes from its logarithmic height.

## 11. Key Takeaways

- A Priority Queue processes elements according to priority rather than insertion order.
- Its ADT provides `insert()` and `top()`.
- Sorted and unsorted arrays or linked lists have opposite performance tradeoffs.
- Partial ordering provides a balance between maintaining a fully sorted structure and storing no ordering information.
- A binary heap is an almost-complete binary tree that satisfies the heap property.
- The highest-priority element is always at the root.
- A heap is efficiently represented using an array because its structure has no gaps.
- `insert()` restores the heap property using Bubble Up.
- `top()` removes the root and restores the heap property using Push Down.
- Both `insert()` and `top()` take `O(log n)` time.
- `heapify()` builds a heap in `O(n)` time.
- A heap of size `k` can find the `k` largest elements in `O(n log k + k)` time and `O(k)` additional space.
