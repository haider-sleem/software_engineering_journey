from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 1- Source: https://neetcode.io/problems/depth-of-binary-tree/history?list=neetcode150&submissionIndex=0


def maxDepth(root: Optional[TreeNode]) -> int:
    """
    Calculate the maximum depth (height) of a binary tree.

    The maximum depth is the number of nodes along the longest path from the
    root node down to the farthest leaf node. Uses a recursive depth-first
    search (DFS) approach.

    Args:
        root (Optional[TreeNode]): The root node of the binary tree.

    Returns:
        int: The maximum depth of the tree. Returns 0 if the tree is empty.
    """

    def visit(node):
        if node is None:
            return 0

        # Recursively find the depth of the left subtree
        left_height = visit(node.left)

        # Recursively find the depth of the right subtree
        right_height = visit(node.right)

        # Return the maximum depth between left and right subtrees plus 1 for the current node
        return 1 + max(left_height, right_height)

    return visit(root)


# 2- Source: https://neetcode.io/problems/invert-a-binary-tree/question?list=neetcode150


def invertTree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """
    Invert a binary tree (swap left and right children for every node).

    This is an iterative approach using a stack (DFS-like traversal)
    to visit each node, swap its left and right children, and push
    the children back into the stack for further processing.

    Args:
        root (Optional[TreeNode]): The root node of the binary tree.

    Returns:
        Optional[TreeNode]: The root node of the inverted binary tree.
    """
    # Base case: if the tree is empty, return None
    if root is None:
        return None

    next_current = [root]

    while next_current:
        current = next_current.pop()

        # Swap left and right children
        current.left, current.right = current.right, current.left

        # Save left child to the stack if it exists
        if current.left is not None:
            next_current.append(current.left)

        # Save right child to the stack if it exists
        if current.right is not None:
            next_current.append(current.right)

    return root


# 3- Source: https://neetcode.io/problems/valid-binary-search-tree/question?list=neetcode150


def isValidBST(root: Optional[TreeNode]) -> bool:
    """
    Determine if a binary tree is a valid binary search tree (BST).

    This is an iterative approach using a stack to track node values
    along with their valid boundary ranges (minimum and maximum limits).

    Args:
        root (Optional[TreeNode]): The root node of the binary tree.

    Returns:
        bool: True if the tree is a valid BST, False otherwise.
    """
    # Base case: an empty tree is a valid BST
    if root is None:
        return True

    # Initialize the stack with the root and its initial infinite boundaries
    next_current = [(root, float("-inf"), float("inf"))]

    while next_current:
        current, low, high = next_current.pop()

        # Validate if the current node's value violates the BST boundaries
        if current.val <= low or current.val >= high:
            return False

        # Push the left child to the stack with updated upper bound (current.val)
        if current.left is not None:
            next_current.append((current.left, low, current.val))

        # Push the right child to the stack with updated lower bound (current.val)
        if current.right is not None:
            next_current.append((current.right, current.val, high))

    return True
