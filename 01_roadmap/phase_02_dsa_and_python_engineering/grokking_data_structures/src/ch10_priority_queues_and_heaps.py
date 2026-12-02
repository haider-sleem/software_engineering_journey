"""
Chapter 10 — Priority Queues and Heaps
Grokking Data Structures

The Story:
Priyanka manages bugs reported by software engineers.
At first, she uses a regular queue, but soon realizes that
critical bugs must be handled before less important ones.

This leads her to Priority Queues, and eventually to Heaps.
"""


# ============================================================
# 1. THE PROBLEM: A REGULAR QUEUE IS NOT ENOUGH
# ============================================================

"""
A regular queue follows FIFO:
First In, First Out.

But imagine these bugs arrive in this order:

1. Minor UI issue
2. Database password exposed
3. Typographical error

Should Priyanka fix them in arrival order?

No. The exposed password is much more urgent.

She needs a Priority Queue.
"""


# ============================================================
# 2. PRIORITY QUEUE: THE ABSTRACT DATA TYPE
# ============================================================

"""
A Priority Queue stores elements together with their priorities.

Its main operations are:

- insert(element, priority):
    Add an element with a priority.

- top():
    Remove and return the highest-priority element.

The ADT defines WHAT these operations do,
not HOW they are implemented.


Possible implementations:

| Implementation       | insert() | top() |
|-----------------------|----------|-------|
| Sorted static array   | O(n)     | O(1)  |
| Unsorted static array | O(1)     | O(n)  |
| Sorted linked list    | O(n)     | O(1)  |
| Unsorted linked list  | O(1)     | O(n)  |

Sorted structures make extraction fast but insertion slow.
Unsorted structures make insertion fast but extraction slow.

We need a better balance.
"""


# ============================================================
# 3. THE SOLUTION: PARTIAL ORDERING WITH A HEAP
# ============================================================

"""
A Heap maintains only the ordering information it needs.

A binary heap has three properties:

1. Binary Tree:
   Each node has at most two children.

2. Almost Complete Tree:
   Every level is full except possibly the last.
   The last level is filled from left to right.

3. Heap Property:
   Every parent has priority greater than or equal
   to the priorities of its children.

Therefore, the root always contains the highest-priority element.

A heap is NOT a fully sorted structure.
It only maintains partial ordering.

Because it is almost complete, its height is O(log n).
"""


# ============================================================
# 4. HOW A TREE BECOMES AN ARRAY
# ============================================================

"""
A heap is conceptually a tree, but we store it in a Python list.

We assign indexes level by level, from left to right.

For a node at index i:

Parent:       (i - 1) // 2
Left child:   2 * i + 1
Right child:  2 * i + 2

The almost-complete structure guarantees that the array
contains no gaps between its elements.
"""


# ============================================================
# 5. BUILDING THE HEAP
# ============================================================


