"""Binary trees: study and interview reference (Python 3.10+).

n = number of nodes, h = height, w = maximum width.
Height is measured in nodes: empty = 0, leaf = 1.
Complexities exclude returned traversal lists unless stated otherwise.
BSTs use distinct integer keys; duplicate insertions are ignored.
BST search/insert/delete cost O(h): O(log n) when balanced, O(n) worst case.
Recursive algorithms may exceed Python's recursion limit on skewed trees.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import heapq


@dataclass
class TreeNode:
    value: int
    left: TreeNode | None = None
    right: TreeNode | None = None


# 1. DEPTH-FIRST TRAVERSALS (DFS)
# Recursive traversals: O(n) time, O(h) auxiliary space.
# Accumulate in one list to avoid expensive repeated list concatenation.

def inorder_recursive(root: TreeNode | None) -> list[int]:
    """Left -> Root -> Right. Sorted order for a valid BST."""
    result = []

    def visit(node):
        if node is not None:
            visit(node.left)
            result.append(node.value)
            visit(node.right)

    visit(root)
    return result


def preorder_recursive(root: TreeNode | None) -> list[int]:
    """Root -> Left -> Right. Useful for reconstruction."""
    result = []

    def visit(node):
        if node is not None:
            result.append(node.value)
            visit(node.left)
            visit(node.right)

    visit(root)
    return result


def postorder_recursive(root: TreeNode | None) -> list[int]:
    """Left -> Right -> Root. Useful for bottom-up calculations."""
    result = []

    def visit(node):
        if node is not None:
            visit(node.left)
            visit(node.right)
            result.append(node.value)

    visit(root)
    return result


# Iterative DFS: O(n) time, O(h) auxiliary space.

def inorder_iterative(root: TreeNode | None) -> list[int]:
    result, stack = [], []
    current = root
    while current is not None or stack:
        while current is not None:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


def preorder_iterative(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    result, stack = [], [root]
    while stack:
        node = stack.pop()
        result.append(node.value)
        # Push right first because the stack is LIFO.
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return result


def postorder_iterative(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    result, stack = [], [(root, False)]
    while stack:
        node, expanded = stack.pop()
        if expanded:
            result.append(node.value)
        else:
            stack.append((node, True))
            if node.right is not None:
                stack.append((node.right, False))
            if node.left is not None:
                stack.append((node.left, False))
    return result


# 2. BREADTH-FIRST TRAVERSAL (BFS)

def levelorder_iterative(root: TreeNode | None) -> list[list[int]]:
    """O(n) time, O(w) auxiliary space. FIFO queue, one level at a time."""
    if root is None:
        return []
    queue = deque([root])
    result = []
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level)
    return result


def levelorder_recursive(root: TreeNode | None) -> list[list[int]]:
    """O(n) time, O(h) auxiliary space. DFS grouping by depth, not queue BFS."""
    result = []

    def visit(node, depth):
        if node is None:
            return
        if depth == len(result):
            result.append([])
        result[depth].append(node.value)
        visit(node.left, depth + 1)
        visit(node.right, depth + 1)

    visit(root, 0)
    return result


# 3. GENERAL BINARY TREE OPERATIONS

def search_binary_tree(root: TreeNode | None, target: int) -> bool:
    """O(n) worst-case time, O(h) space. No ordering assumption."""
    if root is None:
        return False
    return (root.value == target or search_binary_tree(root.left, target)
            or search_binary_tree(root.right, target))


def tree_height(root: TreeNode | None) -> int:
    """O(n) time, O(h) space."""
    if root is None:
        return 0
    return 1 + max(tree_height(root.left), tree_height(root.right))


def count_nodes(root: TreeNode | None) -> int:
    """O(n) time, O(h) space."""
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


def is_balanced(root: TreeNode | None) -> bool:
    """O(n) time, O(h) space. Return -1 for an unbalanced subtree."""
    def height(node):
        if node is None:
            return 0
        left = height(node.left)
        if left == -1:
            return -1
        right = height(node.right)
        if right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return height(root) != -1


def minimum_depth(root: TreeNode | None) -> int:
    """O(n) worst-case time, O(w) space. BFS finds nearest leaf first."""
    if root is None:
        return 0
    queue = deque([(root, 1)])
    while queue:
        node, depth = queue.popleft()
        if node.left is None and node.right is None:
            return depth
        for child in (node.left, node.right):
            if child is not None:
                queue.append((child, depth + 1))
    return 0


# 4. BINARY SEARCH TREE OPERATIONS

def bst_search_recursive(root: TreeNode | None, target: int) -> TreeNode | None:
    """O(h) time, O(h) space."""
    if root is None or root.value == target:
        return root
    if target < root.value:
        return bst_search_recursive(root.left, target)
    return bst_search_recursive(root.right, target)


def bst_search_iterative(root: TreeNode | None, target: int) -> TreeNode | None:
    """O(h) time, O(1) space."""
    while root is not None:
        if root.value == target:
            return root
        root = root.left if target < root.value else root.right
    return None


def bst_insert_recursive(root: TreeNode | None, value: int) -> TreeNode:
    """O(h) time and space. Always assign the returned root."""
    if root is None:
        return TreeNode(value)
    if value < root.value:
        root.left = bst_insert_recursive(root.left, value)
    elif value > root.value:
        root.right = bst_insert_recursive(root.right, value)
    return root


def bst_insert_iterative(root: TreeNode | None, value: int) -> TreeNode:
    """O(h) time, O(1) auxiliary space."""
    if root is None:
        return TreeNode(value)
    current = root
    while True:
        if value == current.value:
            break
        if value < current.value:
            if current.left is None:
                current.left = TreeNode(value)
                break
            current = current.left
        else:
            if current.right is None:
                current.right = TreeNode(value)
                break
            current = current.right
    return root


def bst_min(root: TreeNode | None) -> TreeNode | None:
    """O(h) time, O(1) space. Leftmost node."""
    while root is not None and root.left is not None:
        root = root.left
    return root


def bst_max(root: TreeNode | None) -> TreeNode | None:
    """O(h) time, O(1) space. Rightmost node."""
    while root is not None and root.right is not None:
        root = root.right
    return root


def bst_delete_recursive(root: TreeNode | None, value: int) -> TreeNode | None:
    """O(h) time and space. Handles zero, one and two children."""
    if root is None:
        return None
    if value < root.value:
        root.left = bst_delete_recursive(root.left, value)
    elif value > root.value:
        root.right = bst_delete_recursive(root.right, value)
    else:
        # Leaf or only right child.
        if root.left is None:
            return root.right
        # Only left child.
        if root.right is None:
            return root.left
        # Two children: copy the inorder successor and remove it.
        successor = bst_min(root.right)
        root.value = successor.value
        root.right = bst_delete_recursive(root.right, successor.value)
    return root


def bst_delete_iterative(root: TreeNode | None, value: int) -> TreeNode | None:
    """O(h) time, O(1) auxiliary space."""
    parent, node = None, root
    while node is not None and node.value != value:
        parent = node
        node = node.left if value < node.value else node.right
    if node is None:
        return root
    if node.left is not None and node.right is not None:
        successor_parent, successor = node, node.right
        while successor.left is not None:
            successor_parent, successor = successor, successor.left
        node.value = successor.value
        parent, node = successor_parent, successor
    child = node.left if node.left is not None else node.right
    if parent is None:
        return child
    if parent.left is node:
        parent.left = child
    else:
        parent.right = child
    return root


def is_valid_bst(root: TreeNode | None) -> bool:
    """O(n) time, O(h) space. Check global bounds, not just children."""
    def validate(node, lower, upper):
        if node is None:
            return True
        if lower is not None and node.value <= lower:
            return False
        if upper is not None and node.value >= upper:
            return False
        return (validate(node.left, lower, node.value)
                and validate(node.right, node.value, upper))

    return validate(root, None, None)


# 5. TREE RECONSTRUCTION
# Distinct values required. Index map avoids O(n^2) searches and slicing.
# Both algorithms: O(n) time, O(n) auxiliary space (map + recursion).

def _traversal_indices(order: list[int], inorder: list[int]) -> dict[int, int]:
    if (len(order) != len(inorder) or len(set(inorder)) != len(inorder)
            or set(order) != set(inorder)):
        raise ValueError('Traversals must contain the same distinct values')
    return {value: i for i, value in enumerate(inorder)}


def build_from_preorder_inorder(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    """Read preorder forward: root, left, right."""
    indices = _traversal_indices(preorder, inorder)
    cursor = 0

    def build(left, right):
        nonlocal cursor
        if left > right:
            return None
        value = preorder[cursor]
        cursor += 1
        mid = indices[value]
        if not left <= mid <= right:
            raise ValueError('Inconsistent traversals')
        node = TreeNode(value)
        node.left = build(left, mid - 1)
        node.right = build(mid + 1, right)
        return node

    return build(0, len(inorder) - 1)


def build_from_postorder_inorder(postorder: list[int], inorder: list[int]) -> TreeNode | None:
    """Read postorder backward: root, right, left."""
    indices = _traversal_indices(postorder, inorder)
    cursor = len(postorder) - 1

    def build(left, right):
        nonlocal cursor
        if left > right:
            return None
        value = postorder[cursor]
        cursor -= 1
        mid = indices[value]
        if not left <= mid <= right:
            raise ValueError('Inconsistent traversals')
        node = TreeNode(value)
        node.right = build(mid + 1, right)
        node.left = build(left, mid - 1)
        return node

    return build(0, len(inorder) - 1)


# 6. TREE VARIANTS
# AVL: maintains height difference <= 1 at every node using rotations.
# Red-black: uses color invariants and rotations; height remains O(log n).
# Both guarantee O(log n) search, insertion and deletion when fully implemented.
# Below is an AVL insertion example (not a complete AVL deletion implementation).

@dataclass
class AVLNode:

    
    value: int
    left: AVLNode | None = None
    right: AVLNode | None = None
    height: int = 1


def _avl_height(node):
    return node.height if node is not None else 0


def _update_height(node):
    node.height = 1 + max(_avl_height(node.left), _avl_height(node.right))


def _rotate_right(node):
    pivot = node.left
    node.left = pivot.right
    pivot.right = node
    _update_height(node)
    _update_height(pivot)
    return pivot


def _rotate_left(node):
    pivot = node.right
    node.right = pivot.left
    pivot.left = node
    _update_height(node)
    _update_height(pivot)
    return pivot


def avl_insert(root: AVLNode | None, value: int) -> AVLNode:
    """O(log n) time and stack space; each rotation is O(1)."""
    if root is None:
        return AVLNode(value)
    if value < root.value:
        root.left = avl_insert(root.left, value)
    elif value > root.value:
        root.right = avl_insert(root.right, value)
    else:
        return root
    _update_height(root)
    balance = _avl_height(root.left) - _avl_height(root.right)
    if balance > 1:
        if value > root.left.value:  # Left-right case
            root.left = _rotate_left(root.left)
        return _rotate_right(root)
    if balance < -1:
        if value < root.right.value:  # Right-left case
            root.right = _rotate_right(root.right)
        return _rotate_left(root)
    return root


def min_heap_example(values: list[int]) -> list[int]:
    """Heapify O(n), peek O(1), push/pop O(log n).
    Draining the heap costs O(n log n); this example uses O(n) extra space.
    A heap is a complete binary tree, not a BST.
    """
    heap = values.copy()
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]
