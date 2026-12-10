# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def diameterOfBinaryTree(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        diameter = 0
        heights = {None: 0}
        stack = [(root, False)]

        while stack:
            node, expanded = stack.pop()

            if not node:
                continue

            if expanded:
                left_height = heights[node.left]
                right_height = heights[node.right]
                diameter = max(diameter, left_height + right_height)
                heights[node] = 1 + max(left_height, right_height)
            else:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))

        return diameter


if __name__ == "__main__":
    solution = Solution()
    tests = [
        ("Empty tree", None, 0),
        ("Single node", TreeNode(1), 0),
        ("Example 1", TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3)), 3),
        ("Example 2", TreeNode(1, left=TreeNode(2)), 1),
        ("Two leaves", TreeNode(1, TreeNode(2), TreeNode(3)), 2),
        ("Left chain", TreeNode(1, left=TreeNode(2, left=TreeNode(3))), 2),
        ("Right chain", TreeNode(1, right=TreeNode(2, right=TreeNode(3))), 2),
        (
            "Zigzag chain",
            TreeNode(1, left=TreeNode(2, right=TreeNode(3, left=TreeNode(4)))),
            3,
        ),
        (
            "Full tree",
            TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
                     TreeNode(3, TreeNode(6), TreeNode(7))),
            4,
        ),
        (
            "Diameter does not pass through root",
            TreeNode(1, left=TreeNode(2,
                                     TreeNode(3, left=TreeNode(4)),
                                     TreeNode(5, right=TreeNode(6)))),
            4,
        ),
        ("Duplicate values", TreeNode(0, TreeNode(0), TreeNode(0)), 2),
    ]

    # Check the maximum allowed size without depending on Python recursion.
    deep_root = TreeNode(0)
    current = deep_root
    for value in range(1, 10000):
        current.right = TreeNode(value)
        current = current.right
    tests.append(("10,000-node chain", deep_root, 9999))

    for name, root, expected in tests:
        actual = solution.diameterOfBinaryTree(root)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{name}: {actual} (expected {expected}) - {status}")

# Given the root of a binary tree, return the length of the diameter of the tree.
#
# The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.
#
# The length of a path between two nodes is represented by the number of edges between them.
#
#
#
# Example 1:
#
#
# Input: root = [1,2,3,4,5]
# Output: 3
# Explanation: 3 is the length of the path [4,2,1,3] or [5,2,1,3].
# Example 2:
#
# Input: root = [1,2]
# Output: 1
#
#
# Constraints:
#
# The number of nodes in the tree is in the range [1, 104].
# -100 <= Node.val <= 100