class Heap:
    """
    A binary heap implemented using a Python list.

    The element_priority function determines the priority
    of each element. It must return values that can be compared
    with < and > (for example, numbers).

    The element with the highest priority stays at the root.

    Implementation note: the heap operations themselves take O(log n)
    for insert() and top(). However, a Python list is a dynamic array.
    Both append() and pop() at the end are O(1) amortized, but may
    occasionally trigger a resize. Therefore, insert() and top() are
    O(log n) amortized, with O(n) worst-case time when a resize happens.
    """

    def __init__(self, elements=None, element_priority=lambda x: x):
        self._priority = element_priority

        if elements is not None and len(elements) > 0:
            self._heapify(elements)
        else:
            self._elements = []

    # --------------------------------------------------------
    # Helper methods: priority comparison and tree navigation
    # --------------------------------------------------------

    def _has_lower_priority(self, element_1, element_2):
        return self._priority(element_1) < self._priority(element_2)

    def _has_higher_priority(self, element_1, element_2):
        return self._priority(element_1) > self._priority(element_2)

    def _parent_index(self, index):
        return (index - 1) // 2

    def _left_child_index(self, index):
        return index * 2 + 1

    def _right_child_index(self, index):
        return index * 2 + 2

    # --------------------------------------------------------
    # Basic inspection methods
    # --------------------------------------------------------

    def __len__(self):
        return len(self._elements)

    def is_empty(self):
        return len(self._elements) == 0

    def peek(self):
        """
        Return the highest-priority element without removing it.

        Time Complexity: O(1)
        """

        if self.is_empty():
            raise ValueError("Cannot peek into an empty heap.")

        return self._elements[0]

    # --------------------------------------------------------
    # 6. INSERT: BUBBLE UP
    # --------------------------------------------------------

    def insert(self, element):
        """
        Add an element at the end of the array,
        then restore the heap property using Bubble Up.

        Time Complexity: O(log n) amortized (append() may resize the list)
        """

        self._elements.append(element)
        self._bubble_up(len(self._elements) - 1)

    def _bubble_up(self, index):
        """
        Move the new element upward until its parent
        has equal or higher priority.

        Instead of repeatedly swapping, we move parent
        elements down and place the new element once.
        """

        element = self._elements[index]

        while index > 0:
            parent_index = self._parent_index(index)
            parent = self._elements[parent_index]

            if self._has_higher_priority(element, parent):
                self._elements[index] = parent
                index = parent_index
            else:
                break

        self._elements[index] = element

    # --------------------------------------------------------
    # 7. TOP: PUSH DOWN
    # --------------------------------------------------------

    def top(self):
        """
        Remove and return the highest-priority element.

        Steps:
        1. Save the root.
        2. Move the last element to the root.
        3. Remove the last array element.
        4. Restore the heap property using Push Down.

        Time Complexity: O(log n) amortized (pop() may resize the list)
        """

        if self.is_empty():
            raise ValueError("Method top called on an empty heap.")

        if len(self) == 1:
            return self._elements.pop()

        highest_priority_element = self._elements[0]

        self._elements[0] = self._elements.pop()
        self._push_down(0)

        return highest_priority_element

    def _highest_priority_child_index(self, index):
        """
        Return the index of the highest-priority child.

        Return None if the node has no children.
        """

        left_index = self._left_child_index(index)
        right_index = self._right_child_index(index)

        if left_index >= len(self):
            return None

        if right_index >= len(self):
            return left_index

        if self._has_higher_priority(
            self._elements[left_index], self._elements[right_index]
        ):
            return left_index

        return right_index

    def _push_down(self, index):
        """
        Move an element downward until the heap property
        is restored.

        Always compare the element with its highest-priority
        child, not an arbitrary child.
        """

        element = self._elements[index]
        current_index = index

        while True:
            child_index = self._highest_priority_child_index(current_index)

            if child_index is None:
                break

            if self._has_lower_priority(element, self._elements[child_index]):
                self._elements[current_index] = self._elements[child_index]
                current_index = child_index
            else:
                break

        self._elements[current_index] = element

    # --------------------------------------------------------
    # 8. HEAPIFY: BUILD A HEAP IN LINEAR TIME
    # --------------------------------------------------------

    def _first_leaf_index(self):
        return len(self) // 2

    def _heapify(self, elements):
        """
        Build a heap from an existing, unordered collection.

        Strategy:
        1. Copy the input elements.
        2. Find the last internal node.
        3. Push down each internal node, moving backward
           toward the root.

        Every leaf is already a valid heap. The leaves are the nodes at
        indexes first_leaf_index through n - 1, so Push Down is applied
        only to the internal nodes.

        Processing parents from bottom to top ensures
        their child subtrees are already valid heaps.

        Time Complexity: O(n)
        """

        self._elements = list(elements)

        last_internal_node_index = self._first_leaf_index() - 1

        for index in range(last_internal_node_index, -1, -1):
            self._push_down(index)


# ============================================================
# 9. PRIYANKA'S BUG MANAGEMENT SYSTEM
# ============================================================

"""
Now Priyanka can use the Heap as a Priority Queue.

Each bug is represented by:

(description, priority)

A higher number means a more urgent bug.

For example:
1 = Desired
2 = Needed
3 = Urgent
4 = Critical

The heap does not need to know what these labels mean.
It only needs a function that determines element priority.

Additional note (beyond the book): if two bugs have the same priority,
the ADT does not say which one comes out first. A binary heap does not
preserve insertion order for equal priorities.
"""


def demonstrate_bug_queue():
    bug_queue = Heap(element_priority=lambda bug: bug[1])

    bug_queue.insert(("Minor UI issue", 1))
    bug_queue.insert(("Database performance issue", 2))
    bug_queue.insert(("Broken login", 3))
    bug_queue.insert(("Exposed database password", 4))

    print("\n--- Priyanka's Bug Queue ---")

    print("Next bug:", bug_queue.peek())

    print("\nProcessing bugs by priority:")

    while not bug_queue.is_empty():
        bug = bug_queue.top()
        print(bug)


# ============================================================
# 10. MAX-HEAP AND MIN-HEAP THROUGH PRIORITY FUNCTIONS
# ============================================================

"""
A Max-Heap places the largest value at the root.

A Min-Heap places the smallest value at the root.

The book's approach is to define priority explicitly.

For a Max-Heap:
    priority(x) = x

For a Min-Heap:
    priority(x) = -x

The heap implementation itself does not need to change.
"""


def demonstrate_max_and_min_heaps():
    numbers = [7, 2, 9, 1, 5]

    max_heap = Heap(numbers)
    min_heap = Heap(numbers, element_priority=lambda x: -x)

    print("\n--- Max-Heap ---")
    print([max_heap.top() for _ in range(len(max_heap))])

    print("\n--- Min-Heap ---")
    print([min_heap.top() for _ in range(len(min_heap))])


# ============================================================
# 11. FIND THE K LARGEST ELEMENTS
# ============================================================

"""
Mario wants to find the k largest frequency counts among the lottery numbers.

Sorting all n elements is one possible solution:

    O(n log n + k)

Another solution is to:
1. Heapify all elements.
2. Extract the largest k elements.

    O(n + k log n) time
    O(n) additional space

Kim proposes a better solution:

Keep a Min-Heap containing only k elements.

The root is always the smallest element among the
k largest elements found so far.

For each new element:
- If the heap contains fewer than k elements, insert it.
- Otherwise, compare it with the root.
- If it is larger, remove the root and insert the new element.
- If it is not larger, ignore it.

This keeps the heap small.
"""


def k_largest_elements(arr, k):
    """
    Return the k largest elements using a heap of size k.

    Each heap element is represented as:
        (original_index, value)

    The negative value makes the smallest value have
    the highest heap priority, so it stays at the root.

    Returns a list of (original_index, value) tuples, ordered from the
    smallest to the largest value. The index is carried along only to
    show where each value came from; it does not affect the priority.

    Ties: a value equal to the current smallest does not replace it. If
    several values tie at the cutoff, which of them are returned is not
    specified (the heap does not preserve insertion order for ties).

    Time Complexity: O(n log k), assuming k >= 2.
        Each of the n elements costs at most O(log k) of heap work, and
        the final k calls to top() cost O(k log k), which is at most
        O(n log k). Returning the heap's elements without extracting
        them one by one would cost only O(k), giving O(n log k + k).
    Additional Space: O(k)
    """

    if not 0 <= k <= len(arr):
        raise ValueError("k must be between 0 and len(arr).")

    if k == 0:
        return []

    heap = Heap(element_priority=lambda element: -element[1])

    for index, value in enumerate(arr):
        if len(heap) >= k:
            # The root is the smallest value in the heap.
            if heap.peek()[1] < value:
                heap.top()
                heap.insert((index, value))

        else:
            heap.insert((index, value))

    return [heap.top() for _ in range(k)]


def demonstrate_k_largest():
    lottery_frequencies = [12, 45, 7, 30, 80, 22, 65, 10]

    result = k_largest_elements(lottery_frequencies, 3)

    print("\n--- Three Largest Frequencies ---")
    print(result)


# ============================================================
# 12. RUN THE STORY
# ============================================================

if __name__ == "__main__":
    demonstrate_bug_queue()

    demonstrate_max_and_min_heaps()

    demonstrate_k_largest()
